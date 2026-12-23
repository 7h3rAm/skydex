"""Which Gaia DR4 single-lined binaries eclipse in TESS, on the DR4 orbit?

Input  : stars.csv with columns tic,gaia_dr3
Output : catalog.csv (one row per star) and control.json, beside --out

For each star: match the DR4 source by DR3 position, read its DR4 orbit, download every
TESS QLP light curve, fold at the DR4 period, take the two deepest dips and require that
their spacing and their absolute phases agree with the conjunctions of the DR4 orbit.
Each dip is then counted event by event. The control shifts the orbit in phase and repeats
the phase test: chance_phase is the fraction of all shifts that still pass, computed exactly,
the fraction of random orbit phases that pass, given the observed dip spacing.

A star is accepted when Gaia DR4 classes it ECL with no eclipsing-binary solution, both dips
match the orbit and show in two or more events, chance_phase is below 0.5, both dips are
narrower than 0.18 in phase and the second is at least 1.5 times as deep as any other dip of the fold.

  python3 sb1_eclipses.py stars.csv --out DIR --cache DIR
Needs numpy and astropy. Uses only public services, no account.
"""

import argparse
import csv
import io
import itertools
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits

GAIA = "https://gea.esac.esa.int/tap-server/tap/sync"
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/sector"
QLP = "https://archive.stsci.edu/hlsps/qlp"
BTJD = 2457000.0
MAX_SECTOR = 105  # newer sectors would move the epoch and the tolerance; pinned for reruns
TP_OFFSET = 936.875  # DR4 epoch J2017.5 (BJD 2457936.875) minus BTJD zero
UA = {"User-Agent": "skywatch-research"}


def get(url, data=None, tries=6, timeout=180):
    body = urllib.parse.urlencode(data).encode() if data else None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if i == tries - 1:
                raise
        except OSError:
            if i == tries - 1:
                raise
        time.sleep(15 * (i + 1))


def tap(query):
    raw = get(GAIA, {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": query})
    text = raw.decode()
    if "<html" in text[:200].lower() or "<?xml" in text[:100]:
        raise RuntimeError(f"Gaia TAP error: {text[:300]}")
    return list(csv.DictReader(io.StringIO(text)))


def gaia_tables(dr3_ids):
    """DR3 positions, then the nearest DR4 source and its spectroscopic orbit."""
    ids = ",".join(dr3_ids)
    dr3 = {
        r["source_id"]: r
        for r in tap(f"select source_id,ra,dec from gaiadr3.gaia_source where source_id in ({ids})")
    }
    near = " or ".join(
        f"contains(point('ICRS',ra,dec),circle('ICRS',{r['ra']},{r['dec']},0.000278))=1"
        for r in dr3.values()
    )
    dr4 = tap(f"select source_id,ra,dec,phot_g_mean_mag from gaiadr4.gaia_source where {near}")
    match = {}
    for sid, r in dr3.items():
        ra, dec = float(r["ra"]), float(r["dec"])
        sep = [
            (np.hypot((float(x["ra"]) - ra) * np.cos(np.radians(dec)), float(x["dec"]) - dec), x)
            for x in dr4
        ]
        d, x = min(sep, key=lambda p: p[0])
        if d * 3600 < 1.0:
            match[sid] = x
    ids4 = ",".join(x["source_id"] for x in match.values())
    orbit = {
        r["source_id"]: r
        for r in tap(
            "select source_id,solution_type,period,period_error,eccentricity,eccentricity_error,"
            "arg_periastron,arg_periastron_error,t_periastron from gaiadr4.nss_two_body_orbit "
            f"where source_id in ({ids4}) and solution_type in ('SB1','AstroSpectroSB1')"
        )
    }
    cls = {
        r["source_id"]: r["classifier_best_class_name"]
        for r in tap(
            "select source_id,classifier_best_class_name from gaiadr4.vari_classifier_result "
            f"where source_id in ({ids4})"
        )
    }
    solved = {
        r["source_id"]
        for r in tap(
            f"select source_id from gaiadr4.vari_eclipsing_binary where source_id in ({ids4})"
        )
    }
    return dr3, match, orbit, cls, solved


def light_curve(tic, ra, dec, cache):
    """Every QLP sector for the star as (time, normalised flux, sector)."""
    raw = get(f"{TESSCUT}?ra={ra}&dec={dec}")
    sectors = sorted({int(r["sector"]) for r in json.loads(raw)["results"] if int(r["sector"]) <= MAX_SECTOR})
    p = f"{tic:016d}"
    T, F, S = [], [], []
    for s in sectors:
        path = cache / f"{tic}_{s}.fits"
        if not path.exists():
            stem = f"{QLP}/s{s:04d}/{p[:4]}/{p[4:8]}/{p[8:12]}/{p[12:]}/hlsp_qlp_tess_ffi_s{s:04d}-{p}_tess"
            # Reprocessed sectors exist only as v02; take the newest version there is.
            blob = get(f"{stem}_v02_llc.fits") or get(f"{stem}_v01_llc.fits")
            if blob is None:
                continue
            path.write_bytes(blob)
        with fits.open(io.BytesIO(path.read_bytes())) as h:
            d = h[1].data
            col = next(c for c in ("DET_FLUX", "KSPSAP_FLUX", "SAP_FLUX") if c in d.columns.names)
            ok = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]) & np.isfinite(d[col])
            t = d["TIME"][ok].astype(float)
            f = d[col][ok].astype(float)
        T.append(t)
        F.append(f / np.median(f))
        S.append(np.full(len(t), s))
    if not T:
        return None
    return np.concatenate(T), np.concatenate(F), np.concatenate(S)


def circ(x):
    """Distance of a phase difference from zero."""
    return min(x % 1, 1 - x % 1)


def find_dips(t, f, period, n=2):
    """The n deepest, separate dips of the fold, as (phase, depth)."""
    ph = (t / period) % 1
    nb = 500
    idx = np.minimum((ph * nb).astype(int), nb - 1)
    med = np.full(nb, np.nan)
    for i in range(nb):
        v = f[idx == i]
        if len(v):
            med[i] = np.median(v)
    sd = 1.4826 * np.median(np.abs(f - np.median(f)))
    out, seen = [], []
    for i in np.argsort(med):
        if len(out) == n or not np.isfinite(med[i]):
            break
        if any(min(abs(i - j), nb - abs(i - j)) < 15 for j in seen):
            continue
        seen.append(i)
        c0 = i / nb
        rel = (ph - c0 + 0.5) % 1 - 0.5
        w = np.abs(rel) < 0.02
        y = 1 - f[w]
        wt = np.clip(y - 2 * sd / np.sqrt(max(1, w.sum() / 20)), 0, None)
        c = c0 + (np.sum(wt * rel[w]) / wt.sum() if wt.sum() > 0 else 0.0)
        out.append((c % 1, float(1 - med[i])))
    return out


def width(t, f, period, phase, nb=500):
    """Full width, in phase, of a dip at half its depth below the out-of-dip level.

    Eclipses are narrow. Ellipsoidal variation is a sinusoid with two minima per orbit,
    about 0.25 wide on this measure.
    """
    idx = np.minimum((((t / period) % 1) * nb).astype(int), nb - 1)
    med = np.array([np.median(f[idx == i]) if np.any(idx == i) else np.nan for i in range(nb)])
    wrap = np.concatenate([med[-3:], med, med[:3]])
    empty = ~np.isfinite(wrap)  # a gap in phase coverage must not end the dip early
    wrap[empty] = np.interp(np.flatnonzero(empty), np.flatnonzero(~empty), wrap[~empty])
    smooth = np.array([np.median(wrap[i : i + 7]) for i in range(nb)])
    base = np.nanpercentile(smooth, 90)
    centre = int(phase * nb) % nb
    near = [(centre + k) % nb for k in range(-5, 6)]
    low = min(near, key=lambda i: smooth[i])
    half = base - (base - smooth[low]) / 2
    n = 1
    for step in (1, -1):
        k = 1
        while k < nb // 2 and smooth[(low + step * k) % nb] < half:
            k += 1
        n += k - 1
    return n / nb


def noise_floor(t, f, period, dips, widths, nb=500):
    """Depth of the deepest fold bin away from both dips."""
    ph = (t / period) % 1
    far = np.ones(len(t), bool)
    for (phase, _), w in zip(dips, widths):
        far &= np.abs((ph - phase + 0.5) % 1 - 0.5) > max(w, 0.03)
    idx = np.minimum((ph[far] * nb).astype(int), nb - 1)
    v = f[far]
    med = [np.median(v[idx == i]) for i in np.unique(idx)]
    return float(1 - min(med)) if med else 0.0  # 0 = not measurable, fails


def conjunctions(e, omega, period, tp):
    out = []
    for nu in np.radians([90 - omega, 270 - omega]):
        ecc = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
        out.append(((tp + TP_OFFSET) / period + (ecc - e * np.sin(ecc)) / (2 * np.pi)) % 1)
    return out


def pair_offsets(phases, pair):
    """Offsets of two dips from two conjunctions, one dip to each, best pairing."""
    pairings = [[circ(c - x) for c, x in zip(phases, order)] for order in (pair, pair[::-1])]
    return min(pairings, key=max)


def chance_pass(phases, pair, tol):
    """Fraction of all phase shifts of the conjunctions that the two dips still match."""
    edges = {0.0, 1.0} | {(c - x + s) % 1 for c in phases for x in pair for s in (-tol, tol)}
    edges = sorted(edges)
    return float(
        sum(
            hi - lo
            for lo, hi in itertools.pairwise(edges)
            if max(pair_offsets(phases, [x + (lo + hi) / 2 for x in pair])) < tol
        )
    )


def orbit_test(phases, orbit, mid, rng):
    """Spacing and absolute phase of two dips against the DR4 orbit."""
    period, sp = float(orbit["period"]), float(orbit["period_error"])
    e, se = float(orbit["eccentricity"]), float(orbit["eccentricity_error"])
    w, sw = float(orbit["arg_periastron"]), float(orbit["arg_periastron_error"])
    tp = float(orbit["t_periastron"])
    a, b = conjunctions(e, w, period, tp)
    sims = [
        conjunctions(min(abs(rng.normal(e, se)), 0.95), rng.normal(w, sw), period, tp)
        for _ in range(500)
    ]
    sd = float(np.std([circ(y - x) for x, y in sims]))
    c1, c2 = phases
    observed, predicted = circ(c2 - c1), circ(b - a)
    offsets = pair_offsets(phases, [a, b])
    drift = abs(mid - TP_OFFSET) / period * sp / period  # phase error at the data's epoch
    tol = max(3 * drift, 0.03)
    ok = abs(observed - predicted) < 3 * sd + 0.01 and max(offsets) < tol
    chance = chance_pass(phases, [a, b], tol)
    return bool(ok), observed, predicted, sd, offsets, drift, chance, (a, b)


def events(t, f, sector, period, phase, half_width):
    """(events seen, events at SNR >= 3, median depth of the detected ones)."""
    seen, depths = 0, []
    for s in np.unique(sector):
        ts, fs = t[sector == s], f[sector == s]
        for k in np.unique(np.round(ts / period - phase)):
            tc = (k + phase) * period
            inn = np.abs(ts - tc) < half_width
            out = (np.abs(ts - tc) > 2 * half_width) & (np.abs(ts - tc) < 6 * half_width)
            if inn.sum() < 3 or out.sum() < 5:
                continue
            dep = np.median(fs[out]) - np.median(fs[inn])
            sd = 1.4826 * np.median(np.abs(fs[out] - np.median(fs[out])))
            # error of a difference of two medians of Gaussian noise
            err = 1.253 * sd * np.sqrt(1 / inn.sum() + 1 / out.sum())
            seen += 1
            if dep > 3 * err:
                depths.append(dep)
    return seen, len(depths), float(np.median(depths)) if depths else 0.0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("stars", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--cache", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    a.cache.mkdir(parents=True, exist_ok=True)
    stars = list(csv.DictReader(a.stars.open()))
    dr3, match, orbit, cls, solved = gaia_tables([s["gaia_dr3"] for s in stars])
    rows = []
    for s in stars:
        tic, sid = int(s["tic"]), s["gaia_dr3"]
        row = {"tic": tic, "gaia_dr3": sid, "status": "ok"}
        rows.append(row)
        x = match.get(sid)
        o = orbit.get(x["source_id"]) if x else None
        if o is None:
            row["status"] = "no DR4 SB1 orbit"
            continue
        row.update(
            gaia_dr4=x["source_id"],
            ra_deg=f"{float(dr3[sid]['ra']):.6f}",
            dec_deg=f"{float(dr3[sid]['dec']):.6f}",
            g_mag=f"{float(x['phot_g_mean_mag']):.2f}",
            dr4_class=cls.get(x["source_id"], ""),
            dr4_eb_solution=x["source_id"] in solved,
            solution=o["solution_type"],
            period_d=o["period"],
            period_err_d=o["period_error"],
            ecc=o["eccentricity"],
            ecc_err=o["eccentricity_error"],
        )
        try:
            lc = light_curve(tic, dr3[sid]["ra"], dr3[sid]["dec"], a.cache)
        except Exception as exc:  # a failed download is an error, never a non-eclipse
            row["status"] = f"download error: {type(exc).__name__}"
            continue
        if lc is None:
            row["status"] = "no QLP light curve"
            continue
        t, f, sector = lc
        period = float(o["period"])
        dips = find_dips(t, f, period)
        if len(dips) < 2:
            row["status"] = "fewer than two dips"
            continue
        mid = float(np.median(t))
        rng = np.random.default_rng(tic)  # per star, so results do not depend on the list
        ok, obs, pred, sd, off, drift, chance, conj = orbit_test([d[0] for d in dips], o, mid, rng)
        half = min(0.05, 0.008 * period)
        ev = [events(t, f, sector, period, d[0], half) for d in dips]
        epoch = (round(mid / period - dips[0][0]) + dips[0][0]) * period + BTJD
        wide = [width(t, f, period, d[0]) for d in dips]
        floor = noise_floor(t, f, period, dips, wide)
        row.update(
            noise_floor=f"{floor:.4f}",
            above_floor=floor > 0 and dips[1][1] >= 1.5 * floor,
            width1=f"{wide[0]:.3f}",
            width2=f"{wide[1]:.3f}",
            sectors=" ".join(str(v) for v in np.unique(sector)),
            points=len(t),
            epoch_bjd=f"{epoch:.4f}",
            # DR4 conjunction phases, counted from epoch_bjd (the deepest TESS dip)
            dr4_conj1=f"{(conj[0] - dips[0][0]) % 1:.4f}",
            dr4_conj2=f"{(conj[1] - dips[0][0]) % 1:.4f}",
            depth1=f"{dips[0][1]:.4f}",
            depth2=f"{dips[1][1]:.4f}",
            spacing_tess=f"{obs:.3f}",
            spacing_dr4=f"{pred:.3f}",
            spacing_sd=f"{sd:.3f}",
            offset1=f"{off[0]:.3f}",
            offset2=f"{off[1]:.3f}",
            period_phase_err=f"{drift:.3f}",
            events1=f"{ev[0][1]}/{ev[0][0]}",
            events2=f"{ev[1][1]}/{ev[1][0]}",
            chance_phase=f"{chance:.3f}",
            orbit_match=ok,
            two_events_each=ev[0][1] >= 2 and ev[1][1] >= 2,
        )
        print(tic, ok, row["events1"], row["events2"], obs, pred, flush=True)
    folded = [r for r in rows if "chance_phase" in r]
    for r in folded:
        r["accepted"] = bool(
            r["dr4_class"] == "ECL"
            and not r["dr4_eb_solution"]
            and r["above_floor"]  # else the second dip may be noise
            and r["orbit_match"]
            and r["two_events_each"]
            and float(r["chance_phase"]) < 0.5  # else the timing test says nothing
            and max(float(r["width1"]), float(r["width2"])) < 0.18  # else ellipsoidal-like
        )
    summary = {
        "input": len(stars),
        "folded": len(folded),
        "orbit_match": sum(r["orbit_match"] for r in folded),
        "orbit_match_and_two_events_each": sum(
            r["orbit_match"] and r["two_events_each"] for r in folded
        ),
        "accepted": sum(r["accepted"] for r in folded),
    }
    cols = list(dict.fromkeys(k for r in rows for k in r))
    with (a.out / "catalog.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        w.writerows(rows)
    (a.out / "control.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
