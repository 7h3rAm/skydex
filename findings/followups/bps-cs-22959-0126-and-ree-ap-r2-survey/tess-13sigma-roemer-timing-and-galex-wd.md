---
parent: bps-cs-22959-0126-and-ree-ap-r2-survey
id: tess-13sigma-roemer-timing-and-galex-wd
title: "Direct 13.1σ TESS pulsation-timing detection of the 85.11-d orbit and GALEX FUV WD limit for BPS CS 22959-0126"
kind: follow-up
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "7-sector 200-s TESS pulsation timing (62,997 cadences) directly detects BPS CS 22959-0126's 85.113-d Romer delay at 13.09σ (a1 sin i / c = 64.7 +/- 5.0 s, blind #1 peak 85.0 d), yielding M2 = 0.84 (+0.24/-0.15) Msun and a GALEX FUV WD limit T_eff < 20,010 K."
reproduce:
  command: "Inspect full 7-sector TESS FM/O-C timing results, joint Gaia+TESS orbital solution, Gaia epoch-photometry alias audit, and 16-band GALEX+XP SED fits in push2_cs22959_results.json"
  files:
    - path: findings/followups/bps-cs-22959-0126-and-ree-ap-r2-survey/code/tess-13sigma-roemer-timing-and-galex-wd/push2_cs22959_results.json
      label: Complete TESS 7-sector pulsation timing, Gaia DR4 joint astrometric-timing orbit, and GALEX/SkyMapper/XP SED white-dwarf analysis
  data_inputs: "TESS 200-s QLP + BARYCORR-aligned TESScut light curves (S66, S67, S93, S94, S101, S103, S104; 62,997 cadences); Gaia DR4 nss_two_body_orbit, EPOCH_ASTROMETRY (160 transits), EPOCH_PHOTOMETRY (162 transits); GALEX AIS FUV/NUV; SkyMapper DR4; Gaia XP; 2MASS; AllWISE."
images:
  figure: findings/followups/bps-cs-22959-0126-and-ree-ap-r2-survey/assets/tess-13sigma-roemer-timing-and-galex-wd/figure.webp
  figure_caption: "Joint TESS pulsation-timing and multi-wavelength SED characterization of BPS CS 22959-0126: (a) 7-sector Fourier spectrum around f0 = 129.176 d^-1 with resolved +/-f_orb FM sidelobes; (b) 42 four-day O-C light-travel-time measurements locked to the 85.113-d Gaia DR4 orbit (13.09σ); (c) 16-band UV-to-MIR SED + GALEX FUV white-dwarf cooling constraints; (d) Gaia DR4 astrometric orbit."
evidence:
  - label: Zero-free-param Gaia match
    value: "11.87σ (Δχ² = +140.9 across 62,997 TESS 200-s cadences, 7 sectors)"
  - label: Full TESS Romer timing fit
    value: "13.09σ (a1 sin i / c = 64.72 +/- 4.97 s vs Gaia 53.14 +/- 9.01 s; Δφ = -0.062 +/- 0.067 cyc)"
  - label: Joint companion mass
    value: "M2 = 0.842 (+0.241/-0.153) Msun (Ω = 305.1° node resolved; a0/a1 = 0.815 +/- 0.152)"
  - label: GALEX FUV WD constraint
    value: "6.3σ FUV detection (21.04 AB); +0.61σ excess -> T_eff,WD < 20,010 K, t_cool > 80 Myr (3σ)"
---

## Findings
- **Direct `13.09σ` detection of the `85.113-d` orbital Rømer light-travel-time delay in TESS pulsation timing:** Across 7 clean 200-s TESS QLP sectors spanning `1,106.5 d` (`S66, S67, S93, S94, S101, S103, S104`; `N = 62,997` cadences; `S102` detector-gap corrupted; `S13` 1800-s smeared), target-barycentered `BTJD_TDB` frequency-modulation (FM) and `O − C` timing directly detect the Gaia DR4 astrometric orbit:
  - **Zero-free-orbital-parameter Gaia DR4 prediction** (`P = 85.11286 d`, `T_p = BTJD 966.636`, `a₁ sin i / c = −53.14 s` for the 180° flipped node): **`Δχ² = +140.94` (`11.87σ`)**.
  - **Gaia-phase-locked amplitude scaling:** `α = −1.261 ± 0.101` (**`Δχ² = +147.64`, `12.15σ`**), resolving Gaia DR4's 180° astrometric node ambiguity to **`Ω = 305.1° ± 11.6°`, `ω₁ = 180°`**.
  - **Fixed Gaia `P = 85.11286 d` with 3-epoch zero-points:** `f₀ = 129.17570 ± 0.00017 d⁻¹` (`P_puls = 668.856 s`), **`a₁ sin i / c = 64.72 ± 4.97 s`** (`+1.13σ` agreement with Gaia's `53.14 ± 9.01 s`), orbital phase offset **`Δφ = −0.0618 ± 0.0666 cycles` (`−0.93σ`)**, **`Δχ² = +171.24` (`13.09σ`)**. Independently verified in BARYCORR-aligned TESScut (`10.55σ`, `56.7 s`) and single-phase global FM (`12.05σ`, `62.4 s`), with resolved orbital FM sidelobes at `f₀ − f_orb` (`7.8σ`) and `f₀ + f_orb` (`5.2σ`).
  - **Completely blind timing periodogram (`45–155 d`):** The **#1 global peak** is **`P = 85.0 d`** (`Δχ² = +171.1`, beating the 1-yr seasonal alias at `111.0 d` by `Δχ² = +48.7`). Across 42 four-day `O − C` segments, `χ²` plunges from `293.9` (flat) to `109.2` (zero-free Gaia) to `63.0` (`40 dof`, `χ²_red = 1.57`; free `P = 84.34 d` gives `χ²_red = 1.16`).
- **Joint Gaia DR4 + TESS binary mass & dark-companion consistency:**
  - Proves unambiguously that the `11.15-min` roAp pulsator **is** the primary of the `85.11-d` binary (zero blend possibility).
  - Joint orbit yields `P_joint = 84.890 ± 0.136 d`, `a₁ sin i / c = 66.38 s`, timing mass function `f_M,PT = 0.0402 ± 0.0093 M_sun`, and (with Gaia `i = 135.6° ± 8.3°`, `M₁ = 1.41 ± 0.10 M_sun`) **`M₂ = 0.842 +0.241 / −0.153 M_sun`** and photocenter-to-barycenter ratio **`a₀ / a₁ = 0.815 ± 0.152`** — consistent with a dark white dwarf (`a₀/a₁ = 1.00`, `1.2σ`), though a faint `~0.7–0.8 M_sun` K-dwarf (`a₀/a₁ ≈ 0.72`) awaits radial-velocity follow-up (`K₁ ≈ 13.6–16.5 km/s`).
- **Gaia DR4 `vari_rotation_modulation` (`P_rot = 0.3682 d`) refuted as a Gaia 6-hr spin alias:** TESS rules out `0.3682 d` (`A = 59.9 ppm`, >70× smaller than Gaia's `4.48 mmag`); Gaia DR4 `EPOCH_PHOTOMETRY` (`162` transits) directly aliases the `129.176 d⁻¹` roAp pulsation itself (`129.158 d⁻¹`, `A_G = 1.70 mmag`, `FAP = 9.6 × 10⁻⁸`) through Gaia's 6-hr (`4 d⁻¹`) spin sampling. No rotation period is detected in Gaia `G` (`0.5–500 d`, `FAP ≥ 0.22`).
- **GALEX FUV/NUV + 16-band SED white-dwarf cooling limit:** Raw GALEX AIS count images confirm a `6.3σ` point-source FUV detection (`17` photons vs `2.14` bg, `p = 1.53 × 10⁻¹⁰`; `FUV = 21.037 ± 0.319 AB`, `NUV = 16.717 ± 0.026 AB`). Modeling all 16 UV-to-MIR bands + Gaia XP with SVO `BT-Settl` (`[M/H] = −0.5`, `T_eff = 6900 K`, `log g = 4.0`, `R₁ = 1.94 R_sun`, `E(B−V) = 0.039`, matching Gaia RVS `[Fe/H] = −0.26` and thick-disk/halo kinematics `v_LSR = 131 km/s`) reproduces both NUV and FUV cleanly, leaving a non-significant FUV excess of `+2.49 ± 4.10 μJy` (`+0.61σ`). This sets a `3σ` upper limit of **`T_eff,WD < 20,010 K`** (`t_cool > 80 Myr` for a `0.65 M_sun` DA WD; model-independent `< 24,440 K`, `> 31 Myr`) — fully consistent with an old cooled halo/thick-disk white dwarf.
