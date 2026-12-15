---
parent: macs0416-system6
id: live-mast-hst-jwst-audit
title: "Live MAST HST+JWST audit confirms both brightenings and +0.90 mag color contrast; microlensing weakens expansion claim"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-15"
summary: "Live STScI MAST reductions confirm HST Sep 2025 A-only (+10.3σ, 4/4 FLTs), JWST Jan 2026 A & B (+8–19.4σ in 4 bands), +0.90 mag color contrast, and rule out caustic stars; saddle microlensing weakens expansion, and JWST 9969 imaged A/B on Dec 7."
reproduce:
  command: "Inspect full independent live STScI MAST HST (DRZ + 4 FLTs) and JWST NIRCam (F150W, F210M, F300M, F444W + dual refs & nulls) photometry, microlensing tests, and MAST/TNS metadata in audit_results.json"
  files:
    - path: findings/followups/macs0416-system6/code/live-mast-hst-jwst-audit/audit_results.json
      label: Independent live STScI MAST HST+JWST difference photometry, FLT checks, color contrast, microlensing bounds, and recent MAST/TNS coverage
  data_inputs: "Public STScI MAST JWST NIRCam L3 i2d mosaics (VENUS PID 6882, PEARLS PID 1176, PID 2883, PID 3538, PID 5890) and HST WFC3/IR F140W drz & individual flt exposures (PID 17908 visit 11 and HFF PID 13496); live TNS public export (2026-12-14 UTC) and MAST observation metadata."
images:
  figure: findings/followups/macs0416-system6/assets/live-mast-hst-jwst-audit/figure.webp
  figure_caption: "Independent live STScI MAST difference-image audit of MACS J0416 System 6 (Site A top, Site B bottom): HST F140W Sep 2025 minus Aug 2014 (DRZ; A = +10.3σ, B = +0.2σ), JWST Jan 2026 in F150W, F210M, F300M, and F444W (A = +9.4 to +19.4σ, B = +8.0 to +13.2σ), and two pre-event JWST null controls (-1.1σ to +0.8σ)."
evidence:
  - label: Independent HST F140W
    value: "Sep 2025 DRZ: A = +152.2 ± 14.7 nJy (+10.3σ), B = +2.1 ± 14.0 (+0.2σ); all 4 individual dithered FLTs recover A (+7.7 to +9.9σ, DQ=0) and zero at B"
  - label: Independent JWST 4-band
    value: "Jan 2026: F150W +64.1/+82.7 (+9.4/+11.4σ), F210M +149.6/+142.1 (+13.8/+13.2σ), F300M +199.4/+123.2 (+13.7/+8.0σ), F444W +132.9/+74.9 (+19.4/+11.5σ); nulls flat"
  - label: Color contrast & caustic kill
    value: "Δ(F150W−F444W) A−B = +0.90 ± 0.19 mag stat (4.8σ; +0.83 vs Dec 2022 ref); single-star caustic microlensing ruled out (3.5 mag too faint, ~5 d vs >129 d)"
  - label: Modeling & archive caveats
    value: "Saddle-point B microlensing (±0.6–0.8 mag) can erase the 32–63% radius expansion (cooling stays robust); TNS AT 2026anfn & proprietary Dec 7, 2026 JWST PID 9969 noted"
---

## Verdict: Strong Candidate — Photometrically & Astrometrically Confirmed (Classification Open)

An independent end-to-end reanalysis directly from public STScI MAST FITS products (completely independent WCS projection, masked L1 alignment, and 5×5 subpixel aperture photometry with surface-brightness-matched MAD noise) reproduces every core observational claim of `macs0416-system6`. Both brightenings A and B are unmistakably real, PSF-shaped point sources (`+8σ` to `+19.4σ` in JWST, `+10.3σ` at A-only in HST), ruling out subtraction artifacts, PSF rotation residuals, cosmic rays, and caustic-crossing single stars. At the same time, unmarginalized intracluster microlensing weakens the claimed photospheric radius expansion, and a live MAST query reveals previously unnoted Dec 7, 2026 JWST imaging covering both sites.

## 1. Independent Live STScI MAST Difference Photometry

| Epoch & Filter | Reference (`ΔPA_V3`) | Parent A / B (nJy) | Independent Audit A / B (nJy, stat) | Audit SNR (A / B) | FWHM (A / B) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **2025-09-02 HST F140W (DRZ)** | Aug 2014 (`+19.0°`) | `+152 ± 26 / +3 ± 16` | **`+152.2 ± 14.7 / +2.1 ± 14.0`** | **`+10.3 / +0.2`** | `0.226″ / —` |
| **2026-01-10 JWST F150W** | Jan 2025 (`+0.05°`) | `+62 ± 7 / +83 ± 8` | **`+64.1 ± 6.8 / +82.7 ± 7.3`** | **`+9.4 / +11.4`** | `0.065″ / 0.071″` |
| **2026-01-10 JWST F150W (2nd ref)** | Jan 2023 (`+0.002°`) | — | **`+63.0 ± 8.1 / +83.5 ± 7.8`** | **`+7.8 / +10.8`** | — |
| **2026-01-10 JWST F210M** | Aug 2023 (`+207.6°`) | `+152 ± 14 / +144 ± 14` | **`+149.6 ± 10.8 / +142.1 ± 10.8`** | **`+13.8 / +13.2`** | `0.079″ / 0.083″` |
| **2026-01-10 JWST F300M** | Jan 2024 `o019` (`-4.8°`) | `+190 ± 18 / +110 ± 14` | **`+199.4 ± 14.6 / +123.2 ± 15.4`** | **`+13.7 / +8.0`** | `0.139″ / 0.124″` |
| **2026-01-10 JWST F444W** | Jan 2023 (`+0.002°`) | `+134 ± 12 / +75 ± 9` | **`+132.9 ± 6.8 / +74.9 ± 6.5`** | **`+19.4 / +11.5`** | `0.163″ / 0.157″` |
| **2026-01-10 JWST F444W (2nd ref)** | Dec 2022 (`+15.5°`) | — | **`+138.2 ± 15.1 / +83.1 ± 15.3`** | **`+9.1 / +5.4`** | `0.163″ / 0.158″` |
| **NULL: F150W 2025 − 2023** | Pre-event control | `−1.2 / −0.8` | **`−1.8 ± 1.6 / −1.2 ± 2.2`** | `−1.1 / −0.5` | — |
| **NULL: F444W 2023 − 2022** | Pre-event control | `+9.0 / +7.5` | **`+2.1 ± 9.4 / +7.7 ± 9.1`** | `+0.2 / +0.8` | — |

- **HST individual `_flt.fits` confirmation:** Image A falls on four widely dithered WFC3/IR positions — `(811,326)`, `(811,376)`, `(856,327)`, `(856,376)` — all with `DQ_center = 0`, yielding `A = +198.0 ± 20.5 (+9.7σ)`, `+183.9 ± 18.5 (+9.9σ)`, `+189.3 ± 24.4 (+7.7σ)`, and `+195.1 ± 21.9 (+8.9σ)` nJy (`r = 0.15″`), while B is consistent with zero in every frame (`−6.8` to `+17.4` nJy). Every single 2014 HFF reference (`ic8o38/45/51/55/63`) individually recovers A (`+150.6` to `+167.8` nJy) and null B (`−5.7` to `+6.9` nJy).
- **Artifact & PSF-rotation immunity:** `PA_V3` matches to `0.05°` in F150W (2026 vs. 2025) and `0.002°` in F444W (2026 vs. 2023), ruling out rotated-PSF diffraction spikes; transient jumps are `+30%` to `+190%` above the pre-event host knot, and relative astrometry between A and B agrees across all four JWST filters to `2.0–9.9 mas`.
- **Color contrast reproduced:** `(F150W − F444W)_A − (F150W − F444W)_B = +0.90 ± 0.19` mag stat (`±0.24` mag with 7% sys, `4.8σ` stat; `+0.83 ± 0.28` mag against the independent Dec 2022 PEARLS reference).
- **Single-star caustic crossing quantitatively ruled out:** D6c.1 (A, minimum, `|μ_A| ≈ 7.8`) and D6c.2 (B, saddle point, `|μ_B| ≈ 4.9`) sit `5.50″` apart well away from critical curves. At `z_s = 1.895` (`DM = 45.81`, `R_E ≈ 3,930 AU` for `1 M_sun`), even an extreme `M_V = −9.5`, `100 R_sun` hypergiant requires `μ_tot ≈ 17,600`, whereas a microcaustic at `|μ_macro| ≈ 7.8` peaks near `μ_max ≈ 710` (**`3.5 mag` too faint**), crosses in `~5` observer days (vs. `>129` obs days observed), and cannot produce twin mirror-mapped detections `5.5″` apart.

## 2. Vulnerabilities, Caveats & Archive Updates

1. **Unmarginalized intracluster microlensing weakens the photospheric expansion claim:** Because B is a negative-parity saddle point and the photosphere (`R ~ 70–170 AU`) is `2–4%` of a `1 M_sun` intracluster star's Einstein radius, cluster microlensing routinely perturbs `μ_A / |μ_B|` by `±0.4–0.8 mag`. Both `type6/joint.py` and `expansion6/radius.py` fix `μ_A / |μ_B|` strictly to smooth macro-models (`1.32–2.06`). Adding a routine `+0.6` to `+0.8 mag` saddle-point demagnification on B drops the inferred blackbody radius growth `R_A / R_B` from `+44%` down to `+9%` or `0%`. Thus **cooling (from the achromatic-invariant `+0.90 mag` color contrast) is robust**, whereas the claimed **`32–63%` radius expansion (`1,300–2,600 km/s`)** and fixed-ratio SN-vs.-TDE rankings are not robust to microlensing.
2. **Intrinsic luminosity naturally favors a core-collapse (Type IIP) SN over a low-dust Type Ia/TDE:** Uncorrected delensed magnitudes are `M_rest-V ≈ −16.3` (B) to `M_rest-Y ≈ −16.7` (A) (`L_bol ≈ 0.9–1.3 × 10^42 erg/s`). Normal Type Ia SNe and optical TDEs require `A_V ≈ 1.1–1.8 mag` (in tension with the blue pre-event host `F606W/F814W = 0.88–0.95`), whereas a normal Type IIP SN naturally matches the luminosity (`A_V ~ 0.3–0.6`), `>45` rest-day duration, and cooling from `~8,000 K` to `~5,500 K` over `25–30` rest days.
3. **Minor HST DRZ aperture & F300M reference systematics:** Individual HST `_flt.fits` frames give `184–198 nJy` (`r = 0.15″`) vs. `152 nJy` in `DRZ` (~10–15% drizzle PSF broadening bias at fixed EE); the `2014` split shows a `+12.9 ± 5.4 nJy` (`+2.4σ`) arc-ridge drizzle floor (10× smaller than the Sep 2025 signal). Against the noisier alternate F300M template `jw03538-o018`, A drops to `+143.9 ± 20.4 nJy` (`+7.1σ`; B = `+120.0 ± 20.2 nJy`), as transparently noted in the parent page.
4. **Prior art, TNS designation, and newly identified Dec 2026 JWST coverage:** No prior literature (PEARLS, VENUS, Diego+24, Rihtaršič+25) reported either transient before Dec 13, 2026. The live TNS export (`2026-12-14 UTC`) now lists **AT 2026anfn** (`MACS0416-S6-A`), submitted by the parent author 6 hours after the Skydex commit (`2026-12-13 09:27 UTC`). Finally, live MAST metadata show **JWST PID 9969 directly imaged both A and B on 2026-12-07** (`6,700 s` each in `F150W, F200W, F277W, F356W`, currently proprietary), complementing the four **HST PID 17908** F140W visits (`2026-07-06` and `2026-08-11/12/14`, releasing Jan–Feb 2027) that will definitively test fading vs. persistent AGN/TDE activity.
