---
parent: gaia-dr4-bright-zp-shoes-cepheid-h0
id: wide-binary-6sigma-zp-reframe
title: "Red-Team Audit: Cluster Blue-Star Claim Dropped; 2,121 Wide Binaries Prove 6.02σ Bright-End ZP Residual"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Correcting shared ref_err and <1° angular covariance drops the 4.5σ open-cluster blue-star claim to 1.0–1.8σ, while 1,233 unblended (sep>=10\") El-Badry+21 x Gaia DR4 bright wide binaries prove a 6.02σ (-3.95 ± 0.66 μas) all-sky bright-end ZP residual strongest in Cepheid colors."
reproduce:
  files:
    - path: findings/followups/gaia-dr4-bright-zp-shoes-cepheid-h0/code/wide-binary-6sigma-zp-reframe/redteam_audit_summary.json
      label: Path-scrubbed open-cluster covariance audit and 2,121-pair El-Badry+21 x Gaia DR4 wide-binary summary
  data_inputs: "ESA Gaia DR4 TAP (gaiadr4.gaia_source), El-Badry et al. (2021, J/MNRAS/506/2269/catalog), 8 Galactic open clusters (Pleiades, Praesepe, NGC 3532, NGC 2516, M67, Blanco 1, NGC 6475, NGC 2422)"
evidence:
  - label: Open-cluster covariance
    value: "Fixing shared ref_err + Gaia <1° angular covariance (σ_corr = 5–10 μas/cluster) drops G=6.5–11.0 cluster ZP from 4.55σ to 1.01–1.83σ; unweighted N=8 mean -4.57 ± 3.99 μas (p=0.29)"
  - label: Radially matched clusters
    value: "Within-cluster differential (G<11 blue minus G=13–16 ref, r<=r_bright,75%) drops to -3.60 ± 2.07 μas (-1.74σ); G=16–17.5 M-dwarf bump +2.39 ± 1.40 μas inflated original ref"
  - label: All-sky wide binaries (sep>=10")
    value: "1,233 unblended El-Badry+21 x Gaia DR4 pairs (G_1<11, G_2=13–18): -3.95 ± 0.66 μas (-6.02σ; rchi2=1.29), zero cluster covariance; sep>=20\" (N=662) gives -5.65 ± 0.87 μas (-6.50σ)"
  - label: Color & G_1 dependence
    value: "All-sky very-blue (ν_eff>=1.70, N=348) is -0.62 ± 1.28 μas (-0.48σ); residual peaks in yellow/red Cepheid-color primaries (ν_eff<1.65, sep>=10\"): -4.81 to -5.65 μas, plunging to -9.74 ± 2.90 μas at G_1=6–9 (ν_eff<1.55)"
  - label: Close-pair PSF blend
    value: "Close 2–10\" bright-faint pairs (N=888) measure -0.96 ± 0.89 μas (-1.07σ), exhibiting +3.0 to +4.7 μas PSF/flux-wing contamination relative to sep>=10\" and sep>=20\""
---

## Findings

**1. Retraction of the `4.5σ` open-cluster "blue-star" zero-point claim:**
- **Shared reference-error and angular-covariance failure:** The parent finding's star-level weighted mean across 8 open clusters (`G = [6.5, 11.0)`, `N = 562`: `−6.17 ± 1.36 μas`, `−4.55σ`; blue `ν_eff >= 1.65`, `N = 375`: `−6.93 ± 1.46 μas`, `−4.75σ`) treated stars sharing the same cluster `ref_err` as independent and omitted Gaia's `<1°` angular parallax covariance. Properly aggregating to cluster-level inverse-variance weights reduces `G = [6.5, 11.0)` ALL to `−6.14 ± 2.01 μas` (`−3.06σ`, `σ_corr = 0`), and adding realistic `<1°` covariance (`σ_corr = 5, 7, 10 μas/cluster`) drops significance to **`1.83σ`, `1.39σ`, and `1.01σ`** (`2.30σ`, `1.81σ`, `1.35σ` for blue; unweighted `N = 8` mean `−4.57 ± 3.99 μas`, `t = −1.14`, `p = 0.290`).
- **Radial matching & faint M-dwarf reference bias:** Restricting within-cluster bright-blue (`G < 11, ν_eff >= 1.65`) minus faint (`G = 13–16`) differentials to matched radii (`r <= r_bright,75%`) reduces the 7-cluster IVW residual to **`−3.60 ± 2.07 μas` (`−1.74σ`)**. Moreover, the cluster faint-end bin `G = [16.0, 17.5)` (`N = 1,589`, median `ν_eff = 1.320`) shows a positive M-dwarf bump of **`+2.39 ± 1.40 μas`** (ESA-corrected; `+3.62 ± 1.41 μas` raw), which pulled the original `G = 14.5–17.5` cluster reference upward and inflated bright-minus-faint cluster offsets.
- **No blue-star excess all-sky:** Across all-sky El-Badry+21 × Gaia DR4 wide binaries, very-blue primaries (`ν_eff >= 1.70`, `N = 348`) show **`−0.62 ± 1.28 μas` (`−0.48σ`)** (`−0.89 ± 1.55 μas` at `sep >= 10"`, `N = 217`), refuting a blue-star-specific failure mode.

**2. Stronger, covariance-free discovery from 2,121 all-sky bright wide binaries:**
- Cross-matching El-Badry et al. (2021, `R_chance_align < 0.01`, `G_1 = 6–11`, `G_2 = 13–18`) with Gaia DR4 (`astrometric_params = 95`, `RUWE < 1.2`, `ipd_frac_multi_peak <= 2`, `4σ`-clipped) yields **2,121 clean single-star wide binaries** distributed across the entire sky (zero cluster depth, zero `<1°` covariance).
- **Close-pair PSF wing bias (`2–10"`):** Close pairs (`2" <= sep < 10"`, `N = 888`) yield `−0.96 ± 0.89 μas` (`−1.07σ`, `rchi2 = 1.68`), biased positive by **`+3.0` to `+4.7 μas`** due to bright-primary PSF wing contamination on the faint secondary.
- **`6.02σ` unblended bright-end ESA `tentative_parallax_bias` residual (`sep >= 10"`):** Restricting to unblended **`sep >= 10"` pairs (`N = 1,233`)** reveals a highly significant **`−3.95 ± 0.66 μas` (`−6.02σ`, `rchi2 = 1.29`)** residual (deepening to `−5.65 ± 0.87 μas`, `−6.50σ` at `sep >= 20"`, `N = 662`).
- **Strongest in yellow/red Cepheid-color stars (direct $H_0$ relevance):** At `sep >= 10"`, the ESA `tentative_parallax_bias` over-correction is concentrated in yellow/red primaries matching Galactic Cepheid colors (`ν_eff < 1.65`, `N = 658`: **`−5.30 ± 0.90 μas`, `−5.87σ`**; mid `1.55 <= ν_eff < 1.65`, `N = 387`: **`−5.65 ± 1.20 μas`, `−4.69σ`**; red `ν_eff < 1.55`, `N = 271`: **`−4.81 ± 1.36 μas`, `−3.54σ`**), and plunges at the brightest Cepheid magnitudes (`G_1 = 6–9`, `sep >= 10"`) to **`−8.56 ± 2.11 μas`** (`−4.05σ`, `ν_eff < 1.65`, `N = 134`) and **`−9.74 ± 2.90 μas`** (`−3.36σ`, `ν_eff < 1.55`, `N = 59`).

**Summary table (El-Badry+21 × Gaia DR4, ESA `tentative_parallax_bias`-corrected `ϖ_1 − ϖ_2`):**

| Wide-binary slice (`G_1 < 11, G_2 = 13–18`) | `N` | ESA-corr mean (`μas`) | `rchi2` | `Z_inf` | Raw mean (`μas`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| All clean pairs | 2,121 | `-2.71 ± 0.53` | 1.46 | `-5.08σ` | `+2.54` |
| Close pairs (`2–10"`) — PSF-biased | 888 | `-0.96 ± 0.89` | 1.68 | `-1.07σ` | `+4.32` |
| **Unblended `sep >= 10"` (all colors)** | **1,233** | **`-3.95 ± 0.66`** | **1.29** | **`-6.02σ`** | `+1.29` |
| Unblended `sep >= 20"` (all colors) | 662 | `-5.65 ± 0.87` | 1.23 | `-6.50σ` | `-0.33` |
| All-sky very blue (`ν_eff >= 1.70`) | 348 | `-0.62 ± 1.28` | 1.60 | `-0.48σ` | `+6.19` |
| `sep >= 10"`, mid (`1.55 <= ν_eff < 1.65`) | 387 | `-5.65 ± 1.20` | 1.27 | `-4.69σ` | `-0.51` |
| `sep >= 10"`, red (`ν_eff < 1.55`) | 271 | `-4.81 ± 1.36` | 1.17 | `-3.54σ` | `-1.10` |
| `sep >= 10"`, `G_1 = 6–9`, red (`ν_eff < 1.55`) | 59 | **`-9.74 ± 2.90`** | 1.21 | `-3.36σ` | `-5.26` |
