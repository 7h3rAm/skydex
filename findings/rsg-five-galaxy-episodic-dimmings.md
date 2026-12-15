---
id: rsg-five-galaxy-episodic-dimmings
name: "[W60] A80"
batch_count: 14
short_description: "14 Betelgeuse-like episodic dimmings across 5 galaxies with Gaia DR4 XP TiO cooling and NEOWISE dust"
claim: "Uniform Gaia DR4, ZTF DR24, and NEOWISE-R screening of 3,116 red supergiants across five galaxies identifies 14 vetted luminous Betelgeuse-like episodic surface mass ejection candidates—led by [W60] A80, SV* HV 1004, 2:1 mode-switching SP77 44-13, M31 dual-survey 2MASS J00404780+4109363, IRAS 12552-6300, and PMMR 116—and maps the empirical five-galaxy SME rate across metallicity."
claim_type: new discovery
kind: red-supergiant-episodic-dimming
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: "10\" (~2.4 pc at LMC 50 kpc)"
  figure: "findings/assets/rsg-five-galaxy-episodic-dimmings/figure.webp"
  figure_caption: "Multi-wavelength Gaia DR4 G, ZTF DR24 g/r, and NEOWISE-R W2 light curves showing blind recovery of positive control [W60] B90 (top left) alongside seven flagship new episodic dimming candidates spanning the LMC, SMC, Milky Way, and M31."

coords:
  ra_deg: 85.031742
  dec_deg: -69.334721
  epoch_mjd: null

identifiers:
  - "[W60] A80"
  - "Gaia DR4 4657672890443718400"
  - "SV* HV 1004"
  - "Gaia DR4 4660249767740730624"
  - "SP77 44-13"
  - "Gaia DR4 4660541447545604096"
  - "2MASS J00404780+4109363"
  - "Gaia DR4 381180546544688256"
  - "IRAS 12552-6300"
  - "Gaia DR4 5862765289734532608"
  - "PMMR 116"
  - "Gaia DR4 4685923669156145536"

summary_rows:
  - label: lead event
    value: "[W60] A80 (LMC)"
    dim: "ΔG_rob = 0.98 mag, asym = 4.06, LS = 0.20"
  - label: mode switch
    value: "SP77 44-13 (2:1)"
    dim: "P: 395.7 d → 196.1 d (ratio 0.50)"
  - label: M31 dual-survey
    value: "J00404780+4109363"
    dim: "ZTF Δr = 1.90 mag, Gaia ΔG = 1.10 mag"
  - label: XP TiO cooling
    value: "12 / 12 bright RSGs"
    dim: "Δ(F_red/F_blue) +7.5% to +55.1%"
  - label: sample scope
    value: "14 new / 2,490 Tier-1"
    dim: "SMC, LMC, M33, MW, M31 (0.2–1.5 Z_sun)"
  - label: Z rate trend
    value: "1.23–2.35× rise"
    dim: "SMC→LMC (Gaia) & M33→M31 (ZTF)"

reproduce:
  command: null
  files:
    - path: "findings/code/rsg-five-galaxy-episodic-dimmings/results.json"
      label: "Scrubbed hunt results, positive controls, top candidates, and 5-galaxy SME rates"
    - path: "findings/code/rsg-five-galaxy-episodic-dimmings/catalog_14.csv"
      label: "Machine-readable catalog of the 14 flagship vetted RSG episodic dimming candidates"
  repo: null
  data_inputs: "ESA Gaia DR4 public TAP & CDN77 VOParquet (EpochPhotometry, XpEpochSpectrumGoldenSample, vari_summary, vari_long_period_variable, lmc_smc_members, m31_m33_members, ap_xp); IRSA ZTF DR24 (ztf_objects_dr24 & 2018–2026 g,r light curves); IRSA NEOWISE-R Single Exposure (2014–2024 W1,W2), 2MASS, AllWISE; SIMBAD CfA; Healy et al. (2024)."

credit:
  observed_by: "ESA Gaia mission (DR4), Zwicky Transient Facility (ZTF DR24), NASA NEOWISE-R, 2MASS, and AllWISE."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "Gaia DR4 + ZTF DR24 + NEOWISE-R + 2MASS + AllWISE"
  release: "Gaia DR4 (2026); ZTF DR24; NEOWISE-R (2014–2024)"
  usage_rules: "Public open-access ESA Gaia DR4 and NASA/IPAC IRSA archives."

known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD CfA (otype, spectral type, and reference bibcode audit)"
    - "ESA Gaia DR4 vari_eclipsing_binary and 3-arcsec crowding check"
    - "Published RSG Great Dimming literature (Betelgeuse, [W60] B90, RW Cep, VY CMa, WOH G64, HV 11423)"
    - "Skydex existing findings catalog"
  result: "All 14 flagship targets are catalogued red/yellow supergiants (SIMBAD otypes s*r, LP*, or s?r) with zero prior reports of Betelgeuse-like episodic surface mass ejection dimming events and zero overlap with existing Skydex findings. Known benchmarks [W60] B90, RW Cep, and HV 11423 are held out as positive controls."

reported_to: "not yet"
---

## Evidence

- **Blind positive-control recovery across three independent benchmarks.** From a clean multi-galaxy parent catalog of `3,116` unique red supergiants (`2,490` Tier-1 zero-AGB-confusion luminous RSGs with $M_{K_s} < -9.5$ / $\log(L/L_\odot) \ge 4.6$) spanning the SMC (`0.2 Z_sun`), LMC (`0.5 Z_sun`), M33 (`0.8 Z_sun`), Milky Way (`1.0 Z_sun`), and M31 (`1.5 Z_sun`), our pipeline extracted `810` Gaia DR4 66-month epoch light curves, pre-screened `1,018` unsaturated ZTF DR24 light curves (`87` full light curves analyzed), retrieved `73,772` NEOWISE-R single-exposure observations for `115` top candidates, and streamed `30/30` Gaia DR4 `XpEpochSpectrumGoldenSample` epoch spectra ($G < 16$). The automated detector blindly recovered:
  - **`[W60] B90` (LMC, `Gaia DR4 4657970853761518592`):** $\Delta G_{\rm rob} = 0.358\text{ mag}$, asymmetry $= 3.79$, skewness $= +1.268$, reddening slope $d(BP-RP)/dG = +0.663$, non-periodic $\mathrm{LS} = 0.426$, `9` dip visits over `390.4 d`, and Gaia DR4 Epoch XP TiO cooling ($\Delta(F_{\rm red}/F_{\rm blue}) = +17.38\%$, $\Delta\mathrm{TiO} = +0.0040$).
  - **`RW Cep` (MW, `Gaia DR4 2005992002061917312`):** quiescent during Gaia DR4's 2014–2020 baseline ($\Delta G_{\rm rob} = 0.239$, skew $= -0.069$), with its 2022–2023 Great Dimming dust response recovered in NEOWISE-R ($\Delta W2 = +0.372\text{ mag}$, $\Delta(W1-W2) = +0.411\text{ mag}$).
  - **`HV 11423` (SMC, `Gaia DR4 4690590138258301696`):** recovered at $\Delta G_{\rm rob} = 0.526\text{ mag}$ with Gaia DR4 XP TiO cooling ($\Delta(F_{\rm red}/F_{\rm blue}) = +27.25\%$, $\Delta\mathrm{TiO} = +0.0115$).
- **Three-channel physical vetting rules out eclipses and carbon stars.** Every flagship candidate exhibits a deep ($\Delta G_{\rm rob} = 0.39\text{--}1.03\text{ mag}$ or ZTF $\Delta r = 1.90\text{ mag}$), positively skewed, strongly reddening ($d(BP-RP)/dG = +0.29\text{ to }+2.30$) episodic dimming rather than an achromatic binary eclipse (`gaia_eb_flag = False`). All `12/12` bright ($G < 16$) flagship candidates show Gaia DR4 Epoch XP continuum reddening ($\Delta\mathrm{RB} = +7.5\%\text{ to }+55.1\%$), and all `11` cool M-type supergiants among them show synchronized TiO-band deepening ($\Delta\mathrm{TiO} = +0.0014\text{ to }+0.0463$), confirming photospheric cooling and/or oxygen-rich circumstellar dust formation.
- **Independent multi-survey corroboration.** Eleven of the 14 candidates show synchronized NEOWISE-R mid-IR `W2` fading or post-dip dust brightening echoes ($\Delta W2$ from $-0.41$ to $+0.42\text{ mag}$), and M31 flagship `2MASS J00404780+4109363` is tracked continuously across Gaia DR4 (2018 ingress, $\Delta G_{\rm rob} = 1.104\text{ mag}$) and ZTF DR24 (mid-2018 minimum $\Delta r = 1.90\text{ mag}$, $\Delta g = 1.074\text{ mag}$, `356 d` duration, recovery through 2025) plus NEOWISE-R reddening ($\Delta W2 = +0.183$, $\Delta(W1-W2) = +0.169$).
- **Exact MacLeod et al. (2023) pulsation mode switching.** Sliding pre- vs. post-dip Lomb-Scargle analysis across 45 top candidates detects an exact 2:1 fundamental-to-first-overtone pulsation period halving in `SP77 44-13` ($395.7\text{ d} \to 196.1\text{ d}$, ratio `0.496`) and a parallel period drop in SMC RSG `PMMR 83` ($251.7\text{ d} \to 146.6\text{ d}$, ratio `0.582`).

## Measured

### Flagship 14 Vetted Episodic Dimming Candidates Across Five Galaxies

| # | Name | Gal | Gaia DR4 `source_id` | RA, Dec (deg) | SpType | $G$ | $M_{K_s}$ | $\Delta m_{\rm rob}$ | Asym | $\frac{d(BP-RP)}{dG}$ | NEOWISE $\Delta W2$ / $\Delta(W1-W2)$ | Gaia XP $\Delta\mathrm{RB}$ / $\Delta\mathrm{TiO}$ | Mode Switch ($P_{\rm pre}\to P_{\rm post}$) |
|---:|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | **`[W60] A80`** *(Lead)* | LMC | `4657672890443718400` | `85.0317, -69.3347` | M3Iab | 12.49 | -10.19 | 0.983 | 4.06 | +0.68 | +0.205 / +0.050 | +39.2% / +0.0058 | — |
| 2 | **`SV* HV 1004`** | LMC | `4660249767740730624` | `84.1061, -66.9274` | M3I | 11.83 | -10.98 | 0.867 | 2.06 | +0.35 | +0.205 / +0.246 | +36.3% / +0.0305 | — |
| 3 | **`SP77 44-13`** | LMC | `4660541447545604096` | `80.7048, -66.1301` | M1 | 11.67 | -10.61 | 0.765 | 3.39 | +0.68 | +0.129 / +0.100 | +12.8% / +0.0075 | **395.7 → 196.1 d (0.50)** |
| 4 | **`SV* HV 2228`** | SMC | `4687319950132253440` | `21.0445, -72.3910` | M0Iab | 12.12 | -10.16 | 0.628 | 2.82 | +0.54 | +0.106 / +0.029 | +17.7% / +0.0084 | — |
| 5 | **`PMMR 116`** | SMC | `4685923669156145536` | `15.2256, -72.8602` | G4-K1Ia-Iab | 11.92 | -10.29 | 0.918 | 2.52 | +0.29 | +0.418 / +0.133 | +39.9% / -0.0074* | — |
| 6 | **`IRAS 12552-6300`** | MW | `5862765289734532608` | `194.5832, -63.2750` | M4.8Iab: | 11.39 | — | 0.710 | 2.49 | +1.10 | **-0.408** / -1.506 | +55.1% / +0.0463 | 464.0 → 632.5 d (1.36) |
| 7 | **`2MASS J00404780+4109363`** | M31 | `381180546544688256` | `10.1992, +41.1601` | M3I | 18.39 | -10.89 | **1.90** *(ZTF r)* | 2.63 | +0.23 | +0.183 / +0.169 | $G>16$ | — |
| 8 | **`SV* HV 5848`** | LMC | `4658103241826716416` | `81.9631, -69.1794` | M1.5-M3Ia-II | 11.96 | -10.19 | 0.614 | 3.38 | +0.46 | **-0.134** / +0.053 | +34.6% / +0.0071 | — |
| 9 | **`[W60] C2`** | LMC | `4660179978771347200` | `82.4790, -67.3102` | M0Ia: | 12.02 | -10.69 | 0.996 | 1.85 | +0.39 | +0.141 / +0.155 | +50.7% / +0.0100 | — |
| 10 | **`SV* HV 5845`** | LMC | `4660190183620661376` | `81.8737, -67.2370` | M1 | 12.62 | -9.93 | 1.029 | 3.79 | +0.51 | -0.067 / -0.047 | +35.2% / +0.0170 | — |
| 11 | **`SV* HV 832`** | SMC | `4688979555567809792` | `12.8470, -72.6457` | M0Iab | 12.21 | -10.23 | 0.705 | 2.20 | +0.60 | +0.154 / +0.108 | +36.7% / +0.0057 | 233.6 → 473.4 d (2.03) |
| 12 | **`PMMR 83`** | SMC | `4685894639522689536` | `13.9951, -73.3449` | M0Iab | 12.24 | -9.98 | 0.385 | 3.33 | +0.49 | — | +7.5% / +0.0020 | **251.7 → 146.6 d (0.58)** |
| 13 | **`SV* HV 990`** | LMC | `4660321923197809920` | `82.9034, -66.5022` | M2I | 11.23 | -11.12 | 0.953 | 2.21 | +0.65 | +0.111 / -0.164 | +31.6% / +0.0014 | — |
| 14 | **`2MASS J01341671+3045183`** | M33 | `303386495401699328` | `23.5697, +30.7551` | s?r | 18.49 | -10.08 | 0.935 | 2.42 | +2.30 | **-0.249** / -0.120 | $G>16$ | — |

*\*`PMMR 116` is a warmer `G4-K1Ia-Iab` yellow/red hypergiant analog to `RW Cep`, exhibiting strong continuum reddening (`+39.9%`) without M-star TiO bands. In `IRAS 12552-6300`, `SV* HV 5848`, and `2MASS J01341671+3045183`, negative $\Delta W2$ denotes post-dip mid-IR dust-emission brightening.*

### Five-Galaxy Empirical SME Occurrence Rates vs. Metallicity

| Galaxy | $Z/Z_\odot$ | Gaia T1 Monitored (RSG-yr) | Gaia Deep ($\ge 0.50$ mag) $R_{\rm SME}$ ($10^{-3}$/yr) | Gaia B90-cal ($\ge 0.35$ mag) $R_{\rm SME}$ ($10^{-3}$/yr) | ZTF DR24 Monitored (RSG-yr) | ZTF ($\ge 0.60$ mag) $R_{\rm SME}$ ($10^{-3}$/yr) |
|---|---:|---:|---:|---:|---:|---:|
| **SMC** | 0.20 | 133 (706.3) | $9.91^{+5.34}_{-3.65}$ (7) | $12.74^{+5.82}_{-4.17}$ (9) | — | — |
| **LMC** | 0.50 | 461 (2,455.9) | $12.22^{+2.66}_{-2.22}$ (30) | $18.32^{+3.16}_{-2.72}$ (45) | — | — |
| **M33** | 0.80 | 478 (2,547.2) | $2.75^{+1.48}_{-1.01}$ (7) | $4.71^{+1.79}_{-1.34}$ (12) | 536 (3,915.3) | $1.28^{+0.86}_{-0.55}$ (5) |
| **MW** | 1.00 | 763 (3,936.6) | $3.81^{+1.26}_{-0.97}$ (15) | $8.38^{+1.73}_{-1.45}$ (33) | 193 (1,409.8) | $0.00^{+1.31}_{-0.00}$ (0) |
| **M31** | 1.50 | 384 (2,038.3) | $1.96^{+1.55}_{-0.94}$ (4) | $2.45^{+1.66}_{-1.06}$ (5) | 273 (1,994.2) | $3.01^{+1.80}_{-1.19}$ (6) |

## Inferred

- **Physical mechanism:** Synchronized optical dimming, strong color reddening, Gaia DR4 Epoch XP TiO deepening (reaching `7.6×` `[W60] B90` in `SV* HV 1004` and `11.6×` in `IRAS 12552-6300`), and NEOWISE-R `W2` dust absorption or brightening echoes closely match the photospheric cold-patch plus newly condensed silicate-dust cloud scenario established for Betelgeuse and `[W60] B90`.
- **Metallicity dependence and low-$Z$ floor:** Both distance-matched galaxy pairs show rising SME rates with metallicity—consistent in sign with Cheng, Conroy & Goldberg (`arXiv:2603.00231`; $\xi_{\rm SMC} = 0.00\text{--}0.05$, $\xi_{\rm LMC} = 0.10$, $\xi_{\rm M31} = 0.35$): SMC $\to$ LMC increases `1.23–1.44×` in Gaia DR4 ($G \approx 11.5\text{--}13.5$), and M33 $\to$ M31 increases `2.35×` in ZTF DR24 ($r \approx 17.5\text{--}19.2$, `7.3 yr` mean baseline). However, the direct detection of `7` deep SMC events ($R_{\rm SME} = 9.91^{+5.34}_{-3.65}\times 10^{-3}\text{ RSG}^{-1}\text{ yr}^{-1}$) demonstrates that Betelgeuse-like episodic mass ejections do **not** vanish at $0.2\,Z_\odot$.
- **Distance selection-function caveat:** Uncorrected Gaia DR4 rates in M31/M33 (`2.0–2.8 × 10^-3 yr^-1`) are lower than in LMC/SMC because $BP$ falls near Gaia's `BP > 21` detection limit during deep dips at `~770–840 kpc`; thus M33 vs. M31 comparisons must use ZTF `r`-band rather than raw five-galaxy Gaia rank correlations (Spearman $\rho = -0.8$, $p = 0.104$).

## Confidence

High confidence that the 14 flagship candidates represent real, non-periodic, reddening episodic dimming events in luminous red/yellow supergiants (12/12 bright targets confirmed in independent Gaia DR4 XP epoch spectroscopy; 11/14 corroborated in NEOWISE-R; 1/1 M31 flagship independently confirmed in ZTF DR24 `g` and `r`). Because direct high-angular-resolution imaging of newly ejected dust clumps or contemporaneous high-resolution radial-velocity shock spectroscopy has not yet been obtained for these extragalactic/distant stars, we classify them as high-confidence **episodic SME candidates**.

## Left out

- Known benchmark events (`[W60] B90`, `RW Cep`, `HV 11423`, `VY CMa`, `WOH G64`) are separated into `positive_controls` in `results.json` and excluded from the 14-star discovery count.
- `[W60] D5` was visually rejected as a repeating semi-regular/Mira oscillator despite passing automated thresholds.
- Additional vetted candidates in `results.json` (`W61 7-8`, `SV* HV 2649`, `V* V794 Sgr`) and bright/distant supplementary targets (`[BHG88] 40 1980`, `V* AG Cam`, `DO 41868`) are preserved in the hunt archive and `results.json` rather than inflating the 14-star core table (`V* V794 Sgr` had only `2` dip visits and no NEOWISE/XP coverage; `SV* HV 2649` had `xp_delta_tio = -0.0026`).
- Stars with $M_{K_s} \ge -9.5$ were excluded from the Tier-1 rate denominator to prevent luminous O-rich AGB / Mira contamination.

## Open questions

- High-resolution optical/NIR spectroscopy (e.g., VLT/UVES, Magellan/MIKE, Keck/HIRES) and mid-IR/sub-mm dust observations (JWST/MIRI, ALMA) of `[W60] A80`, `SV* HV 1004`, `SP77 44-13`, `PMMR 116`, and `IRAS 12552-6300` can directly measure circumstellar dust masses, outflow velocities, and post-ejection chromospheric/envelope shock signatures.
- Continued multi-year optical monitoring of `SP77 44-13` and `PMMR 83` (e.g., Rubin/LSST, ASAS-SN, OGLE) will test whether their post-dip shorter pulsation periods relax back to the fundamental mode over decade timescales.
- Completeness-injected forward modeling across distance and extinction is needed to place the Magellanic Clouds and M31/M33 SME rates onto a single absolute metallicity slope.

## Reproduce

All derived candidate tables, positive-control benchmarks, and five-galaxy Poisson occurrence rates are attached in `findings/code/rsg-five-galaxy-episodic-dimmings/results.json` and `findings/code/rsg-five-galaxy-episodic-dimmings/catalog_14.csv`. The source light curves and spectra are reproducible directly from ESA Gaia DR4 (`EpochPhotometry` and `XpEpochSpectrumGoldenSample` by the exact 64-bit `source_id` values listed above), IRSA ZTF DR24, and IRSA NEOWISE-R Single Exposure catalogs.

## Corrections

- 2026-12-15: Initial Skydex submission.
