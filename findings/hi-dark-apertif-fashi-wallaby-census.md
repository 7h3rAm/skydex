---
id: hi-dark-apertif-fashi-wallaby-census
name: "FASHI J021056.23+403457.0"
batch_count: 15
short_description: "6 WSRT Apertif 15\" HI confirmations, 2 isolated starless dark halos, and 7 uncataloged WALLABY/FASHI HI UDGs"
claim: "Cross-matching 77,408 ALFALFA, FASHI, and WALLABY H I detections with Legacy DR9/DR10, Subaru HSC DR2 Wide, and 13,604 public 15\" WSRT Apertif cubes yields 15 vetted discoveries—led by 6 high-significance (7.7–14.5σ) Apertif interferometric confirmations anchored by 3 Mpc-isolated FASHI J021056.23+403457.0 (13.15σ, 1.8\" offset), 2 clean isolated starless dark-halo candidates (HSC-verified FASHI J142003+523043 and FASHI J095256-044647), and 7 uncataloged WALLABY/FASHI H I-bearing UDGs—while transparently demoting FASHI J132024+425853 and flagging FASHI J141455+415552."
claim_type: new discovery
kind: hi-dark-and-ultra-diffuse-galaxies
moving: false
hunt: hi-dark-galaxies
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: ps1
  blink_surveys: ["ps1", "dss2", "unwise"]
  scale_label: "15\" (~6.9 kpc at 95 Mpc)"
  figure: "findings/assets/hi-dark-apertif-fashi-wallaby-census/figure.webp"
  figure_caption: "15\" WSRT Apertif moment-0 H I contours (left, dashed yellow 1.5' FAST/Arecibo beam, red X Apertif peak vs. cyan + single-dish position) and 1D interferometric H I spectra (right) confirming all six high-significance (7.7–14.5σ) detections, anchored at bottom by dead-center 3 Mpc-isolated giant UDG FASHI J021056.23+403457.0 (13.15σ, 1.8\" offset)."

coords:
  ra_deg: 32.73484
  dec_deg: 40.58223
  epoch_mjd: null

identifiers:
  - "FASHI J021056.23+403457.0"
  - "AGC 311353"
  - "AGC 311323"
  - "FASHI J020803.06+414702.2"
  - "FASHI J152447.04+550732.6"
  - "FASHI J224939.64+394859.7"
  - "FASHI J142003.09+523043.2"
  - "FASHI J095256.90-044647.7"
  - "WALLABY J133801-211734"
  - "WALLABY J130343-162557"

summary_rows:
  - label: lead Apertif lock
    value: "FASHI J021056+403457"
    dim: "13.15σ (15\" WSRT), 1.8\" offset, 3.01 Mpc isolated"
  - label: Apertif confirmed
    value: "6 / 20 cubes (7.7–14.5σ)"
    dim: "AGC 311353/311323 + 4 FASHI (15\" positions & spectra)"
  - label: HSC starless halo
    value: "FASHI J142003+523043"
    dim: "HSC ~29 mag/arcsec² starless, EGS/Euclid, 1.99 Mpc iso"
  - label: ASKAP 30\" UDG
    value: "WALLABY J133801-211734"
    dim: "r_eff = 4.66 kpc, (g-r)0 = +0.16, M_HI/L_g = 8.4"
  - label: blind controls
    value: "Cloud-9 & Coma P"
    dim: "both recovered; HiPS/NERSC flux ratio = 1.0004"
  - label: archival audits
    value: "2 key demotions"
    dim: "J132024 WSRT tidal tail; J141455 216 mJy NVSS/LoTSS AGN"

reproduce:
  command: null
  files:
    - path: "findings/code/hi-dark-apertif-fashi-wallaby-census/results.json"
      label: "Scrubbed combined primary survey census and archival radio/multi-wavelength deep-vet JSON"
    - path: "findings/code/hi-dark-apertif-fashi-wallaby-census/apertif_results.csv"
      label: "All 15\" WSRT Apertif DR1/DR2 cube extraction metrics and verdicts"
  repo: null
  data_inputs: "ALFALFA α.100 (31,502 sources) & Kwon+25 (arXiv:2506.03678); FASHI DR1 (41,741 sources) & Monaci+26 (arXiv:2604.14699); WALLABY PDR2+PDR1 (4,165 sources, CASDA TAP); WSRT Apertif DR1+DR2 public H I cubes (13,604 cubes, ASTRON); DESI Legacy Surveys DR9/DR10; Subaru HSC DR2 Wide; Pan-STARRS1 DR2; LOFAR LoTSS DR2; NVSS; Serra et al. (2012) ATLAS3D WSRT map of NGC 5103."

credit:
  observed_by: "FAST (FASHI DR1), Arecibo (ALFALFA), ASKAP (WALLABY PDR1/PDR2), WSRT/ASTRON (Apertif DR1/DR2 & ATLAS3D), DESI Legacy Surveys (DR9/DR10), Subaru HSC-SSP (DR2 Wide), Pan-STARRS1, LOFAR (LoTSS DR2), and VLA (NVSS)."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "WSRT Apertif DR1/DR2 + FASHI DR1 + ALFALFA α.100 + WALLABY PDR1/PDR2 + Legacy DR9/DR10 + Subaru HSC DR2 Wide"
  release: "Apertif DR1/DR2; FASHI DR1; ALFALFA α.100; WALLABY PDR2; Legacy DR10/DR9; HSC DR2 Wide"
  usage_rules: "Public open-access radio (ASTRON, CASDA, NADC/VizieR) and optical (NOIRLab, NAOJ, STScI) archives."

known_check:
  date: "2026-12-15"
  sources:
    - "HECATE (204,733), 2MRS (44,599), SGA-2020, SDSS DR18, SIMBAD, NED (12-arcmin audit)"
    - "Kwon et al. (2025, ApJS 279, 38; 142 ALFALFA Q=0 dark-galaxy candidates)"
    - "Monaci et al. (2026, MNRAS 548, 3; 70 <50 Mpc FASHI dark-galaxy candidates)"
    - "Serra et al. (2012, MNRAS 422, 1835; ATLAS3D Paper XIII WSRT H I map of NGC 5103)"
    - "LOFAR LoTSS DR2, NVSS, AllWISE, Gaia DR3/DR4, and Skydex existing findings catalog"
  result: "The 6 Apertif confirmations provide the first 15\" interferometric H I positions, fluxes, and exact optical-counterpart resolutions for 3 vetted FASHI sources, 2 Kwon+25 Q=0 candidates (AGC 311353, AGC 311323), and 1 Monaci+26 candidate (J152447, resolved to an uncataloged blue LSB dwarf); the 2 isolated starless halos and 7 WALLABY/FASHI UDGs are absent from Monaci+26, Kwon+25, SGA-2020, SIMBAD, NED optical galaxy catalogs, and Skydex."

reported_to: "not yet"
---

## Evidence

- **Blind positive-control recovery and 0.04% photometric calibration.** Mining `77,408` blind 21-cm detections (`31,502` ALFALFA $\alpha.100$, `41,741` FASHI DR1, `4,165` WALLABY PDR2+PDR1) against a `373,705`-galaxy 3D tidal-isolation catalog (`HECATE + 2MRS + SIMBAD + H I`), we photometered `489` priority fields in Legacy Survey DR10 (`HiPS2FITS/NERSC = 1.0004`) and DR9 North, visually audited all `68` top fields, and blindly recovered both positive controls:
  - **Cloud-9 (`FASHI J125153.61+401759.1`, `arXiv:2508.20157`):** classified `STARLESS_RELHIC` ($\mu_{\rm lim,g}(10'',3\sigma) = 27.63$, $\max\text{S/N}_{4\text{--}8''} = 4.09\sigma$, `54.6 kpc` from M94).
  - **Coma P (`AGC 229385`):** classified `ALMOST_DARK_LSB` (`18.52σ` blue dwarf at `12.8"` offset, `r_eff = 14.2"` / `0.38 kpc`, `m_g0 = 19.31`, `(g-r)0 = +0.06`, `⟨μ_e,g0⟩ = 27.06`, `M_HI/L_g = 62.8`).
- **Live `15"` WSRT Apertif DR1 & DR2 interferometric confirmations (6 high-significance `7.7–14.5σ` locks).** Cross-matching all `13,604` public Apertif H I cubes (`13,457` DR1 + `147` DR2; `2,720` unique pointings) and streaming `31` priority cubes via HTTP byte-range reads (`20` valid `HTTP 206` cubes) confirmed `6` detections at `7.72σ–14.51σ` smoothed moment-0 S/N (`5.89σ–8.75σ` native), led by **`FASHI J021056.23+403457.0`** (`13.15σ`, `1.8"` dead-center offset, `3,013 kpc` isolated, `64%` single-dish flux recovered, shredded PS1 LSB fragments with `0` Gaia/WISE/SIMBAD entries) and **`AGC 311353`** (`14.34σ`, `93%` flux recovered, `728 kpc` isolated, extreme almost-dark UDG). For Monaci+26 candidate **`FASHI J152447.04+550732.6`**, the `7.72σ` `15"` Apertif position directly pinpoints an uncataloged ultra-blue LSB dwarf in Legacy DR10 (`m_g = 18.03`, `g-r = +0.19`, `M_HI/L_g ≈ 2.5`), resolving it from "dark" to an almost-dark/LSB dwarf.
- **Subaru HSC DR2 Wide ultra-deep starless verification of isolated halo `FASHI J142003.09+523043.2`.** Archival multi-wavelength deep-vetting reveals full HSC DR2 Wide `g` and `r` coverage (`cov = 1.000`, `~29 mag/arcsec²`) with maximum clipped/smoothed LSB S/N inside `45"` of only `3.20` (`g`) and `3.38` (`r`). It also lies inside CFHT EGS (`860 s`) and Euclid DR1 (`0.115°`), is radio-quiet (`NVSS < 1.37 mJy/bm`, `LoTSS = 0` inside `90"`), UV-dark (`GALEX`), and has `0` SDSS DR18 $z$-matches within `10'`.
- **Transparent archival demotions (self-audit integrity).** Deep archival radio vetting uncovered two critical downgrades that we explicitly remove from the clean 15-object census:
  1. **`FASHI J132024.60+425853.1` demoted from Cloud-9 analog to starless tidal-tail H I cloud:** Astrometrically plate-solving Serra et al. (2012, ATLAS3D Paper XIII) `37.4"×36.9"` WSRT H I maps of NGC 5103 (`< 5"` accuracy) shows NGC 5103 is an actively interacting system with a `3'` western H I tidal tail curving south into a faint `3.6 × 10^19 cm^-2` WSRT knot `~1.7'` W-SW of `J132024` right on FAST's `2.9'` beam rim, embedded in FASHI's `12.6'×11.5'` diffuse H I envelope at matching velocity (`cz = 1340.7` vs. `1276.3 km/s`). Although genuinely starless in LS DR9 and Subaru HSC DR2 Wide, it is likely tidal debris rather than an isolated RELHIC.
  2. **`FASHI J141455.13+415552.5` flagged for bright radio-loud AGN in FAST beam wing:** LOFAR LoTSS DR2 (`ILTJ141504.73+415556.8`, **`1,119.3 mJy`** at `144 MHz`, `107.2"`) and NVSS (**`216.3 mJy/bm` [`357σ`]** at `1.4 GHz`, `102.6"` = `1.71'`) reveal a bright steep-spectrum radio galaxy injecting `~60–100 mJy` into FAST's beam wing (`15–25×` `J141455`'s `3.81 mJy` peak), creating high risk of a FAST `1.1 MHz` standing-wave ripple.

## Measured

### Part A — 6 WSRT Apertif `15"` Interferometric Confirmations (`7.7–14.5σ`)

| # | Target | Group | Apertif Peak RA, Dec (deg) | `cz` (km/s) | `W_50` | `log M_HI` | Mom-0 S/N (nat / sm) | Off (") | `S_Ap / S_SD` (Jy km/s) | `r_nb` (kpc) | Optical / IR Counterpart |
|---:|---|---|---|---:|---:|---:|---:|---:|---|---:|---|
| 1 | **`FASHI J021056.23+403457.0`** *(Lead)* | Vetted FASHI | `32.73484, +40.58223` | `6620` | `31.8` | `9.27` | `6.38 / 13.15` | **`1.8`** | `0.61 / 0.94` (64%) | **`3013`** | 0 Gaia/WISE/SIMBAD; shredded PS1 LSB (`lsb=7.7–8.9σ`, `M_HI/L_g ≈ 4–9`) |
| 2 | **`AGC 311353`** | Kwon+25 Q=0 | `327.40266, +33.32844` | `5262` | `92.0` | `9.26` | `8.75 / 14.34` | `26.5` | `1.19 / 1.28` (**93%**) | `728` | 0 SIMBAD/WISE; faint PS1 `r/i` LSB (`3.0/2.9σ`, extreme almost-dark UDG) |
| 3 | **`AGC 311323`** | Kwon+25 Q=0 | `329.92413, +34.20343` | `5046` | `21.0` | `8.63` | `7.98 / 8.95` | `14.3` | `0.25 / 0.33` (**78%**) | `628` | 0 SIMBAD/WISE; PS1 DR2 ultra-blue LSB (`3.3"`, `g=20.66, g-r=-0.14`, `M_HI/L_g ≈ 9.1`) |
| 4 | **`FASHI J020803.06+414702.2`** | Vetted FASHI | `32.01600, +41.78492` | `5588` | `32.0` | `9.26` | `6.41 / 14.51` | `9.6` | `0.57 / 1.60` (36%) | `432` | 0 Gaia/WISE/SIMBAD; shredded PS1 LSB smudge (`lsb=8.0–9.9σ`) |
| 5 | **`FASHI J152447.04+550732.6`** | Monaci+26 | `231.20161, +55.12938` | `2622` | `104.6` | `8.39` | `5.89 / 7.72` | `17.6` | `0.54 / 0.67` (**80%**) | `191` | **LS DR10 resolves uncataloged blue LSB dwarf (`m_g=18.03, g-r=+0.19`, `M_HI/L_g≈2.5`)** |
| 6 | **`FASHI J224939.64+394859.7`** | Vetted FASHI | `342.42454, +39.81796` | `5344` | `44.9` | `9.52` | `6.90 / 14.44` | `26.3` | `0.74 / 3.24` (23%) | `537` | Uncataloged PS1 extended galaxy (`3.7"`, `g=19.39, r=18.93`) + AllWISE `W1=16.21` |

### Part B — 2 Clean Isolated `> 50 Mpc` Starless Dark-Halo Candidates (Radio-Quiet, Zero Neighbors `< 20'`)

| # | Target | RA, Dec (deg) | `v_helio` (km/s) | `D` (Mpc) | `W_50` (km/s) | `S/N_HI` | `log M_HI` | `r_nb` (kpc) | Optical Limit & Deep-Vet Notes |
|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| 7 | **`FASHI J142003.09+523043.2`** | `215.0129, +52.5120` | `4365.5` | `65.8` | `23.0` | `12.9` | `8.08` | `1,990` | **Subaru HSC DR2 Wide (`~29`) + LS DR9 (`28.02`) starless**; EGS/Euclid DR1; NVSS `<1.37 mJy/bm`, `LoTSS=0`; `M_HI/L_g > 39.9` (`r_e=1 kpc`) |
| 8 | **`FASHI J095256.90-044647.7`** | `148.2371, -4.7799` | `4857.8` | `70.5` | `52.5` | `15.9` | `8.90` | `1,947` | **LS DR10 starless (`27.96`)**; NVSS `<1.21 mJy/bm`; clean profile (`W_20/W_50 = 1.99`, `f_HI = 0.072`); `M_HI/L_g > 213` (`r_e=1 kpc`) |

### Part C — 7 Newly Uncovered Uncataloged WALLABY & FASHI H I-Bearing UDGs / Blue LSB Dwarfs

| # | Target | Survey | RA, Dec (deg) | `v_helio` (km/s) | `D` (Mpc) | `log M_HI` | Off (") | `r_eff` | `m_g0` | `(g-r)0` | `⟨μ_e,g0⟩` | `M_HI/L_g` |
|---:|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
| 9 | **`WALLABY J133801-211734`** | ASKAP 30" | `204.5068, -21.2928` | `12,444` | `177.8` | `9.75` | `11.4` | `5.4"` (`4.66 kpc`) | `19.29` | `+0.16` | `24.95` | `8.4` |
| 10 | **`WALLABY J130343-162557`** | ASKAP 30" | `195.9330, -16.4327` | `12,611` | `180.2` | `9.88` | `4.5` | `9.1"` (`7.92 kpc`) | `16.95` | `+0.32` | `23.73` | `1.3` |
| 11 | **`FASHI J040124.92-025902.6`** | FAST | `60.3538, -2.9841` | `7,315` | `92.3` | `9.53` | `24.7` | nucleated UDG | `18.61` | `+0.17` | diffuse | `10.0` |
| 12 | **`FASHI J032011.13-034045.7`** | FAST | `50.0464, -3.6794` | `5,986` | `76.4` | `9.79` | `11.0` | `13.4"` (`4.95 kpc`) | `16.79` | `+0.48` | `24.42` | `5.0` |
| 13 | **`FASHI J030757.24-020658.8`** | FAST | `46.9885, -2.1163` | `4,529` | `56.5` | `9.00` | `24.5` | `8.5"` (`2.33 kpc`) | `17.81` | `+0.44` | `24.45` | `3.8` |
| 14 | **`FASHI J035918.96-021018.6`** | FAST | `59.8290, -2.1718` | `4,558` | `56.9` | `8.93` | `9.5` | `9.9"` (`2.73 kpc`) | `17.65` | `+0.41` | `24.62` | `2.7` |
| 15 | **`FASHI J161617.04+453122.4`** | FAST | `244.0710, +45.5229` | `1,987` | `31.5` | `7.61` | `19.7` | `5.8"` (`0.89 kpc`) | `18.65` | `+0.43` | `24.48` | `1.1` |

## Inferred

- **Interferometry resolves "dark" candidates into extreme UDGs and almost-dark dwarfs:** All `6` Apertif `15"` confirmations prove the H I gas is genuinely astrophysical (ruling out FAST/Arecibo RFI or baseline ripples) while simultaneously revealing that `5–6/6` host faint, uncataloged LSB/UDG stellar counterparts (`M_HI/L_g ≈ 2.5–9+`) shredded or missed by standard optical pipelines. Notably, `FASHI J021056.23+403457.0` (`log M_HI = 9.27`, `3.01 Mpc` from the nearest galaxy) is a rare giant isolated H I-bearing UDG.
- **Physics ceiling on isolated single-dish starless candidates:** While `FASHI J142003+523043` (`log M_HI = 8.08`, HSC-starless) and `FASHI J095256-044647` (`log M_HI = 8.90`, `f_HI = 0.072 < f_b = 0.157`) pass every archival optical, UV, and radio-continuum test, both exceed the Benítez-Llambay et al. (2017) hydrostatic RELHIC ceiling (`~10^7 M_sun`), making them extreme face-on dark H I disk candidates (`M_HI/L_g > 40–213` for `r_e = 1 kpc`) rather than hydrostatic Cloud-9 twins—and still requiring interferometric confirmation against unflagged single-dish artifacts.

## Confidence

Very high confidence in the `6` WSRT Apertif `15"` detections (`7.72σ–14.51σ`, independent instrument + `15"` spatial localization) and `2` ASKAP `30"` WALLABY UDGs (`rel = 0.996–1.000`). High confidence in the `5` FASHI UDG optical counterparts (high-S/N H I matching newly measured uncataloged diffuse galaxies within `9.5"–24.7"`). Moderate/candidate confidence in the `2` single-dish isolated starless dark-halo candidates (`FASHI J142003+523043` and `FASHI J095256-044647`), which remain **candidates** until verified by VLA/WSRT/MeerKAT H I interferometry.

## Left out

- **Demoted / cautionary single-dish candidates (excluded from the 15-object clean batch and documented in `results.json`):**
  - `FASHI J132024.60+425853.1`: demoted via Serra+2012 WSRT `35"` map of NGC 5103 (tidal-tail H I cloud rather than isolated RELHIC).
  - `FASHI J141455.13+415552.5`: flagged for `1,119.3 mJy` LoTSS / `216.3 mJy` NVSS radio galaxy at `1.71'` in FAST's beam wing (standing-wave ripple risk).
  - `FASHI J072045.05+572422.5` (`W_20/W_50 = 3.79`, `f_HI = 0.70`), `FASHI J085601.74+631318.9` (`8.5'×4.2'`, `SNR = 9.9`), and Monaci+26 recovery `FASHI J001847.80-003030.6` (`W_50 = 8.54 km/s`, `W_20/W_50 = 7.05` RFI/CNM warning).
  - Two marginal Apertif detections (`FASHI J020049.56+364008.6` `4.83σ` sm / `5.57σ` ch, `97%` flux, `3.63 Mpc` iso; `FASHI J225237.86+354656.2` `6.00σ` sm, `1.26 Mpc` iso), two `< 50 Mpc` FASHI starless satellites (`J134608+603545`, `J091112+601944`), `11` independent Monaci+26 recoveries, and `3` primary-beam-corrected Apertif non-detections (`J163214+522931` PB-limited at `0.32°`; `J153301+570153` and `J105332+530811` resolved-out or spurious).

## Open questions

- Dedicated VLA D/C-array or WSRT/MeerKAT 21-cm synthesis imaging of `FASHI J142003.09+523043.2` and `FASHI J095256.90-044647.7` is the decisive test to separate genuine extreme dark H I disks from unflagged FAST single-dish baseline ripples.
- Deeper optical/NIR imaging (Legacy/DECam, Subaru HSC, or Euclid VIS) of the `6` Apertif-confirmed galaxies outside the Legacy DR10 footprint (`J021056`, `AGC 311353`, `AGC 311323`, `J020803`, `J224939`) will replace Pan-STARRS1 shredded photometry with exact total magnitudes, effective radii, and `M_HI/L_g` ratios.

## Reproduce

The unified scrubbed primary census and archival radio/multi-wavelength deep-vet JSON is attached in `findings/code/hi-dark-apertif-fashi-wallaby-census/results.json`, alongside the full Apertif extraction table `findings/code/hi-dark-apertif-fashi-wallaby-census/apertif_results.csv`. All underlying H I catalogs (ALFALFA, FASHI DR1, WALLABY PDR1/PDR2, Apertif DR1/DR2) and optical/radio images (Legacy DR9/DR10, HSC DR2 Wide, PS1, LoTSS DR2, NVSS) are publicly accessible at the exact coordinates listed above.

## Corrections

- 2026-12-15: Initial Skydex submission.
