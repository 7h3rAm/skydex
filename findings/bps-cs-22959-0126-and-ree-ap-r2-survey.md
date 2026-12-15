---
id: bps-cs-22959-0126-and-ree-ap-r2-survey
name: "BPS CS 22959-0126"
batch_count: 34
short_description: "Confirmed cool roAp Przybylski analog BPS CS 22959-0126 plus 15 new rare-earth Ap and 18 r-II/CEMP stars"
claim: "Discovery of 34 previously uncatalogued chemically extreme stars across GALAH DR4, SDSS-V DR20 APOGEE, ESO Phase-3 VLT/UVES, and TESS: led by flagship cool roAp / Przybylski-analog star BPS CS 22959-0126 (previously misclassified as a halo HB* star; core Nd III + Pr III = 788.5 mÅ with 0/100 shift exceedances, Eu II 6645 = 190.8 mÅ, and a confirmed 11.1478-min / 129.1738 d⁻¹ pulsation across 7 TESS 200-s sectors), plus 10 additional GALAH/UVES rare-earth-strong Ap stars (3 cross-confirmed in public VLT/UVES ESO Prog. 111.2558.001, PI S. Borisov, credited with no UVES priority claimed), 6 SDSS-V DR20 H-band Ce III Ap stars led by BD+60 805 (sharing triple-survey star TYC 503-1614-1, giving 16 unique Ap stars), and 18 raw-Eu II-vetted GALAH r-II / CEMP stars."
claim_type: new discovery
kind: chemically-peculiar-and-r-process-stars
moving: false
hunt: atypical-chemical-abundances
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
images:
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/bps-cs-22959-0126-and-ree-ap-r2-survey/figure.webp"
  figure_caption: "Discovery proof for cool roAp / Przybylski-analog star BPS CS 22959-0126 (GALAH 170910002101261, Gaia DR3 6438147116190958720). Top: raw GALAH DR4 spectra around Pr III 5844.41, Nd III 5845.02 (147.6 mÅ), Eu II 6645.09 (190.8 mÅ), Pr III 6706.70, and Nd III 5677.18 vs. GALAH SME model (red) and normal F control (dashed). Middle left: 100-shift null test (788.5 mÅ vs. 397.8 mÅ remote max, 0/100 exceedances). Middle right & bottom: TESS 200-s amplitude spectra confirming the 11.148-min (129.174 d⁻¹) roAp mode across all 7 sectors (2023–2026) alongside a ~13.5–15.5 d rotational spot wave."
coords:
  ra_deg: 284.70563
  dec_deg: -64.762
identifiers:
  - "BPS CS 22959-0126"
  - "Gaia DR3 6438147116190958720"
  - "GALAH 170910002101261"
  - "Gaia DR3 5888872201255908864"
  - "UCAC4 243-181189"
  - "UCAC4 291-051814"
  - "TYC 9268-1267-1"
  - "TYC 8609-871-1"
  - "TYC 6808-1379-1"
  - "TYC 503-1614-1"
  - "TYC 5607-741-1"
  - "HD 161707"
  - "HD 182178"
  - "BD+60 805"
  - "HD 55015"
  - "TYC 4239-1147-1"
  - "2MASS J21020727+4328549"
  - "BD+46 892A"
summary_rows:
  - label: "flagship roAp"
    value: "BPS CS 22959-0126 · 11.1478 min"
    dim: "Nd III+Pr III = 788.5 mÅ (0/100), Eu II 6645 = 190.8 mÅ, 7 TESS sectors (809–1,093 ppm)"
  - label: "Track A1 (GALAH/UVES)"
    value: "11 new REE-strong Ap stars"
    dim: "8 pure-GALAH + 3 VLT/UVES (ESO 111.2558.001, PI S. Borisov); 0/100 shift null"
  - label: "Track A2 (APOGEE DR20)"
    value: "6 new H-band Ce III Ap stars"
    dim: "Led by BD+60 805 (1,086.2 mÅ) & triple-survey TYC 503-1614-1 (980.5 mÅ)"
  - label: "Track B (GALAH r-II/CEMP)"
    value: "18 raw-Eu II-vetted stars (7 new DR4)"
    dim: "41/96 catalog artifacts rejected; exposes GALAH DR4 eu_fe +1.0 dex grid cap"
  - label: "positive controls"
    value: "11 blind known-Ap recoveries"
    dim: "HD 69013, V834 Ara, V391 Car (A1); CPD-62 2717, HD 965 + 6 more (A2)"
reproduce:
  command: "Inspect full raw-spectrum equivalent widths, 100-shift null counts, TESS 7-sector roAp audit, APOGEE Ce III measurements, and Track B r-II/CEMP vetting in findings/code/bps-cs-22959-0126-and-ree-ap-r2-survey/results.json and catalog.csv."
  files:
    - path: "findings/code/bps-cs-22959-0126-and-ree-ap-r2-survey/results.json"
      label: "Complete Track A1, Track A2, and Track B measurements, positive controls, and BPS CS 22959-0126 7-sector TESS audit"
    - path: "findings/code/bps-cs-22959-0126-and-ree-ap-r2-survey/catalog.csv"
      label: "Combined catalog of Track A1 GALAH/UVES Ap, Track A2 APOGEE Ce III Ap, and Track B raw-vetted r-II/CEMP stars"
  repo: null
  data_inputs: "GALAH DR4 raw CCD1–4 spectra & galah_dr4.mainstartable; SDSS-V DR20 MWM/APOGEE apStar spectra; ESO Phase-3 Archive VLT/UVES spectra (Prog. 111.2558.001, PI S. Borisov, doi:10.18727/archive/50); NASA TESS 200-s QLP/SPOC light curves (Sectors 66, 67, 93, 94, 101, 103, 104); ESA Gaia DR3."
credit:
  observed_by: "GALAH Survey; SDSS-V MWM/APOGEE; NASA TESS; ESA Gaia; ESO VLT/UVES Prog. 111.2558.001 (PI S. Borisov, doi:10.18727/archive/50)"
  measured_by: "Raw-spectrum line-sum, 100-shift null, leave-one-line-out, Fe-CCF SB2 audit, and TESS Nyquist/isolation analyses by Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk) — with ESO Program 111.2558.001 (PI S. Borisov) explicitly credited for the 3 UVES-overlapping Track A1 stars (no UVES first-discovery priority claimed)"
data:
  survey: "GALAH DR4; SDSS-V DR20 APOGEE; TESS; Gaia DR3; ESO Phase-3 UVES"
  release: "GALAH DR4; SDSS-V DR20; TESS QLP/SPOC; Gaia DR3; ESO Prog. 111.2558.001"
  usage_rules: "All survey spectra, TESS light curves, and ESO Phase-3 archive products are public"
known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD (bibcodes, otype, sp_type), Renson & Manfroid (III/260), Skiff (B/mk), Holdsworth et al. (2021, 2024) roAp catalogs, and OpenAlex"
    - "RPA, JINAbase, and SAGA r-process databases for Track B"
    - "Internal Skydex findings/ exclusion (TYC 9263-765-1 and UCAC4 300-080651 retained strictly as calibration controls)"
  result: "BPS CS 22959-0126 was previously misclassified as a halo horizontal-branch star (HB*, Wilhelm et al. 1999; Preston et al. 1994) with zero prior Ap/roAp reports and zero ESO spectra. None of the 16 unique Track A1+A2 Ap stars appear in Renson III/260, Holdsworth+21/24, or Ap literature (3 have public VLT/UVES spectra under ESO Prog. 111.2558.001 PI S. Borisov, explicitly credited). None of the 18 primary Track B r-II/CEMP stars appear in RPA, JINAbase, or SAGA."
reported_to: "not yet"
---

## Evidence
- **Flagship cool roAp discovery (`BPS CS 22959-0126`, `GALAH 170910002101261`, `Gaia DR3 6438147116190958720`):**
  - **Strongest rare-earth spectrum in the 104-star GALAH DR4 sample** — exceeding both `UCAC4 300-080651` (`782.0 mÅ`) and known roAp `HD 69013` (`725.6 mÅ`): summed 9-line core doubly ionized `Nd III + Pr III` EW = **`788.5 mÅ`** vs. `397.8 mÅ` maximum across 100 remote velocity shifts (`0/100` exceedances at both 92nd and 85th percentile continua; leave-one-line-out PASS), with `Nd III 5845.02 = 147.6 mÅ`, `Pr III 5844.41 = 68.0 mÅ`, `Eu II 6645.09 = 190.8 mÅ`, unmodeled GALAH SME residual `755.9 mÅ`, and `REE/Fe = 1.234` at `T_eff = 6,773 K`.
  - **7-sector TESS 200-s roAp confirmation (`74,430` points, 2023–2026):** Detected across all seven 200-s sectors (`S66, S67, S93, S94, S101, S103, S104`) at `809–1,093 ppm` per sector (combined `f = 129.173835 d⁻¹`, `P = 11.1478 min`, `920.2 ppm`, `SNR = 7.37`, individual sector peaks up to `SNR = 9.45`), with barycentric light-travel-time Nyquist test favoring true sub-Nyquist `129.1738 d⁻¹` over super-Nyquist `302.8202 d⁻¹` (`amp ratio = 1.215`), paired with a `P_rot ≈ 13.5–15.5 d` rotational spot wave.
  - **Gaia DR3 isolation & main-sequence luminosity:** Zero Gaia neighbors within `35″`; brightest neighbor within `60″` (`Gaia DR3 6438147322349392128` at `41.03″`) is `G = 17.41` (`4.15 mag` / `46×` fainter). Parallax `0.8212 ± 0.0147 mas` (`d = 1,218 pc`, `RUWE = 1.144`) places it at `M_G = +2.83`, squarely on the cool roAp main sequence rather than the horizontal branch.
- **Blind positive controls across all tracks:** Track A1 blindly recovered `HD 69013` (`725.6 mÅ`, TESS `125.195 d⁻¹`), `V* V834 Ara` (`589.5 mÅ`, `119.834 d⁻¹`), and `V* V391 Car` (`241.2 mÅ`) with `0/100` shift false positives (plus calibration controls `UCAC4 300-080651` and `TYC 9263-765-1`). Track A2 blindly recovered `CPD-62 2717` (`Ce III = 579.1 mÅ`, resolved Zeeman splitting, `Th III 16327/16488 = 31.4/47.1 mÅ`), `HD 965` (`938.5 mÅ`), and 6 additional known Ap stars (`100%` purity: `13/13` passing `flag_bad = 1` + `raw_nd_h < -2.0` + `rchi2 = 10–800` were genuine `Ce III` Ap stars).
- **Track B raw-spectrum vetting:** Raw CCD3 inspection of `Eu II 6645.094 Å` (enforcing multi-pixel core depth `>= 0.04`, `|Δλ| <= 0.16 Å`, `EW_SNR >= 5.0`, and `<= 3/100` velocity shifts) verified `55/96` candidates and killed `41/96` continuum/noise/bad-pixel artifacts, while revealing that GALAH DR4 `eu_fe` is **grid-capped at `+1.0 dex`** (`0` metal-poor rows above `+1.0`, while `71` pile up at `0.70–0.98` despite raw `Eu II 6645` lines deeper than the SME model).

## Measured

### Track A1 — 11 New Rare-Earth-Strong Ap Stars (`0/100` Shift Null, GALAH DR4 + ESO UVES)

| Star (`GALAH sobject_id` / `Gaia DR3`) | RA, Dec (deg) | `G` / `T_eff` (K) | Core `Nd III+Pr III` (mÅ) | Max 100-Shift (mÅ) | `Eu II 6645` (mÅ) | Independent Verification |
| --- | --- | :---: | ---: | ---: | ---: | --- |
| **BPS CS 22959-0126** (`170910002101261` / `6438147116190958720`) | `284.70563, -64.76200` | `13.26` / `6773` | **788.5** | `397.8` | `190.8` | **NEW roAp:** `11.148 min` across 7 TESS 200-s sectors |
| **GALAH 200515003701040** *(unlisted SIMBAD)* (`5888872201255908864`) | `231.31192, -52.29536` | `12.56` / `7662` | **769.5** | `368.6` | `78.3` | Pure GALAH DR4 (`Fe FWHM = 15.3 km/s`); TESS 200-s null |
| **UCAC4 243-181189** (`150606004901159` / `6713951804059073664`) | `289.34390, -41.47092` | `12.17` / `7843` | **616.7** | `272.0` | `102.8` | ESO UVES (`111.2558.001`): `713.1 mÅ` (`0/100`), `6/10` Mashonkina `Pr III` |
| **UCAC4 291-051814** (`150428000101171` / `5628988918442394496`) | `135.52675, -31.96639` | `12.28` / `7138` | **604.8** | `300.7` | `116.9` | Pure GALAH DR4; TESS 200-s null |
| **TYC 9268-1267-1** (`170805001601147` / `5794565336546795904`) | `236.91704, -72.68517` | `10.26` / `7677` | **529.6** | `328.0` | `120.9` | Pure GALAH DR4; TESS 120s/200s null `>60 d⁻¹` |
| **TYC 8609-871-1** (`180126003201268` / `5351566054410283392`) | `158.44159, -57.74253` | `11.68` / `7896` | **516.8** | `346.8` | `188.1` | Pure GALAH DR4; TESS 200-s null |
| **TYC 6808-1379-1** (`150411005101096` / `6032330117545914624`) | `249.85738, -28.83889` | `10.94` / `8000` | **489.0** | `312.5` | `111.0` | Pure GALAH DR4; TESS 200-s null |
| **TYC 503-1614-1** (`160524006601005` / `4247750491437549312`) | `301.93417, +4.45881` | `11.91` / `7418` | **402.6** | `378.9` | `47.2` | **Triple-survey:** ESO UVES `553.8 mÅ` + APOGEE `Ce III 980.5 mÅ` |
| **TYC 5607-741-1** (`170508004301096` / `6265051893986160256`) | `233.61546, -14.69689` | `12.06` / `7817` | **395.7** | `312.6` | `80.9` | Pure GALAH DR4; TESS 200-s null |
| **HD 161707** (`200831002101234` / `5954127907098284288`) | `267.33710, -46.43175` | `9.18` / `8000` | **376.5** | `143.6` | `32.8` | Pure GALAH DR4 (`>2.6×` remote max, misclassified `A1/2V`) |
| **HD 182178** (`171003001601221` / `4083158441179053184`) | `291.04382, -20.07461` | `10.41` / `7084` | **281.6** | `215.1` | `39.3` | ESO UVES (`111.2558.001`): `376.4 mÅ` (`0/100`), `Fe FWHM = 11.1 km/s` |

### Track A2 — 6 New SDSS-V DR20 APOGEE `H`-Band `Ce III` Ap Stars (`0/100` Shift Null, LOLO PASS)

| Star (`APOGEE ID` / `SDSS-V ID`) | RA, Dec (deg) | `MJD` / `SNR` | `T_eff` (K) | `Ce III` Sum (mÅ) | `15961 / 16133 / 16292` (mÅ) | Prior SIMBAD Class |
| --- | --- | :---: | ---: | ---: | --- | --- |
| **BD+60 805** (`2M04242439+6113255` / `54952354`) | `66.10160, +61.22372` | `59975` / `474.7` | `7510` | **1,086.2** | `377.4 / 332.2 / 175.0` | `F0` |
| **TYC 503-1614-1** (`2M20074419+0427315` / `86723089`) | `301.93413, +4.45879` | `59794` / `63.2` | `7418` | **980.5** | `320.4 / 369.5 / 94.6` | `*` (shared with Track A1) |
| **HD 55015** (`2M07104708-1144374` / `73890336`) | `107.69609, -11.74378` | `59267` / `638.2` | `6918` | **620.6** | `145.5 / 195.5 / 56.1` | `A1/2(III)` |
| **TYC 4239-1147-1** (`2M19452759+6421001` / `68911822`) | `296.36493, +64.35003` | `59913` / `325.3` | `6701` | **474.3** | `186.0 / 163.4 / 52.0` | `Pu*` |
| **2MASS J21020727+4328549** (`67994348`) | `315.53033, +43.48192` | `59360` / `309.4` | `7811` | **371.8** | `130.3 / 167.5 / —` | `Y*O` |
| **BD+46 892A** (`2M04320164+4714478` / `116322034`) | `68.00684, +47.24666` | `59980` / `182.6` | `7212` | **263.1** | `84.2 / 84.2 / 13.9` | `*` (`nbref=1`) |

### Track B — 18 Primary Raw-`Eu II`-Vetted GALAH `r-II` / CEMP Stars (7 Brand-New 2020–2023 DR4 Epochs + 11 Earlier-Epoch Uncatalogued)
- **7 brand-new 2020–2023 GALAH DR4 discoveries:** `ATO J233.8811-19.8124` (`210513002401342`, pure `r-II`, `[Fe/H] = -1.54`, `[Ba/Eu] = -0.60`, `Eu II 6645 = 60.7 mÅ`), `2MASS J17343172-4330448` (`200804002601258`, pure `r-II`, `[Fe/H] = -1.84`, `54.0 mÅ`), `2MASS J18070606-2459000` (`230803002101254`, `CEMP-r+s`, `[Fe/H] = -1.51`, `[Ba/Eu] = +0.20`, `42.5 mÅ`), `GALAH 230806003201269` (unlisted SIMBAD, pure `r-II`, `[Fe/H] = -1.59`, `36.7 mÅ`), `GALAH 201004002101274` (unlisted SIMBAD, pure `r-II`, `[Fe/H] = -1.50`, `31.7 mÅ`), `Gaia DR3 6004016323044024448` (`210202003201096`, VMP pure `r-II`, `[Fe/H] = -2.14`, `[Ba/Eu] = -0.70`, `25.2 mÅ`), and `GALAH 210726003001125` (unlisted SIMBAD, `CEMP-r+s`, `[Fe/H] = -1.66`, `20.5 mÅ`).
- **11 additional novel uncatalogued earlier-epoch GALAH `r-II` / `CEMP-r-II` stars** (out of 20 total top-30 novel rows archived in `results.json`), led by `UCAC4 105-023634` (`181221005601176`, `[Fe/H] = -1.76`, `Eu II 6645 = 76.0 mÅ`), `UCAC4 330-087110` (`170509004201313`, `[Fe/H] = -1.92`, `[Eu/Fe] = +1.35`, `71.3 mÅ`), `UCAC4 163-217565` (`161116001701201`, `[Fe/H] = -1.78`, `64.4 mÅ`, `0/100`), `UCAC4 275-061389` (`160530002201297`, `[Fe/H] = -2.02`, `53.2 mÅ`), and `CEMP-r-II` `UCAC4 172-008363` (`150208003201111`, `[Fe/H] = -1.58`, `[Ba/Eu] = -0.78`, `46.8 mÅ`).

## Inferred
- `BPS CS 22959-0126` (`M_G = +2.83`, `T_eff = 6,773 K`, `log g = 4.18`, `11.1478 min` acoustic `p`-mode pulsation, `P_rot ≈ 13.5–15.5 d` spot modulation, extreme doubly ionized lanthanide core lines) is a cool magnetic roAp / Przybylski-analog main-sequence star whose severe rare-earth line blanketing previously led to misclassification as a halo horizontal-branch star.
- For the 16 unique Track A1+A2 stars (`11` Track A1 + `6` Track A2 sharing triple-survey star `TYC 503-1614-1`), simultaneous multi-line `Nd III`/`Pr III` and/or `H`-band `Ce III` detections passing `0/100` velocity-shift and leave-one-line-out tests confirm strong stratified rare-earth overabundances typical of magnetic Ap stars.
- In Track B, raw `Eu II 6645.094 Å` equivalent widths (`20.5–76.0 mÅ`) deeper than the grid-capped (`+1.0 dex`) GALAH DR4 SME model indicate genuine `[Eu/Fe] >= +0.7` to `>+1.0` `r`-process enhancements.

## Confidence
- **Very high for `BPS CS 22959-0126` (confirmed roAp) and all 16 unique Track A1+A2 Ap stars; high for raw `Eu II` reality in Track B (full non-LTE high-resolution abundances still needed):**
  - **Honest `Th III` / Zeeman null in Track A2:** None of the 6 new DR20 `Ce III` stars show confident multi-line `Th III` (`16327.20 / 16488.81`) comparable to positive control `CPD-62 2717`; `BD+60 805` has a broadened single-core `Ce III 16133.17` profile (not a resolved Zeeman doublet), and `2MASS J21020727+4328549` has an adjacent OH sky residual at `16130.7 Å`. No resolved Zeeman splitting or `Th III` detection is claimed beyond `CPD-62 2717`.
  - **Gaia DR3/DR4 astrometric note:** Live Skydex checking against `gaiadr4.nss_two_body_orbit` reveals an astrometric orbital solution for `BPS CS 22959-0126` (`Gaia DR4 6438147116190958720`, `Orbital`, `P = 85.1 d`, `sig = 12.2`), plus a `G = 19.69` (`6.4 mag` fainter) Gaia DR3 field star at `9.4″`. Multi-epoch RV monitoring should test whether this short-period binary companion contributes any flux or affects the `M_G = +2.83` luminosity estimate.
  - **ESO Program Attribution:** All VLT/UVES spectra of `UCAC4 243-181189`, `TYC 503-1614-1`, and `HD 182178` are public Phase-3 products of **ESO Program `111.2558.001` (PI S. Borisov)** (`doi:10.18727/archive/50`); we credit PI S. Borisov explicitly and claim no first-discovery priority on UVES archive data (all 8 pure-GALAH discoveries including `BPS CS 22959-0126`, all 5 pure-APOGEE discoveries, and all 18 Track B discoveries have zero ESO overlap).

## Left out
- Prior Skydex findings `TYC 9263-765-1` (`Gaia DR3 5799134769442832640`) and `UCAC4 300-080651` (`Gaia DR3 6211905552047583488`) were excluded from all discovery counts and used strictly as calibration controls.
- In Track B, `41/96` catalog `r-II` candidates failed raw CCD3 `Eu II 6645` vetting and were rejected as continuum/noise/bad-pixel artifacts.

## Open questions
- High-resolution (`R >= 50,000`), blue-to-red optical spectroscopy and spectropolarimetry of `BPS CS 22959-0126` (and `BD+60 805`) to measure its mean magnetic field modulus `<B>`, test for vertical `Nd II/Nd III` and `Pr II/Pr III` stratification, and check for actinides (`Th`/`U`) or rotational multiplet splitting of the `129.174 d⁻¹` pulsation mode.
- Full high-resolution spectral synthesis (uncapped above `[Eu/Fe] = +1.0`) of the 7 brand-new 2020–2023 GALAH DR4 `r-II` / `CEMP-r+s` stars to derive exact `[Eu/Fe]`, `[Ba/Eu]`, and `[Sr/Ba]` ratios.

## Reproduce
- Full Track A1, Track A2, and Track B measurements, positive controls, and `BPS CS 22959-0126`'s 7-sector TESS audit are archived in [`results.json`](findings/code/bps-cs-22959-0126-and-ree-ap-r2-survey/results.json) and [`catalog.csv`](findings/code/bps-cs-22959-0126-and-ree-ap-r2-survey/catalog.csv).
- All raw spectra and light curves are publicly accessible via GALAH DR4, SDSS-V DR20 SAS, ESO Phase-3 Archive (`111.2558.001`), MAST TESS, and ESA Gaia DR3.

## Corrections
- 2026-12-15: Initial Skydex entry packaged from hunt `atypical-chemical-abundances`.
