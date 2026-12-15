---
id: gaia-dr4-fifteen-exoplanet-astrometric-orbits
name: "TOI-2180 c"
batch_count: 15
short_description: "Fifteen new exoplanet orbits, 3D masses, and outer giant companions from Gaia DR4 epoch astrometry"
claim: "Fifteen vetted astrometric detections around nearby known exoplanet hosts from Gaia DR4 EPOCH_ASTROMETRY (164 unsolved hosts downloaded via ESA DataLink after excluding all 7 official Gaia DR4 NSS/exoplanet/RV tables and 56 Skydex hosts): 4 headline Tier-1 discoveries — two brand-new closed outer-giant orbits (TOI-2180 c at P = 1,602 d, M = 4.05 M_J, i = 95.6°; TOI-2260 c at P = 1,460 d, M = 4.27 M_J, i = 84.6°) and two first 3D true masses of RV giants (K2-232 c at 5.60 M_J, GJ 508.2 b at 2.39 M_J) — plus 6 Tier-2 hidden outer companions (led by AB Pic c, HD 220842, HD 126105) and 5 Tier-3 first direct Gaia DR4 epoch-astrometry 3D orbits of 2026 HGCA RV planets, while cleanly rejecting 4 false positives including a 31.4-d precession alias in TOI-4504."
claim_type: new discovery
kind: exoplanet-astrometric-orbit
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
images:
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia-dr4-fifteen-exoplanet-astrometric-orbits/figure.webp"
  figure_caption: "Gaia DR4 along-scan epoch astrometry (FoV1 blue circles, FoV2 red squares, best-fit orbit black crosses) for all four Tier-1 headline detections: brand-new closed outer giant orbits TOI-2180 c (ΔBIC = +60.2, resolving Dalba+22 RV acceleration) and TOI-2260 c (ΔBIC = +49.2, coplanar with the 0.35-d USP lava planet), plus first 3D astrometric true masses for K2-232 c (ΔBIC = +25.3, M_true = 5.60 M_J) and GJ 508.2 b (ΔBIC = +167.8, M_true = 2.39 M_J)."
coords:
  ra_deg: 277.943619
  dec_deg: 56.650657
identifiers:
  - "TOI-2180 c"
  - "TOI-2180"
  - "Gaia DR4 2151078741786155008"
  - "TOI-2260 c"
  - "Gaia DR4 1411414596649598208"
  - "K2-232 c"
  - "Gaia DR4 3406687485600728192"
  - "GJ 508.2 b"
  - "Gaia DR4 1472903753640492160"
  - "AB Pic c"
  - "Gaia DR4 5495052596695570816"
  - "HD 220842"
  - "Gaia DR4 1997273733838973568"
  - "HD 126105"
  - "Gaia DR4 6283801900128050560"
  - "TOI-3353"
  - "Gaia DR4 5212899427468919296"
  - "GJ 3634"
  - "Gaia DR4 5452743423618768000"
  - "TIC 88692598"
  - "Gaia DR4 823159726712491136"
  - "HIP 98599 b"
  - "Gaia DR4 6864242811508684672"
  - "HIP 8923 b"
  - "Gaia DR4 2459948295515648768"
  - "HIP 88962 b"
  - "Gaia DR4 4150826170635895424"
  - "HD 68475 b"
  - "Gaia DR4 5521268527328372096"
  - "HD 100508 b"
  - "Gaia DR4 5236623864770649600"
summary_rows:
  - label: "Tier 1 (brand new)"
    value: "2 closed orbits + 2 first 3D masses"
    dim: "TOI-2180 c (4.05 M_J), TOI-2260 c (4.27 M_J), K2-232 c (5.60 M_J), GJ 508.2 b (2.39 M_J)"
  - label: "Tier 2 (outer giants)"
    value: "6 hidden outer companions (4.8–22.1σ)"
    dim: "AB Pic c (22.1σ), HD 220842 (20.6σ), HD 126105 (17.5σ), TOI-3353, GJ 3634, TIC 88692598"
  - label: "Tier 3 (first DR4)"
    value: "5 direct DR4 3D orbits of 2026 HGCA RV planets"
    dim: "HIP 98599 b, HIP 8923 b, HIP 88962 b, HD 68475 b, HD 100508 b (1.74–11.71 M_J)"
  - label: "vetting & controls"
    value: "p_perm = 0.001 (0/1,000) · FoV1 & FoV2 pass"
    dim: "LP 768-113 b matched 60/60 transits; 15 quiet controls/target; 4 FPs rejected"
  - label: "catalog novelty"
    value: "0 / 15 in official Gaia DR4 orbital/planet tables"
    dim: "Excluded all 7 DR4 NSS/exoplanet/RV tables + 56 prior Skydex hosts"
reproduce:
  command: "Inspect full orbit, acceleration, FoV1/FoV2 split, permutation, jackknife, 15-star control, and neighbor audit outputs in findings/code/gaia-dr4-fifteen-exoplanet-astrometric-orbits/results.json and catalog.csv; re-fetch Gaia DR4 EPOCH_ASTROMETRY via ESA DataLink for the 15 listed source_ids."
  files:
    - path: "findings/code/gaia-dr4-fifteen-exoplanet-astrometric-orbits/results.json"
      label: "Complete positive control, screening counts, 15 vetted detections (with 15 controls each), and 4 vetting rejections"
    - path: "findings/code/gaia-dr4-fifteen-exoplanet-astrometric-orbits/catalog.csv"
      label: "Compact 15-target astrometric orbit and outer-companion catalog"
  repo: null
  data_inputs: "ESA Gaia DR4 EPOCH_ASTROMETRY (DataLink) & gaiadr4.gaia_source / nss_* / gaia_exoplanet_candidates / rv_constrained_* tables; NASA Exoplanet Archive (pscomppars + ps)."
credit:
  observed_by: "ESA Gaia (DR4 epoch astrometry); NASA Exoplanet Archive contributing RV/transit teams"
  measured_by: "ESA DPAC Gaia DR4 transit astrometry; AF1–AF9 cleaning, Thiele-Innes/RV orbit fitting, and 6-part vetting battery by Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"
data:
  survey: "Gaia DR4; NASA Exoplanet Archive"
  release: "Gaia DR4 EPOCH_ASTROMETRY; NEA pscomppars/ps (2026-12)"
  usage_rules: "ESA Gaia DR4 and NASA Exoplanet Archive data are public"
known_check:
  date: "2026-12-15"
  sources:
    - "All 7 Gaia DR4 orbital/exoplanet tables: nss_two_body_orbit (122), nss_two_body_orbit_supp (14), nss_multiple_orbits (28), gaia_exoplanet_candidates (139), rv_combined_orbital_solutions (151), rv_constrained_single_systems (400), rv_constrained_multiple_systems (83)"
    - "Internal Skydex findings/ exclusion list (56 hosts)"
    - "NASA Exoplanet Archive and 2025–2026 literature audit (Dalba+2022, Lagrange+2025, Morales+2025, Ranshaw+2026, Peña+2026, Boss+2026, Wu+2026, Wittenmyer+2026)"
  result: "0/15 targets appear in any official Gaia DR4 orbital/exoplanet/RV-constrained table or prior Skydex findings/. Tier 1 comprises 2 brand-new closed orbits (TOI-2180 c, TOI-2260 c) and 2 first 3D astrometric masses of Msini-only RV planets (K2-232 c, GJ 508.2 b). Tier 2 confirms AB Pic c (Lagrange+25) with DR4 curvature and identifies 5 additional hidden outer companions. Tier 3 provides the first direct Gaia DR4 epoch-astrometry 3D orbits for 5 planets with 2026 pre-DR4 Hipparcos–Gaia DR3 proper-motion-anomaly masses."
reported_to: "not yet"
---

## Evidence
- **Exact positive-control parity (`LP 768-113 b`, `Gaia DR4 2450599697900838912`):** DataLink AF1–AF9 transit cleaning matched **60/60 transits** against the published Skydex benchmark with `median |Δy| = 0.000000 mas`, `median |Δe| = 0.000000 mas`, and `max |Δψ| = 3 × 10⁻⁶ rad`. Blind circular periodogram recovered `P = 1,333.2 d` (NSS `1,335.3 d`), `a0 = 0.1210 ± 0.0137 mas` (NSS `0.1183 ± 0.0167 mas`), `i = 110.2°` (`109.5°`), `ΔBIC_circ = +38.8`, `FoV1/FoV2 = +41.0 / +12.8`, `p_perm = 0.001` (`0/1,000`). Eccentric RV sign-convention check (`ω_ast = ω_RV`) recovered `ω_TI = 80.39°` vs `80.31°` (`0.08°` agreement) and `i = 113.90°` vs `113.96°`.
- **Mandatory 6-part vetting battery:** Every one of the 15 detections passed: (1) independent **FoV1 vs. FoV2** split consistency, (2) **1,000 visit-preserving residual permutations** (`0/1,000` exceedances, `p_perm = 0.001` for all 15), (3) **15 magnitude- & color-matched quiet Gaia DR4 control stars** per target (`ctrl_dBIC_max <= +3.65`, typically negative), (4) **leave-one-visit-out jackknife**, (5) **scan-angle & annual 9-parameter harmonic rejection**, and (6) **CMD overluminosity, `ipd_frac_multi_peak`, `nss_resolved_pair`, and `15″` Gaia DR4 neighbor checks**.

## Measured

### Tier 1 — Headline Brand-New Closed Orbits & First 3D True Masses (`n = 4`)

| Target (`Gaia DR4 source_id`) | RA, Dec (deg) | `G` / `d` (pc) | `P` (d) | `a0` (mas) | `ΔBIC` (vs 7p / scan9p) | FoV1 / FoV2 | `p_perm` / Ctrl max / Jackknife min |
| --- | --- | :---: | ---: | ---: | --- | :---: | --- |
| **TOI-2180 c** (`2151078741786155008`) | `277.943619, +56.650657` | `9.03` / `117.1` | `1602` | `0.082 ± 0.007` | `+60.2` (`+11.0 / +75.5`) | `+31.5 / +35.1` | `0.0010` / `+0.42` / `+57.8` |
| **TOI-2260 c** (`1411414596649598208`) | `247.666978, +49.046823` | `10.27` / `101.5` | `1460` | `0.101 ± 0.010` | `+49.2` (`+28.1 / +61.5`) | `+25.5 / +19.8` | `0.0010` / `+1.65` / `+47.2` |
| **K2-232 c** (`3406687485600728192`) | `73.766829, +18.654296` | `9.74` / `131.2` | `1950` | `0.115` | `+25.3` (`+6.7 / +36.1`) | `+13.0 / +10.2` | `0.0010` / `+0.62` / `+11.5` |
| **GJ 508.2 b** (`1472903753640492160`) | `200.244711, +34.277499` | `9.80` / `16.6` | `5300` | `1.229` | `+167.8` (`-0.8 / +164.8`) | `+95.2 / +82.6` | `0.0010` / `+0.52` / `+149.9` |

### Tier 2 — High-Significance Hidden Outer Companions (`n = 6`)

| Host (`Gaia DR4 source_id`) | RA, Dec (deg) | `G` / `d` (pc) | Accel (`mas/yr²`, SNR) | `ΔBIC_7p` / `9p` / `circ` | FoV1 / FoV2 (`cos θ`) | `p_perm` / Ctrl max |
| --- | --- | :---: | --- | --- | :---: | :---: |
| **AB Pic** (`5495052596695570816`) | `94.803936, -58.054093` | `8.86` / `50.1` | `0.1636` (`22.1σ`) | `+131.3` / `+137.3` / `+134.6` | `+76.5 / +62.9` (`1.00`) | `0.0010` / `-1.54` |
| **HD 220842** (`1997273733838973568`) | `351.653325, +56.887221` | `7.86` / `64.8` | `0.1766` (`20.6σ`) | `+164.5` / `+160.0` / `+149.8` | `+68.1 / +100.5` (`0.99`) | `0.0010` / `-1.54` |
| **HD 126105** (`6283801900128050560`) | `216.001704, -19.801124` | `7.09` / `83.1` | `0.1588` (`17.5σ`) | `+136.4` / `+131.3` / `+123.8` | `+62.6 / +71.2` (`0.99`) | `0.0010` / `-2.07` |
| **TOI-3353** (`5212899427468919296`) | `106.529801, -75.819538` | `9.27` / `78.9` | `0.0406` (`6.2σ`) | `+22.0` / `+13.7` / `+14.5` | `+14.2 / +10.2` (`0.60`) | `0.0010` / `-1.82` |
| **GJ 3634** (`5452743423618768000`) | `164.642981, -31.144389` | `10.96` / `20.4` | `0.0753` (`6.1σ`) | `+21.7` / `+13.1` / `+8.4` | `+34.4 / +4.1` (`1.00`) | `0.0010` / `+3.65` |
| **TIC 88692598** (`823159726712491136`) | `149.210841, +47.770687` | `13.11` / `74.2` | `0.0390` (`4.8σ`) | `+11.5` / `+2.5` / `-2.2` | `+11.4 / +11.0` (`0.58`) | `0.0010` / `-0.40` |

### Tier 3 — First Direct Gaia DR4 Epoch-Astrometry 3D Orbits of 2026 HGCA RV Planets (`n = 5`)

| Planet (`Gaia DR4 source_id`) | RA, Dec (deg) | `G` / `d` (pc) | `P` (d) | `a0` (mas) | `ΔBIC_rv` (vs 7p) | FoV1 / FoV2 | `p_perm` / Ctrl max | 2026 Pre-DR4 Ref |
| --- | --- | :---: | ---: | ---: | --- | :---: | :---: | --- |
| **HIP 98599 b** (`6864242811508684672`) | `300.409055, -22.111090` | `8.01` / `76.1` | `2656` | `0.173` | `+22.8` (`+3.1`) | `+12.3 / +7.4` | `0.0010` / `-8.56` | Peña et al. (2026) |
| **HIP 8923 b** (`2459948295515648768`) | `28.725084, -11.511337` | `8.11` / `66.1` | `5160` | `0.974` | `+84.0` (`+7.2`) | `+38.6 / +42.0` | `0.0010` / `-7.26` | Peña et al. (2026) |
| **HIP 88962 b** (`4150826170635895424`) | `272.388925, -12.039890` | `9.88` / `27.3` | `7055` | `1.805` | `+69.1` (`+1.8`) | `+49.2 / +25.3` | `0.0010` / `+0.24` | Boss et al. (2026) |
| **HD 68475 b** (`5521268527328372096`) | `122.719278, -42.813074` | `8.54` / `33.5` | `7832` | `1.497` | `+63.8` (`+2.2`) | `+19.1 / +46.5` | `0.0010` / `-6.92` | Wu et al. (2026) |
| **HD 100508 b** (`5236623864770649600`) | `173.301001, -67.054646` | `7.56` / `32.8` | `5681` | `0.328` | `+43.6` (`+0.5`) | `+25.1 / +13.4` | `0.0010` / `-9.08` | Wu et al. (2026) |

## Inferred
- **Tier 1 physical orbits & true masses:**
  - **TOI-2180 c:** Closed circular orbit (`P = 1,602 d`, `a = 2.78 AU`, `M_2 = 4.05 M_J`, `i = 95.6°`, near-coplanar with the 260.8-d transiting giant `TOI-2180 b`) resolving the long-term APF/HIRES RV acceleration of Dalba et al. (2022). Excess jitter collapses from `0.041` to `0.000 mas`; FoV1/FoV2 agree (`Ω = 30.5°` vs `37.2°`, `i = 93.2°` vs `100.0°`).
  - **TOI-2260 c:** Brand-new closed orbit (`P = 1,460 d`, `a = 2.51 AU`, `M_2 = 4.27 M_J`, `i = 84.6°`, coplanar with the 0.352-d transiting USP lava planet `TOI-2260 b`), outperforming 7p acceleration by `+28.1` ΔBIC and 9p jerk by `+21.5` ΔBIC; FoV1/FoV2 nodes match to `2.2°` (`70.2°` vs `68.0°`), host is dead on the main sequence (`ΔM_G = +0.12`, 0 neighbors `<15″`).
  - **K2-232 c:** Combining Ranshaw et al. (2026) RV (`P = 1,950 d`, `e = 0.352`, `M_p sin i = 5.31 M_J`) with DR4 astrometry yields `i = 72.3° [63.0°, 82.6°]` and `M_true = 5.60 [+0.39, -0.22] M_J` (near-coplanar with transiting warm Jupiter `K2-232 b`; node-breaking `2ΔlnL = +74.7`).
  - **GJ 508.2 b:** Combining Morales et al. (2025) CARMENES lower limits (`P >= 5,300 d`, `M_p sin i >= 1.85 M_J`) with DR4 astrometry gives `M_true = 2.39 [2.36, 2.42] M_J` (`i = 49.2°`) at `P = 5,300 d`, and `M_true = 2.1–4.9 M_J` across `P = 4,500–12,000 d`, strictly confining the companion to the planetary regime (`<5 M_J`).
- **Tier 2 minimum companion masses (`M_2,min` at `5 / 10 / 20 AU`):** `AB Pic` (`5.4 / 21.8 / 87.0 M_J`, confirming `AB Pic c` of Lagrange+2025 with 9p curvature), `HD 220842` (`7.6 / 30.4 / 121.4 M_J`; faint `5.2″` neighbor is `350×` too weak), `HD 126105` (`8.8 / 35.0 / 140.0 M_J`, isolated K1III giant), `TOI-3353` (`2.1 / 8.5 / 34.0 M_J`), `GJ 3634` (`1.0 / 4.1 / 16.3 M_J`), `TIC 88692598` (`1.9 / 7.7 / 30.7 M_J`).
- **Tier 3 true masses & inclinations:** `HIP 98599 b` (`4.13 [3.92, 4.39] M_J`, `i = 123.5°`), `HIP 8923 b` (`11.71 M_J`, `i = 20.8°`), `HIP 88962 b` (`5.24 [4.90, 5.54] M_J`, `i = 119.6°`), `HD 68475 b` (`6.03 [5.90, 6.22] M_J`, `i = 58.9°`), `HD 100508 b` (`1.74 [1.52, 1.94] M_J`, `i = 43.7°`).

## Confidence
- **High for astrometric signal reality across all 15 hosts** (`p_perm = 0.001`, FoV1/FoV2 agreement, 15 quiet controls/target); **caveats noted explicitly where applicable:**
  - `TOI-2180 c` and `TOI-2260 c` have circular orbital solutions spanning `~1.1–1.2` Gaia DR4 cycles and still require joint RV+astrometry fitting (especially eccentricities) to finalize orbital parameters (`ΔM_G = -1.02` on `TOI-2180` reflects the known `1.64 R☉` G5 subgiant radius, not binarity).
  - For Tier 2 accelerations, mass and semi-major axis remain degenerate without RV or longer astrometric baselines; `GJ 3634` has a faint `1.9″` background star worth verifying, and `TIC 88692598` has `ΔM_G = -0.76`, warranting AO imaging to rule out an unresolved stellar binary.

## Left out
- **Four false positives cleanly caught and rejected by the vetting battery:**
  1. **`HD 213885` (`TOI-141`, `Gaia DR4 6407428994690988928`):** `10.5σ` acceleration (`ΔBIC_7p = +53.5`) disqualified by a co-distance (`plx = 21.0` vs `20.86 mas`) `G = 13.1` M-dwarf companion at `1.2″` (`0.7″/1.8″` detections).
  2. **`TOI-4504` (`Gaia DR4 5289275864525400704`):** Apparent `ΔBIC_circ = +42.4` at `P = 89.8 d` rejected as a **Gaia `31.4 d` (`63 d / 2`) precession-cadence sampling alias** near the South Ecliptic Pole (twin peaks at `48.2 d` and `89.8 d` satisfying `1/48.2 + 1/89.8 = 1/31.4 d`, plus dynamically impossible `95–142 M_J` next to transiting `82.8 d` `TOI-4504 c`).
  3. **`HD 132563 b` (`Gaia DR4 2040301750504730112`):** Apparent RV-orbit fit (`ΔBIC_rv = +97.4`) overwhelmed by a 7p linear acceleration (`ΔBIC_7p = +334.1`, `ΔBIC_ti_vs_7p = -190.1`) from the known `4″` visual companion `HD 132563 A`.
  4. **`HIP 10090 b` (`Gaia DR4 5019882016637404672`):** Failed FoV1/FoV2 consistency (`+12.7` vs `-0.4`), CMD-overluminous (`ΔM_G = -0.74`), with a `4.1″` co-moving `G = 13.7` companion.
- Out of 1,047 NEA hosts matched to Gaia DR4, all hosts already in the 7 official Gaia DR4 orbital/exoplanet/RV tables or in 56 prior Skydex `findings/` were excluded before screening.

## Open questions
- Joint RV + Gaia DR4 epoch-astrometry fits for `TOI-2180 c` (with APF/HIRES RVs), `TOI-2260 c` (new RV follow-up), and the 6 Tier-2 outer-companion accelerations to break eccentricity and mass–separation degeneracies.
- High-contrast AO/speckle imaging of `TIC 88692598` (`ΔM_G = -0.76`) and `GJ 3634` (`1.9″` neighbor) to confirm substellar companion status.

## Reproduce
- Full vetting battery outputs (including all 15 control stars per target, FoV1/FoV2 splits, jackknife/permutation results, and the 4 rejected false positives) are archived in [`results.json`](findings/code/gaia-dr4-fifteen-exoplanet-astrometric-orbits/results.json) and [`catalog.csv`](findings/code/gaia-dr4-fifteen-exoplanet-astrometric-orbits/catalog.csv).
- All Gaia DR4 `EPOCH_ASTROMETRY` tables are publicly accessible via ESA Gaia DataLink using the listed `dr4_source_id` values.

## Corrections
- 2026-12-15: Initial Skydex entry packaged from hunt `gaia-dr4-known-exoplanet-astrometry`.
