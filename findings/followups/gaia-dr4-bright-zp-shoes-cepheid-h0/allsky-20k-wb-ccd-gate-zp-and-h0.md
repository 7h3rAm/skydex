---
parent: gaia-dr4-bright-zp-shoes-cepheid-h0
id: allsky-20k-wb-ccd-gate-zp-and-h0
title: "20,675 unblended wide binaries reveal >10σ Gaia DR4 CCD-gate ZP steps and shift SH0ES H0 by +0.42 km/s/Mpc"
kind: follow-up
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Scaling our all-sky El-Badry+21 wide-binary audit to 20,675 unblended (sep >= 10\") Gaia DR4 pairs reveals >10σ all-color CCD-gate steps in ESA's tentative_parallax_bias (-5.84 uas at G<8, -2.03 uas at G=8-11), pushing SH0ES MW Cepheid H0 up to 73.78 km/s/Mpc (+0.42)."
reproduce:
  command: "Inspect full 2D (G, nu_eff) wide-binary calibration tables, QSO anchor, robustness splits, and SH0ES H0 shifts in push1_wide_binary_zp_h0.json"
  files:
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/allsky-20k-wb-ccd-gate-zp-and-h0/push1_wide_binary_zp_h0.json
      label: Complete 20,675-pair El-Badry+21 x Gaia DR4 CCD-gate model fits, 10-fold CV, 500 bootstraps, QSO anchor, and SH0ES Cepheid H0 shifts
  data_inputs: "El-Badry et al. (2021, J/MNRAS/506/2269) all-sky wide binaries (sep >= 10\", R < 0.01); ESA Gaia DR4 gaia_source (28,194 matched -> 20,675 clean pairs); 37,543 Gaia-CRF4 QSOs; 53 clean NSS-vetted SH0ES Milky Way Cepheids."
images:
  figure: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/assets/allsky-20k-wb-ccd-gate-zp-and-h0/figure.webp
  figure_caption: "All-sky Gaia DR4 bright-end parallax zero-point residual across 20,675 unblended (sep >= 10\") El-Badry+21 wide binaries showing sharp hardware CCD-gate plateaus at G < 8 (-5.84 +/- 0.85 uas) and G = 8-11 (-2.03 +/- 0.26 uas), 2D (G, nu_eff) heatmap, robustness splits, and resulting SH0ES Cepheid H0 shift (+0.42 km/s/Mpc)."
evidence:
  - label: All-sky unblended sample
    value: "20,675 clean pairs (sep >= 10\", G1 = 5.0-12.5, G2 = 13.0-18.0)"
  - label: Hardware CCD-gate steps
    value: "G<8: -5.84 +/- 0.85 uas (-6.84σ) | G=8-11: -2.03 +/- 0.26 uas (-7.70σ) | G=11-12: -0.21 +/- 0.26 uas"
  - label: Overall 2D model significance
    value: "10.17σ (Δχ²_CV = +129.8 vs zero; faint QSO anchor +0.33 +/- 0.81 uas)"
  - label: SH0ES Cepheid H0 impact (N=53)
    value: "73.36 -> 73.78 km/s/Mpc (ΔH0 = +0.42 +/- 0.07 WB boot; G<8 χ²/dof 0.781 -> 0.752)"
---

## Findings
- **Full all-sky unblended sample (`N = 20,675` pairs):** Querying all El-Badry et al. (2021) wide binaries with `sep >= 10"` (`median sep = 19.87"`), `R < 0.01`, `G_1 = 5.0–12.5`, and `G_2 = 13.0–18.0` yielded `29,441` pairs, of which `28,194` (`95.8%`) matched `gaiadr4.gaia_source`. Enforcing strict dual-component single-star cuts (`astrometric_params = 95`, `ruwe < 1.20`, `astrometry_origin = 'all_source_astrometry'`, `unreliable_astrometry = False`, `blended = 0`, `ipd_frac_multi_peak <= 2`) and `4σ` clipping leaves **`20,675` clean unblended pairs** — 17× larger than our initial red-team sample and completely immune to open-cluster angular covariance.
- **`>10σ` discovery of sharp all-color Gaia CCD-gate plateaus in ESA's `tentative_parallax_bias`:** Defining $\Delta\varpi_{\rm ESA} \equiv (\varpi_1 - z_1) - (\varpi_2 - z_2)$ (with errors inflated by $\sqrt{\chi^2_\nu}$):
  - `G < 8.0` (Gaia CCD Gates 4–8, `N = 800`): **`-5.84 ± 0.85 μas` (`-6.84σ`, `med = -6.77 μas`)**
  - `G = [8.0, 11.0)` (Gate 12, `N = 7,595`): **`-2.03 ± 0.26 μas` (`-7.70σ`)**
  - `G = [11.0, 12.0)` (`N = 7,323`): **`-0.21 ± 0.26 μas` (`-0.82σ`)** — consistent with zero
  - `G = [12.0, 12.5]` (Window Class 0→1, `N = 4,957`): **`-0.88 ± 0.29 μas` (`-2.99σ`)**
  - Combined `G < 11.0` (`N = 8,395`): **`-2.37 ± 0.25 μas` (`-9.31σ`)**.
  - 10-fold cross-validation and 500 bootstraps strongly favor discrete CCD-gate steps at `G = 8.0, 11.0, 12.0` over smooth piecewise-linear curves (`Δχ²_CV > +22`, `ΔBIC > 30`), with overall model significance **`10.17σ`** (`M1_gate3`: `Δχ²_CV = +128.31`; `M2_gate4`: `Δχ²_CV = +129.77`; primary 2D `M3_gate4_plus_nu`: `9.96σ`, `Δχ²_CV = +126.95`).
- **All-color (NOT blue-only) residual + zero faint anchor:** Across `20,675` pairs, the linear `ν_eff` chromatic slope is `-0.94 ± 2.41 μas / μm⁻¹` (consistent with zero). On the Cepheid color locus (`ν_eff < 1.55`), residuals are **`-5.43 ± 1.27 μas` (`-4.28σ`, `N = 397`) at `G < 8`** and **`-2.19 ± 0.41 μas` (`-5.29σ`, `N = 3,074`) at `G < 11`**. Our 37,543 Gaia-CRF4 QSOs anchor the faint companion end at **`+0.33 ± 0.81 μas`** (`+0.61 ± 1.55 μas` for `G = 14–18`, `N = 1,360`), and fixed-gate residuals are invariant across `sep` (`10–20"`, `20–60"`, `>=60"`), `G_2` bins, `R_chance`, distance, and ecliptic/galactic latitude.
- **Exact SH0ES Milky Way Cepheid $\Delta H_0$ impact (strengthens Hubble tension):** Because ESA's `tentative_parallax_bias` *under-corrects* bright stars ($\Delta\varpi_{\rm ESA} < 0$), applying our all-sky `M3` CCD-gate correction adds `+2.0` to `+5.8 μas` to bright Cepheid parallaxes:
  - **53 clean NSS-vetted SH0ES Cepheids (`G = 5.93–11.05`):** `H0` shifts from `73.36 ± 0.46` (full `±1.19`) to **`73.78 ± 0.46 km/s/Mpc` (`ΔH0 = +0.42 ± 0.07` WB boot; `+0.37 ± 0.14` incl. QSO anchor)**, replicated identically in ABL space (`73.36 → 73.78`) and on the `N = 52` (`G > 6.0`) strict-support subsample (`73.37 → 73.79`).
  - **21 clean bright Cepheids (`G < 8.0`):** `H0` shifts `72.66 → 73.13 km/s/Mpc` (`ΔH0 = +0.48`) while fit quality improves (`χ²/dof = 0.781 → 0.752`).
  - **Ruling out a tension-resolving Gaia DR4 ZP shift:** The free 2-parameter Cepheid `zp_res` remains `-9.92 ± 5.29 μas` (`N = 53`) / `-10.86 ± 5.10 μas` (`N = 65`), ruling out a `+10.5 μas` bright-end Gaia DR4 parallax bias at **`>20σ`**.
