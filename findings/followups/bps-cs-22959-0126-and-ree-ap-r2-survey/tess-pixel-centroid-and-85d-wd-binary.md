---
parent: bps-cs-22959-0126-and-ree-ap-r2-survey
id: tess-pixel-centroid-and-85d-wd-binary
title: "TESS pixel maps confirm BPS CS 22959-0126's roAp pulsation, retract P_rot, and confirm an 85.1 d WD binary"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "TESS FFI pixel Fourier maps lock the 11.148-min roAp pulsation onto BPS CS 22959-0126 (1.7\"–4.4\") while retracting P_rot ≈ 13.5–15.5 d as lunar scattered light. Independent Gaia DR4 epoch astrometry confirms a circular 85.11 d white-dwarf binary (M2_min = 0.651 Msun)."
evidence:
  - label: TESS pixel-level attribution
    value: "200-s TESScut Fourier centroids in S67, S93, S94 lock 129.1738 d⁻¹ onto target (1.71\", 2.11\", 4.43\" vs WCS; nearest 9.4\" star is 377× fainter)."
  - label: Retracted rotation period
    value: "Parent P_rot ≈ 13.5–15.5 d claim retracted: background pixels peak at 15.20–15.53 d (TESS 13.7-d lunar scattered light)."
  - label: Exact Gaia DR4 ID & parallax
    value: "Fixes int64 JSON rounding (6438147116190958592 → 6438147116190958720); DR4 orbital parallax 0.7414 ± 0.0109 mas gives d = 1,349 pc, M_G = +2.62."
  - label: 85.11 d WD binary confirmation
    value: "Gaia DR4 NSS P = 85.113 ± 0.140 d, e = 0.021 (ΔBIC = +385.9; FoV1/2 = +216.1/+146.9; Early/Late = +241.7/+40.6); M2_min = 0.651 Msun WD, v_LSR = 130.8 km/s."
reproduce:
  command: "Inspect TESS pixel centroid maps (S66, S67, S93, S94), Gaia DR4 NSS orbit/epoch-astrometry ΔBIC verification, companion mass/dilution curve, and Galactic kinematics in findings/followups/bps-cs-22959-0126-and-ree-ap-r2-survey/code/tess-pixel-centroid-and-85d-wd-binary/audit_summary.json."
  files:
    - path: "findings/followups/bps-cs-22959-0126-and-ree-ap-r2-survey/code/tess-pixel-centroid-and-85d-wd-binary/audit_summary.json"
      label: "Scrubbed TESS pixel centroid, Gaia DR4 NSS/epoch astrometry, companion mass/dilution, and kinematics audit"
  data_inputs: "MAST TESS FFI 200-s TESScut cubes (Sectors 66, 67, 93, 94); ESA Gaia DR4 TAP & DataLink (gaia_source, nss_two_body_orbit, nss_masses, all_source_rvs, EPOCH_ASTROMETRY)."
---

## Findings

**Independent red-team audit locks the `11.1478-min` roAp pulsation dead-center on `BPS CS 22959-0126`, retracts the parent `P_rot ≈ 13.5–15.5 d` spot-wave claim, fixes an `int64` JSON source-ID rounding error and DR4 distance, and upgrades the star to a rare post-mass-transfer roAp + white-dwarf binary (`P = 85.113 d`, `M2_min = 0.651 M_sun`) on a thick-disk/halo orbit.**

### 1. TESS Pixel-by-Pixel Fourier Attribution Locks Pulsation Onto Target
- Analyzing raw 200-s TESS FFI `TESScut` pixel cubes at `f = 129.173835 d⁻¹` (`P = 11.1478 min`) across three high-SNR sectors confirms the pulsation originates directly from `BPS CS 22959-0126` (single-pixel peaks `SNR = 5.36–8.67`, `0.23–0.29 e⁻/s`):
  - **Sector 67:** Peak SNR pixel `(5, 6)` (`SNR = 5.36`), pulsation centroid offset **`1.71"`** from Gaia WCS.
  - **Sector 93:** Peak SNR pixel `(5, 4)` (`SNR = 8.67`), pulsation centroid offset **`2.11"`** from Gaia WCS.
  - **Sector 94:** Peak SNR pixel `(5, 5)` (`SNR = 8.61`), pulsation centroid offset **`4.43"`** from Gaia WCS.
- The nearest Gaia DR4 neighbor (`Gaia DR4 6438147111892633856` at `9.37"`) has `G = 19.71` — **`6.44 mag` (`377×`) fainter** than `BPS CS 22959-0126` (`G = 13.27`) — ruling out any blend contamination.

### 2. Retraction of Parent `P_rot ≈ 13.5–15.5 d` Rotational Period Claim
- **Retraction:** The low-frequency `~13.5–15.5 d` modulation noted in the parent finding is **not stellar rotation**. Pixel-level background checks in Sectors 66 and 67 show the background sky pixels themselves peak at **`P = 15.20 d` (S66)** and **`P = 15.53 d` (S67)**, matching TESS's `13.7-d` lunar scattered-light orbital cycle and leaking residual `~1.6%` (`15,792–17,421 ppm`) low-frequency power into simple background-subtracted light curves. The true rotation period of `BPS CS 22959-0126` remains unmeasured.

### 3. Exact Gaia DR4 `source_id`, Orbital Parallax, and Absolute Magnitude Correction
- **JSON `int64` precision fix:** The parent audit JSON rounded `source_id` via IEEE-754 float64 to `6438147116190958592`; the exact Gaia DR3/DR4 identifier is **`6438147116190958720`**.
- **Orbital parallax update:** Accounting for the `85.11 d` astrometric orbit in Gaia DR4 shifts the parallax from DR3's biased single-star `0.8212 ± 0.0147 mas` (`d = 1,218 pc`, `M_G = +2.83`) to **`0.7414 ± 0.0109 mas` (`d = 1,349 pc`, `M_G = +2.62`)** — placing `BPS CS 22959-0126` cleanly on the cool roAp A/F main sequence (`M1 ≈ 1.41 M_sun` in `gaiadr4.nss_masses`).

### 4. Independent Verification of the `85.11 d` White-Dwarf Binary & Halo/Thick-Disk Orbit
- **Epoch-astrometry verification:** Gaia DR4 `nss_two_body_orbit` reports a circular astrometric solution (`Orbital / Circular`, **`P = 85.113 ± 0.140 d`**, `e = 0.021`, `i = 135.6° ± 8.3°`, `a0 = 0.1128 ± 0.0093 mas = 0.1522 ± 0.0125 AU`, `significance = 12.18`, `tuwe = 0.980`). Independent refitting of the 166 Gaia DR4 DataLink `EPOCH_ASTROMETRY` transits confirms the orbit decisively across every split:
  - Full dataset: **`ΔBIC = +385.9`**
  - Field-of-view split: **`FoV1 ΔBIC = +216.1`**, **`FoV2 ΔBIC = +146.9`**
  - Temporal half-split: **`Early ΔBIC = +241.7`**, **`Late ΔBIC = +40.6`**
- **Dark white-dwarf companion (`M2_min = 0.651 M_sun`):** The astrometric mass function `f_M = a0_AU³ / P_yr² = 0.06492 M_sun` yields a minimum dark companion mass of **`M2_min = 0.651 M_sun`** for `M1 = 1.41 M_sun` (`0.621–0.688 M_sun` for `M1 = 1.30–1.55 M_sun`; `a_rel = 0.482 AU`, predicted `K1 = 13.61 km/s`). Luminous main-sequence companions (`L ∝ M⁴`) are ruled out by photocenter cancellation at **`3.5σ` to `12.0σ`** for `M2 = 1.0–1.4 M_sun` (and `2.0–4.3σ` for `0.4–0.6 M_sun`), consistent with zero SB2 spectral dilution (`fraction_double_lined = 0.0`).
- **Thick-disk / halo kinematics:** With `(l, b) = (331.01°, −25.13°)`, `d = 1,349 pc`, `pm = (+7.18, −17.22) mas/yr`, and `RV = −82.95 km/s`, `BPS CS 22959-0126` sits **`Z = −573 pc`** below the Galactic plane with heliocentric `(U, V, W) = (−138.3, −37.2, −24.2) km/s` (**`v_LSR = 130.8 km/s`**). A circular `85.11 d` orbit with a `~0.65 M_sun` dark WD companion on a metal-poor/thick-disk-halo trajectory upgrades `BPS CS 22959-0126` into a rare **post-mass-transfer roAp + WD binary**, where AGB/RGB mass transfer from the now-WD progenitor offers a natural formation channel for both its extreme `s`/`r`-process lanthanides (`Nd III`, `Pr III`, `Eu II`) and its circularized `85 d` orbit.
