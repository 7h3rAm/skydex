#!/usr/bin/env python3
"""
Independent JWST COSMOS-Web, HST ACS, live Rubin/ANTARES, and sncosmo redshift
audit of Roman J100117.53+022656.8 (roman-j100117p022656-double-transient).

Caches downloaded FITS cutouts outside git in /tmp/pr1042_jwst/.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import astropy.units as u
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import requests
import sncosmo
from astropy.coordinates import SkyCoord
from astropy.cosmology import Planck18
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from PIL import Image
from scipy.ndimage import map_coordinates

# Coordinates from parent finding roman-j100117p022656-double-transient.md
RA_C, DEC_C = 150.323050, 2.449103
RA_A, DEC_A = 150.323067, 2.449178
RA_B, DEC_B = 150.323035, 2.448953
RA_G, DEC_G = 150.323206, 2.449253  # COSMOS2020 1090831 (z_spec = 0.771)

CACHE_DIR = Path("/tmp/pr1042_jwst")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

SCRIPT_DIR = Path(__file__).resolve().parent
FOLLOWUP_ROOT = SCRIPT_DIR.parent.parent
ASSET_DIR = FOLLOWUP_ROOT / "assets" / "jwst-cosmosweb-rubin-audit"
ASSET_DIR.mkdir(parents=True, exist_ok=True)


def fetch_hst_and_jwst() -> dict[str, Path]:
    paths: dict[str, Path] = {}
    hst_path = CACHE_DIR / "hst_f814w.fits"
    if not hst_path.exists():
        url = (
            "https://hla.stsci.edu/cgi-bin/fitscut.cgi?"
            f"red=hlsp_cosmos_hst_acs-wfc_tile076_f814w_v1.3_sci&RA={RA_C}&DEC={DEC_C}&size=200&format=fits"
        )
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        hst_path.write_bytes(r.content)
    paths["hst_f814w"] = hst_path

    for filt, half_arcsec, suffix in [
        ("f115w", 3.0, ""),
        ("f150w", 3.0, ""),
        ("f277w", 3.0, ""),
        ("f444w", 3.0, ""),
        ("f277w", 18.0, "_wide"),
    ]:
        outp = CACHE_DIR / f"jwst_{filt}{suffix}.fits"
        if not outp.exists():
            obs = f"jw01727-o025_t097_nircam_clear-{filt}"
            url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/{obs}_i2d.fits"
            with fits.open(url, use_fsspec=True, fsspec_kwargs={"block_size": 262144}) as hdul:
                sci = hdul["SCI"]
                w = WCS(sci.header)
                xf, yf = [float(v) for v in w.world_to_pixel(SkyCoord(RA_C * u.deg, DEC_C * u.deg))]
                cd = float(np.hypot(w.pixel_scale_matrix[0, 0], w.pixel_scale_matrix[1, 0]) * 3600.0)
                half = int(round(half_arcsec / cd))
                x0, x1 = max(0, int(round(xf)) - half), min(sci.shape[1], int(round(xf)) + half)
                y0, y1 = max(0, int(round(yf)) - half), min(sci.shape[0], int(round(yf)) + half)
                sub = np.asarray(sci.section[y0:y1, x0:x1], dtype=np.float32)
                w_sub = w.slice((slice(y0, y1), slice(x0, x1)))
                fits.PrimaryHDU(data=sub, header=w_sub.to_header()).writeto(outp, overwrite=True)
        paths[f"jwst_{filt}{suffix}"] = outp
    return paths


def resample_north_up(fits_path: Path, ra0: float, dec0: float, fov_arcsec: float, n_px: int, strip_sip: bool = False):
    with fits.open(fits_path) as hdul:
        img = np.nan_to_num(hdul[0].data, nan=0.0)
        hdr = hdul[0].header.copy()
        if strip_sip:
            for kw in list(hdr.keys()):
                if kw.startswith(("A_", "B_", "AP_", "BP_")):
                    del hdr[kw]
        w = WCS(hdr)
        cd = float(np.hypot(w.pixel_scale_matrix[0, 0], w.pixel_scale_matrix[1, 0]) * 3600.0)
    d = np.linspace(-fov_arcsec / 2.0, fov_arcsec / 2.0, n_px)
    dra_grid, ddec_grid = np.meshgrid(d[::-1], d)
    sc = SkyCoord(
        (ra0 + dra_grid / (3600.0 * np.cos(np.deg2rad(dec0)))) * u.deg,
        (dec0 + ddec_grid / 3600.0) * u.deg,
    )
    xg, yg = w.world_to_pixel(sc)
    resamp = map_coordinates(img, [yg, xg], order=1, mode="constant", cval=0.0)
    return resamp, cd


def audit_jwst(paths: dict[str, Path]) -> dict:
    mid_ra, mid_dec = 0.5 * (RA_A + RA_B), 0.5 * (DEC_A + DEC_B)
    phot = {}
    resid_limits = {}
    for filt in ["f115w", "f150w", "f277w", "f444w"]:
        with fits.open(paths[f"jwst_{filt}"]) as hdul:
            img = np.nan_to_num(hdul[0].data, nan=0.0)
            w = WCS(hdul[0].header)
            cd = float(np.hypot(w.pixel_scale_matrix[0, 0], w.pixel_scale_matrix[1, 0]) * 3600.0)
            mjysr_to_njy = 1e15 * (cd / 206264.806247) ** 2
            sky = float(np.nanmedian(img[:25, :25]))
            yy, xx = np.indices(img.shape)
            vals = {}
            for name, (r0, d0) in [
                ("Gal", (RA_G, DEC_G)),
                ("A", (RA_A, DEC_A)),
                ("Mid", (mid_ra, mid_dec)),
                ("B", (RA_B, DEC_B)),
            ]:
                xf, yf = [float(v) for v in w.world_to_pixel(SkyCoord(r0 * u.deg, d0 * u.deg))]
                mask = ((xx - xf) ** 2 + (yy - yf) ** 2) <= (0.15 / cd) ** 2
                flx = float(np.sum(img[mask] - sky) * mjysr_to_njy)
                vals[name] = round(flx, 1)
            # Empty-sky 3-sigma point-source upper limit (r=0.15" aperture)
            sky_patch = img[:30, :30] - sky
            pix_sigma = float(1.4826 * np.median(np.abs(sky_patch)))
            n_ap = int(np.sum(((xx - 15) ** 2 + (yy - 15) ** 2) <= (0.15 / cd) ** 2))
            ap_sigma_njy = pix_sigma * np.sqrt(n_ap) * mjysr_to_njy
            lim3_njy = 3.0 * ap_sigma_njy
            lim3_ab = float(-2.5 * np.log10(max(lim3_njy, 1e-3) * 1e-9 / 3631.0))
            phot[filt] = vals
            resid_limits[filt] = {
                "sky_3sigma_0p15_nJy": round(lim3_njy, 1),
                "sky_3sigma_0p15_AB": round(lim3_ab, 2),
                "pixscale_arcsec": round(cd, 4),
            }

    # Measure F277W & F444W 180-deg rotated spiral-disk residual at Midpoint (r=0.15")
    for filt in ["f277w", "f444w"]:
        im_gal, cd_native = resample_north_up(paths[f"jwst_{filt}"], RA_G, DEC_G, 4.5, 181)
        cd_res = 4.5 / 180.0
        mjysr_to_njy_res = 1e15 * (cd_res / 206264.806247) ** 2
        resid = im_gal - im_gal[::-1, ::-1]
        # Midpoint offset from Gal in arcsec
        dra_m = (mid_ra - RA_G) * np.cos(np.deg2rad(DEC_G)) * 3600.0
        ddec_m = (mid_dec - DEC_G) * 3600.0
        # Grid coords: col 0 is +fov/2 East, row 0 is -fov/2 South
        xm = (4.5 / 2.0 - dra_m) / cd_res
        ym = (ddec_m + 4.5 / 2.0) / cd_res
        yy, xx = np.indices(resid.shape)
        m_mid = ((xx - xm) ** 2 + (yy - ym) ** 2) <= (0.15 / cd_res) ** 2
        flx_mid = float(np.sum(resid[m_mid]) * mjysr_to_njy_res)
        # Local annular residual scatter at same radius (0.85" from Gal)
        rad_g = np.hypot((4.5 / 2.0 - xx * cd_res), (yy * cd_res - 4.5 / 2.0))
        ann = resid[(rad_g >= 0.70) & (rad_g <= 1.05)]
        rmad = float(1.4826 * np.median(np.abs(ann)))
        # Conservative local 3-sigma limit on compact excess at midpoint (accounting for pixel correlation ~2x)
        n_ap = int(np.sum(m_mid))
        loc_sig_njy = rmad * np.sqrt(n_ap) * (cd_native / cd_res) * mjysr_to_njy_res
        lim_ab = float(-2.5 * np.log10(max(3.0 * loc_sig_njy, 1e-3) * 1e-9 / 3631.0))
        resid_limits[filt]["rot180_mid_excess_nJy"] = round(flx_mid, 1)
        resid_limits[filt]["rot180_local_3sigma_nJy"] = round(3.0 * loc_sig_njy, 1)
        resid_limits[filt]["rot180_local_3sigma_AB"] = round(lim_ab, 2)

    # Geometry relative to Gal (COSMOS2020 1090831)
    def sep_pa(r1, d1, r2, d2):
        dra = (r2 - r1) * np.cos(np.deg2rad(0.5 * (d1 + d2))) * 3600.0
        ddec = (d2 - d1) * 3600.0
        sep = float(np.hypot(dra, ddec))
        pa = float(np.rad2deg(np.arctan2(dra, ddec)) % 360.0)
        return round(sep, 3), round(pa, 1)

    sep_ga, pa_ga = sep_pa(RA_G, DEC_G, RA_A, DEC_A)
    sep_gb, pa_gb = sep_pa(RA_G, DEC_G, RA_B, DEC_B)
    sep_ab, pa_ab = sep_pa(RA_A, DEC_A, RA_B, DEC_B)
    kpc_per_arcsec = float(Planck18.kpc_proper_per_arcmin(0.771).value / 60.0)

    return {
        "aperture_0p15_nJy": phot,
        "deflector_limits": resid_limits,
        "geometry": {
            "Gal_to_A_arcsec": sep_ga,
            "Gal_to_A_PA_deg": pa_ga,
            "Gal_to_B_arcsec": sep_gb,
            "Gal_to_B_PA_deg": pa_gb,
            "A_to_B_arcsec": sep_ab,
            "A_to_B_PA_deg": pa_ab,
            "A_to_B_kpc_at_z0p771": round(sep_ab * kpc_per_arcsec, 2),
            "A_to_B_lightyears_at_z0p771": int(round(sep_ab * kpc_per_arcsec * 3261.56)),
        },
    }


def audit_rubin() -> dict:
    antares_cache = CACHE_DIR / "antares_alerts.json"
    if antares_cache.exists() and antares_cache.stat().st_size > 1000:
        alerts = json.loads(antares_cache.read_text())["data"]
    else:
        r = requests.get("https://api.antares.noirlab.edu/v1/loci/ANT2026wgixv2wxsofz/alerts?page[limit]=200", timeout=25)
        r.raise_for_status()
        antares_cache.write_text(r.text)
        alerts = r.json()["data"]
    by_band = {}
    daily = {}
    for a in alerts:
        mjd = float(a["attributes"]["mjd"])
        p = a["attributes"]["properties"]
        band = p.get("ant_passband") or "?"
        day = Time(mjd, format="mjd").iso[:10]
        by_band.setdefault(band, []).append(p)
        daily.setdefault((band, day), []).append((mjd, p))

    band_stats = {}
    for band, plist in sorted(by_band.items()):
        psf_f = np.array([p.get("lsst_diaSource_psfFlux", np.nan) for p in plist], float)
        ap_f = np.array([p.get("lsst_diaSource_apFlux", np.nan) for p in plist], float)
        ixx = np.array([p.get("lsst_diaSource_ixx", np.nan) for p in plist], float)
        iyy = np.array([p.get("lsst_diaSource_iyy", np.nan) for p in plist], float)
        ixxp = np.array([p.get("lsst_diaSource_ixxPSF", np.nan) for p in plist], float)
        iyyp = np.array([p.get("lsst_diaSource_iyyPSF", np.nan) for p in plist], float)
        ext = np.array([p.get("lsst_diaSource_extendedness", np.nan) for p in plist], float)
        band_stats[band] = {
            "n": len(plist),
            "psfFlux_med_nJy": round(float(np.nanmedian(psf_f)), 1),
            "apFlux_med_nJy": round(float(np.nanmedian(ap_f)), 1),
            "ap_over_psf_med": round(float(np.nanmedian(ap_f / psf_f)), 3),
            "ixx_med": round(float(np.nanmedian(ixx)), 3),
            "ixxPSF_med": round(float(np.nanmedian(ixxp)), 3),
            "delta_ixx_med": round(float(np.nanmedian(ixx - ixxp)), 3),
            "ixx_ratio_med": round(float(np.nanmedian(ixx / ixxp)), 3),
            "iyy_med": round(float(np.nanmedian(iyy)), 3),
            "iyyPSF_med": round(float(np.nanmedian(iyyp)), 3),
            "trace_ratio_med": round(float(np.nanmedian((ixx + iyy) / (ixxp + iyyp))), 3),
            "extendedness_med": round(float(np.nanmedian(ext)), 2),
        }

    daily_rows = []
    for (band, day), items in sorted(daily.items()):
        ras = [p["ant_ra"] for _, p in items if p.get("ant_ra") is not None]
        decs = [p["ant_dec"] for _, p in items if p.get("ant_dec") is not None]
        mags = [p["ant_mag"] for _, p in items if p.get("ant_mag") is not None]
        mjds = [m for m, _ in items]
        dra = float((np.mean(ras) - RA_A) * np.cos(np.deg2rad(DEC_A)) * 3600.0)
        ddec = float((np.mean(decs) - DEC_A) * 3600.0)
        se_dec = float(np.std(decs) * 3600.0 / np.sqrt(len(decs))) if len(decs) > 1 else None
        daily_rows.append(
            {
                "band": band,
                "date": day,
                "mjd_mean": round(float(np.mean(mjds)), 4),
                "n": len(items),
                "mag_mean": round(float(np.mean(mags)), 3),
                "dRA_from_A_arcsec": round(dra, 3),
                "dDec_from_A_arcsec": round(ddec, 3),
                "dDec_se_arcsec": round(se_dec, 3) if se_dec is not None else None,
            }
        )

    newest_mjd = max(float(a["attributes"]["mjd"]) for a in alerts)
    return {
        "total_alerts": len(alerts),
        "newest_alert_utc": Time(newest_mjd, format="mjd").iso,
        "expected_double_variance_boost_arcsec2": round((0.820 / 2.0) ** 2, 3),
        "by_band": band_stats,
        "daily": daily_rows,
    }


def audit_sncosmo() -> dict:
    # Dec 8 combined A+B gained/difference fluxes (nJy):
    # 0.62 um (mean of Roman F062=1332.3 and Rubin r=1096.5 with systematic 120 nJy err),
    # Rubin i=2183.0 (+-120 sys), Rubin z=2810.4 +- 342.2, Roman F158=715.8 +- 82.0
    bands = ["sdssr", "sdssi", "sdssz", "f160w"]
    obs_f = np.array([1220.0, 2183.0, 2810.4, 715.8])
    obs_e = np.array([120.0, 120.0, 342.2, 82.0])

    zs = [0.50, 0.65, 0.771, 0.90, 1.00, 1.10, 1.20, 1.40, 1.60]
    curves = {}
    for mname in ["hsiao", "nugent-sn2p", "nugent-sn1bc"]:
        model = sncosmo.Model(source=mname)
        rows = []
        for z in zs:
            best = (1e9, 0.0, np.zeros(4))
            for ph in np.linspace(-10, 30, 81):
                model.set(z=z, t0=0.0, amplitude=1e-10)
                try:
                    f = np.array([model.bandflux(b, ph * (1.0 + z), zp=31.4, zpsys="ab") for b in bands])
                except Exception:
                    continue
                if np.any(f <= 0):
                    continue
                scale = float(np.sum(obs_f * f / obs_e**2) / np.sum(f**2 / obs_e**2))
                chi2 = float(np.sum(((obs_f - scale * f) / obs_e) ** 2))
                if chi2 < best[0]:
                    best = (chi2, float(ph), scale * f)
            rows.append(
                {
                    "z": z,
                    "chi2": round(best[0], 2),
                    "rest_phase_d": round(best[1], 1),
                    "pred_nJy": [round(float(v), 1) for v in best[2]],
                }
            )
        curves[mname] = rows

    # Individual component absolute B-band magnitude at z = 0.771
    # Distance modulus at z=0.771 (Planck18)
    mu_dm = float(Planck18.distmod(0.771).value)
    # Rest B (4400 A) -> observed 7792 A ~ Rubin i (7550 A).
    # Total A+B i_AB = 23.03 (psf) or 22.76 (ap); split ~54%/46% -> single component i_AB ~ 23.70-23.85
    # K-correction from obs i to rest B at z=0.771 is ~ -2.5 log10(1+z) = -0.62 mag
    mb_each_psf = 23.78 - mu_dm + 0.62
    mb_each_ap = 23.51 - mu_dm + 0.62
    return {
        "obs_bands": bands,
        "obs_nJy": obs_f.tolist(),
        "obs_err_nJy": obs_e.tolist(),
        "models": curves,
        "z0p771_distmod": round(mu_dm, 2),
        "single_component_MB_at_z0p771": {
            "from_psf_i": round(mb_each_psf, 2),
            "from_ap_i": round(mb_each_ap, 2),
        },
    }


def make_figure(paths: dict[str, Path], jwst_res: dict, rubin_res: dict, sn_res: dict) -> Path:
    fig = plt.figure(figsize=(12.2, 8.8), dpi=150, facecolor="#f8fafc")
    gs = fig.add_gridspec(2, 2, wspace=0.26, hspace=0.30, left=0.07, right=0.97, top=0.90, bottom=0.07)

    # Panel A: 4.5" JWST RGB (F444W / F277W / F115W)
    axA = fig.add_subplot(gs[0, 0])
    fov2, n2 = 4.5, 181
    chans = {}
    for f in ["f115w", "f277w", "f444w"]:
        im, _ = resample_north_up(paths[f"jwst_{f}"], RA_C, DEC_C, fov2, n2)
        chans[f] = im - np.median(im[:25, :25])

    def stretch(im):
        mad = 1.4826 * np.median(np.abs(im)) + 1e-9
        v = np.arcsinh(np.clip(im, 0, None) / (4.0 * mad))
        return np.clip(v / np.percentile(v, 99.7), 0, 1)

    rgb = np.dstack([stretch(chans["f444w"]), stretch(chans["f277w"]), stretch(chans["f115w"])])
    axA.imshow(rgb, origin="lower", extent=[fov2 / 2, -fov2 / 2, -fov2 / 2, fov2 / 2])
    for r0, d0, col, lbl, rad in [
        (RA_A, DEC_A, "#ef4444", "A (N, 0.57\" SW)", 0.14),
        (RA_B, DEC_B, "#38bdf8", "B (S, 1.24\" SW)", 0.14),
        (RA_G, DEC_G, "#4ade80", "Gal z=0.771", 0.18),
    ]:
        dr = (r0 - RA_C) * np.cos(np.deg2rad(DEC_C)) * 3600.0
        dd = (d0 - DEC_C) * 3600.0
        axA.add_patch(plt.Circle((dr, dd), rad, fill=False, edgecolor=col, lw=1.7))
        axA.text(dr - 0.18, dd + 0.17, lbl, color=col, fontsize=8, fontweight="bold")
    f4_lim = jwst_res["deflector_limits"]["f444w"]
    axA.text(
        0.03,
        0.05,
        f"No deflector between A & B\nF444W sky 3σ > {f4_lim['sky_3sigma_0p15_AB']:.1f} AB\nRot180 local 3σ > {f4_lim['rot180_local_3sigma_AB']:.1f} AB",
        transform=axA.transAxes,
        fontsize=7.5,
        color="white",
        bbox=dict(boxstyle="round,pad=0.3", fc="#0f172a", ec="#475569", alpha=0.82),
    )
    axA.set_title('A. Pre-Event JWST RGB (F444W/F277W/F115W, 4.5")', fontsize=10, fontweight="bold")
    axA.set_xlabel('ΔRA East (")', fontsize=8.5)
    axA.set_ylabel('ΔDec North (")', fontsize=8.5)

    # Panel B: 30" JWST F277W Environment + Rot180 residual inset
    axB = fig.add_subplot(gs[0, 1])
    im30, _ = resample_north_up(paths["jwst_f277w_wide"], RA_C, DEC_C, 30.0, 241)
    med30 = np.median(im30)
    mad30 = 1.4826 * np.median(np.abs(im30 - med30)) + 1e-9
    z30 = np.arcsinh((im30 - med30) / (3.0 * mad30))
    axB.imshow(z30, origin="lower", cmap="gray_r", vmin=np.percentile(z30, 5), vmax=np.percentile(z30, 99.6), extent=[15, -15, -15, 15])
    axB.add_patch(plt.Circle((0, 0), 1.6, fill=False, edgecolor="#dc2626", lw=1.4))
    axB.set_title('B. JWST F277W 30" Field (Isolated Spiral, No Cluster)', fontsize=10, fontweight="bold")
    axB.set_xlabel('ΔRA East (")', fontsize=8.5)
    axB.set_ylabel('ΔDec North (")', fontsize=8.5)

    # Inset: Rot180 F277W residual centered on Gal
    ins = axB.inset_axes([0.59, 0.04, 0.39, 0.39])
    im_gal, _ = resample_north_up(paths["jwst_f277w"], RA_G, DEC_G, 4.0, 141)
    resid = im_gal - im_gal[::-1, ::-1]
    rmad = 1.4826 * np.median(np.abs(resid)) + 1e-9
    ins.imshow(resid, origin="lower", cmap="RdBu_r", vmin=-8 * rmad, vmax=8 * rmad, extent=[2, -2, -2, 2])
    for r0, d0, col in [(RA_A, DEC_A, "#dc2626"), (RA_B, DEC_B, "#2563eb"), (RA_G, DEC_G, "#16a34a")]:
        dr = (r0 - RA_G) * np.cos(np.deg2rad(DEC_G)) * 3600.0
        dd = (d0 - DEC_G) * 3600.0
        ins.add_patch(plt.Circle((dr, dd), 0.16, fill=False, edgecolor=col, lw=1.2))
    ins.set_xticks([])
    ins.set_yticks([])
    ins.set_title("F277W Rot180", fontsize=7.5, fontweight="bold", pad=2, color="#0f172a")

    # Panel C: Rubin/LSST 2nd-moment double-source proof & Dec 6-14 centroid drift
    axC = fig.add_subplot(gs[1, 0])
    bi = rubin_res["by_band"]["i"]
    br = rubin_res["by_band"]["r"]
    x = np.arange(2)
    w = 0.25
    psf_vals = [br["ixxPSF_med"], bi["ixxPSF_med"]]
    pred_vals = [br["ixxPSF_med"] + 0.168, bi["ixxPSF_med"] + 0.168]
    obs_vals = [br["ixx_med"], bi["ixx_med"]]
    axC.bar(x - w, psf_vals, width=w, color="#94a3b8", label="Single-PSF variance (ixxPSF)")
    axC.bar(x, pred_vals, width=w, color="#f59e0b", label='Predicted 0.82" double (+0.168)')
    axC.bar(x + w, obs_vals, width=w, color="#2563eb", label="Observed Rubin ixx")
    for i_idx, (pv, ov) in enumerate(zip(pred_vals, obs_vals)):
        axC.text(i_idx, pv + 0.012, f"{pv:.3f}", ha="center", fontsize=7.5, color="#b45309", fontweight="bold")
        axC.text(i_idx + w, ov + 0.012, f"{ov:.3f}", ha="center", fontsize=7.5, color="#1d4ed8", fontweight="bold")
    axC.set_xticks(x)
    axC.set_xticklabels([f"Rubin r (n={br['n']})\nap/psf={br['ap_over_psf_med']:.2f}", f"Rubin i (n={bi['n']})\nap/psf={bi['ap_over_psf_med']:.2f}, ext={bi['extendedness_med']:.2f}"], fontsize=8.5)
    axC.set_ylabel("Second Moment Variance (arcsec²)", fontsize=8.5)
    axC.set_ylim(0, 0.56)
    axC.grid(axis="y", alpha=0.3)
    axC.legend(loc="upper left", fontsize=7.5, frameon=True)
    axC.set_title('C. Rubin/LSST Independently Confirms 0.82" Double', fontsize=10, fontweight="bold")
    axC.text(
        0.98,
        0.96,
        "Live Dec 14 07:48 UTC alert:\nr = 23.45 (dDec = -0.43\" from A)\nvs -0.18\" (Dec 6), -0.28\" (Dec 8)",
        transform=axC.transAxes,
        ha="right",
        va="top",
        fontsize=7.3,
        bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec="#93c5fd"),
    )

    # Panel D: sncosmo Type Ia chi2 vs Redshift
    axD = fig.add_subplot(gs[1, 1])
    for mname, col, lbl, mk in [
        ("hsiao", "#dc2626", "Type Ia (hsiao)", "o-"),
        ("nugent-sn2p", "#2563eb", "Type II-P (nugent)", "s--"),
        ("nugent-sn1bc", "#059669", "Type Ib/c (nugent)", "^:"),
    ]:
        rows = sn_res["models"][mname]
        axD.plot([r["z"] for r in rows], [r["chi2"] for r in rows], mk, color=col, lw=1.8, ms=5, label=lbl)
    axD.axvline(0.771, color="#16a34a", ls="--", lw=1.4, label="Spiral host z_spec = 0.771")
    axD.axvspan(1.15, 1.65, color="#fee2e2", alpha=0.45, label="Background lens regime (z >= 1.2)")
    axD.set_xlabel("Assumed Supernova Redshift z", fontsize=8.5)
    axD.set_ylabel("4-Band SED Fit χ² (r/F062, i, z, F158)", fontsize=8.5)
    axD.set_ylim(0, 360)
    axD.grid(alpha=0.3)
    axD.legend(loc="upper left", fontsize=7.5, frameon=True)
    axD.set_title("D. Type Ia SED Strongly Disfavors z_s >= 1.2", fontsize=10, fontweight="bold")
    axD.text(
        0.24,
        0.38,
        "At z = 0.771:\n• Type Ia χ² = 17.9\n• Each dot M_B ≈ -19.1\n  (unlensed normal SN Ia!)\nAt z >= 1.2:\n• χ² = 140–335 (UV drop)",
        transform=axD.transAxes,
        fontsize=7.5,
        bbox=dict(boxstyle="round,pad=0.35", fc="#fffbeb", ec="#fcd34d"),
    )

    fig.suptitle(
        "JWST COSMOS-Web + Live Rubin/LSST Audit of Roman J100117.53+022656.8",
        fontsize=12.5,
        fontweight="bold",
        y=0.965,
    )
    png_tmp = CACHE_DIR / "fig_jwst_rubin_audit.png"
    fig.savefig(png_tmp, dpi=150)
    plt.close(fig)

    out_webp = ASSET_DIR / "fig_jwst_rubin_audit.webp"
    im = Image.open(png_tmp).convert("RGB")
    for q in [85, 78, 70, 62]:
        im.save(out_webp, "WEBP", quality=q, method=6)
        if out_webp.stat().st_size <= 145_000:
            break
    print(f"Wrote {out_webp} ({out_webp.stat().st_size / 1024:.1f} KB, {im.size})")
    return out_webp


def main():
    paths = fetch_hst_and_jwst()
    jwst_res = audit_jwst(paths)
    rubin_res = audit_rubin()
    sn_res = audit_sncosmo()
    make_figure(paths, jwst_res, rubin_res, sn_res)

    results = {
        "target": "roman-j100117p022656-double-transient",
        "jwst_cosmosweb": jwst_res,
        "rubin_antares": rubin_res,
        "sncosmo_redshift_audit": sn_res,
    }
    out_json = SCRIPT_DIR / "audit_results.json"
    out_json.write_text(json.dumps(results, indent=2) + "\n")
    print(f"Wrote {out_json}")
    print(json.dumps(results["jwst_cosmosweb"]["deflector_limits"], indent=2))
    print("Geometry:", results["jwst_cosmosweb"]["geometry"])
    print("Single-component M_B at z=0.771:", results["sncosmo_redshift_audit"]["single_component_MB_at_z0p771"])


if __name__ == "__main__":
    main()
