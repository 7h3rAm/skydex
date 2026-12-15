---
parent: gaia-dr4-accreted-halo-planet-audit
id: exofop-live-status-and-rvoi00044-tess
title: "Live ExoFOP audit updates TOI-5962.01 priority (retired FP/NEB 2026-09-29) and verifies Gaia-RVOI-00044 RVs/TESS"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Live ExoFOP-TESS checks confirm TOI-6342.01 and TOI-6235.01 remain active APCs, but TOI-5962.01 was already retired as TFOP FP/NEB on 2026-09-29. Independent 55-RV Gaia DR4 and 4-sector TESS-SPOC audits verify Gaia-RVOI-00044's 2.9513 d SB1 signal and rule out transits."
evidence:
  - label: Live ExoFOP-TESS status (2026-12-15)
    value: "TOI-6342.01 (APC, mod 2025-12-21) & TOI-6235.01 (APC, mod 2025-07-31) remain active; TOI-5962.01 retired 2026-09-29 as TFOPWG = FP (TESS Disp = EB: FP/NEB)."
  - label: Gaia-RVOI-00044 raw 55-RV audit
    value: "P = 2.951325 d (FAP = 2.56×10⁻⁷, 0/500 shuffles), OLS F = 17.09 (p = 1.98×10⁻⁶), K = 1.854 ± 0.422 km/s; ~1.9× inflated RVS errors explain rv_chisq_pvalue = 0.981."
  - label: 4-sector TESS-SPOC photometry
    value: "TIC 68016328 (S16, S23, S50, S77; N = 7,359) rules out transits (< 221 ppm) and strong ellipsoidal modulation (A2 = 20 ± 15 ppm, A1 = 41 ± 15 ppm)."
  - label: Stellar radius & evolutionary tension
    value: "Gaia DR4 FLAME fits a single 12.2 Gyr MSTO star (R = 1.32 R_sun, logg = 4.08, Teff = 6584 K) in mild tension with SDSS ASPCAP (Teff = 6020 K, logg = 4.32)."
reproduce:
  command: "Inspect live ExoFOP-TESS TOI rows (8,183 TOIs queried 2026-12-15) and Gaia-RVOI-00044 epoch-RV/TESS-SPOC audit summary in findings/followups/gaia-dr4-accreted-halo-planet-audit/code/exofop-live-status-and-rvoi00044-tess/exofop_check.json."
  files:
    - path: "findings/followups/gaia-dr4-accreted-halo-planet-audit/code/exofop-live-status-and-rvoi00044-tess/exofop_check.json"
      label: "Live 2026-12-15 ExoFOP-TESS status snapshot and Gaia-RVOI-00044 RV/TESS/FLAME audit summary"
  data_inputs: "ExoFOP-TESS live TOI table (2026-12-15, 8,183 rows); ESA Gaia DR4 DataLink EPOCH_PARAMETERS_RVS_SINGLE & FLAME (Gaia DR4 1488224554820860288); MAST TESS-SPOC (TIC 68016328, S16, S23, S50, S77); SDSS-V DR20 ASPCAP."
---

## Findings

**Priority correction for `TOI-5962.01` plus independent epoch-RV and 4-sector TESS-SPOC verification of `Gaia-RVOI-00044`.**

### 1. Live ExoFOP-TESS Audit (2026-12-15): `TOI-5962.01` Already Retired as `FP/NEB`
Querying the live ExoFOP-TESS TOI catalog (`8,183` rows on `2026-12-15`) clarifies novelty and disposition status across the three parent TOI refutations:

| TOI | TIC ID | TESS Disp | TFOPWG Disp | Date Modified | ExoFOP Comment / Audit Implication |
| --- | ---: | :---: | :---: | :---: | --- |
| **`TOI-6342.01`** | `184739529` | `PC` | **`APC`** | `2025-12-21` | **Active candidate** — ready for TFOPWG `FP/EB` update from our Gaia DR4 primary/secondary eclipses, SB1 RVs, and `835 d` outer orbit. |
| **`TOI-6235.01`** | `150902766` | `PC` | **`APC`** | `2025-07-31` | **Active candidate** — ready for TFOPWG `FP/EB` update from our 34-RV Gaia DR4 phase-locked SB1 (`K = 33.74 km/s`, `0.340 M_sun`). |
| **`TOI-5962.01`** (`Ross 236`) | `239541449` | **`EB`** | **`FP`** | **`2026-09-29`** | **Already retired** (*"Two stars in pixel; retired as TFOP FP/NEB"*). **Correction:** our Gaia DR4 `+125.2 mmag` eclipse on the bound `1.705"` companion B (`Gaia DR4 1887706884726268928`) is an **independent epoch-photometry confirmation** identifying the exact eclipsing host within the existing TFOP `FP/NEB` retirement rather than a new ExoFOP refutation. |

### 2. Independent Verification of `Gaia-RVOI-00044` (`Gaia DR4 1488224554820860288`, `TYC 3039-527-1`, `TIC 68016328`)
- **Raw Gaia DR4 `EPOCH_PARAMETERS_RVS_SINGLE` audit (`55` clean RVs):** Removing the single catastrophic velocity outlier (`−935.7 km/s`) from the 56 raw transits leaves **`55` clean RVs spanning `5.3 yr` (`654` orbital cycles)** that independently recover **`P = 2.951325 d`** (`FAP = 2.56 × 10⁻⁷`, **`0/500` empirical shuffles**), with an OLS sinusoidal `F`-test of **`F = 17.09` (`p = 1.98 × 10⁻⁶`)** and **`K = 1.854 ± 0.422 km/s`**.
- **Resolution of `rv_chisq_pvalue = 0.981`:** The benign single-star catalog `rv_chisq_pvalue = 0.981` does not contradict the orbit — per-transit Gaia DR4 RVS formal uncertainties are overestimated by **`~1.9×`** relative to the empirical post-fit scatter, suppressing `χ²` while leaving the phase-coherent `654`-cycle sinusoidal signal highly significant.
- **4-sector TESS-SPOC photometry (`S16, S23, S50, S77`, `N = 7,359`):** Phase-folding at `P = 2.951325 d` rules out transits to **`< 221 ppm`** and detects no strong stellar-binary ellipsoidal modulation (**`A2 = 20 ± 15 ppm`**, **`A1 = 41 ± 15 ppm`**), leaving a non-transiting brown dwarf / massive planet or near-face-on low-mass stellar binary.
- **MSTO radius & `Teff` tension:** Gaia DR4 `FLAME` models the star's `−0.75 mag` CMD offset naturally as a single **`12.2 Gyr` main-sequence turnoff star (`R = 1.32 R_sun`, `log g = 4.08`, `T_eff = 6584 K`)**, whereas SDSS-V ASPCAP (`T_eff = 6020 K`, `log g = 4.32`, `[Fe/H] = −2.486`, `[Al/Fe] = −0.185`) prefers a cooler, higher-gravity dwarf. High-resolution optical spectroscopy (`v sin i`, SB2 check, and precision RVs) remains essential to settle inclination and evolutionary state.
