---
parent: lens-first-silent-lensed-grb-search
id: full54-allsky-extension
title: "Full-catalog extension to 54/54 massive-LRG sightlines (6,344 target-days, 1.17B bins): 0 silent echoes, 95% CL < 19.5% (3:1)"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: >-
  Scanned all 42 remaining massive-LRG sightlines (±60 d, 4,896 target-days), completing 54/54 (6,344 target-days,
  1.17B bins). Vetting 368 alerts + 14-det BGO autopsy of GRB 100816A (SAA plateau) leaves 0 silent echoes; 324
  injections tighten 95% CL to <19.5% (3:1) & <23.7% (5:1).

reproduce:
  command: "bash findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/run_all.sh"
  files:
    - path: findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/verify_full54_limits.py
      label: Standalone stdlib verifier for all 54 targets, 6,344 target-days, 1.166B bins, 324 injection trials, and combined 95% CL limits
    - path: findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/phase2_42target_summary.csv
      label: Per-target exposure, alert counts, and injection recovery flags for all 42 newly scanned massive-LRG sightlines
    - path: findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/full42_forensic_vet_summary.csv
      label: Machine-readable 12-detector + 3-band + free-stretch forensic vet table for all 368 Phase-2 candidates
    - path: findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/phase2_calibration_bundle.json
      label: Complete 252-trial Phase-2 + combined 324-trial real-data injection calibration bundle
    - path: findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/run_all.sh
      label: Reproducible stdlib verification entrypoint
  data_inputs: >-
    Public NASA HEASARC AWS S3 continuous daily Fermi-GBM POSHIST and tetrahedral CTIME PHA streams (n1, n4, n7, na;
    3,226 valid unique spacecraft-days = 4,896 target-days) plus full 12-NaI and 2-BGO CTIME streams for 368 forensically
    vetted alerts and raw Swift-BAT 64 ms 4-band rate files (*brtms.lc.gz) for 26 Fermi-occulted sightlines.

images:
  figure: findings/followups/lens-first-silent-lensed-grb-search/assets/full54-allsky-extension/fig_full54_extension.webp
  figure_caption: >-
    (A) Combined 54-sightline (324 real-data injection trials, 6,344 target-days, 1.166 billion live bins) 95% CL
    silent-echo upper limit curve compared against Phase 1 (12 targets, 72 trials), tightening the hidden echo bound
    to < 19.5% (3:1), < 23.7% (5:1), and < 51.9% (10:1). (B) Full 14-detector (12 NaI + 2 BGO) forensic autopsy of
    the sole automated survivor (GRB 100816A on 2010-07-29 01:42:09 UTC), revealing an isotropic >300 keV particle
    excess across backside detectors (n2 at 114°: +4.61σ, na at 107°: +4.29σ) and both BGOs (b0: +4.92σ, b1: +4.65σ)
    at the South Atlantic Anomaly boundary (lon = 329.4°).

evidence:
  - label: Full-catalog completion
    value: "54 / 54 template-bearing massive-LRG sightlines scanned (±60 d; 100% of non-control catalog; GRB 120701A lacks BAT/GBM rate data)"
  - label: Combined continuous exposure
    value: "6,344 spacecraft target-days (1,448 Phase-1 + 4,896 Phase-2) · 3,453.65 clean live-days · 1,165,606,875 live 0.256 s bins (50–300 keV)"
  - label: 4-tet full-sky validation
    value: "Tetrahedral detector set (n1, n4, n7, na) achieves 100.0% unocculted sky coverage and blindly recovers positive control GRB 251214B (SNR = 8.97, r₂₅₆ = 0.512, live = 0.450)"
  - label: Forensic vetting & BGO autopsy
    value: "819 Phase-2 pre-filter hits → 368 vetted across all 12 NaI detectors + 3 bands + stretch; sole automated pass (GRB 100816A @ 2010-07-29) falsified by 14-det BGO autopsy (b0 +4.92σ, b1 +4.65σ, backside n2 +4.61σ >300 keV, SAA plateau)"
  - label: 324-trial real-data calibration
    value: "Empirical BAT→GBM 1-det scale 8.765 × 10⁸ cnts/(erg cm⁻²); combined N_eff = 15.35 (3:1), 12.62 (5:1), 5.77 (10:1), 2.26 (15:1–20:1), 1.78 (30:1)"
  - label: Tightened 95% CL limits
    value: "f_echo(≤3:1, |Δt| ≤ 60 d) < 19.5% · f_echo(≤5:1) < 23.7% · f_echo(≤10:1) < 51.9% (0 novel silent echoes)"
---

## Findings

To complete the all-sky massive-LRG sightline catalog published in [lens-first-silent-lensed-grb-search](/lens-first-silent-lensed-grb-search), we built `50–300 keV` templates for all **42 remaining template-bearing sightlines** (`16` *Fermi*-GBM + `26` *Swift*-BAT-only; the sole omitted catalog entry `GRB 120701A` was a ground-discovered burst with no public BAT `*brtms` or matching GBM rate telemetry), including high-redshift and sub-arcsecond sightlines such as `GRB 081028A` (`z = 3.038, sep = 0.30″`), `GRB 160804A` (`z = 0.736, sep = 0.59″`), `GRB 151111A` (`z = 3.50`), `GRB 080905B` (`z = 2.374, W1 = 15.10`), `GRB 131030A` (`z = 1.293`, BAT `SNR = 363.7`), `GRB 200131A` (BAT `SNR = 560.9`), and `GRB 110709B` (`SNR = 132.0`).

### 1. Date-Deduplicated 4-Detector Tetrahedral Sweep (`4,896` New Target-Days)

Using a date-first multi-target streaming engine over the full-sky tetrahedral detector quartet (`n1, n4, n7, na` — `100.0%` unocculted sky coverage, verified to blindly recover positive control `GRB 251214B` at `SNR = 8.97, r₂₅₆ = 0.512, live = 0.450`), we scanned `[-60 d, +60 d]` around all `42` remaining sightlines (`3,226` valid unique spacecraft-days out of `3,281` targeted, yielding `4,896` target-days and `2,591.38` clean live-days at `52.9%` mean live fraction). Combined with the `12` Phase-1 targets (`1,448` target-days, `862.27` live-days), our continuous `50–300 keV` search now spans:

- **`54 / 54` (`100%`)** template-bearing massive-LRG sightlines across `±60 d`,
- **`6,344` spacecraft target-days** (`17.4` target-years),
- **`3,453.65` clean live-days** (`9.46` live-years), and
- **`1,165,606,875` (`1.166 billion`)** live `0.256 s` matched-filter bins.

### 2. Full 12-Detector Vetting (`368` Alerts) & 14-Detector BGO Autopsy of Sole Automated Survivor

The Phase-2 sweep logged `819` raw 4-detector pre-filter hits (`SNR ≥ 5.0, r₂₅₆ ≥ 0.42`). Every broad on-sky or bright alert (`368` unique candidates) was audited across **all 12 NaI detectors**, 3 energy bands (`12–50`, `50–300`, `>300 keV`), free time-stretch `s`, and the `fermigtrig` catalog:

- **`367 / 368` alerts failed immediately** as cataloged solar flares (e.g., `GRB 241010A` on `2024-08-15` matched `SFLARE24081591` `8.0°` away with `soft_snr = 704, HR = 0.04`), unrelated off-axis GRBs (`sep = 25°–140°`), or background fluctuations that vanished across all 12 detectors.
- **Sole automated gate survivor — `GRB 100816A` (`2010-07-29 01:42:09.548 UTC`, `Δt = -17.955 d`, `12-det SNR = 8.21, χ²/11 = 1.98, r₂₅₆ = 0.531`):** A dedicated **14-detector (12 NaI + 2 BGO) forensic autopsy** cleanly falsified it as a **South Atlantic Anomaly (SAA) edge particle plateau**:
  1. Fermi was at `lat = +0.6°, lon = 329.4° (−30.6° W)` with `in_saa_window = True` (just outside the onboard SAA boundary flag).
  2. **All 14 detectors lit up isotropically above `300 keV`**, including both BGO particle monitors (`b0 = +4.92σ`, `b1 = +4.65σ`) and deep backside NaI detectors facing away from `GRB 100816A` (`n2` at `114.2°`: `+4.61σ`, `na` at `106.7°`: `+4.29σ`).
  3. The `±15 s` context lightcurve shows a flat, `>35 s` elevated particle plateau rather than a `6.1 s` GRB pulse.

**Result:** **`0` surviving novel silent lensed-GRB echoes** across all `54 / 54` massive-LRG sightlines.

### 3. Combined 324-Trial Real-Data Calibration & Tightened 95% CL Limits

Calibrating all `42` Phase-2 targets via **`252` real-data 4-tet Poisson injections** (`6` flux ratios `3:1–30:1` per target, using the empirically measured joint Swift+GBM scale `8.765 × 10⁸ cnts / (erg cm⁻²)` for BAT-only templates) and combining with the `72` Phase-1 trials (`324` total real-data trials):

| Flux Dimming `μ₁/μ₂` | Phase-1 `N_eff` (`12` targets) | Phase-2 Rec (`42` targets) | Phase-2 `N_eff` | Combined `N_eff` (`54` targets) | Combined 95% CL `f_echo` (`|Δt| ≤ 60 d`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`3:1`** | `6.55` | `16 / 42` (`38.1%`) | `8.80` | **`15.35`** | **`< 19.5%`** *(was `< 45.7%`)* |
| **`5:1`** | `6.55` | `11 / 42` (`26.2%`) | `6.07` | **`12.62`** | **`< 23.7%`** *(was `< 45.7%`)* |
| **`10:1`** | `4.17` | `3 / 42` (`7.1%`) | `1.60` | **`5.77`** | **`< 51.9%`** *(was `< 71.9%`)* |
| **`15:1`** | `1.19` | `2 / 42` (`4.8%`) | `1.07` | **`2.26`** | `—` *(individual bright bursts)* |
| **`20:1`** | `1.19` | `2 / 42` (`4.8%`) | `1.07` | **`2.26`** | `—` *(individual bright bursts)* |
| **`30:1`** | `1.19` | `1 / 42` (`2.4%`) | `0.58` | **`1.78`** | `—` *(individual bright bursts)* |

*(Note: Phase-2 per-target efficiency is lower than Phase 1 because Phase 1 intentionally targeted the 12 brightest/highest-SNR sightlines (`SNR = 72–422`), whereas Phase 2 completes the remaining 42 sightlines down to `SNR = 7.5–87` using 4 tetrahedral detectors. Bright Phase-2 sightlines such as `GRB 200131A`, `GRB 131030A`, `GRB 110709B`, `GRB 100816A`, `GRB 130528A`, and `GRB 240511A` remain strongly sensitive to `5:1–15:1` silent echoes.)*

### Reproduce

```bash
bash findings/followups/lens-first-silent-lensed-grb-search/code/full54-allsky-extension/run_all.sh
```
