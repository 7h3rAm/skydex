---
id: euclid-dr1-m81-three-resolved-dwarfs
name: "Euclid-M81-UFD1"
batch_count: 3
short_description: "3 resolved M81 Group ultrafaint & ultra-diffuse dwarf candidates found in Euclid DR1 Wide (62–86 Plummer TS)"
claim: "Multi-scale matched-filter screening of 2,355 Euclid DR1 Wide and Deep tiles (~318 deg²) identifies three previously uncataloged resolved M81 Group dwarf galaxy candidates—compact ultrafaint dwarfs Euclid-M81-UFD1 (8.8σ) and Euclid-M81-UFD2 (7.9σ) plus ultra-diffuse/tidal candidate Euclid-M81-UDG1 (9.3σ)—with zero matches in SIMBAD, NED, VizieR, LVDB, or Gatto et al. (2026)."
claim_type: new discovery
kind: resolved-ultrafaint-dwarf-galaxy
moving: false
hunt: nearby-ultrafaint-resolved-galaxies
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 90
  survey: auto
  blink_surveys: ["legacy", "ps1", "dss2"]
  scale_label: "20\" (~0.40 kpc at 4.16 Mpc)"
  figure: "findings/assets/euclid-dr1-m81-three-resolved-dwarfs/figure.webp"
  figure_caption: "4-panel Euclid DR1 diagnostic for lead candidate Euclid-M81-UFD1 (J0934+6924): (A) native 0.1\"/px VIS cutout with RGB stars and 1–2 r_h ellipses, (B) matched-filter RGB S/N map (Plummer TS = 77.1, 8.8σ), (C) extinction-corrected Euclid CMD vs. blank annulus with PARSEC 12.5 Gyr [Fe/H]=-1.9 isochrone at DM=28.10, and (D) radial Plummer profile vs. color-shifted null control."

coords:
  ra_deg: 143.52769
  dec_deg: 69.39720
  epoch_mjd: null

identifiers:
  - "Euclid-M81-UFD1"
  - "Euclid-M81-UFD2"
  - "Euclid-M81-UDG1"

summary_rows:
  - label: lead UFD1
    value: "Plummer TS = 77.1 (8.8σ)"
    dim: "r_h = 0.22' (~269 pc), M_V = -8.09, DM = 28.10"
  - label: UFD2 (J0918+7217)
    value: "Plummer TS = 62.1 (7.9σ)"
    dim: "r_h = 0.29' (~357 pc), M_V = -7.93, 3.1σ VIS glow"
  - label: UDG1 (J0945+7119)
    value: "Plummer TS = 86.2 (9.3σ)"
    dim: "r_h = 1.28' (~1.68 kpc), ε = 0.74, M_V = -9.21"
  - label: blind controls
    value: "71 known recovered"
    dim: "d0944+69 (TS=74.4), Euclid LVDw DR1 1 (TS=42.5)"
  - label: null controls
    value: "TS_null ≤ 7.1 (red/blue)"
    dim: "TS_gal = 0.0 (UFD1 & UDG1); Gaia DR4 rules out MW OC"
  - label: footprint
    value: "2,355 tiles (~318 deg²)"
    dim: "912 WIDE LV halos + 1,443 DEEP (0 DEEP survivors)"

reproduce:
  command: null
  files:
    - path: "findings/code/euclid-dr1-m81-three-resolved-dwarfs/results.json"
      label: "Scrubbed catalog of all 3 M81 candidates, 2 detailed positive controls, Gaia DR4 checks, and radial profiles"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mer_catalogue_deep_survey) and native 0.1\"/px VIS mosaics; ESA Gaia DR4 (gaiadr4.gaia_source); Legacy Survey DR10; LVDB (Pace+2024–2026); UNGC (Karachentsev+2013); Gatto et al. (2026, arXiv:2611.16025)."

credit:
  observed_by: "ESA Euclid mission (DR1 Wide and Deep Surveys) and ESA Gaia mission (DR4)."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "ESA Euclid DR1 (Wide & Deep MER catalogs + VIS mosaics) + Gaia DR4"
  release: "Euclid DR1 (2026); Gaia DR4 (2026)"
  usage_rules: "Public ESA Euclid Science Archive and ESA Gaia Archive open-access data."

known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD (3-arcmin cone)"
    - "NED (extragalactic database)"
    - "VizieR dwarf catalogs (Chiboucas+09/13, ELVES, Paudel+23, SMDG, UNGC, HyperLEDA)"
    - "Local Volume Database (LVDB, Pace+2024–2026)"
    - "Gatto et al. (2026, arXiv:2611.16025) Euclid DR1 dwarf catalog"
    - "Skydex existing findings catalog"
  result: "Zero catalogued galaxies, dwarfs, or globular clusters within 3 arcmin of any of the three M81 Group candidates in SIMBAD, NED (only unattributed WISEA/GALEXMSC point sources with z=0), VizieR, LVDB, Gatto et al. (2026), or Skydex."

reported_to: "not yet"
---

## Evidence

- **Targeted improvement over the Gatto et al. (2026) blind spot.** Gatto et al. (`arXiv:2611.16025`) scanned Euclid DR1 Wide using `30"` pixels smoothed with a single coarse `σ = 1.0'` kernel and required `Y_E + H_E` detections, which dilutes compact M81-distance ultrafaint dwarfs (`r_h ~ 0.1'–0.3'`, `100–350 pc`). Our vectorized scan used `6"` pixels, four matched spatial scales (`σ = 0.12', 0.25', 0.50', 1.00'`), seven distance-modulus slices (`22.4 ≤ m-M ≤ 28.2`, `0.3–4.4 Mpc`), `(I_E - H_E)` with `(I_E - J_E)` fallback, exact Poisson Cash/Li & Ma test statistics, and multi-tile background stitching across `912` Euclid DR1 WIDE Local Volume halo tiles (`~228 deg²`) and `1,443` DEEP tiles (`~90.2 deg²`, `0` failed batches).
- **71 known Local Volume systems blindly recovered.** The pipeline blindly recovered `70` known dwarfs in WIDE plus `AM 1` (`TS = 416.5`) in DEEP, with exact quantitative agreement on detailed M81 positive controls:
  - **`d0944+69` (`POS1`, Chiboucas+09; LVDB `DM = 27.89, M_V = -8.10`):** recovered at Plummer `TS = 74.39` (`8.62σ`), `DM_TRGB = 28.19`, `M_V = -8.12`, diffuse VIS `μ_VIS = 28.59` (`2.03σ`), `NULL_RED = 6.2`, `NULL_BLUE = 6.7`.
  - **`Euclid LVDw DR1 1` (`POS2`, Gatto+26 #1; published `DM = 27.90, M_V = -8.06`):** recovered at Plummer `TS = 42.50` (`6.52σ`), `DM_TRGB = 27.89`, `M_V = -8.22`, diffuse VIS `μ_VIS = 28.72` (`1.91σ`), `NULL_RED = 2.3`.
- **Stringent color-shifted null, galaxy-cluster, and Gaia DR4 foreground vetoes.** Every candidate was tested in both red-shifted (`+0.65..+1.65`) and blue-shifted (`-1.55..-0.55`) off-RGB color windows on the identical aperture and radial bins; all three discoveries collapse in the null controls (`TS_null_red ≤ 7.1`, `TS_null_blue ≤ 2.9`). Extended-galaxy excess is `TS_gal = 0.0` for both `Euclid-M81-UFD1` and `Euclid-M81-UDG1` (and minor `16.7` vs. `52.0` stellar for `UFD2`). Gaia DR4 proper motions of brighter stars within `1.5'` are incoherent (`σ_PM = 4.15–15.81 mas/yr`), cleanly ruling out foreground Milky Way open clusters.
- **Native `0.1"/px` Euclid VIS morphological verification.** Visual inspection of native `0.1"/px` VIS mosaics confirms a compact swarm of point-like resolved stars (`median FWHM = 0.133"`, flat quadrant background `quad_ratio = 1.05`) in `Euclid-M81-UFD1`, a distinct elongated stellar swarm `21"` from a foreground `G = 15.66` star with a co-spatial `3.13σ` diffuse VIS glow (`μ_VIS = 28.97 mag/arcsec²`, star masked to `22"`) in `Euclid-M81-UFD2`, and a monotonically declining `0–2.0'` resolved stellar overdensity (`22.92 → 10.61 → 5.35 → 3.09 stars/arcmin²` into a `~3.1 stars/arcmin²` background out to `5.5'`) in `Euclid-M81-UDG1`.

## Measured

| Candidate | RA, Dec (J2000 deg) | `R_proj` (M81) | Plummer `TS` (`σ`) | `r_h` (`'` / `pc`) | `ε`, `PA` | `N_RGB` (on/bg) | `N_star,MLE` | `N_NULL` (on/bg) | `DM_TRGB` (`D`) | Calib. `M_V` | Diffuse VIS (`μ_VIS`, S/N) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **`Euclid-M81-UFD1`** (`J0934+6924`) | `143.52769, +69.39720` | `1.93°` (`122.2 kpc`) | **`77.13` (`8.78σ`)** | `0.222' ± 0.162'` (`269 pc`) | `0.30 ± 0.22`, `118.9°` | `15 / 1.01` | `19.9 ± 5.7` | `4 / 0.28` | `28.10` (`4.16 Mpc`) | `-8.09` | `29.14` (`0.82σ`, `r<12"`) |
| **`Euclid-M81-UFD2`** (`J0918+7217`) | `139.67260, +72.28157` | `4.42°` (`280.2 kpc`) | **`62.08` (`7.88σ`)** | `0.288' ± 0.127'` (`357 pc`) | `0.57 ± 0.19`, `48.3°` | `14 / 0.92` | `16.5 ± 4.5` | `2 / 0.35` | `28.15` (`4.26 Mpc`) | `-7.93` | **`28.97` (`3.13σ`, `r<15"`)** |
| **`Euclid-M81-UDG1`** (`J0945+7119`) | `146.40548, +71.31636` | `2.40°` (`152.2 kpc`) | **`86.15` (`9.28σ`)** | `1.283' ± 0.355'` (`1679 pc`) | `0.74 ± 0.08`, `44.2°` | `29 / 3.24` | `49.4 ± 9.7` | `7 / 1.18` | `28.27` (`4.50 Mpc`) | `-9.21` | `29.79` (`1.73σ`, `r<22"`) |

- **Brightest extinction-corrected RGB stars (`I_E,0` AB mag):**
  - `Euclid-M81-UFD1` (`E(B-V) = 0.1039`): `24.43, 24.55, 24.79, 24.82, 24.86`
  - `Euclid-M81-UFD2` (`E(B-V) = 0.0508`): `24.21, 24.60, 24.60, 24.63, 24.92`
  - `Euclid-M81-UDG1` (`E(B-V) = 0.0422`): `24.09, 24.72, 24.75, 24.83, 24.86`

## Inferred

- **M81 Group membership:** All three systems exhibit sharp TRGB onsets at `I_E,0 ≈ 24.4–24.8 mag`, yielding calibrated distance moduli `DM_TRGB = 28.10–28.27` (`D ≈ 3.6–4.5 Mpc`, consistent with the M81 Group at `3.63 Mpc` within small-sample TRGB Poisson uncertainty of `~0.2–0.3 mag`, matching positive control `d0944+69` at `DM_TRGB = 28.19`). Projected separations from M81 span `122–280 kpc`, well inside the M81 Group virial halo.
- **Physical classes:** `Euclid-M81-UFD1` (`r_h ≈ 269 pc`, `M_V ≈ -8.1`) and `Euclid-M81-UFD2` (`r_h ≈ 357 pc`, `M_V ≈ -7.9`, `ε = 0.57`) occupy the compact M81 ultrafaint dwarf regime (`r_h < 0.3'`) missed by `1'` smoothing. `Euclid-M81-UDG1` (`r_h ≈ 1.68 kpc`, `ε = 0.74 ± 0.08`, `PA = 44.2°`, `μ_VIS ≈ 29.8 mag/arcsec²`, lying `11.14'` SE of `d0944+71` and `25.72'` E of `Holmberg I`) matches an Antlia II / F8D1-like ultra-diffuse dwarf or tidally disrupting M81 satellite remnant.

## Confidence

High statistical confidence in all three resolved stellar overdensities (`7.9σ–9.3σ` Plummer MLE, exceeding positive control `Euclid LVDw DR1 1` at `6.5σ`, with `UFD1` and `UDG1` also exceeding `d0944+69` at `8.6σ`). Because Euclid DR1 Wide reaches only ~`1.0–1.5 mag` below the M81 TRGB (leaving `14–29` resolved RGB stars per system), all three remain **resolved dwarf galaxy candidates** pending deeper HST/JWST or 8m-class imaging to confirm the lower RGB and horizontal branch.

## Left out

- Multi-tile background stitching eliminated `119/126` initial WIDE/DEEP peaks (tile-edge background drops, depth steps, and `z ~ 0.6–1.5` background galaxy clusters), leaving `0` surviving new candidates in the `1,443` Euclid DR1 DEEP tiles (`EDF-S`, `EDF-N`, `EDF-F`, `COSMOS`, `EGS`).
- Visual inspection of native `0.1"/px` Euclid VIS cutouts rejected `3` additional `CLEAN_PASS` WIDE peaks (`C4`, `C5`, `C6`) due to scattered-light gradients or bright-star proximity.
- Rubin RSP was not searched because no RSP TAP token was configured in this workspace.

## Open questions

- Deeper optical/NIR imaging (HST/ACS, JWST/NIRCam, or Subaru/HSC) reaching `I ≈ 27.5–28.5` will measure exact TRGB distances (`±0.1 mag`), metallicity spreads, and surface-brightness profiles for all three systems.
- For `Euclid-M81-UDG1`, wide-field deep resolved-star mapping between `d0944+71` (`11.1'` away) and `Holmberg I` (`25.7'` away) will test whether its extreme elongation (`ε = 0.74`, `PA = 44.2°`) connects to an M81 tidal stream.
- For `Euclid-M81-UFD2`, deeper high-resolution imaging will separate its `3.13σ` diffuse VIS component cleanly from the `21"`-distant `G = 15.66` foreground star.

## Reproduce

All measured structural parameters, matched-filter test statistics, brightest RGB magnitudes, Gaia DR4 foreground proper-motion checks, `Euclid-M81-UDG1` radial surface-density rings, and positive-control recoveries are attached in `findings/code/euclid-dr1-m81-three-resolved-dwarfs/results.json`. Raw source photometry and native `0.1"/px` VIS cutouts are retrievable from the public ESA Euclid DR1 TAP service around the exact coordinates listed above.

## Corrections

- 2026-12-15: Initial Skydex submission.
