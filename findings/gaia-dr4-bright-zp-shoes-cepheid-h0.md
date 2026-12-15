---
id: gaia-dr4-bright-zp-shoes-cepheid-h0
name: "Gaia DR4 Bright-End Parallax Zero-Point & SH0ES Cepheid H0 Audit"
short_description: "4.5σ bright blue-star Gaia DR4 bias residual, 12 new SH0ES binary Cepheids, and Rung-1 H0 = 72.63 km/s/Mpc"
claim: "An independent Gaia DR4 parallax zero-point calibration (37,551 quasars, 2,419 wide binaries, and 5,469 open-cluster stars) uncovers a 4.5σ chromatic bright-end blue-star residual in ESA's tentative_parallax_bias, flags 12 newly detected NSS binary SH0ES Cepheids (including 4 NaN-parallax JerkColour stars), and yields a Rung-1 Milky Way Cepheid calibration of H0 = 72.63 ± 0.43 (stat) ± 0.85 (ZP sys) km/s/Mpc."
claim_type: new discovery
kind: hubble-constant-parallax-calibration
moving: false
hunt: resolve-hubble-tension
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  figure: "findings/assets/gaia-dr4-bright-zp-shoes-cepheid-h0/figure.webp"
  figure_caption: "(a,b) Gaia DR4 vs. SH0ES photometric parallaxes and residuals for the 75 Milky Way HST/WFC3 Cepheids showing 12 newly flagged DR4 NSS binaries (red diamonds) and 3 rescued orbital binaries (green stars). (c) Resulting Leavitt-law zero-point M_W,1 and implied Rung-1 H0 across 13 DR3 and DR4 calibration and binary-scrub variants compared to Planck CMB and SH0ES 2022."

coords: null

identifiers:
  - "Gaia-CRF4"
  - "SH0ES-MW-75"

summary_rows:
  - label: ESA bright bias
    value: "-6.17 ± 1.36 μas (4.5σ)"
    dim: "8 open clusters (G=6.5–11.0; blue stars -6.20 μas)"
  - label: empirical ZP check
    value: "+0.18 ± 0.85 μas (0.21σ)"
    dim: "G=6.5–13.0 clusters (N=1,292; vs ESA -3.08 μas)"
  - label: new NSS binaries
    value: "12 SH0ES Cepheids"
    dim: "3 orbits, 4 NaN JerkColour, 4 VIMF, 1 RUWE=1.41"
  - label: Rung-1 H0 (clean)
    value: "72.63 ± 0.43 ± 0.85"
    dim: "km/s/Mpc (N=53, emp ZP, χ²/dof = 1.44)"
  - label: Rung-1 H0 (ESA)
    value: "73.25 ± 0.44 (N=65)"
    dim: "73.36 ± 0.46 NSS-cleaned (N=53, ΔH0 = +0.10)"
  - label: DR4 precision
    value: "9.14 μas median σ_ϖ"
    dim: "2.2× sharper than DR3/EDR3 (20.0 μas)"

reproduce:
  command: null
  files:
    - path: "findings/code/gaia-dr4-bright-zp-shoes-cepheid-h0/results.json"
      label: "Complete QSO, wide-binary, open-cluster, NSS, and parallax/ABL Leavitt-law fit results"
    - path: "findings/code/gaia-dr4-bright-zp-shoes-cepheid-h0/cepheids_75_dr3_dr4_nss.csv"
      label: "Matched DR3/DR4 astrometry, ESA & empirical ZP, and NSS flags for all 75 SH0ES Cepheids"
  repo: null
  data_inputs: "ESA Gaia DR4 public TAP (gaiadr4.gaia_source, all_source_astrometry, qso_candidates/Gaia-CRF4, nss_two_body_orbit, nss_acceleration_astro, nss_vim_fl, nss_multiplicity); Riess et al. (2021, ApJL 908, L6) 75 Milky Way HST/WFC3 Cepheids."

credit:
  observed_by: "ESA Gaia mission (DR4) and NASA/ESA Hubble Space Telescope (SH0ES / Riess et al. 2021)."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "ESA Gaia DR4 + HST/WFC3 SH0ES Milky Way Cepheids"
  release: "Gaia DR4 (December 2026); Riess et al. (2021)"
  usage_rules: "Public ESA Gaia DR4 archive and published Riess et al. (2021) Cepheid photometry table."

known_check:
  date: "2026-12-15"
  sources:
    - "ESA Gaia DR4 documentation and gaiadr4.gaia_source tentative_parallax_bias"
    - "Riess et al. (2021, ApJL 908, L6) and Riess et al. (2022, ApJL 934, L7)"
    - "ESA Gaia DR4 NSS tables (nss_two_body_orbit, nss_acceleration_astro, nss_vim_fl, nss_multiplicity)"
    - "Skydex existing findings catalog"
  result: "First independent empirical calibration of the Gaia DR4 bright-end parallax zero-point and complete Gaia DR4 NSS binarity audit propagated into the 75 SH0ES Milky Way HST/WFC3 Cepheids; no prior matching study exists in Skydex."

reported_to: "not yet"
---

## Evidence

- **Exact positive-control reproduction of Riess et al. (2021) in Gaia DR3/EDR3.** Applying our parallax-space and bias-free Astrometry-Based Luminosity (ABL) likelihoods to the `N = 65` SH0ES Cepheid sample with Gaia DR3 + Lindegren+21 reproduces Riess et al. (2021; $M_{W,1} = -5.915 \pm 0.022\text{ mag}$, $\mathrm{zp} = -14 \pm 6\,\mu\text{as}$) to `0.001 mag`: $M_{W,1} = -5.9141 \pm 0.0228\text{ mag}$, $\mathrm{zp}_{\rm res} = -13.5 \pm 5.2\,\mu\text{as}$, $H_0 = 73.03 \pm 0.77\text{ (R1) km s}^{-1}\text{ Mpc}^{-1}$. Across all 8 tested variants, ABL-space and parallax-space fits agree to `< 0.0001 mag`.
- **Quasar anchor (`N = 37,551` Gaia-CRF4 QSOs, `G = 13.5–20.0`, `RUWE < 1.2`).** All clean Gaia DR4 quasars carry unified `astrometric_params = 95`. Raw QSO parallaxes have an inverse-variance weighted mean of `-49.28 ± 0.77 μas` (median `-46.51 μas`, `χ²/dof = 1.097`), deepening from `-43.9 ± 1.8 μas` (`G = 19.5–20.0`) to `-63.6 ± 6.6 μas` (`G = 14.0–15.5`) with a `+10.17 μas · sin(β)` ecliptic-latitude term. Subtracting ESA's `tentative_parallax_bias` flattens QSO residuals to `+0.33 ± 0.77 μas` (`0.4σ`, flat to `< 2 μas` across `G = 14–20`).
- **Wide-binary bright-end bridge (`N = 2,419` physical DR4 pairs, `G1 = 6–14.5`, `G2 = 14.5–18.0`, `sep = 2–4"`, `|Δμ| < 1 mas/yr`, `RUWE < 1.2`).** Anchoring the faint secondary to our piecewise-linear QSO spline gives an independent empirical zero-point of `-52.65 ± 5.74 μas` (`G ≤ 11.0` plateau, $\nu_{\rm eff} = 1.45, \beta = 0$), `-51.06 ± 3.94 μas` (`G = 12`), `-57.97 ± 2.89 μas` (`G = 13`), and `-53.16 ± 2.27 μas` (`G = 14.5`). Separation invariance across `2.0–2.5"`, `2.5–3.0"`, and `3.0–4.0"` rules out PSF/window-overlap bias; in the bright Cepheid-color slice (`G1 < 11.5`, $\nu_{\rm eff} \in [1.30, 1.55]$, `N = 55`), ESA's differential residual is `-1.46 ± 6.81 μas` (`0.21σ`).
- **Independent open-cluster discovery of a `4.5σ` chromatic bright-end ESA residual (`N = 5,469` single stars across 8 rich clusters: NGC 2516, NGC 3532, NGC 2422, NGC 6475, M67, Praesepe, Blanco 1, Pleiades).** Differencing bright members against each cluster's `G = 14.5–17.5` reference parallax reveals a **`-6.17 ± 1.36 μas` (`4.5σ`)** residual in ESA's `tentative_parallax_bias` at `G = 6.5–11.0` (`N = 562`; `-11.32 ± 3.15 μas` at `G = 6.5–9.0`). Splitting `G < 11.5` members by wavenumber shows this residual is **chromatic and concentrated in blue A/B stars** ($\nu_{\rm eff} \ge 1.65$, `N = 393`: **`-6.20 ± 1.42 μas`**, `4.4σ`), whereas red/giant Cepheid-color members ($\nu_{\rm eff} < 1.55$, `N = 78`) yield **`+1.63 ± 4.56 μas`** (`0.36σ`). Our empirical QSO+WB `zp_DR4` model eliminates the bright-end offset across all clusters (`-1.00 ± 1.36 μas` at `G = 6.5–11.0`; **`+0.18 ± 0.85 μas`**, `0.21σ` across `G = 6.5–13.0`, `N = 1,292`, vs. ESA `-3.08 ± 0.85 μas`).
- **Complete Gaia DR4 NSS binarity scrub of the 75 SH0ES Cepheids.** Careful separation of `solution_type = 'Pulsation'` (`13/20` entries in `nss_two_body_orbit` are RV pulsation fits, not binaries) reveals **12 previously unflagged SH0ES Rung-1 calibration Cepheids** with new Gaia DR4 astrometric/VIMF binary solutions (compared to only 1 in DR3, `RX-CAM`):
  - **3 astrometric orbits (`nss_two_body_orbit`):** `YZ-CAR` (`Orbital`, `P = 821.3 d`), `R-CRU` (`OrbitalAlternative`, `P = 238.6 d`, plus `PulsationSB1`), `V0636-SCO` (`OrbitalAlternative`, `P = 1346.9 d`, orbital parallax `1.244 mas` vs. $\varpi_{\rm phot} = 1.239\text{ mas}$).
  - **4 high-weight `JerkColour` acceleration solutions (`nss_acceleration_astro`) with `parallax = NaN` in `gaiadr4.gaia_source`:** `AP-PUP` (`27.1σ`), `AP-SGR` (`15.9σ`), `R-MUS` (`34.0σ`), `RV-SCO` (`12.3σ`, plus 2 companions in `nss_multiplicity`). Any naive query of `gaiadr4.gaia_source` alone silently drops these 4 nearby Cepheids.
  - **4 Variability-Induced Movers (`nss_vim_fl`):** `KN-CEN` (`12.7σ`), `RY-CMA` (`8.7σ`, also `PulsationSB1`), `BN-PUP` (`7.0σ`), `VX-PER` (`5.4σ`).
  - **1 elevated DR4 RUWE binary:** `T-MON` (`RUWE_DR4 = 1.41`).
  - **3 previously unusable binaries rescued by DR4 orbits:** `DL-CAS` (`P = 682.8 d`, `0.550` vs. `0.550 mas`), `SY-NOR` (`P = 551.3 d`, `0.439` vs. `0.435 mas`), and `RX-CAM` (`P = 1110.5 d`, `1.066` vs. `1.090 mas`).

## Measured

### Leavitt-Law Fit Comparison Across Gaia DR3 & DR4 Calibration Variants

| Model / Sample Variant | `N` | `M_W,1` [mag] | `zp_res` [μas] | `χ²/dof` | Implied `H0` [km/s/Mpc] (`±R1`) | `ΔH0` vs DR3 Fid. |
|---|---:|---:|---:|---:|---:|---:|
| DR3 + L21 (`1p`, `zp=0`) [R21 ctrl] | 65 | `-5.8662 ± 0.0136` | `0 (fix)` | 1.16 | `74.66 ± 0.47` | `+1.63` |
| **DR3 + L21 (`2p`, prior 10 μas) [R21 fid]** | **65** | **`-5.9141 ± 0.0228`** | **`-13.5 ± 5.2`** | **1.07** | **`73.03 ± 0.77`** | **`0.00`** |
| DR4 RAW (no bias correction) | 65 | `-6.1531 ± 0.0211` | `0 (fix)` | 4.71 | `65.42 ± 0.64` | `-7.61` |
| DR4 + ESA (`gaia_source` only, drops 4 `JerkColour`) | 61 | `-5.9042 ± 0.0136` | `0 (fix)` | 1.82 | `73.36 ± 0.46` | `+0.33` |
| **DR4 + ESA (comb + `JerkColour`, `1p`)** | **65** | **`-5.9074 ± 0.0130`** | **`0 (fix)`** | **1.80** | **`73.25 ± 0.44`** | **`+0.23`** |
| DR4 + ESA (comb + `JerkColour`, `2p` free `zp`) | 65 | `-5.9511 ± 0.0248` | `-10.5 ± 5.1` | 1.71 | `71.80 ± 0.82` | `-1.23` |
| DR4 + ESA (`all_source_astrometry` single-star) | 65 | `-5.9094 ± 0.0139` | `0 (fix)` | 2.07 | `73.19 ± 0.47` | `+0.16` |
| DR4 + ESA (+ 3 Rescued Orbits + `CY-AUR`/`Z-SCT`) | 70 | `-5.9063 ± 0.0129` | `0 (fix)` | 1.88 | `73.29 ± 0.44` | `+0.26` |
| **DR4 + Empirical QSO+WB ZP (`1p`)** | **65** | **`-5.9279 ± 0.0123`** | **`0 (fix)`** | **1.62** | **`72.57 ± 0.41 (±0.85 sys)`** | **`-0.46`** |
| DR4 + Empirical QSO+WB ZP (`2p` free `zp`) | 65 | `-5.9395 ± 0.0242` | `-2.8 ± 5.0` | 1.64 | `72.18 ± 0.80` | `-0.85` |
| DR4 + ESA, NSS-Cleaned Tier 1 | 53 | `-5.9044 ± 0.0135` | `0 (fix)` | 1.63 | `73.36 ± 0.46` | `+0.33` |
| **DR4 + Empirical ZP, NSS-Cleaned Tier 1** | **53** | **`-5.9261 ± 0.0128`** | **`0 (fix)`** | **1.44** | **`72.63 ± 0.43 (±0.85 sys)`** | **`-0.40`** |
| DR4 + Empirical ZP, NSS-Cleaned Tier 2 (isolated) | 49 | `-5.9272 ± 0.0130` | `0 (fix)` | 1.32 | `72.59 ± 0.43 (±0.85 sys)` | `-0.44` |

*(Uncertainties on $M_{W,1}$ and $H_0$ include $\sqrt{\chi^2/\mathrm{dof}}$ inflation; median formal DR4 parallax uncertainty is `9.14 μas` vs. `20.0 μas` in DR3; empirical ZP systematic is `±0.0252 mag` / `±0.85 km/s/Mpc` from `dM_W,1/dzp = -0.00417 mag/μas` × `6.05 μas` median empirical ZP uncertainty.)*

## Inferred

- **Mapping to $H_0$:** Anchored to Riess et al. (2021) ($M_{W,1} = -5.915 \leftrightarrow H_0 = 73.0\text{ km s}^{-1}\text{ Mpc}^{-1}$ via $\Delta H_0/H_0 = +0.460517\,\Delta M_{W,1}$), our NSS-cleaned empirical calibration gives **$H_0 = 72.63 \pm 0.43\text{ (R1 stat)} \pm 0.85\text{ (ZP sys) km s}^{-1}\text{ Mpc}^{-1}$** (`ΔH0 = -0.40 km/s/Mpc` vs. DR3 fiducial), while ESA's `tentative_parallax_bias` gives **$H_0 = 73.25 \pm 0.44\text{ (R1)} \pm 1.18\text{ (full ladder) km s}^{-1}\text{ Mpc}^{-1}$** (`73.36 ± 0.46` NSS-cleaned). Both remain `4.0–4.7σ` above Planck $\Lambda$CDM (`67.4 ± 0.5 km/s/Mpc`).
- **Consistency of free slope and metallicity:** In the NSS-cleaned `N = 53` empirical-ZP fit, freeing slope and metallicity independently recovers $b_W = -3.28 \pm 0.04$ and $Z_W = -0.16 \pm 0.10\text{ mag/dex}$, matching the SH0ES extragalactic calibration (`-3.26`, `-0.17`).
- **Residual ZP elimination:** Switching from ESA's `tentative_parallax_bias` to our empirical QSO+WB calibration reduces the Cepheid free-`zp` residual from `-10.5 ± 5.1 μas` (`2.1σ`) to `-2.8 ± 5.0 μas` (`0.56σ`, consistent with zero) and cuts `χ²/dof` from `1.80` to `1.62` (`1.44` after NSS binary scrubbing).
- **Negligible binary bias on $H_0$:** Scrubbing all 12 newly detected Gaia DR4 NSS binary Cepheids improves `χ²/dof` (`1.62 → 1.44` empirical; `1.80 → 1.63` ESA) while shifting $H_0$ by less than `0.10 km/s/Mpc` (`0.14%`). Including the 3 rescued orbital binaries (`DL-CAS`, `RX-CAM`, `SY-NOR`) plus `CY-AUR` and `Z-SCT` (`N = 70`) shifts $M_{W,1}$ by `< 0.0011 mag` (`< 0.04 km/s/Mpc`).

## Confidence

High confidence in the bright-end open-cluster residual (`4.5σ`), the 12 newly flagged Gaia DR4 NSS binary identifications (directly from ESA Gaia DR4 NSS tables), and the Rung-1 Leavitt-law shift (`±0.43 stat ± 0.85 ZP sys km/s/Mpc`, corroborated by both parallax-space and ABL-space fits). Full-ladder $H_0$ assumes Rung-2/3 SH0ES host-galaxy calibration fixed to Riess et al. (2021/2022) and carries an additional ~`1.1 km/s/Mpc` rung-2/3 ladder error budget.

## Left out

- In the `N = 65` fiducial sample, `10` of the `75` Riess+21 Cepheids are excluded following Riess+21's standard bright/binary cuts (`DL-CAS`, `RX-CAM`, `SY-NOR`, `CY-AUR`, `Z-SCT`, `SV-PER`, `U-AQL`, `RW-CAM`, plus `2` standard outliers); the `N = 70` test explicitly restores the 3 DR4-rescued orbital binaries plus `CY-AUR`/`Z-SCT` and confirms `< 0.04 km/s/Mpc` sensitivity.
- Four additional Tier-2 companion/resolved-pair Cepheids (`RY-SCO` `2.26"`, `RY-VEL` `3.19"`, `BK-AUR` `nss_multiplicity`, `AQ-CAR` `SB1`) are scrubbed in the `N = 49` Tier-2 sensitivity check (`H0 = 72.59 ± 0.43 ± 0.85 km/s/Mpc`).
- A companion Probe B archival audit of 12 unlisted co-varying Gaia DR4 lensed-quasar pairs from Mathur (2026; `doi:10.5281/zenodo.25104103`) found `0/12` with DESI DR1 or SDSS spectroscopic redshifts and `10/12` blended (`sep < 2.1"`) or southern (`dec < -28°`) for ZTF, so no archival time-delay $H_0$ was extracted.

## Open questions

- An official ESA Gaia DR4 bright-end parallax zero-point paper (`G < 13`, with explicit color/$\nu_{\rm eff}$ and window-class terms) will test whether the `-6.20 ± 1.42 μas` blue-star open-cluster residual traces bright-star G-band gate/window calibration differences that partially spare redder Cepheids.
- Incorporating Gaia DR4 parallaxes for Milky Way cluster Cepheids and red-giant-branch stars in globular clusters can tighten the bright-end ZP systematic below `±3 μas` (`±0.4 km/s/Mpc`).
- Joint refitting of the full 3-rung SH0ES covariance matrix with Gaia DR4 + JWST/HST Rung-2 Cepheid photometry will yield the definitive full-ladder $H_0$ shift.

## Reproduce

The full quantitative outputs (QSO bins and WLS spline, wide-binary bins and empirical ZP knots, all 8 open clusters, all 24 NSS-flagged Cepheids, and all 13 parallax-space/ABL-space Leavitt-law fits) are attached in `findings/code/gaia-dr4-bright-zp-shoes-cepheid-h0/results.json` alongside the 75-Cepheid matched catalog `findings/code/gaia-dr4-bright-zp-shoes-cepheid-h0/cepheids_75_dr3_dr4_nss.csv`.

## Corrections

- 2026-12-15: Initial Skydex submission.
