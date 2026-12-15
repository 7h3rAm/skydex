---
id: jwst-hst-highz-lyc-leaker-null-audit
name: "Calibrated Null Audit of High-z Lyman-Continuum Leakers (JWST NIRSpec x HST UVIS)"
batch_count: null
short_description: "Calibrated null search for new high-z Lyman-continuum leakers across 3,598 JWST spectra and 13 HST UV mosaics"
claim: >-
  A calibrated cross-match of 3,598 unique Grade=3 JWST NIRSpec galaxies (2.45 <= z_spec <= 4.50;
  4,528 valid target-mosaic pairs across 13 deep HST WFC3/UVIS F275W and F336W mosaics in GOODS-S,
  GOODS-N, EGS, COSMOS, and Abell 2744) yields 0 new uncontaminated star-forming Lyman-continuum
  leakers at empirical S/N >= 4.0 while blindly recovering the benchmark leaker CDFS-6664 (+5.42
  sigma) with 0/4,528 sign-inverted false alarms. Forensic 1D+2D NIRSpec, Chandra X-ray, and 30 mas
  JWST vetting proves that 15/16 (94%) raw >= 4 sigma detections are impostors—including 3 hidden
  spectroscopic double-redshift interlopers (DJA_2586, DJA_4359, DJA_3922) that pass imaging-only
  astrometric cuts—setting a 95% Poisson upper limit < 0.083% on undiscovered bright SF leakers.
claim_type: null-result
kind: lyman-continuum-null-result
moving: false
hunt: high-z-lyman-continuum-leakers
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  figure: "findings/assets/jwst-hst-highz-lyc-leaker-null-audit/figure.webp"
  figure_caption: >-
    Three-panel calibrated null-audit summary across 4,528 valid JWST NIRSpec x HST WFC3/UVIS
    target-mosaic pairs: (A) empirical 500-aperture S/N distribution (r = 0.30") vs symmetric
    sign-inverted null control showing 0 / 4,528 negative false alarms at |S/N| >= 4.0; (B) complete
    forensic resolution of all 16 centered S/N_emp >= 4.0 detections (1 blind control CDFS-6664,
    2 Chandra X-ray + broad-line AGN, 3 hidden double-redshift interlopers, 3 wrong DJA redshifts,
    7 imaging/SED/cross-band rejections); (C) blind recovery SED of CDFS-6664 (+5.42 sigma F336W,
    clean F275W non-detection).

coords: null

identifiers:
  - "CDFS-6664"
  - "JADES-GDS-191576"
  - "JADES-GDN-24755"
  - "GDS-Rieke-198217"
  - "JADES-GDS-UDEEP-280664"
  - "2CXO J123633.4+621418"
  - "2CXO J141914.3+524608"

summary_rows:
  - label: sample & coverage
    value: "3,598 unique Grade=3 JWST galaxies · 4,528 pairs"
    dim: "DJA v4.4 (80,367 spectra; 2.45 <= z <= 4.50) x 13 HST UVIS mosaics (5 fields)"
  - label: null & positive controls
    value: "0 / 4,528 negative FPs · CDFS-6664 at +5.42σ"
    dim: "500 local blank-sky apertures per target; 5/5 bright HDUV benchmarks recovered"
  - label: impostor rate
    value: "15 / 16 (94%) raw >= 4σ detections are impostors"
    dim: "2 X-ray AGN · 3 hidden double-z interlopers · 3 wrong DJA z · 7 imaging/SED blends"
  - label: astrophysical limit
    value: "0 new SF leakers (95% Poisson UL < 0.083%)"
    dim: "Observed bright SF incidence 1/3,598 = 0.028% at HDUV/UVCANDELS depths"

reproduce:
  command: "Inspect full null-control table, positive controls, and all 16 forensic audits in findings/code/jwst-hst-highz-lyc-leaker-null-audit/results.json and catalog.csv"
  files:
    - path: findings/code/jwst-hst-highz-lyc-leaker-null-audit/results.json
      label: Complete mosaic breakdown, sign-inverted null control, positive controls, and forensic audit of all 16 >= 4 sigma detections
    - path: findings/code/jwst-hst-highz-lyc-leaker-null-audit/catalog.csv
      label: Machine-readable forensic table of all 16 centered S/N_emp >= 4.0 UVIS detections
  repo: null
  data_inputs: >-
    DAWN JWST Archive (DJA) NIRSpec v4.4 (80,367 total spectra; 7,242 unique Grade=3 galaxies in
    2.45 <= z <= 4.50), 13 deep HST WFC3/UVIS F275W/F336W mosaics (HDUV GOODS-S/GOODS-N, UVCANDELS
    GOODS-S/GOODS-N/EGS/COSMOS, PRIMER-COSMOS F336W, Abell 2744 DJA v7.0/v7.1 cluster+parallel),
    JWST NIRCam 30 mas mosaics, and Chandra Source Catalog 2.1 (CSC 2.1).

credit:
  observed_by: "JWST (NASA/ESA/CSA, DAWN JWST Archive v4.4); HST WFC3/UVIS (HDUV, UVCANDELS, PRIMER, UNCOVER/DJA); Chandra X-ray Observatory (CSC 2.1)"
  measured_by: "Joshua Wolk (@woshuajolk), 500-aperture empirical drizzle-noise photometry, 1D+2D NIRSpec unexplained-line scanning, and multiband vetting"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt high-z-lyman-continuum-leakers"

data:
  survey: "DAWN JWST Archive (DJA) NIRSpec v4.4; HST WFC3/UVIS (HDUV, UVCANDELS, PRIMER, A2744); JWST NIRCam; Chandra CSC 2.1"
  release: "DJA NIRSpec v4.4; HDUV; UVCANDELS; Chandra CSC 2.1"
  usage_rules: "Public archival data; no proprietary data used."

known_check:
  date: "2026-12-15"
  sources:
    - "Saxena et al. (2022) and Zhu et al. (2024, arXiv:2409.20349) HDUV GOODS-S LyC leaker benchmarks"
    - "Kerutt et al. (2024) and Rivera-Thorsen et al. (2022) GOODS-S LyC samples"
    - "Chandra Source Catalog 2.1 (CSC 2.1), Xue+16 CDFN, AEGIS-XD, and LQAC/SDSS QSO catalogs"
    - "Existing Skydex findings/"
  result: >-
    Blindly recovered known GOODS-S SF leaker CDFS-6664 (Saxena+22, Zhu+24) and known Chandra X-ray
    broad-line QSOs 2CXO J123633.4+621418 and 2CXO J141914.3+524608. No prior unified DJA v4.4 x
    13-mosaic HST UVIS null audit with 2D NIRSpec double-redshift interloper forensics was found in
    Skydex findings/.

reported_to: "not yet"
---

## Evidence

- **Zero-false-alarm empirical noise calibration:** Correlated HST drizzle noise was measured locally around every target from **500 source-masked blank-sky apertures** (`r = 0.20"` and `r = 0.30"`), enforcing strict red-leak redshift cuts (`z_spec >= 2.45` for F275W; `z_spec >= 3.12` for F336W). Across all **4,528 valid target–mosaic pairs**, symmetric sign-inverted negative-flux controls produced **`0 / 4,528` false alarms at `|S/N_emp| >= 4.0`** in both `r = 0.20"` (`+11` positive vs `0` negative) and `r = 0.30"` (`+15` vs `0`), and only `1` negative fluctuation at `|S/N_emp| >= 3.5` (`+21` vs `-1`).
- **Blind positive-control recovery:**
  - *In-sample blind recovery:* **CDFS-6664** (`DJA_3570` / `JADES-GDS-191576`, `z = 3.79535`) was recovered blindly at `S/N_emp = +5.42` (`r = 0.30"`, `+4.64` at `0.20"`), `m_F336W = 27.87`, clean F275W non-detection (`+0.27σ`), `Hα/Hβ = 2.84`, `O32 = 8.3`, `f900/f1500 = 0.042–0.072`, `f_esc,abs = 0.33–0.60`, matching Saxena+22 and Zhu+24 (`arXiv:2409.20349`, `~5σ`, `f_esc = 0.38 ± 0.07`).
  - *Targeted HDUV GOODS-S benchmarks (Zhu+24):* recovered every bright HDUV-covered leaker (`122032127` `+5.07σ`, `1181371` `+4.49σ`, `F336W-189` `+4.18σ`, `109004028` peak `+5.67σ`, `126049137` `+3.79σ`).
- **Complete forensic destruction of all 15 remaining `S/N_emp >= 4.0` detections** via 1D+2D NIRSpec unexplained-line scanning, Chandra CSC 2.1 cross-matching, and 7–10-band 30 mas HST+JWST imaging, uncovering **3 subtle spectroscopic double-redshift interlopers** (`DJA_2586`, `DJA_4359`, `DJA_3922`) that pass tight imaging-only astrometric cuts (`Δθ <= 0.27"`, `P_contam <= 0.011`).

## Measured

### Sign-Inverted Null Control Across 4,528 Valid Target–Mosaic Pairs

| Threshold ($\|\mathrm{S/N}_{\rm emp}\|$) | $r = 0.20''$ Positive | $r = 0.20''$ Negative (Null) | $r = 0.30''$ Positive | $r = 0.30''$ Negative (Null) |
|---|---:|---:|---:|---:|
| $\ge 3.0$ | `42` | `8` | `50` | `13` |
| $\ge 3.5$ | `15` | `1` | `21` | `1` |
| **$\ge 4.0$** | **`11`** | **`0`** | **`15`** | **`0`** |
| $\ge 4.5$ | `8` | `0` | `12` | `0` |
| $\ge 5.0$ | `7` | `0` | `8` | `0` |

**Mosaic pair breakdown (`4,528` valid pairs; `3,598` unique Grade=3 `target_id`s with valid photometry in `results.json`; `3,619` pre-dedup count across fields in hunt summary):** HDUV GOODS-S F275W (`702`) & F336W (`378`), HDUV GOODS-N F275W (`692`) & F336W (`329`), UVCANDELS EGS F275W (`1,138`), COSMOS F275W (`603`), GOODS-S F275W (`272`), GOODS-N F275W (`267`), Abell 2744 cluster F275W (`77`) & F336W (`35`), Abell 2744 parallel F275W (`5`) & F336W (`1`), PRIMER-COSMOS F336W (`29`).

### Complete Forensic Census of All 16 Centered $\mathrm{S/N}_{\rm emp} \ge 4.0$ Detections

| Target ID | Field | $z_{\rm spec}$ | Band | $\mathrm{S/N}_{0.20''}$ | $\mathrm{S/N}_{0.30''}$ | $\Delta\theta$ | Classification & Key Forensic Measurement |
|---|---|---:|---|---:|---:|---:|---|
| **`DJA_3570`** | GOODS-S | `3.7954` | F336W | `+4.64` | `+5.42` | `0.173"` | **Blind Positive Control (`CDFS-6664`)**: F275W `+0.27σ`, `Hα/Hβ = 2.84`, `O32 = 8.3`, `f_esc,abs = 0.33–0.60` |
| **`DJA_2568`** | GOODS-N | `3.4154` | F336W | `+4.41` | `+3.83` | `0.024"` | **X-Ray + Broad-Line AGN**: `2CXO J123633.4+621418` (`0.09"`), `CIV 17σ`, `MgII 17σ`, `HeII 12σ`, broad `Hα` (`2868 km/s`), F275W `+0.58σ` |
| **`DJA_1282`** | EGS | `2.6959` | F275W | `+7.79` | `+5.88` | `0.018"` | **X-Ray + Broad-Line QSO**: `2CXO J141914.3+524608` (`0.18"`), `SDSS J141914.27+524608.4`, broad `Hα` (`4952 km/s`) |
| **`DJA_2586`** | GOODS-N | `2.9806` | F275W | `+12.93` | `+11.27` | `0.146"` | **Double-$z$ Interloper**: 4 superposed lines at `z_fg = 0.7506` (`Paα 3.284 µm` `6.6σ/6.0σ`, `Hα` `8.1σ`, `[O III]`, `[O II]`); `z_phot = 0.28` |
| **`DJA_4359`** | GOODS-S | `2.5748` | F275W | `+6.08` | `+7.70` | `0.270"` | **Double-$z$ Interloper**: G140M foreground `z_fg = 1.0926` `[O III]` (`7.1σ`) + `Hα` (`8.4σ`); NW knot `F336W-F435W = -1.09` |
| **`DJA_3922`** | GOODS-S | `3.5647` | F336W | `+3.45` | `+4.40` | `0.200"` | **Double-$z$ / Blend**: `0.22"` SW 30 mas JWST companion; G395M `Δy = -2 pix` `7.2σ` doublet at `3.517 µm`; `f_esc > 600%` |
| `DJA_0466` | COSMOS | `4.3809` | F336W | `+4.24` | `+5.95` | `0.326"` | **JWST-Resolved Interloper**: blue foreground galaxy `0.31"` SW in JWST NCRGB/F814W/F115W detached from red `z=4.38` core |
| `DJA_2951` | GOODS-N | `3.3339` | F336W | `+8.88` | `+7.55` | `0.065"` | **Wrong DJA $z$**: no lines at `3.334`; `19.2σ` `[O III]` at `1.275 µm` proves `z_true = 1.55` |
| `DJA_3271` | GOODS-N | `3.4781` | F336W | `+8.17` | `+6.14` | `0.091"` | **Wrong DJA $z$**: zero confirmed lines in PRISM/G235M at `3.478`; `z_phot = 1.75` |
| `DJA_4676` | GOODS-S | `3.7058` | F336W | `+3.00` | `+5.12` | `0.301"` | **Wrong DJA $z$ + Neighbor**: zero lines in PRISM/G235M/G395M; `14.4σ` neighbor at `0.30"` |
| `DJA_4578` | GOODS-S | `4.1426` | F336W | `+4.09` | `+4.71` | `0.118"` | **Unphysical SED**: F435W dropout (`m > 29.5`) contradicts F336W `m = 27.97` (`f_esc,rel > 1000%`) |
| `DJA_3533` | GOODS-S | `3.6018` | F336W | `+3.32` | `+4.77` | `0.286"` | **Foreground Neighbor**: detached `0.33"` N source in both F336W and F275W |
| `DJA_2241` | EGS | `3.0657` | F275W | `+5.89` | `+3.85` | `0.029"` | **Foreground Blend**: `f115w = 2.40 µJy` exceeds `z=3.066` PRISM continuum (`0.036 µJy`) by `~67×`; `z_phot = 0.85` |
| `DJA_1502` | EGS | `3.4329` | F275W | `+3.24` | `+4.76` | `0.259"` | **Foreground Neighbor**: `0.49"` neighbor, `z_phot = 0.84`, `f_esc,rel = 826%` |
| `DJA_4231` | GOODS-S | `3.4727` | F275W | `+3.50` | `+4.91` | `0.229"` | **Cross-Band Contradiction**: F336W (`750 Å`) non-detected (`-1.25σ`) vs F275W (`605 Å`) `+4.91σ` |
| `DJA_3023` | GOODS-N | `2.7443` | F275W | `+1.65` | `+4.28` | `0.087"` | **Cross-Reduction Contradiction**: deeper HDUV GOODS-N F275W is blank (`+0.35σ`, `m = 29.6`) |

## Inferred

- **Empirical bright star-forming LyC incidence & upper limit:** Recovering `1` confirmed star-forming leaker (`CDFS-6664`) and `0` new uncontaminated star-forming leakers across `3,598` unique Grade=3 JWST NIRSpec galaxies gives an observed bright detection fraction of **`1 / 3,598 = 0.028%`** and a **95% one-sided Poisson upper limit (`2.9957 / 3,598`) of `< 0.083%`** on undiscovered bright star-forming LyC leakers at HDUV (`m_5σ ~ 27.8`) and UVCANDELS (`m_5σ ~ 26.4`) depths.
- **Methodological implication:** **`94%` (`15 / 16`) of raw `>= 4σ` high-$z$ HST UVIS detections are non-SF-leaker impostors**, and **3 of them (`DJA_2586`, `DJA_4359`, `DJA_3922`) are line-of-sight double-redshift superpositions** that survive tight imaging-only astrometric cuts (`Δθ <= 0.27"`, `P_contam <= 0.011`). Joint 2D NIRSpec unexplained-line scanning, Chandra X-ray vetting, and 30 mas JWST imaging are strictly necessary to prevent false LyC claims.
- **Sensitivity caveat:** This null limit applies only to individual bright (`>= 4σ`) leakers detectable along transparent IGM sightlines at HDUV/UVCANDELS depths; fainter leakers (`m_LyC > 28`), galaxies behind opaque IGM sightlines (`T_IGM -> 0`), and population-averaged stacked LyC escape fractions remain unconstrained by individual `>= 4σ` thresholds.

## Confidence

- **High (computed):** The `0 / 4,528` sign-inverted null rate, `+5.42σ` blind recovery of `CDFS-6664`, and forensic line/X-ray/imaging identifications of all 16 `>= 4σ` detections are directly computed from archival HST, JWST, and Chandra data. No synthetic completeness injection curve across `f_esc` and `T_IGM` was run, so the `< 0.083%` figure is strictly an empirical upper limit on bright `>= 4σ` detections at the inhomogeneous depths of these 13 mosaics.

## Left out

- `5` clean offset peak detections (`S/N_pk >= 5.5`) and `8` Tier-2 (`3.5 <= S/N < 4.0`) detections were also inspected during the hunt and yielded 0 new confirmed SF leakers; only the complete 16-object `S/N_emp >= 4.0` centered sample is tabulated above.
- Lower-confidence (`Grade < 3`) DJA NIRSpec spectra and galaxies below the strict red-leak cuts (`z < 2.45` in F275W; `z < 3.12` in F336W) were excluded by design.
- Faint Zhu+24 HDUV benchmarks below `S/N ~ 3` in our standardized `0.20"–0.30"` empirical apertures (`z19863`, `16444`, `15718`, `3452147`, `4062373`, `9358`) are recorded transparently in `results.json`.

## Open questions

- **Inverse-variance stacking** of the ~3,580 vetted non-detections (binned by `O32`, `EW(Lyα)`, `β_UV`, and `M_UV`) to measure the population-averaged `f_esc,abs` below the single-object `m ~ 27.8` threshold.
- **Deep follow-up of `DJA_2568`** (`2CXO J123633.4+621418`, `z = 3.4154`): a red/LRD-like broad-line X-ray AGN showing direct HDUV F336W LyC emission (`+4.41σ`, `Δθ = 0.024"`) and a clean F275W drop (`+0.58σ`), relevant to ionizing-photon escape from dust-reddened high-$z$ AGN.
- **Expansion to future ultra-deep UV mosaics** (e.g., deeper HST UVIS programs or UVEX/HWO) and DJA v5+ NIRSpec releases with automated 2D double-redshift line screening built in from the start.

## Reproduce

- Derived machine-readable outputs are attached in `findings/code/jwst-hst-highz-lyc-leaker-null-audit/results.json` and `findings/code/jwst-hst-highz-lyc-leaker-null-audit/catalog.csv`.
- Public inputs: fetch DJA NIRSpec v4.4 (`Grade = 3`, `2.45 <= z <= 4.50`), cross-match footprints against the 13 public HST WFC3/UVIS F275W/F336W mosaics, run `r = 0.20"` and `0.30"` aperture photometry calibrated against 500 local source-masked blank-sky apertures (plus sign-inverted null control), and vet every `S/N_emp >= 4.0` target with Chandra CSC 2.1, 30 mas JWST NIRCam cutouts, and 1D+2D NIRSpec unexplained-line scans.

## Corrections

- 2026-12-15: first posted.
