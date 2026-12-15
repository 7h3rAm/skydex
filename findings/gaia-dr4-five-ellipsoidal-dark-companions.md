---
id: gaia-dr4-five-ellipsoidal-dark-companions
name: "TIC 188379100 + 4 Gaia DR4 Ellipsoidal Dark-Companion Candidates"
batch_count: 5
short_description: "Five candidate dark companions in ellipsoidal Gaia DR4 and TESS binaries, led by detached F/G star TIC 188379100"
claim: >-
  Five previously uncatalogued candidate dark compact companions in phase-locked ellipsoidal
  binaries discovered across Gaia DR4 SB1 orbits, Gaia DR4 epoch RVs and RVS spectra, and TESS
  light curves: three Tier-1 detached main-sequence stars (TIC 188379100, TIC 373611762, TIC
  311359241; M2_min = 1.24-1.38 Msun, immune to the stripped-giant trap, single MS companions
  excluded by SED and RVS stacks) plus two Tier-2 giant mass-gap/black-hole-mass candidates
  (HD 300315, f(M) = 1.777 Msun; ZTF J190651, f(M) = 1.263 Msun). None is confirmed dark:
  equal-mass inner binaries are not excluded for Tier 1, and missing UV photometry plus Ca II
  emission in HD 300315 leave stripped-giant + hot-star impostors open for Tier 2.
claim_type: new discovery
kind: ellipsoidal-dark-companion-candidate
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: "10\" (~8,500 AU at 850 pc)"
  figure: "findings/assets/gaia-dr4-five-ellipsoidal-dark-companions/figure.webp"
  figure_caption: >-
    Lead Tier-1 detached main-sequence candidate Gaia DR4 911554242471893888 (TIC 188379100):
    (top left) TESS Sector 47 QLP SAP_FLUX phase-locked ellipsoidal light curve (c2 = -4.93 ppt,
    a4/a2 = 0.119); (top right) 44 Gaia DR4 epoch RVs (P = 2.39486 d, K = 115.44 km/s, f(M) =
    0.3788 Msun, split-half K1/K2 = 111.3/119.4 km/s); (bottom left) 10-band GALEX NUV-WISE W3
    SED ruling out a single 1.38 Msun MS companion (4.73x NUV excess, 62.1 sigma at fixed R1);
    (bottom right) Morris+Gomel Roche inclination constraint giving M2 ~ 1.38-1.80 Msun.

coords:
  ra_deg: 129.260639
  dec_deg: 40.066786

identifiers:
  - "Gaia DR4 911554242471893888"
  - "TIC 188379100"
  - "Gaia DR4 975044751144356224"
  - "TIC 373611762"
  - "Gaia DR4 3338444273495299072"
  - "TIC 311359241"
  - "Gaia DR4 5307730209442216192"
  - "HD 300315"
  - "TIC 444084089"
  - "Gaia DR4 4262419694582401920"
  - "ZTF J190651.53-011900.6"
  - "TIC 374080423"

summary_rows:
  - label: tier 1 (3 MS stars)
    value: "TIC 188379100 · TIC 373611762 · TIC 311359241"
    dim: "Detached F6V-G0V (log g = 4.07-4.30) · f(M) = 0.339-0.379 Msun · M2 >= 1.24-1.38 Msun"
  - label: tier 2 (2 giants)
    value: "HD 300315 (f(M) = 1.777) · ZTF J190651 (1.263)"
    dim: "M2 >= 5.09 / 2.68 Msun nominal (still >= 2.28 / 1.74 Msun if stripped to 0.3 Msun)"
  - label: positive controls
    value: "Gaia BH4 & TIC 9961832 blindly verified"
    dim: "Exact Keplerian phase signs (c2 < 0, c1 < 0, s1 > 0, a4/a2 < 0.10) recovered"
  - label: key caveat
    value: "Candidates only — NOT confirmed dark"
    dim: "Tier 1: inner K-dwarf binary open; Tier 2: no UV data + HD 300315 Ca II emission"

reproduce:
  command: "Inspect vetted discovery table, positive controls, and excluded impostors in findings/code/gaia-dr4-five-ellipsoidal-dark-companions/results.json and catalog.csv"
  files:
    - path: findings/code/gaia-dr4-five-ellipsoidal-dark-companions/results.json
      label: Complete screening funnel, positive controls (Gaia BH4, TIC 9961832), 5 vetted candidates, and audited exclusions
    - path: findings/code/gaia-dr4-five-ellipsoidal-dark-companions/catalog.csv
      label: Machine-readable summary table of the 5 ellipsoidal dark-companion candidates
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP & DataLink (nss_two_body_orbit, nss_two_body_orbit_supp, all_source_rvs,
    EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_SPECTRUM_RVS), MAST TESS QLP SAP_FLUX / SPOC PDCSAP_FLUX
    (strictly excluding KSPSAP), GALEX, 2MASS, AllWISE, eRASS1/2RXS, SIMBAD, and AAVSO VSX.

credit:
  observed_by: "ESA Gaia (DPAC, DR4); NASA TESS (QLP/SPOC); GALEX; 2MASS; WISE"
  measured_by: "Joshua Wolk (@woshuajolk), Keplerian phase-locked Fourier, epoch-RV, RVS SB2, and SED pipeline"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt ellipsoidal-compact-companions (requested by Tharindu Jayasinghe)"

data:
  survey: "Gaia DR4; TESS; GALEX; 2MASS; AllWISE; eRASS1/2RXS"
  release: "Gaia DR4; TESS QLP/SPOC; GALEX AIS; 2MASS; AllWISE"
  usage_rules: "Public archival data; no proprietary data used."

known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD TAP"
    - "AAVSO VSX (VizieR B/vsx/vsx)"
    - "eRASS1 and 2RXS X-ray catalogs"
    - "OpenAlex literature search"
    - "Gaia DR4 bh_two_body_orbit (126 candidates) and vari_compact_companion"
    - "All 1,072 existing Skydex findings/ (3,140 Gaia IDs and 863 TIC IDs strictly excluded up front)"
  result: >-
    Zero hits in SIMBAD, VSX, eRASS1, 2RXS, OpenAlex, Gaia DR4 BH/VCC tables, or existing Skydex
    findings/ for all 3 Tier-1 MS stars. HD 300315 appears in SIMBAD only as unstudied F0 star
    (otype='*', 0 OpenAlex papers); ZTF J190651.53-011900.6 appears only as a ZTF EB* entry (0
    OpenAlex papers). A sixth finalist (TYC 8630-958-1 / Gaia DR4 5345306191114022272) was excluded
    both for overlap with findings/erosita-gaia-dr4-compact-xray-binaries.md and a 5.3 sigma
    anti-phased RVS Ca II absorption detection.

reported_to: "not yet"
---

## Evidence

- **Blind positive-control calibration (2/2 recovered):** Using an exact Keplerian conjunction-phase convention (`t_periastron` relative to J2017.5 = BTJD 936.875; $\phi = 0$ at compact-object inferior conjunction, $\phi = 0.25$ at maximum approaching velocity), Fourier decomposition ($c_0 + c_1\cos 2\pi\phi + s_1\sin 2\pi\phi + c_2\cos 4\pi\phi + s_2\sin 4\pi\phi + c_4\cos 8\pi\phi + s_4\sin 8\pi\phi$), Morris+Gomel Roche amplitudes, Gaia DR4 `EPOCH_PARAMETERS_RVS_SINGLE` checks, and multi-band SEDs:
  - **Gaia BH4 (`6081751760764752640`):** `var_expl = 98.4%` (`N = 26`, split-half `K1/K2 = 317.9/322.2 km/s`), TESS `c2 = -5.25` to `-6.36 ppt`, `|s2/c2| = 0.03` (S11), `c1 = -1.64 ppt`, Doppler beaming `s1 = +4.90 ppt` (predicted `+3.82 ppt`), `a4/a2 = 0.023–0.076`, single-MS SED exclusion `dchi2 = +516,665` (+inner binary `+184,970`).
  - **TIC 9961832 (`948585824160038912`):** `var_expl = 98.7%` (`N = 20`, `K1/K2 = 112.7/118.7 km/s`), TESS `c2 = -49.55` to `-46.68 ppt`, `c1 = -4.34 ppt`, `s1 = +2.12 ppt` (predicted `+1.39 ppt`), `a4/a2 = 0.024–0.030`, with its known hot-companion UV excess properly flagged (`T_fit = 13,071 K`).
- **Screening funnel across unsearched Gaia DR4 regimes:**
  - *Channel 1A (`nss_two_body_orbit` + `_supp`, $\log g > 3.5$, $P \in [0.2, 40]$ d, $e < 0.30$, $f(M) > 0.30\,M_\odot$, `plx/e_plx > 5`):* `675` raw → `671` novel (`109` true MS with `M_G > 2.5`).
  - *Channel 1B (expanded giants/warm SB1s, $f(M) > 0.80\,M_\odot$, $e < 0.30$):* `820` raw → `806` novel (including 7 rows from `nss_two_body_orbit_supp`).
  - *Priority audit:* `195` audited with Gaia DR4 epoch RVs → `134` verified (`var_expl > 0.70`) → `130` with TESS `QLP SAP_FLUX`/`SPOC PDCSAP_FLUX` → `56` phase-locked non-contact ellipsoidals (`c2 < -1 ppt`, `a4/a2 < 0.13`) → `21` deep-vetted finalists (LOO RV, GALEX–WISE SED, Gaia DR4 `EPOCH_SPECTRUM_RVS` shift-and-stack SB2 search, Roche, SIMBAD/VSX/eRASS1/OpenAlex).
  - *Channel 2 (non-NSS `all_source_rvs` MS/subgiants):* `8,193` raw → `100` clean bright variables (`85` with TESS) screened by Lomb-Scargle + RV periodogram lock → **`0` locked ellipsoidal survivors** (dominated by W UMa contact binaries with `P_phot ~ 0.15–0.21 d` or spotted/blended stars).
- **Adversarial impostor elimination:** The GALEX UV + RVS $T_{\rm eff}$ + RVS shift-and-stack SB2 + Roche battery caught and killed **9 major impostors / overlapping targets** (detailed in `Left out`), leaving **5 novel vetted candidates**.

## Measured

| Rank & Tier | Gaia DR4 Source ID | TIC / Alt ID | RA, Dec (deg) / $d$ | $G$ / $M_G$ | $T_{\rm eff}$ (Phot / RVS) / $\log g$ | $P$ (d) / $e$ | $K$ (km/s) / $f(M)$ (LOO min) | $N_{\rm RV}$ (`var_expl`) | TESS $c_2$ / $c_1$ / $s_1$ (ppt) / $a_4/a_2$ | RVS SB2 SNR (`3σ` UL) | Fixed-$R_1$ SED +MS $\Delta\chi^2$ (max $\sigma$) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **#1 Tier 1 (MS)** | `911554242471893888` | `TIC 188379100` | `129.260639, +40.066786` / `850.5 pc` | `13.02` / `+3.22` | `6157 / 6096 K` / `4.07` | `2.39486 ± 0.00003` / `0.0717` | `115.44` / `0.3788` (`0.3584`) | `44` (`0.960`) | `-4.93 / +0.89 / -1.92` (`1 sec`, S47) / `0.119` | `0.15` (`<27%` vs `126%`) | `+5,992.8` (`62.1σ`, `4.73×` NUV) |
| **#2 Tier 1 (MS)** | `975044751144356224` | `TIC 373611762` | `114.005641, +45.421396` / `690.9 pc` | `12.72` / `+3.30` | `6384 / 6362 K` / `4.13` | `5.25629 ± 0.00023` / `0.198` | `87.12` / `0.3391` (`0.3453`) | `18` (`0.990`) | `-0.97 / -0.45 / +0.93` (`3 sec`, S20/47/60) / `0.116` | `1.04` (`<35%` vs `76%`) | `+1,090.4` (`14.6σ`, `1.71×` NUV) |
| **#3 Tier 1 (MS)** | `3338444273495299072` | `TIC 311359241` | `80.991256, +9.232069` / `609.1 pc` | `13.37` / `+3.84` | `6344 / 6327 K` / `4.30` | `3.03772 ± 0.00017` / `0.0686` | `104.34` / `0.3550` (`0.3466`) | `28` (`0.979`) | `-1.50` / spot / spot (`3 sec`, S06/32/98) / `0.073` | `1.38` (`<28%` vs `104%`) | `+2,877.8` (`24.3σ`; free-$R_1$ `+82.9`) |
| **#4 Tier 2 (Giant)** | `5307730209442216192` | `HD 300315` / `TIC 444084089` | `147.277799, -55.813986` / `2.26 kpc` | `10.08` / `-2.08` | `6224 / 7500 K` / `2.41` | `31.0969 ± 0.0031` / `0.0144` | `82.02` / `1.7770` (`1.7788`) | `27` (`0.9986`) | `-41.9 / -5.54 / +1.04` (`4 sec`, S09/36/63/90) / `0.046` | `-4.68` (`<7.3%` abs; `2.3%` em!) | `+333.9` (`11.3σ`, no UV!) |
| **#5 Tier 2 (Giant)** | `4262419694582401920` | `ZTF J190651.53-011900.6` / `TIC 374080423` | `286.714756, -1.316876` / `2.34 kpc` | `13.80` / `+0.29` | `4731 / 4432 K` / `2.40` | `17.4836 ± 0.0027` / `0.1576` | `89.79` / `1.2628` (`1.0648`) | `32` (`0.959`) | `-70.6 / -40.3 / +3.80` (`2 sec`, S54/80) / `0.055` | `0.40` (`<32%` vs `45%`) | `+227.9` (`9.4σ`, no UV!) |

Additional measured quantities:
- **Split-half RV amplitudes (`K1 / K2`):** `TIC 188379100`: `111.28 / 119.39 km/s`; `TIC 373611762`: `85.23 / 94.56 km/s`; `TIC 311359241`: `108.28 / 104.26 km/s`; `HD 300315`: `81.49 / 83.07 km/s` (`rms = 2.06 km/s`, `vbroad = 21.6 ± 1.3 km/s`, `fraction_emission_lines = 0.18`); `ZTF J190651`: `92.02 / 83.74 km/s` (`fraction_emission_lines = 0.0`).
- **Multi-sector TESS stability:** `TIC 373611762` spans 4 yr (`c2 = -1.18, -0.97, -0.89 ppt`, `c1 = -0.39, -0.68, -0.44 ppt`, median `s1 = +0.93 ppt` vs predicted `+1.05 ppt`); `TIC 311359241` spans 7 yr (`c2 = -1.50, -1.71, -1.42 ppt`, 8% scatter, superposed `±4 ppt` migrating 1st-harmonic starspot wave); `HD 300315` spans 6 yr (`c2 = -41.7, -49.7, -40.9, -42.2 ppt`, `s1 = +1.04 ppt` vs predicted `+0.98 ppt`); `ZTF J190651` spans 2 sectors (`c2 = -77.5, -63.6 ppt`).

## Inferred

- **Tier-1 Detached Main-Sequence Candidates (immune to the stripped-giant trap):**
  - `TIC 188379100`: `M1 = 1.26 Msun`, `R1 = 1.63 Rsun` (`fill_90 = 0.42`) → `M2 >= 1.38 Msun`; Morris+Gomel `A2(90°) = 5.29 ppt` vs observed `-4.93 ppt` implies `i ~ 71° (55°–90°)` → **`M2 ~ 1.38–1.80 Msun`** (neutron star or Chandrasekhar-limit white dwarf if single and dark).
  - `TIC 373611762`: `M1 = 1.20 Msun`, `R1 = 1.49 Rsun` (`fill_90 = 0.23`, `RUWE = 0.991`) → `M2 >= 1.27 Msun`; `A2(90°) = 0.84 ppt` vs observed `-0.97 ppt` implies **`M2 ~ 1.27–1.60 Msun`** at `i ~ 60°–90°`.
  - `TIC 311359241`: `M1 = 1.07 Msun`, `R1 = 1.18 Rsun` (`fill_90 = 0.28`, `RUWE = 0.994`) → `M2 >= 1.24 Msun`; `A2(90°) = 1.48 ppt` matches observed `-1.50 ppt` to 1%, giving **`M2 ~ 1.24–1.60 Msun`**.
- **Tier-2 Giant Mass-Gap / Black-Hole-Mass Candidates:**
  - `HD 300315`: nominal giant `M1 = 3.52 Msun`, `R1 = 17.19 Rsun` → `M2 >= 5.09 Msun` (black-hole mass); even if stripped down to `M1 = 0.30–0.50 Msun`, `M2 >= 2.28–2.54 Msun` (lower mass gap). Observed `A2 = 41.9 ppt` is `2.7×` larger than the unstripped Roche prediction (`15.35 ppt`), consistent with either a stripped giant or tidal/disk distortion.
  - `ZTF J190651`: nominal giant `M1 = 1.23 Msun`, `R1 = 10.76 Rsun` (`fill_90 = 0.77`) → `M2 >= 2.68 Msun` (or `>= 1.74–1.98 Msun` if stripped to `0.30–0.50 Msun`).
- **Honest Non-Darkness Caveats (CRITICAL):**
  - *Tier 1:* While single MS companions (`1.24–1.38 Msun`) are decisively excluded by fixed-$R_1$ SEDs and Gaia RVS SB2 stacks, **an equal-mass inner binary of two K dwarfs** (`2 × 0.62–0.69 Msun`, contributing only `4–8%` of optical flux) is **not 100% excluded** (`TIC 188379100`: WISE IR excess `dchi2_fixR = +61.3`, `dchi2_freeR = +13.4`; `TIC 373611762`: `dchi2_fixR = +11.5`, `2.6σ`; `TIC 311359241`: `dchi2_fixR = +77.2`, `dchi2_freeR = +6.6`, no GALEX UV). `TIC 188379100` also has only 1 TESS sector so far.
  - *Tier 2:* **Neither giant has archival GALEX/Swift UV photometry.** In `HD 300315`, Gaia DR4 flags `fraction_emission_lines = 0.18`, the RVS stack detects a `~2.3%` anti-phased Ca II triplet *emission* feature (`sb2_max_snr = -4.68`), and RVS `Teff = 7500 K` exceeds GSP-Phot `6224 K`; therefore a **stripped giant + rapidly rotating B/Be star + disk (LB-1 / HR 6819 impostor)** or inner binary is **NOT ruled out**. In `ZTF J190651`, high extinction (`A_V ~ 0.9–2.1`) and lack of UV photometry leave a reddened B/A star, faint subgiant, or `2 × 1.34 Msun` inner binary unexcluded.

## Confidence

- **Orbital and ellipsoidal signals:** High (computed from Gaia DR4 epoch RVs with `var_expl = 0.959–0.999`, LOO stability, and `12–337σ` phase-locked TESS `c2` detections).
- **Dark-compact-companion nature (judgment call, NOT confirmed):** Moderate for the 3 Tier-1 MS systems (single MS star excluded, but inner K-dwarf binary requires high-resolution optical/NIR spectroscopy); low-to-moderate and strictly candidate-only for the 2 Tier-2 giants pending UV photometry and optical spectroscopy to rule out stripped-giant + hot-star or hierarchical triple impostors.

## Left out

- **9 major false positives / overlaps eliminated during deep vetting:**
  - `Gaia DR4 6626435626290607104` (`TIC 441155956`, killed by GALEX FUV > NUV upturn + `5.3×` excess `A2` + `vbroad = 97.9 km/s`), `405195568422706176`, `2079141028874426624`, `6759978121027713920`, `2795099265230898176`, `5827618614629683712` (all killed by GALEX UV excess matching a luminous hot companion), `2184840143973460736` (1,700 K Phot-vs-RVS $T_{\rm eff}$ mismatch + `19×` excess `A2`), `209386703724361088` (`100×` excess `A2` + UV), and `5345306191114022272` (`TYC 8630-958-1`, excluded for overlap with `findings/erosita-gaia-dr4-compact-xray-binaries.md` AND a `5.3σ` anti-phased RVS Ca II absorption detection at `q = 2.7`).
- **TESS `KSPSAP` fluxes** were strictly excluded throughout to avoid spline-detrending distortion of ellipsoidal harmonics.
- **Channel 2 non-NSS `all_source_rvs`** yielded 0 locked ellipsoidal survivors across 100 screened bright variables (`85` with TESS).

## Open questions

- **Tier-1 decisive test:** High-resolution (`R >= 40,000`) optical/NIR spectra at opposite orbital quadratures for `TIC 188379100`, `TIC 373611762`, and `TIC 311359241` to search for faint K-dwarf inner-binary lines down to `~2%` flux ratio, plus additional TESS/ground photometry for `TIC 188379100`.
- **Tier-2 urgent test:** A single **Swift/UVOT** snapshot plus 1–2 m optical spectrum (`Hα`, `He I`, `Mg II`) of bright `HD 300315` (`G = 10.08`) will immediately distinguish a Be-star + disk impostor from an accreting/quiescent compact object; deep blue/UV imaging + optical spectroscopy is needed for `ZTF J190651`.

## Reproduce

- Derived machine-readable outputs are attached in `findings/code/gaia-dr4-five-ellipsoidal-dark-companions/results.json` and `findings/code/gaia-dr4-five-ellipsoidal-dark-companions/catalog.csv`.
- Public inputs: query ESA Gaia DR4 `nss_two_body_orbit` + `nss_two_body_orbit_supp` + `all_source_rvs`, retrieve DataLink `EPOCH_PARAMETERS_RVS_SINGLE` and `EPOCH_SPECTRUM_RVS`, fetch MAST TESS `QLP SAP_FLUX` / `SPOC PDCSAP_FLUX` light curves, and run phase-locked Fourier, Morris+Gomel Roche, shift-and-stack SB2, and GALEX–WISE SED fits.

## Corrections

- 2026-12-15: first posted.
