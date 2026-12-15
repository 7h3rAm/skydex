---
id: roman-wfi-four-strong-lenses
name: "Roman J033002.87-524347.3"
batch_count: 4
short_description: "Four new galaxy-scale strong gravitational lens candidates in Roman WFI commissioning imaging"
claim: "Four newly discovered galaxy-scale strong gravitational lens candidates — flagship Grade-A 5-band lens Roman J033002.87-524347.3 (θ_E = 1.131″, SIE + shear beating unlensed ring+2-clump and spiral+2-clump models by ΔBIC_eff = +101.2 and +47.7) plus three Grade-B candidates (Roman J033021.95-522050.3, 8-band Roman J134528.41+485152.7, and z_phot ≈ 0.98 Roman J032255.69-372302.9) — uncovered from a systematic HTTP byte-range search of 140 standard-grid Roman WFI commissioning skycells across programs P1060, P1061, P1089, and P1023; all four are confirmed in individual L2 exposures with 100% clear preceding-exposure persistence audits and zero matches in lenscat or Euclid DR1 ECLIPSE. No spectroscopy exists; all four remain unconfirmed strong-lens candidates."
claim_type: new discovery
kind: strong-gravitational-lens-candidate
moving: false
hunt: strong-lenses-roman
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
images:
  cutout: "findings/assets/roman-wfi-four-strong-lenses/cutout.webp"
  cutout_label: "Roman WFI F158/F106/F062 RGB · 4.5″ × 4.5″ · P1061 (N up, E left)"
  crosshair: false
  fov_arcsec: 4.5
  scale_label: '1" bar (~6.7 kpc at z_phot = 0.601)'
  figure: "findings/assets/roman-wfi-four-strong-lenses/figure.webp"
  figure_caption: "All four newly discovered Roman WFI strong-lens candidates (top to bottom: Grade-A Roman J033002.87-524347.3 [P1061], Grade-B Roman J033021.95-522050.3 [P1061], Grade-B 8-band Roman J134528.41+485152.7 [P1023], and Grade-B Roman J032255.69-372302.9 [P1060]). Columns left to right: Roman RGB, F062, F158, deflector-subtracted F062 residual, empirical-PSF-convolved SIE + shear forward model, and model residual (North up, East left)."
coords:
  ra_deg: 52.511946
  dec_deg: -52.729804
identifiers:
  - "Roman J033002.87-524347.3"
  - "WISEA J033002.94-524347.7"
  - "Roman J033021.95-522050.3"
  - "WISEA J033021.93-522050.3"
  - "Roman J134528.41+485152.7"
  - "WISEA J134528.40+485152.4"
  - "Roman J032255.69-372302.9"
  - "SSTSL2 J032255.68-372302.8"
summary_rows:
  - label: "Grade-A flagship"
    value: "Roman J033002.87-524347.3 (P1061)"
    dim: "θ_E = 1.131″, 5 bands, ΔBIC_eff = +101.2 / +47.7 vs ring / spiral + 2 clumps"
  - label: "Grade-B candidates"
    value: "3 multi-band lenses (P1061, P1023, P1060)"
    dim: "θ_E = 0.854″–2.107″, 4–8 WFI bands, z_phot = 0.535–0.980"
  - label: "L2 & persistence"
    value: "19 / 19 individual L2 exposures confirmed"
    dim: "F062 int S/N = 25–45; 100% preceding same-detector frames CLEAR"
  - label: "search scope & control"
    value: "140 skycells · 18,441 red ETGs"
    dim: "Positive control Roman J162850 recovered at Rank #1 / 59 (score 144.73)"
  - label: "novelty audit"
    value: "0 matches in lenscat & ECLIPSE DR1"
    dim: "32,838 lenscat + 15,071 Euclid ECLIPSE DR1 checked (nearest 179″–991″)"
reproduce:
  command: "Inspect candidate photometry, SIE vs unlensed model fits, L2 persistence logs, and novelty crossmatches in findings/code/roman-wfi-four-strong-lenses/results.json and catalog.csv; fetch the listed Roman L3 skycells and L2 *_cal.asdf exposures from STScI open S3 (https://stpubdata.s3.amazonaws.com/roman/public/)."
  files:
    - path: "findings/code/roman-wfi-four-strong-lenses/results.json"
      label: "Complete photometry, empirical-PSF SIE vs ring/spiral ΔBIC_eff fits, L2 persistence audit, and novelty checks"
    - path: "findings/code/roman-wfi-four-strong-lenses/catalog.csv"
      label: "Summary table of the 4 Roman WFI strong-lens candidates"
  repo: null
  data_inputs: "STScI NASA Roman WFI public commissioning L3 coadds and L2 *_cal.asdf exposures (Programs 1060, 1061, 1089, 1023, plus control P1020); DESI Legacy Surveys DR9/DR10 photometric redshifts; lenscat (32,838 systems); Euclid DR1 ECLIPSE (15,071 systems)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Commissioning Programs 1060, 1061, 1089, 1023)"
  measured_by: "STScI Roman SOC L2/L3 calibration; byte-range arc detection, empirical PSF stacking, SIE + shear lens modeling, and L2 persistence audit by Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"
data:
  survey: "Roman WFI Commissioning; DESI Legacy Surveys DR9/DR10"
  release: "STScI Public Roman Commissioning S3 (P1023, P1060, P1061, P1089)"
  usage_rules: "STScI public Roman commissioning data and DESI Legacy Surveys are publicly accessible"
known_check:
  date: "2026-12-15"
  sources:
    - "lenscat (32,838 known strong lenses, 30″ cone)"
    - "Euclid DR1 ECLIPSE strong-lens catalog (15,071 systems, 30″ cone; nearest matches 990.8″, 276.5″, out-of-footprint, and 179.2″)"
    - "SIMBAD (30″ cone), NED (15″ cone), VizieR, and Skydex findings/ (30″ cone)"
  result: "0/4 candidates appear in lenscat, Euclid DR1 ECLIPSE, SIMBAD, or Skydex findings/. NED lists only the unremarkable host galaxies (WISEA J033002.94-524347.7, WISEA J033021.93-522050.3, WISEA J134528.40+485152.4, and SSTSL2 J032255.68-372302.8) with no redshift or lens classification."
reported_to: "not yet"
---

## Evidence
- **Blind positive-control recovery:** Directly scanning L3 `F158` coadds (`16.5 <= F158 <= 20.5`, `F062 - F158 >= 1.15`) with dual elliptical-isophote subtraction and PSF-matched scaled color-difference (`I_F062_conv - alpha * I_F158`) recovered the known commissioning lens `Roman J162850.04+750754.6` (`P1020`, `248p76x51y44`) at **Rank #1 / 59** red ETGs in its skycell (`sep = 0.00″`, `score = 144.73`, `color_diff S/N = 22.23`, opposite counter-image detected).
- **Flagship Grade-A (`Roman J033002.87-524347.3`, P1061):** Around a pure `DEV` red elliptical (`z_phot = 0.601 ± 0.037`, `F062 - F158 = +2.19`), a curved two-knot East blue tangential arc (`r ≈ 1.15″`, `F062 - F158 = +0.43`, **1.76 mag bluer** than the deflector) is detected across all 5 bands (`F062 S/N = 40.2` down to `F213 S/N = 6.8`) alongside an opposite West counter-image (`r ≈ 0.85″`, `F062 S/N = 5.6`). An empirical-PSF-convolved (`35` stacked stars, `FWHM = 0.156″`) 1-source SIE + external shear model (`χ²/dof = 1.072`; 2-clump `1.008`) simultaneously reproduces both the East arc and West counter-image, decisively beating a smooth unlensed ring (`ΔBIC_eff = +775.4`), an unlensed elliptical ring + 2 free clumps (`ΔBIC_eff = +101.2`), and a log-spiral arm + 2 free clumps (`ΔBIC_eff = +47.7`) after accounting for drizzle pixel-noise correlation (`f_corr_var`).
- **Individual L2 exposure confirmation & persistence audit:** Every candidate is independently detected in multiple individual L2 calibrated exposures (`F062 int_arc_sn = 25.2–45.3`, `F158 int_arc_sn = 40.6–150.0`), and **100% of immediately preceding exposures on the same WFI detector** (`wfi14`, `wfi05`, `wfi13`) have `prev_sat_pix = 0` and `persistence = CLEAR` (one exposure is `FIRST_EXP_IN_PROG`).
- **Multi-archive novelty:** All four have zero hits in `lenscat` (32,838 systems), **Euclid DR1 ECLIPSE** (15,071 systems — despite three of the four lying inside Euclid DR1 Wide coverage, with nearest ECLIPSE entries `179.2″–990.8″` away), SIMBAD, and Skydex `findings/`.

## Measured

| Candidate (Grade) | Prog / Skycell | RA, Dec (deg) | Deflector (`F158`, `F062-F158`, `z_phot`, Morph) | Bands | Arc `F062` (mag, S/N) | Counter-Image `F062` (mag, S/N) | L2 Confirmed (`det`, `F062 int S/N`) |
| --- | --- | --- | --- | :---: | --- | --- | --- |
| **Roman J033002.87-524347.3** (**A**) | `P1061` / `054m53x62y59` | `52.511946, -52.729804` | `18.75`, `+2.19`, `0.601 ± 0.037` (`DEV`, LS DR10) | 5 (`F062–F213`) | `24.64` (`40.2`) | `26.32` (`5.6`) | 5/5 (`wfi14`, `25.2–28.3`, 5/5 CLEAR) |
| **Roman J033021.95-522050.3** (**B**) | `P1061` / `054m53x62y64` | `52.591463, -52.347310` | `19.67`, `+2.37`, `0.714 ± 0.035` (`DEV`, LS DR10) | 5 (`F062–F213`) | `23.93` (`89.1`) | `23.09` (`69.8`) | 5/5 (`wfi05`, `31.0–32.3`, 5/5 CLEAR) |
| **Roman J134528.41+485152.7** (**B**) | `P1023` / `205p50x34y40` | `206.368360, +48.864634` | `18.87`, `+1.80`, `0.535 ± 0.041` (`EXP`, LS DR9) | 8 (`F062–F213`) | `24.40` (`12.0`) | `24.74` (`8.1`) | 4/4 (`wfi14`, `43.0–45.3`, CLEAR) |
| **Roman J032255.69-372302.9** (**B**) | `P1060` / `052m38x63y58` | `50.732032, -37.384142` | `20.15`, `+2.75`, `0.980 ± 0.100` (`DEV`, LS DR10) | 4 (`F062–F213`) | `24.52` (`19.3`) | `26.91` (`6.0`) | 5/5 (`wfi13`, `26.9`, 5/5 CLEAR) |

## Inferred
Assuming `FlatLambdaCDM` (`H_0 = 70 km s⁻¹ Mpc⁻¹`, `Ω_m = 0.3`), deflector `z_L = z_phot`, and fiducial source redshifts `z_S = 1.5–2.5`:
- **Roman J033002.87-524347.3 (Grade A):** `θ_E = 1.131″` (`R_E = 7.57 kpc`), `q_lens = 0.517`, `γ_ext = 0.124`, `σ_SIE = 251.3–281.8 km/s`, `M_E(< R_E) = 3.49–4.39 × 10¹¹ M☉`.
- **Roman J033021.95-522050.3 (Grade B):** `θ_E = 2.107″` (`R_E = 15.17 kpc`), `q_lens = 0.574`, `γ_ext = 0.104`, `σ_SIE = 360.2–418.8 km/s`, `M_E(< R_E) = 1.44–1.94 × 10¹² M☉` (group/massive-elliptical scale).
- **Roman J134528.41+485152.7 (Grade B):** `θ_E = 0.901″` (`R_E = 5.70 kpc`), `q_lens = 0.582`, `γ_ext = 0.095`, `σ_SIE = 218.2–240.3 km/s`, `M_E(< R_E) = 1.98–2.40 × 10¹¹ M☉`.
- **Roman J032255.69-372302.9 (Grade B):** `θ_E = 0.854″` (`R_E = 6.81 kpc`), `q_lens = 0.401`, `γ_ext = 0.225`, `σ_SIE = 259.0–341.4 km/s`, `M_E(< R_E) = 3.33–5.79 × 10¹¹ M☉`.

## Confidence
- **High for physical reality of all arcs/rings in Roman imaging; Grade-A vs. Grade-B calibrated honestly for lensing interpretation:** None of the four have spectroscopic redshifts for either deflector or source, so all four remain **strong-lens candidates**.
  - `Roman J033002.87-524347.3` earns **Grade A** because a single-source SIE + shear model explains both the curved East arc and opposite West counter-image across 5 bands while beating unlensed ring+2-clump and spiral+2-clump models by `ΔBIC_eff = +101.2` and `+47.7`. (Note: an unrelated compact companion sits at `r ≈ 2.2″` SE, excluded by the `0.35″–1.65″` modeling annulus.)
  - `Roman J033021.95-522050.3` is graded **B** because free-clump unlensed models beat SIE (`ΔBIC_eff = -317.5 / -499.5`, though SIE beats a smooth ring by `+1,529.1`) and the bright SW feature could be a resolved companion/background galaxy alongside a lensed NW arc.
  - `Roman J134528.41+485152.7` is graded **B** because while SIE beats unlensed spiral + 2 clumps by `+27.9` and the blue ring wraps `>240°` across all 8 WFI bands, an unlensed ring + 2 clumps fits slightly better (`ΔBIC_eff = -23.0`) and LS DR9 classifies the host as `EXP`, leaving an inner star-forming S0 ring as a viable alternative.
  - `Roman J032255.69-372302.9` is graded **B** because an inner `0.45″` SE knot leaves residual `χ²` (`ΔBIC_eff = -50.2 / -15.0` on the 2D-Sérsic residual, vs `+14.5` against spiral+2-clumps on the elliptical-median residual), despite a crisp opposite NE counter-image detected in both `F062` (`S/N = 6.0`) and `F158` (`S/N = 5.2`).

## Left out
- From 747 standard-grid multi-filter skycells across `P1060`, `P1061`, `P1089`, and `P1023`, we scanned the deepest 35 cells per program (`140` total). `P1089` skycells near `014m38` overlapping the resolved stellar halo of NGC 300 inflated raw counts (`14,168` sources) and were excluded during visual vetting.
- Out of 358 cutouts scoring `>= 120.0`, 350 were rejected on contact-sheet inspection (spirals, mergers, edge-on disks, artifacts), and 4 of the 8 shortlisted systems were dropped prior to final Grade-A/B promotion.

## Open questions
- Optical/NIR spectroscopy (e.g., VLT/MUSE or X-shooter for the three Southern systems, Keck/LRIS or Gemini/GMOS for `Roman J134528.41+485152.7`) to measure exact deflector (`z_L`) and arc (`z_S`) redshifts and confirm matching emission lines across arc and counter-image.
- Joint multi-band pixel-level lens modeling across all 4–8 Roman WFI bands (simultaneously fitting deflector light and lensed source surface brightness) to tighten mass-to-light alignment and test the inner-ring hypothesis for `Roman J134528.41+485152.7`.

## Reproduce
- Complete 4–8 band photometry, empirical PSF parameters, SIE vs. unlensed model `ΔBIC_eff` statistics, individual L2 exposure confirmation and persistence tables, and novelty audit results are in [`results.json`](findings/code/roman-wfi-four-strong-lenses/results.json) and [`catalog.csv`](findings/code/roman-wfi-four-strong-lenses/catalog.csv).
- All source L3 skycell and L2 `*_cal.asdf` files are publicly hosted on STScI open S3 (`https://stpubdata.s3.amazonaws.com/roman/public/`).

## Corrections
- 2026-12-15: Initial Skydex entry packaged from hunt `strong-lenses-roman`.
