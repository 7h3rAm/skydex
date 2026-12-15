---
parent: gaia-dr4-apogee-nsc-and-cluster-ejecta
id: galactic-bar-and-cn-age-redteam-audit
title: "26-potential rotating-bar and [C/N]-age audit confirms 2 young/intermediate outbound giants and drops 1316474963047554432"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Re-integrating Track 2a giants across 26 rotating Galactic bar potentials confirms the ~29–30 Myr inner-Galaxy tracebacks of both outbound giants (with Gaia DR4 617423096651345152 genuinely ~1.0 Gyr old via [C/N]), while downgrading inbound 1316474963047554432."
evidence:
  - label: 26-potential bar grid (400 MC draws)
    value: "MW14+DehnenBar, strong Dehnen bars, 3D Long-Murali bars, and McM17+DehnenBar (Ω_b = 35–41 km/s/kpc): bar torque tightens r_min,100 by 0.02–0.12 kpc."
  - label: Brand-new young DR20 giant (617423096651345152)
    value: "Absent in APOGEE DR17; [C/N] = −0.509 ± 0.028 → ~1.01 Gyr (Spoo+22), ruling out a ~10 Gyr Splash/GSE origin; r_min,100 = 0.59–0.92 kpc (t = 29–30 Myr)."
  - label: Outbound giant 794811568170240896
    value: "[C/N] = −0.217 → ~4.52 Gyr; r_min,100 = 0.41–0.48 kpc in McM17+bar (0.67–0.79 kpc MW14+bar); R_cross(z=0) = 1.0–2.1 kpc (P<0.5 = 0% in MW14+bar)."
  - label: Downgraded 3rd star (1316474963047554432)
    value: "Dropped from primary NSC ejecta: unreported rv_amplitude_robust = 88.3 km/s (p_χ² = 1.16×10⁻¹¹), VARIABLE (0.997), APOGEE DR17 AFlag = 4, ~7.17 Gyr, inbound."
reproduce:
  command: "Inspect 26-potential rotating-bar orbit integrations (100 Myr & 500 Myr, 400 MC draws each), APOGEE DR20/DR17 [C/N] ages, and Gaia DR4 RVS variability flags in findings/followups/gaia-dr4-apogee-nsc-and-cluster-ejecta/code/galactic-bar-and-cn-age-redteam-audit/audit_summary.json."
  files:
    - path: "findings/followups/gaia-dr4-apogee-nsc-and-cluster-ejecta/code/galactic-bar-and-cn-age-redteam-audit/audit_summary.json"
      label: "Scrubbed 26-potential Galactic bar orbit grid, APOGEE DR20/DR17 [C/N] ages, and Gaia DR4 RVS variability audit"
  data_inputs: "ESA Gaia DR4 (gaia_source, all_source_rvs); SDSS-V DR20 APOGEE (aspcap_apogee_star); APOGEE DR17 via VizieR (III/286/catalog); galpy MWPotential2014, McMillan17, DehnenBarPotential, and SoftenedNeedleBarPotential."
---

## Findings

**Track 2a revision: rotating-bar torque preserves the `~29–30 Myr` inner-Galaxy tracebacks of both outbound super-solar giants (and reveals `Gaia DR4 617423096651345152` is genuinely `~1.0 Gyr` young and brand-new in SDSS-V DR20), while the third star `UCAC4 586-053381` (`1316474963047554432`) is dropped/downgraded due to unreported RV/photometric variability and inbound phase.**

### 1. Rotating Galactic Bar Re-Integration Across 26 Potentials (`Ω_b = 35–41 km/s/kpc`)
We re-integrated all three Track 2a super-solar APOGEE DR20 giants backwards for `100 Myr` and `500 Myr` (`400` full-covariance Monte Carlo draws per potential) across **26 potentials**: axisymmetric `MWPotential2014` and `McMillan17`, 14 `MW14 + DehnenBarPotential` models (`Ω_b = 35, 38, 41 km/s/kpc`, `A_f = 0.01–0.02`, `R_b = 3.5–4.5 kpc`, `φ_b = 25°–30°`), 4 strong Dehnen bars (`α = 0.015–0.025`), 4 massive 3D Long-Murali bars (`SoftenedNeedleBarPotential`, `M_bar = 1.0–1.5 × 10¹⁰ M_sun`, replacing the `MW14` bulge), and 2 `McMillan17 + DehnenBar` potentials (`Ω_b = 38 km/s/kpc`):

| Star (`Gaia DR4`) | `Axisym_MW14` `r_min,100` | `MW14 + Bar` (22 pots) `r_min,100` | `McM17 + Bar` `r_min,100` | `t_min` (Myr) | `R_cross(z=0)` (kpc, nom / MC) | `P(r_min < 0.5 kpc)` (`MW14+bar` / `McM17+bar`) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`794811568170240896`** (`UCAC4 626-045763`) | `0.786 kpc` | **`0.668–0.787 kpc`** | **`0.406–0.480 kpc`** | `28.0–28.8` | `1.00–1.34` / `1.41–1.66` | `0.0%` / `23.8%–35.8%` |
| **`617423096651345152`** *(DR20-new)* | `0.926 kpc` | **`0.821–0.924 kpc`** | **`0.588–0.648 kpc`** | `29.3–30.0` | `1.58–1.82` / `1.92–2.09` | `0.0%` / `0.0%` |
| **`1316474963047554432`** *(dropped)* | `7.041 kpc` | `7.041 kpc` *(inbound)* | `7.219 kpc` *(inbound)* | `0.0` | none (`<100 Myr`) | `0.0%` / `0.0%` |

- **Bar torque does not break the tracebacks:** Across all bar families and pattern speeds, bar torque slightly **tightens `r_min,100` by `0.02–0.12 kpc`** relative to the axisymmetric baseline rather than scattering the orbits outward.
- **Inner-bar / Nuclear Stellar Disk (NSD) degeneracy remains:** For both outbound giants, the most recent Galactic midplane crossing sits at **`R_cross(z=0) = 1.00–1.82 kpc`** nominal (`1.41–2.09 kpc` MC median), and **`P(r_min,100 < 0.5 kpc) = 0.0%`** across all 22 `MW14+bar` models (reaching `23.8%–35.8%` only for `794811568170240896` in `McM17+bar`). Thus an inner-bar / NSD dynamical kick remains an open alternative to strict `<0.1 kpc` Nuclear Star Cluster ejection.

### 2. APOGEE `[C/N]` Ages Rule Out an Old Splash/GSE Origin for `617423096651345152`
Using the Spoo et al. (2022) APOGEE evolved-giant `[C/N]`–age calibration (`log10(Age/yr) = 10.14 + 2.23 [C/N]`):
- **`Gaia DR4 617423096651345152`** (`sdss_id = 56015403`, `[Fe/H] = +0.212`, `[C/Fe] = −0.061`, `[N/Fe] = +0.448`): **absent from APOGEE DR17** (brand-new in SDSS-V DR20) with **`[C/N] = −0.509 ± 0.028` → `Age ≈ 1.01 Gyr`**. Being genuinely `~1 Gyr` old at `|Z| = 2.91 kpc` on an `e = 0.948` radial orbit decisively rules out a `~10 Gyr` Gaia-Sausage-Enceladus / Splash heating origin.
- **`Gaia DR4 794811568170240896`** (`UCAC4 626-045763`, `APOGEE DR17 AFlag = 0`, `N_vis = 2`, `[Fe/H] = +0.331`): **`[C/N] = −0.217 ± 0.019` → `Age ≈ 4.52 Gyr`** (intermediate-age inner-Galaxy giant).

### 3. Downgrade / Drop of Third Star `UCAC4 586-053381` (`1316474963047554432`)
We **drop `Gaia DR4 1316474963047554432`** from the primary NSC-ejecta candidate tier based on four red-team disqualifiers missed in the parent summary table:
1. **Unreported Gaia DR4 RVS variability:** `rv_amplitude_robust = 88.31 km/s`, `rv_chisq_pvalue = 1.16 × 10⁻¹¹` (`69` transits, `26` deblended, `rv_uwe = 10.43`, `rv_uwe_robust = 1.64`), contrasting sharply with `794811568170240896` (`p = 0.789`) and `617423096651345152` (`p = 0.709`).
2. **Photometric variability:** Flagged `VARIABLE` (`prob = 0.997`) in Gaia.
3. **APOGEE DR17 quality flag & older age:** Carries `APOGEE DR17 AFlag = 4` (`ASPCAP` warning bit) and `[C/N] = −0.128 ± 0.018` → **`Age ≈ 7.17 Gyr`**.
4. **Inbound orbital phase:** Currently falling inward (`r_min,100 = 7.04–7.22 kpc` at `t = 0 Myr`), requiring `>180–330 Myr` multi-passage backward integration where bar chaos degrades traceback fidelity.
