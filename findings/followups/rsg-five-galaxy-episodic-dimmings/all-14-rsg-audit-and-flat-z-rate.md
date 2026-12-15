---
parent: rsg-five-galaxy-episodic-dimmings
id: all-14-rsg-audit-and-flat-z-rate
title: "Full 14-star RSG periodicity sweep: 4 rock-solid Magellanic Great Dimmings survive, 6 periodic SR|Ms retracted, Z-trend null"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Auditing all 14 RSGs confirms 14/14 luminous O-rich RSGs, retains 4 rock-solid Magellanic Great Dimmings ([W60] A80, PMMR 116, SV* HV 1004, PMMR 83), retracts 6/14 periodic SR|Ms and all 4 mode switches, and shows the 5-galaxy rising Z-rate disappears (p = 0.56-1.00)."
reproduce:
  command: "Inspect full 14-star forensic scorecard and recalibrated 112-candidate 5-galaxy SME rates in push5_rsg_all14_audit.json and push5_rsg_clean_scorecard.csv"
  files:
    - path: findings/followups/rsg-five-galaxy-episodic-dimmings/code/all-14-rsg-audit-and-flat-z-rate/push5_rsg_all14_audit.json
      label: Complete 14-star forensic periodicity/luminosity/LPV audit and recalibrated 5-galaxy Fisher/Poisson metallicity tests
    - path: findings/followups/rsg-five-galaxy-episodic-dimmings/code/all-14-rsg-audit-and-flat-z-rate/push5_rsg_clean_scorecard.csv
      label: Machine-readable 14-row post-audit scorecard with M_Ks, log L, Gaia LS power, LPV flags, and final verdicts
  data_inputs: "Gaia DR4 EPOCH_PHOTOMETRY, gaia_source, vari_long_period_variable; ZTF DR24 live light curves; 2MASS; NEOWISE-R; VSX; ASAS-SN; SIMBAD."
evidence:
  - label: RSG luminosity & blending
    value: "14/14 confirmed luminous O-rich RSGs (log L = 4.78-5.26, 0 C-stars, 0 bright <5\" blends)"
  - label: Post-audit catalog_14 breakdown
    value: "4 CONFIRMED_SME_CAND | 4 CAVEAT_SRC_LPV | 6 RETRACT_PERIODIC_OR_AGB | 0/4 mode switches"
  - label: 4 rock-solid flagships
    value: "[W60] A80 (LMC), PMMR 116 (SMC, ΔW2=+0.42), SV* HV 1004 (LMC), PMMR 83 (SMC)"
  - label: Recalibrated Z-rate trend
    value: "SMC->LMC 1.09x (p=1.00) | M33->M31 ZTF 1 vs 1 (p=1.00) -> rising Z-trend retracted; firm SMC floor"
---

## Findings
- **Luminosity, membership, blending, and O-rich purity (14/14 PASS):** Every star in `catalog_14.csv` is a genuine luminous O-rich RSG/YHG (`M_Ks = −10.00` to `−11.14`, `log(L/L_sun) = 4.78–5.26`; `0` AGB stars `< 4.5`, `0` foreground M-dwarfs, `0` carbon stars, and `0` `< 5"` Gaia DR4 neighbors with `flux_ratio > 0.05`).
- **Per-star periodicity / repeating-minima audit (`catalog_14.csv`):**
  - **`CONFIRMED_SME_CAND` (4 / 14):**
    1. **`[W60] A80` (LMC, `log L = 4.87`):** Isolated `1.12 mag` dip (`MJD 57218`) + 3.5 yr flat (`Gaia LS pow = 0.198, FAP = 0.28`), ASAS-SN `Type = L`.
    2. **`PMMR 116` (SMC, `G4-K1Ia`, `log L = 5.22`):** 4 yr flat → `400 d` `0.93 mag` Great Dimming (`13` visits) + **unsaturated** NEOWISE `ΔW2 = +0.42` (`RW Cep` analog; `LS pow = 0.358`).
    3. **`SV* HV 1004` (LMC, `log L = 5.18`):** 4 yr flat → sharp `0.90 mag` 2019 plunge (`8` visits, `ΔTiO = +0.031`; post-2019 recovery check recommended given historical ASAS-3 SRC range).
    4. **`PMMR 83` (SMC, `log L = 4.78`):** 5.5 yr razor-flat + clean `[W60] B90`-like `0.40 mag` dip (`MJD 58107`, `LS pow = 0.238`; mode-switch claim retracted, `pre permFAP = 0.334`).
  - **`CAVEAT_SRC_LPV` (4 / 14):** `SP77 44-13` (2016 dip real, `ASAS-SN L`, mode switch retracted), `SV* HV 2228` (`0.81 mag` dip superposed on `445 d` SRC), `[W60] C2` (3 `~560 d` troughs then 2 yr bright, `RUWE = 1.74`), `SV* HV 832` (2 equal dips `1,465 d` apart = LSP; mode switch retracted).
  - **`RETRACT_PERIODIC_OR_AGB` (6 / 14):** `IRAS 12552-6300` (MW; 3 repeating dips `dt = 741, 668 d`, `LS pow = 0.564`, NEOWISE `W2 = 0.6` saturated → dust echo fake), `2MASS J00404780+4109363` (M31; VSX `SR|M P = 721.3 d`, `Gaia LS = 0.769`, repeating minima), `SV* HV 5848` (LMC; 5 repeating `440 d` dips, `LS = 0.626`), `SV* HV 5845` (LMC; 4 repeating `560 d` dips, `LS = 0.690`), `SV* HV 990` (LMC; smooth `820 d` pulsator, `LS = 0.858`), and `2MASS J01341671+3045183` (M33; live ZTF DR24 reveals **6 repeating `r = 19.16–19.31` dips** across 2014–2022, `ZTF P = 418 d, FAP = 4.0e-4`).
  - **All 4 / 4 MacLeod+23 mode-switch claims retracted** (`SP77 44-13`, `IRAS 12552-6300`, `SV* HV 832`, `PMMR 83`).
- **Recalibrated 5-galaxy metallicity SME rate trend (NULL — rising trend retracted):** Re-auditing all `112` original automated Tier-1 candidates with the exact same periodicity/VSX/repeating-minima filter removes `9/11` automated ZTF M33/M31 events and collapses every rising-$Z$ signal to statistical noise:
  - **SMC → LMC (Gaia Deep `≥ 0.50 mag`, clean):** `5/706.3` (`7.08 × 10⁻³ /yr`) → `19/2455.9` (`7.74 × 10⁻³ /yr`), ratio **`1.09×`**, **Fisher `p_2s = 1.000`** (`B90 ≥ 0.35`: `9.91 → 13.03 × 10⁻³ /yr`, `1.32×`, `p_2s = 0.558`).
  - **M33 → M31 (ZTF `≥ 0.60 mag`, clean):** `1/3915.3` (`0.26 × 10⁻³`) → `1/1994.2` (`0.50 × 10⁻³`), **Fisher `p_2s = 1.000`** (pure 1-vs-1 noise).
  - **What survives robustly:** A **firm, non-zero low-metallicity SMC (`0.2 Z_sun`) Great Dimming floor** (`7.1–9.9 × 10⁻³ RSG⁻¹ yr⁻¹` in Gaia DR4, statistically indistinguishable from LMC), anchored by clean SMC discoveries `PMMR 116` and `PMMR 83`.
