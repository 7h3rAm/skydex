---
id: sdssv-euclid-six-lowz-little-red-dots
name: "SDSSV J055814.52-255716.6"
batch_count: 6
short_description: "Six new X-ray-quiet low-redshift Little Red Dot AGN analogs from SDSS-V DR20 and Southern Euclid DR1"
claim: "Six newly discovered, spectroscopically confirmed, X-ray-quiet low-redshift (z = 0.1370–0.3302) Little Red Dot (LRD) AGN analogs uncovered from SDSS-V DR20 BOSS (4 Southern LCO targets outside DESI DR1, 3 with Euclid DR1 VIS/Y/J/H detections, plus 2 Northern APO targets), led by SDSSV J055814.52-255716.6; all exhibit broad Hα (FWHM = 1,627–4,801 km/s), steep intrinsic Balmer decrements (Hα/Hβ = 6.0–39.8), blackbody optical–NIR SED turnovers (T_bb = 2,829–4,963 K beating reddened QSOs by ΔBIC = +4.8 to +111.6), and X-ray/radio non-detections, alongside 2 additional Tier-1B faint-SPIDERS PSF analogs and 3 Southern Euclid DR1 Tier-2 photometric candidates."
claim_type: new discovery
kind: little-red-dot-agn-analog
moving: false
hunt: low-z-little-red-dots
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
images:
  fov_arcsec: 24
  survey: legacy
  figure: "findings/assets/sdssv-euclid-six-lowz-little-red-dots/figure.webp"
  figure_caption: "Flagship Tier-1A low-z LRD analog SDSSV J055814.52-255716.6 (z = 0.3215, Southern LCO): rest-frame Milky-Way-dereddened BOSS spectrum (top left, k_opt = +1.76), Legacy Surveys DR10 grz cutout with 6.5″ WISE beam circle (top right, Δθ_g-z = 0.025″), broad+narrow Hα+[N II] fit (bottom left, FWHM = 4,801 km/s, ΔBIC = 1,027), Hβ+[O III] region (bottom center, log [O III]/Hβ = +1.01), and UV–optical–NIR–WISE SED showing a T_bb = 2,829 K blackbody turnover preferred over a reddened QSO by ΔBIC = +39.8 (bottom right)."
coords:
  ra_deg: 89.560484
  dec_deg: -25.954609
identifiers:
  - "SDSSV J055814.52-255716.6"
  - "SDSS-V 72441560"
  - "SDSSV J030409.04-445559.6"
  - "SDSS-V 92425659"
  - "SDSSV J162443.38+425828.0"
  - "SDSS-V 60959295"
  - "SDSSV J034003.40-483757.7"
  - "SDSS-V 93007475"
  - "SDSSV J032704.56-470055.8"
  - "SDSS-V 93082754"
  - "SDSSV J041159.57-071442.2"
  - "SDSS-V 75702188"
summary_rows:
  - label: "Tier-1A sample"
    value: "6 confirmed X-ray-quiet LRD analogs"
    dim: "z = 0.1370–0.3302; 4 Southern LCO (0% DESI), 3 in Euclid DR1"
  - label: "lead object"
    value: "SDSSV J055814.52-255716.6 (z = 0.3215)"
    dim: "k_opt = +1.76, FWHM_Hα = 4,801 km/s, Hα/Hβ = 8.1, T_bb = 2,829 K"
  - label: "SED model test"
    value: "ΔBIC(BB − red QSO) = +4.8 to +111.6"
    dim: "T_bb = 2,829–4,963 K; 0/6 detected in eRASS1/4XMM/CSC2/2RXS"
  - label: "positive controls"
    value: "3 / 3 blind recoveries"
    dim: "J1025+1402 (The Egg), J1022+0841, J1717+3807"
  - label: "additional tiers"
    value: "2 Tier-1B PSF + 3 Euclid DR1 Tier-2"
    dim: "Tier-1B in faint stacked-eROSITA SPIDERS carton; Tier-2 z_NISP = 1.56–1.71"
reproduce:
  command: "Inspect derived spectroscopic fits, SED comparisons, and verification flags in findings/code/sdssv-euclid-six-lowz-little-red-dots/results.json and catalog.csv; re-download the 1D BOSS FITS spectra via SDSS-V DR20 SAS using the listed sdss_id values."
  files:
    - path: "findings/code/sdssv-euclid-six-lowz-little-red-dots/results.json"
      label: "Screening funnel, 3 blind positive controls, 6 Tier-1A + 2 Tier-1B + 3 Tier-2 objects, and rejected impostor examples"
    - path: "findings/code/sdssv-euclid-six-lowz-little-red-dots/catalog.csv"
      label: "Compact spectroscopic, SED, Euclid, and X-ray table for all Tier-1A, Tier-1B, and Tier-2 objects"
  repo: null
  data_inputs: "SDSS-V DR20 (DR20Q_prop, spAll, mos_legacy_survey_dr10, 1D BOSS FITS); SDSS DR1–17; ESA Euclid DR1 Wide Survey (dr1.mer_catalogue_wide_survey, dr1.spectro_z_spe_qso_candidates_wide_survey); Legacy Surveys DR10; AllWISE; GALEX; eRASS1 Main+Hard; 4XMM-DR13; CSC2; 2RXS; RACS-DR1; NVSS; ALeRCE ZTF."
credit:
  observed_by: "SDSS-V BOSS (LCO & APO); ESA Euclid; DESI Legacy Surveys; NASA WISE; GALEX"
  measured_by: "SDSS-V DR20, Euclid DR1, and Legacy Surveys DR10 pipelines; 1D spectral decomposition, CCM89 dereddening, SED fitting, and multi-wavelength vetting by Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"
data:
  survey: "SDSS-V DR20; Euclid DR1; Legacy Surveys DR10; AllWISE; eRASS1"
  release: "SDSS-V DR20; Euclid DR1 Wide; LS DR10; eRASS1"
  usage_rules: "All input spectra, catalogs, and survey cutouts are public archival products"
known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD and NED cone searches for all Tier-1A, Tier-1B, and Tier-2 objects"
    - "Published low-z LRD catalogs: Lin et al. (2025, arXiv:2507.10659), Lin et al. (2026, arXiv:2605.21574; Zenodo 10.5281/zenodo.20309302), Ding et al. (2026, arXiv:2604.14551), Park et al. (2026, arXiv:2605.14233)"
    - "AGN/Hot-DOG catalogs: Assef et al. (2018), Secrest et al. (2015), and internal Skydex findings/"
  result: "0/6 Tier-1A objects, 0/2 Tier-1B objects, and 0/3 Track A Euclid Tier-2 candidates appear in SIMBAD, NED, Assef+18, Secrest+15, published 2025–2026 LRD catalogs, or Skydex findings/. Four of the six Tier-1A objects and both Tier-1B objects lie in the Southern LCO footprint with 0% DESI DR1 overlap."
reported_to: "not yet"
---

## Evidence
- **3/3 blind positive controls recovered:** Running the identical 1D spectral fitter, Milky Way SFD98 CCM89 dereddening, multi-band blackbody-vs-red-QSO SED fitter, and Legacy DR10 `g-z` centroid audit blindly recovered `J1025+1402` ("The Egg", `z = 0.1004`, `k_opt = +2.08`, `Hα/Hβ = 34.0`, `ΔBIC_abs = +400.8`, `T_bb = 3,532 K`, `ΔBIC_BB = +220.0`), `J1022+0841` (`z = 0.2227`, `k_opt = +1.98`, `Hα/Hβ = 14.2`, `T_bb = 3,980 K`, `ΔBIC_BB = +47.0`), and `J1717+3807` (`z = 0.1961`, `k_opt = +0.77`, `Hα/Hβ = 20.8`, `T_bb = 2,446 K`, `ΔBIC_BB = +50.7`).
- **Screening funnel & multi-wavelength vetting:** Screened 95,587 SDSS-V DR20 AGN/QSOs (48,413 LCO + 47,174 APO), 5,000 non-Hot-DOG red `spAll` objects, 5,000 low-`z` SDSS DR1–17 compact sources, and 1,300 Southern Euclid DR1 V-shaped sources (plus 532 Southern LCO broad-Hα crossmatches yielding 27 Euclid DR1 matches). Downloaded and fitted 200 1D BOSS/SDSS FITS spectra; 19 passed strict spectroscopic LRD cuts, and after rejecting 11 Milky Way dust, X-ray-bright, and red-QSO impostors, **6 X-ray-quiet Tier-1A** (`bhm_gua` non-X-ray cartons, undetected in eRASS1 Main+Hard, 4XMM-DR13, CSC2, 2RXS, RACS-DR1, and NVSS) and **2 Tier-1B** (`bhm_spiders_agn_lsdr10` faint stacked-eROSITA carton) spectroscopically confirmed LRD analogs survive.
- **Spatial compactness & isolation:** All 6 Tier-1A objects have tight Legacy Surveys DR10 `g-z` sub-pixel centroid alignment (`Δθ_g-z = 0.005″–0.065″`) and clean `6.5″` WISE beam isolation (neighbor peak flux ratio `0.03–0.11`, except `0.27` for `SDSSV J030409.04-445559.6`). Three Southern Tier-1A objects (`J0304-4455`, `J0340-4837`, `J0327-4700`) have `0.16″`-resolution Euclid DR1 VIS/Y/J/H detections (`H = 17.23–19.25 AB`) pinning down the near-IR blackbody peak.

## Measured

### Tier 1A — Spectroscopically Confirmed, X-Ray-Quiet Low-`z` LRD Analogs (`n = 6`)

| Name (`SDSS-V ID`, Obs / Carton) | RA, Dec (deg) | `z` | `E(B-V)` | Morph / `Δθ_g-z` | `k_opt,dr` | `FWHM_Hα` (km/s) / `ΔBIC_br` | `Hα/Hβ_int` | `log([O III]/Hβ)` / `log([N II]/Hα)` | `T_bb` (K) / `ΔBIC_BB` | Euclid / X-ray / Radio |
| --- | --- | ---: | ---: | --- | ---: | --- | ---: | :---: | --- | --- |
| **SDSSV J055814.52-255716.6** (`72441560`, LCO `bhm_gua_bright`) | `89.560484, -25.954609` | `0.3215` | `0.031` | `REX 0.24″` / `0.025″` | `+1.76` | `4801` / `1027` | `8.1` | `+1.01` / `-0.79` | `2829` / `+39.8` | — / NONE / NONE |
| **SDSSV J030409.04-445559.6** (`92425659`, LCO `bhm_gua_dark_d3`) | `46.037659, -44.933230` | `0.2376` | `0.019` | `REX 0.23″` / `0.005″` | `+0.79` | `1627` / `101` | `6.0` | `+1.50` / `-0.67` | `4963` / `+28.3` | `Euclid H=19.25` / NONE / NONE |
| **SDSSV J162443.38+425828.0** (`60959295`, APO `bhm_gua_dark`) | `246.180768, +42.974436` | `0.2625` | `0.009` | `PSF 0.00″` / `0.023″` | `+0.33` | `1903` / `43` | `>8.0` | `+0.75` / `-0.56` | `4114` / `+4.8` | — / NONE / NONE (0 ZTF) |
| **SDSSV J034003.40-483757.7** (`93007475`, LCO `bhm_gua_dark_d3`) | `55.014184, -48.632708` | `0.1370` | `0.011` | `REX 0.48″` / `0.026″` | `+0.11` | `1825` / `652` | `39.8` | `+0.77` / `-0.17` | `4295` / `+54.0` | `Euclid H=17.23` / NONE / NONE |
| **SDSSV J032704.56-470055.8** (`93082754`, LCO `bhm_gua_dark_d3`) | `51.768980, -47.015504` | `0.3302` | `0.014` | `SER 0.48″` / `0.023″` | `+0.24` | `2338` / `212` | `11.0` | `+0.46` / `-0.21` | `4905` / `+22.5` | `Euclid H=18.20` / NONE / NONE |
| **SDSSV J041159.57-071442.2** (`75702188`, APO `bhm_gua_bright`) | `62.998219, -7.245068` | `0.2037` | `0.096` | `SER 0.71″` / `0.065″` | `+0.93` | `4237` / `297` | `6.2` | `+1.69` / `-0.25` | `4469` / `+111.6` | — / NONE / NONE |

### Additional Tiers Documented (Excluded from `batch_count: 6`)
- **Tier 1B (`n = 2`, faint stacked-eROSITA SPIDERS carton, public eRASS1 = NONE, unresolved `PSF 0.00″`):**
  - **SDSSV J062707.04-582612.8** (`98368384`, `96.779338, -58.436878`, `z = 0.4271`): `k_opt,dr = +2.66`, `FWHM_Hα = 2,996 km/s`, `Hα/Hβ = 8.7`, `log([O III]/Hβ) = +1.03`, `log([N II]/Hα) = -0.65`, `T_bb = 3,705 K` (`ΔBIC_BB = +52.1`).
  - **SDSSV J021806.01-404901.3** (`93777562`, `34.525044, -40.817024`, `z = 0.4732`): V-shaped (`k_blue = -2.16`, `k_opt,dr = +0.33`), `FWHM_Hα = 3,180 km/s`, `Hα/Hβ = 6.0`, `log([N II]/Hα) < -2.0`, `T_bb = 3,055 K` (`ΔBIC_BB = +12.6`, `W3` undetected).
- **Track A Euclid DR1 Tier 2 (`n = 3`, photometric + NISP template redshift, clean flags `(0,0,0,0)`, eRASS1 = NONE, awaiting slit spectroscopy):**
  - `EUCL J043220.84-320040.8` (`68.086836, -32.011324`, `z_NISP = 1.705`, `plp = 0.891`, `VIS-Y = +0.62`, `Y-H = +1.03`, `H = 20.92`, `W1-W2 = +1.01`).
  - `EUCL J040437.26-521008.6` (`61.155240, -52.169057`, `z_NISP = 1.630`, `plp = 0.811`, `VIS-Y = +0.74`, `Y-H = +1.00`, `H = 21.15`, `W1-W2 = +0.83`).
  - `EUCL J032931.53-403011.6` (`52.381361, -40.503213`, `z_NISP = 1.560`, `plp = 0.819`, `VIS-Y = +0.54`, `Y-H = +1.01`, `H = 21.32`, `W1-W2 = +0.48`).

## Inferred
- **Blackbody luminosities & X-ray weakness:** Fitted rest-frame blackbody turnovers span `T_bb = 2,829–4,963 K` (`λ_peak = 0.584–1.024 µm`) with `log(L_bb / erg s⁻¹) = 43.44–44.30` and public X-ray upper limits `log(L_X / erg s⁻¹) < 42.40–43.63` (`log(L_X / L_bb) < -0.11` to `-1.31`; flagship `J0558-2557` reaches `log(L_X / L_bb) < -1.07` with `log L_bb = 44.30`).
- **Host-evolutionary diversity:** `J0558-2557`, `J0304-4455`, and `J1624+4258` are compact/PSF low-metallicity analogs (`log([N II]/Hα) = -0.79` to `-0.56`), whereas `J0340-4837`, `J0327-4700`, and `J0411-0714` (`r_eff = 0.48″–0.71″`, `log([N II]/Hα) = -0.25` to `-0.17`) display a visible older stellar host component (`D_n4000`) alongside the heavily reddened broad-Hα nucleus.
- **Optical variability:** ALeRCE ZTF (`ZTF20aajinpm`) detects modest long-term variability (`σ_r = 0.16 mag` over 6 years) in `SDSSV J055814.52-255716.6` (analogous to variable LRD `J1717+3807`), whereas `SDSSV J162443.38+425828.0` has 0 ZTF alerts.

## Confidence
- **High for the broad-Hα, steep-Balmer, X-ray-quiet AGN nature of all 6 Tier-1A objects; moderate-to-high for pure LRD classification:** Flagship `SDSSV J055814.52-255716.6`, `J0304-4455`, and `J1624+4258` satisfy every spectroscopic, morphological, and SED benchmark of the low-`z` LRD class (`J1025+1402` / Lin et al. 2026). Caveats: (1) `J0304-4455` has a faint neighbor near the edge of the `6.5″` WISE beam (`ratio = 0.272`), (2) `J0340-4837`, `J0327-4700`, and `J0411-0714` are mildly resolved (`0.48″–0.71″`) transitional host+LRD systems, (3) for `J0340-4837`, the formal Hα absorption trough (`ΔBIC_abs = +48.9`) is partially degenerate with the strong narrow Hα+[N II] complex at BOSS resolution, and (4) SIMBAD lists a coarse-PSF ROSAT source (`1RXS J055813.4-255736`) `24.6″` from `SDSSV J055814.52-255716.6`, though higher-resolution eRASS1, 4XMM-DR13, CSC2, and 2RXS show no X-ray detection at the optical position.

## Left out
- **11 rejected spectroscopic impostors:** 3 Milky Way foreground-dust impostors (including `B3_7257_56658_97` behind Orion dust, `E(B-V) = 0.765`, whose apparent `k_opt = +1.63` collapsed to `-0.82` after dereddening, plus `B1_APO_76231334` and `B1E_APO_76179736`), 2 X-ray-bright AGN (`4XMM J022542.4-032025` and `1RXS J205845.3-505541`), and 6 dusty red QSOs where a reddened power law + hot-dust torus outperformed the blackbody SED (`ΔBIC < 0`, e.g., `B1_LCO_78846393` with `ΔBIC = -57.3`).
- **Tier-1B (`n = 2`) and Euclid Tier-2 (`n = 3`)** were conservatively excluded from `batch_count: 6` due to SPIDERS faint-X-ray targeting (`Tier 1B`) and lack of slit spectroscopy (`Tier 2`).
- **Euclid DR1 NISP-Y dead-column stripe artifacts** were removed via `flag_vis = flag_y = flag_j = flag_h = 0` and monotonic `Y-J, J-H > 0.25`.

## Open questions
- Deep pointed X-ray observations (`Chandra` / `XMM-Newton` or public eRASS:4) to tighten `L_X / L_bb` upper limits for Tier-1A and measure exact X-ray fluxes for Tier-1B.
- Higher-resolution (`R >= 5,000`) optical/NIR spectroscopy (e.g., Magellan/MagE or VLT/X-shooter) to test for narrow Balmer absorption troughs, measure `Paβ`/`Paα`, and obtain slit redshifts for the 3 Track A Euclid DR1 Tier-2 candidates.
- Mid-IR photometry/spectroscopy (`JWST` MIRI or SPHEREx) to confirm the sharp mid-IR turnover beyond `W2`/`W3`.

## Reproduce
- Complete screening funnel, 3 positive controls, all 6 Tier-1A, 2 Tier-1B, and 3 Tier-2 candidates, and rejected impostor records are provided in [`results.json`](findings/code/sdssv-euclid-six-lowz-little-red-dots/results.json) and [`catalog.csv`](findings/code/sdssv-euclid-six-lowz-little-red-dots/catalog.csv).
- All 1D spectra and photometry are publicly accessible from SDSS-V DR20 (`sdss_id`), ESA Euclid DR1 TAP, Legacy Surveys DR10, AllWISE, GALEX, and eRASS1.

## Corrections
- 2026-12-15: Initial Skydex entry packaged from hunt `low-z-little-red-dots`.
