---
parent: gaia-dr4-fifteen-exoplanet-astrometric-orbits
id: rv-imaging-and-fov-redteam-audit
title: "Red-Team Audit: Prior RV Credit on TOI-2180 c, AB Pic c Reframe, TOI-2260 c Confirmed New, 3 Tier-2 Pruned"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Credits Dalba+24 for the prior RV orbit of TOI-2180 c (reframed as first 3D true-mass/coplanarity confirmation) and Lagrange+25 / Palma-Bifani+23 on AB Pic c, verifies TOI-2260 c is brand-new, and prunes 3 weak Tier-2 candidates (TIC 88692598, GJ 3634, TOI-3353)."
reproduce:
  files:
    - path: findings/followups/gaia-dr4-fifteen-exoplanet-astrometric-orbits/code/rv-imaging-and-fov-redteam-audit/redteam_exoplanets_audit.json
      label: Path-scrubbed FoV1/FoV2 & Early/Late epoch-astrometry audit, prior-art ledger, and pruned-candidate diagnostics
  data_inputs: "ESA Gaia DR4 epoch astrometry (gaiadr4.astrometric_epoch_data), NASA Exoplanet Archive (ps table), arXiv full-text & literature audit (Dalba+2024 arXiv:2401.03021, Palma-Bifani+2023 arXiv:2211.01474, Lagrange+2025 arXiv:2501.10488)"
evidence:
  - label: "TOI-2180 c (REFRAMED)"
    value: "Prior RV orbit by Dalba+24 (ApJS 271, 16; P=1558+68/-19 d, e=0.31, M sin i=3.94 M_J); blind Gaia DR4 orbit (P=1602 d, 0.6σ match, M_true=4.05 M_J, i=95.6–96.1°) provides first 3D true-mass & coplanarity confirmation"
  - label: "TOI-2260 c (CONFIRMED NEW)"
    value: "Zero prior outer-planet publications (only Giacalone+22 USP TOI-2260 b); Gaia DR4 P=1455 d [1401,1522], M=4.33 M_J, a=2.52 AU, i=84.9°, predicted RV K=77.2 m/s, dBIC_circ=143.5 (FoV1=81.4, FoV2=51.7)"
  - label: "AB Pic c (REFRAMED)"
    value: "Credits Palma-Bifani+23 (arXiv:2211.01474) & Lagrange+25 (arXiv:2501.10488); Gaia DR4 27.1σ acceleration (0.164 mas/yr^2, 1,206x wide AB Pic b) is first direct DR4 epoch confirmation consistent with SPHERE/GPI/HARPS"
  - label: "3 Tier-2 candidates pruned"
    value: "TIC 88692598 (E/L sign flip cos=-0.524, chi2_r=3.22), GJ 3634 (1.90\" G=17.55 neighbor + 9:1 FoV1/FoV2 dBIC=359/39), TOI-3353 (P=91.92 d = 1/4-yr annual harmonic, E/L cos=0.239)"
---

## Findings

**1. Literature attribution & reframing for `TOI-2180 c` and `AB Pic c`:**
- **`TOI-2180 c` — prior RV discovery credited to Dalba et al. (2024, *ApJS* 271, 16, `arXiv:2401.03021`):** Although `TOI-2180 c` was omitted from the NASA Exoplanet Archive `ps` table (which listed only `TOI-2180 b`), Section IV.11.2 of Dalba et al. (2024) already resolved the outer companion in APF/Keck RVs with `P = 1558 (+68/−19) d`, `e = 0.31`, and `M sin i = 3.94 (+0.27/−0.22) M_J`. Our blind Gaia DR4 epoch-astrometry solution (`P = 1602 d`, `1σ = [1510, 1728] d`, `Δχ^2 = 0.20` at `P = 1558 d` — a **`0.6σ` independent match**; `a_0 = 0.0823–0.0835 mas`, `dBIC_circ = 100.6`, `FoV1 = 43.8`, `FoV2 = 61.9`, `χ^2_red = 1.01`) is therefore reframed from a new discovery to the **first 3D astrometric true-mass (`M_true = 4.05 M_J`) and edge-on coplanarity (`i = 95.6°` circular; `i = 96.1°` at `e = 0.31`) confirmation** of Dalba+24's RV planet, proving it is a planetary-mass giant rather than a face-on brown dwarf.
- **`AB Pic c` — prior imaging/RV/GaiaPMEX detections credited to Palma-Bifani et al. (2023, *A&A* 670, A90, `arXiv:2211.01474`) and Lagrange et al. (2025, `arXiv:2501.10488`):** Our Gaia DR4 `7p` acceleration (`|a| = 0.16439 mas/yr^2`, `PA = 244.0°`, **`27.09σ`**, `dBIC_7p = 725.3`, `FoV1 = 430.6`, `FoV2 = 260.2`, `cos_f12 = 0.998`, `1,206×` stronger than wide `AB Pic b`'s maximum `0.000136 mas/yr^2` pull) is reframed as the **first direct Gaia DR4 epoch-astrometry confirmation** of `AB Pic c`, consistent with SPHERE/GPI/HARPS/GaiaPMEX (`P ~ 8–15 yr`, `M ~ 4.4–9.0 M_J`).

**2. `TOI-2260 c` verified as a brand-new discovery:**
- Exhaustive arXiv and NASA Exoplanet Archive checks find zero prior outer-planet reports around `TOI-2260` (only the `0.352 d` ultra-short-period planet `TOI-2260 b`, Giacalone et al. 2022).
- Gaia DR4 epoch astrometry (`N = 79`, `0` neighbors `<15"`) cleanly resolves a **`P = 1455 d` (`1σ = [1401, 1522] d`)**, **`M = 4.33 M_J`** (`a = 2.52 AU`, `i = 84.9°`) cold giant with **`dBIC_circ = 143.5`** (`dBIC_circ = 123.7` removing pre-nominal scans; `FoV1 = 81.4`, `FoV2 = 51.7`; `Δχ^2` early/late `95.3 / 70.1`; `1 yr` and `2 yr` aliases ruled out at `Δχ^2 = +151.7` and `+121.0`). Its predicted RV semi-amplitude **`K = 77.2 m/s`** is straightforwardly testable with ground-based Doppler spectroscopy.

**3. Three weak Tier-2 candidates flagged and pruned:**

| Pruned Tier-2 Target | Gaia DR4 Source ID | Failure Mode Identified in Red-Team Audit |
| --- | --- | --- |
| **`TIC 88692598`** | `823159726712491136` | **Early/Late acceleration sign flip** (`cos_early_late_7p = −0.524`, `a_snr_early = 0.19` vs `a_snr_late = 3.27`), inflated circular residuals (`χ^2_red = 3.22`), and negative circular `dBIC = −2.18` in vetting |
| **`GJ 3634`** | `5452743423618768000` | **Close `1.90"` neighbor** (`5452743423619455616`, `G = 17.55`, `ΔG = 6.59`) plus a **9.15:1 FoV1/FoV2 imbalance** (`dBIC_7p`: `FoV1 = 359.2` vs `FoV2 = 39.3`; vetting `dBIC_ti`: `FoV1 = 27.7` vs `FoV2 = −1.27`) and null E/L coherence (`cos = 0.088`) |
| **`TOI-3353`** | `5212899427468919296` | **Annual scanning-law harmonic**: fitted period **`P = 91.92 d`** lies within `0.7%` of `1/4 yr` (`91.31 d`), accompanied by weak E/L alignment (`cos_early_late_7p = 0.239`) and modest FoV coherence (`cos_f12 = 0.606`) |
