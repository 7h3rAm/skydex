---
parent: roman-wfi-four-strong-lenses
id: sersic-5band-and-euclid-redteam-audit
title: "Euclid DR1 confirms passive elliptical host and 5-band Sérsic subtraction recovers Roman J033002's West counter-image"
kind: follow-up
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Euclid DR1 confirms Roman J033002.87-524347.3 has a pure passive elliptical host (n_VIS = 4.50, z_phot = 0.640). Clean 5-band 2D-Sérsic subtraction recovers the West counter-image in all 5 Roman bands matching the East arc colors and exposes the parent use_sersic_sub=False bug."
evidence:
  - label: Euclid DR1 host morphology & photo-z
    value: "object_id = -525119663527298132: sersic_vis_index = 4.50, has_spiral_arms_yes = 0.0, phz_median = 0.640 (70% int 0.59–0.67)."
  - label: 5-band West counter-image recovery
    value: "West_Upper_Knot recovered in all 5 bands: F062 = 26.12 (10.9σ), F106 = 25.74 (4.2σ), F146 = 25.46 (4.2σ), F158 = 25.33 (3.3σ), F213 = 25.11 (4.6σ)."
  - label: Achromatic arc/counter-image color match
    value: "West_Upper F062−F158 = +0.79 vs East_Upper +0.59 (East_Arc_Total +0.77), 1.47 mag bluer than elliptical host (+2.26); plus ultra-blue Lower Knot pair."
  - label: Parent pipeline bug & Euclid NISP hint
    value: "Parent use_sersic_sub = False drove negative NIR counter-image fluxes and ΔPA = 81.6° (SIE needs refit); Euclid NISP spe_z = 1.5905 (rel = 0.021) unconfirmed."
reproduce:
  command: "Inspect Euclid DR1 MER/MORPH/PHZ/SPE/NISP tables, elliptical-median vs. 2D PSF-convolved Sérsic 5-band residual photometry, and parent PA diagnostics in findings/followups/roman-wfi-four-strong-lenses/code/sersic-5band-and-euclid-redteam-audit/audit_summary.json."
  files:
    - path: "findings/followups/roman-wfi-four-strong-lenses/code/sersic-5band-and-euclid-redteam-audit/audit_summary.json"
      label: "Scrubbed Euclid DR1 host/NISP audit and 5-band 2D-Sérsic Roman WFI residual photometry"
  data_inputs: "ESA Euclid DR1 TAP & SAS (mer_wide, morph_wide, phz_wide, spe_wide, EUC_SIR_W-COMBSPEC_102017310); STScI Roman WFI Commissioning P1061 L3 coadds (054m53x62y59: F062, F106, F146, F158, F213)."
---

## Findings

**Independent red-team audit strengthens `Roman J033002.87-524347.3` as a Grade-A galaxy-scale strong-lens candidate while identifying a parent subtraction-config bug (`use_sersic_sub = False`) that requires refitting the SIE mass-to-light alignment.**

### 1. Euclid DR1 Independently Confirms a Pure Passive Elliptical Deflector
- Crossmatching `Roman J033002.87-524347.3` (`RA = 52.511946°, Dec = −52.729804°`) against ESA Euclid DR1 (`mer_wide`, `morph_wide`, `phz_wide`) uniquely matches **`object_id = -525119663527298132`** (`sep = 0.055"`):
  - **Morphology:** Pure de Vaucouleurs passive elliptical with **`sersic_sersic_vis_index = 4.50`**, `Re_VIS = 1.07"`, axis ratio `q = 0.625`, `concentration = 4.10`, **`has_spiral_arms_yes = 0.0`**, `bar_strong = 0.0`, `bar_weak = 0.0`.
  - **Photometry & Photo-z:** **`phz_median = 0.640`** (`phz_mode_1 = 0.641`, 70% interval `[0.59, 0.67]`), refining Legacy DR10 `z_phot = 0.601 ± 0.037` with a smooth passive SED (`VIS = 20.07`, `Y = 18.92`, `J = 18.55`, `H = 18.17` AB).

### 2. Clean 5-Band 2D-Sérsic Subtraction Recovers the West Counter-Image in All 5 Bands
- Fitting a clean 2D empirical-PSF-convolved Sérsic model independently in all 5 Roman WFI bands (`n = 3.35–3.87`, `Re = 0.79"–0.87"`, `q = 0.65–0.75`, `PA = 56.3°–57.2°`, masking the `0.50"–1.65"` arc annulus and SE companion) cleanly recovers the **West counter-image (`West_Upper_Knot` at `r = 0.86"`) in all 5 bands**, with achromatic colors matching the East arc and sitting **`1.47 mag` bluer than the elliptical host** (`Host_core_0p5 F062 − F158 = +2.26`, `Host_1p2 = +2.21`):

| Component | `F062` (mag, S/N) | `F106` (mag, S/N) | `F146` (mag, S/N) | `F158` (mag, S/N) | `F213` (mag, S/N) | `F062 − F158` |
| --- | :---: | :---: | :---: | :---: | :---: | ---: |
| **`East_Upper_Knot`** | `26.24` (`18.6σ`) | `25.90` (`9.3σ`) | `25.82` (`7.2σ`) | `25.65` (`7.0σ`) | `25.27` (`7.1σ`) | **`+0.59`** |
| **`West_Upper_Knot`** | **`26.12` (`10.9σ`)** | **`25.74` (`4.2σ`)** | **`25.46` (`4.2σ`)** | **`25.33` (`3.3σ`)** | **`25.11` (`4.6σ`)** | **`+0.79`** |
| **`East_Arc_Total`** | `24.67` (`29.4σ`) | `24.21` (`14.7σ`) | `24.19` (`11.8σ`) | `23.90` (`11.8σ`) | `23.60` (`12.5σ`) | **`+0.77`** |
| **`East_Lower_Knot`** | `25.85` (`28.5σ`) | `25.86` (`9.8σ`) | `25.93` (`6.8σ`) | `25.80` (`6.3σ`) | `25.55` (`5.4σ`) | **`+0.05`** |
| **`West_Lower_Knot`** | `26.24` (`11.8σ`) | `26.61` (`2.4σ`) | `27.35` (`1.0σ`) | `27.24` (`0.8σ`) | non-det (`−1.5σ`) | **`−1.00`** *(ultra-blue)* |
| **`SE_Companion` (`2.2"`)** | `24.91` (`67.4σ`) | `24.24` (`43.5σ`) | `24.29` (`30.8σ`) | `24.23` (`25.1σ`) | `24.35` (`16.3σ`) | `+0.68` |

- **Disfavoring a host ring:** Finding **two distinct color-matched opposite-side pairs** — a redder `Upper` pair (`F062 − F158 ≈ +0.59` vs `+0.79`) and an ultra-blue `Lower` pair (`+0.05` vs `−1.00`, both peaking strongly in `F062` at `28.5σ` and `11.8σ`) — around a `n_VIS = 4.50` passive elliptical strongly disfavors a uniform star-forming host ring and favors a multi-clump background source multiply imaged across the caustic.

### 3. Parent Pipeline Bug (`use_sersic_sub = False`) & SIE Refit Needed
- In the parent verification script, `Roman J033002.87-524347.3` was inadvertently run with **`use_sersic_sub = False`** (elliptical-median subtraction instead of 2D PSF-convolved Sérsic subtraction). Because the bright East arc biases the elliptical-isophote median upward at `r ≈ 0.8"–1.3"`, elliptical-median subtraction over-subtracted the West counter-image in the NIR (producing spurious negative fluxes of `−47.6` to `−123.1 nJy` in `F106–F213`) and drove an unphysical mass-to-light misalignment (**`ΔPA = 81.6°`**, `PA_lens = 154.9°` vs `PA_light = 56.5°`).
- **Action required:** Re-fit the empirical-PSF SIE + shear lens model directly on the clean 2D-Sérsic residual (or jointly fit deflector Sérsic + lensed source across all 5 bands) to recover a physical mass-to-light PA alignment and unbiased `θ_E` and `q_lens`.

### 4. Unconfirmed Euclid DR1 NISP `z ~ 1.59` Spectral Hint
- Euclid DR1 `spe_wide` lists a low-reliability rank-0 spectroscopic solution for `object_id = -525119663527298132` at **`spe_z = 1.5905 ± 0.0016`** (`spe_z_prob = 0.930`, **`spe_z_rel = 0.021`**; rank-1 `z = 1.4072`).
- Direct inspection of the 4-dither combined NISP 1D spectrum (`EUC_SIR_W-COMBSPEC_102017310_20250826T153733.151917Z.fits`, HDU `3767`) shows a `3.8–5.1σ` empirical feature near `17000–17006 Å` (`RGS000` `3.6σ`, `RGS180` `3.8–4.2σ`, consistent with `Hα` at `z = 1.5905`) but **zero supporting `[O III] 5008` (`0.6σ`), `Hβ` (`0.6σ`), or `[S II]` (`−2.3σ`)**. Given `spe_z_rel = 0.021` and slitless grism contamination risk from the bright host/nearby sources, this `z ~ 1.59` feature is recorded strictly as an **unconfirmed spectral hint** pending targeted slit/IFU spectroscopy.
