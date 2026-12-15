---
id: gaia-dr4-23-stream-kinks-and-kshir-n1
name: "Gaia DR4 Census of 23 Cold Stellar Streams & Tier-B Spur Candidate Kshir-N1"
short_description: "Gaia DR4 audit of 23 cold stellar streams: blind AAU-ATLAS spur recovery and Tier-B spur candidate Kshir-N1"
claim: >-
  Systematic Gaia DR4, Pan-STARRS1 DR2, Euclid DR1, and 3D galpy orbit-backtracking audit of 23 cold
  globular-cluster stellar streams finds zero new >=4.5-sigma global dark-matter subhalo perturbations
  after hostile look-elsewhere, orbit, dust, and completeness vetting; blindly recovers Bonaca+19 GD-1
  (12.18 sigma spur) and Tavangar+26's Dec 2026 AAU-ATLAS northern spur (arXiv:2612.15636; 8.05 sigma
  local, 3.35 sigma global); rules out a bright G < 20.7 Gaia DR4 Phoenix-PM RGB extension along
  Euclid DR1's Severn stream (Z = +0.7 sigma); and identifies one provisional Tier-B off-track northern
  spur candidate, Kshir-N1 (RA = 229.8-244.7 deg, Dec = +67.4 to +69.2 deg, d = 11.0 kpc; N = 39 vs 10
  mirror, Z_local = 6.72 sigma field-normalized, Z_global = 2.75 sigma, p = 0.0030) on a bar-immune
  orbit (r_peri = 14.43 kpc) awaiting DESI DR2 / WEAVE radial velocities.
claim_type: new discovery
kind: stellar-stream-perturbation
moving: false
hunt: tidal-stream-kinks
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
coords:
  ra_deg: 235.57
  dec_deg: 68.60
identifiers:
  - "Kshir-N1"
  - "Kshir"
  - "AAU-ATLAS"
  - "GD-1"
  - "Phoenix"
  - "Severn"
images:
  figure: "findings/assets/gaia-dr4-23-stream-kinks-and-kshir-n1/figure.webp"
  figure_caption: "Tier-B off-track northern spur candidate Kshir-N1 in Gaia DR4: sky position with MWPotential2014 orbit overlay (top left), core vs north/south-mirror density profile (middle left), Gaia DR4 N_obs and SFD98 E(B-V) uniformity (bottom left), dereddened Gaia DR4 CMD (top right), and proper-motion offset distribution (bottom right)."
summary_rows:
  - label: streams audited
    value: "23 cold GC streams (Gaia DR4)"
    dim: "0 new >=4.5σ global confirmed subhalo hits; 1 Tier-B candidate (Kshir-N1)"
  - label: blind controls
    value: "GD-1 spur 12.18σ · AAU-ATLAS spur 8.05σ"
    dim: "AAU-ATLAS independently recovers Dec 2026 Tavangar+26 (arXiv:2612.15636, Z_glob = 3.35σ)"
  - label: Tier-B candidate
    value: "Kshir-N1 (RA 235.57°, Dec +68.60°, d = 11.0 kpc)"
    dim: "N = 39 vs 10 mirror (6.72σ local, 2.75σ global); bar-immune r_peri = 14.43 kpc"
  - label: Euclid DR1 check
    value: "Phoenix ↔ Severn link: NULL (+0.7σ)"
    dim: "ON = 13 vs 10.75 expected in Gaia DR4 (G < 20.7); Pelissier+26 arXiv:2612.13301"
reproduce:
  command: "Run fetch_all_dr4_async.py, refined_scan.py, backtrack_perturbers.py, hostile_audit_leiptr_kshir.py, vet_kshir_and_final.py, and euclid_dr1_kinks.py (metrics archived in results.json)"
  files:
    - path: findings/code/gaia-dr4-23-stream-kinks-and-kshir-n1/results.json
      label: Machine-readable 23-stream Gaia DR4 audit, positive controls, Kshir-N1 metrics, hostile vetoes, and Euclid DR1 check
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP (gaiadr4.gaia_source, G < 20.7, ruwe < 1.4; Gaia DR4 RVS); ESA Euclid DR1 TAP
    (dr1.mer_catalogue_wide_survey, point_like_prob > 0.80); Pan-STARRS1 DR2 via MAST (20.4 < g < 22.3,
    iPSF - iKron < 0.05); IRSA SFD98/SandF extinction (refPixelValueSandF); Mateu (2023) galstreams +
    Ibata+24 tracks + Pelissier+26 (arXiv:2612.13301); Baumgardt MW GCs (165) + Pace LVDB dwarfs (71) +
    LMC/SMC/Sgr; SDSS DR18 SkyServer; LAMOST DR7 CfA VizieR.
credit:
  observed_by: "ESA Gaia (DPAC, DR4); ESA Euclid (DR1); Pan-STARRS1 (DR2); IRSA SFD98/SandF; SDSS; LAMOST"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted search and vetting scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt tidal-stream-kinks"
data:
  survey: "Gaia DR4; Euclid DR1; Pan-STARRS1 DR2; SFD98/SandF"
  release: "Gaia DR4; Euclid DR1; PS1 DR2; galstreams / Ibata+24 / Pelissier+26"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "Mateu (2023) galstreams and Ibata+24 cold stream catalogs (23 target streams)"
    - "Bonaca et al. (2019) GD-1 spur/gaps; Tavangar et al. (Dec 2026, arXiv:2612.15636) AAU-ATLAS northern spur"
    - "Pelissier et al. (Dec 8, 2026, arXiv:2612.13301) Euclid DR1 streams (Severn, Mandovi, Tarn-Garonne, Duwamish, Lot)"
    - "Known perturbed/dual systems: Pal 5 (Erkal+17, Pearson+17, Bonaca+20), Jhelum-a/b (Bonaca+19b), M30 (Sollima+20), NGC 1261a/b (Ibata+24), NGC 288"
    - "Baumgardt MW GCs (165) + Pace LVDB MW dwarfs (71) + LMC/SMC/Sgr (223 baryonic perturbers; 287 masked systems)"
  result: >-
    AAU-ATLAS northern spur matches Tavangar et al. (Dec 2026, arXiv:2612.15636) and is reported as an
    independent blind recovery. No prior report of an off-track northern spur at Kshir phi1 = -8.7 to
    -2.7 deg (Kshir-N1) was found in these catalogs on 2026-12-15.
reported_to: "not yet"
---

## Evidence

- **Positive Control #1 (`GD-1`, PASSED at >12σ):** Blind Gaia DR4 recovery of Bonaca et al. (2019)'s `φ1 ≈ -36°` northern off-track spur (`Z = 12.18σ`, `N = 96` vs `20.1` expected background, matching stream proper motion), southern blob (`φ1 = -18°`, `Z = 8.69σ`, `N = 89` vs `30.0`), and all three known gaps (`φ1 = -22.5°` at `6.45σ`, `φ1 = -9.0°` at `5.62σ`, and `φ1 = -43.0°` at `4.36σ` wide / `>5σ` in the tight core), with flat SFD98 `E(B-V) = 0.0101–0.0127 mag` and peak Gaia DR4 `N_good_obs_al`.
- **Independent Blind Positive Control #2 (`AAU-ATLAS` Northern Spur — Tavangar et al., Dec 2026, `arXiv:2612.15636`):** Using ultra-tight Gaia DR4 proper-motion selection (`|Δμ_φ1*| < 0.45`, `|Δμ_φ2| < 0.30 mas/yr`), our pipeline blindly recovered the northern off-track spur (`φ1_ours ∈ [-9.2°, +0.8°]`, `+0.45° < Δφ2 < +1.35°`): `N = 32` vs `5` south-mirror vs `2` far-sideband (`Z_mir = 8.05σ`, `Z_far = 7.52σ`; 5,000-trial global look-elsewhere `p = 0.00040`, `Z_global = 3.35σ`). Relative to the smooth `MWPotential2014` orbit, counts sharpen to `51` north vs `3` south vs `5` far, with indistinguishable CMD (`KS G_0 p = 0.697`, `(BP-RP)_0 p = 0.215`), identical parallax (`p = 0.608`), uniform background (`N/S = 1.020`), bar-immune orbit (`r_peri = 12.66 kpc`, `0` close baryonic flybys), and IMF-consistent Pan-STARRS1 DR2 sub-Gaia photometry (`Core +3.43σ`, `North Spur +0.70σ`).
- **Additional Blind Known-System Recoveries:** `Pal 5` trailing-tail bar/Sgr fanning and kink (`Δχ² = 195.2`, gap `7.06σ`, Sgr flyby `b_nom = 3.48 kpc` at `-1.02 Gyr`), `Jhelum-a/b` (`7.52σ`), `NGC 1261a/b` (`6.82σ`), `NGC 288` extra-tidal envelope (`8.46σ`), and `M30` L1/L2 S-curve (`5.85σ`).
- **Provisional Tier-B Candidate (`Kshir-N1`):** Off-track northern excess along `Kshir` (`φ1 ∈ [-8.7°, -2.7°]`, `Δφ2 ∈ [+0.45°, +1.35°]`) with `N = 39` vs `10` mirror vs `16` far (`Z_mir = 6.72σ` field-normalized, `Z_far = 5.65σ`), uniform dust (`ΔE(B-V) = +0.0007 mag`), flat all-sky Gaia DR4 HEALPix-7 completeness (`N/S = 1.056`, `N_obs = 580` vs `582`), matched proper motion (`KS dmu1/dmu2 p = 0.173`), matched parallax (`p = 0.778`), and a bar-immune orbit (`r_peri = 14.43 kpc`, no close baryonic flybys).
- **Euclid DR1 (`arXiv:2612.13301`) `Phoenix ↔ Severn` Kinematic Null:** Testing Pélissier et al. (Dec 8, 2026)'s open question in Gaia DR4 (`G < 20.7`) yields `ON (|φ2| < 0.35°) = 13` vs `10.75` expected from off-track sidebands (`Z = +0.7σ`), ruling out a bright Phoenix-PM RGB extension along `Severn` (consistent with Severn's `33.5 mag/arcsec²` surface brightness).
- **Hostile Veto of All Naive `4.5–7.2σ` Triggers:** Uniform circle-union geometry, continuous `MWPotential2014` orbit residuals, and 1,000–5,000-trial global look-elsewhere permutations eliminated naive triggers in `Leiptr` (`Z_glob = -0.05σ` pos, `+0.57σ` PM; `12` vs `9` wings), `Svol/M3` (`Z_glob = -0.57σ` PM, `-0.87σ` pos; `r_peri = 4.74 kpc` bar + M3 + NGC 4833), `Ylgr` (tail drops below background gradient), `Phlegethon` (degree-2 track tilt), `Phoenix` (circle-union scallop edge), and `Sylgr` (low-N stream widening).

## Measured

- **Census Scale:** `23` cold globular-cluster streams audited in ESA Gaia DR4 (`G < 20.7`, `RUWE < 1.4`), spanning `d = 3.0–21.4 kpc` and `L = 12.8°–75.0°`, with `287` known GCs and MW dwarfs masked. Full per-stream table (`SNR`, `N_on`, `σ_core`, top gaps/kinks/spurs) is recorded in `findings/code/gaia-dr4-23-stream-kinks-and-kshir-n1/results.json`.
- **`Kshir-N1` Measurements:**
  - Sky footprint: `RA = 229.8°–244.7°`, `Dec = +67.4°..+69.2°` (median `RA = 235.57°`, `Dec = +68.60°`); stream coordinates `φ1 ∈ [-8.7°, -2.7°]`, `Δφ2 ∈ [+0.45°, +1.35°]`, `d = 11.0 kpc`.
  - Gaia DR4 counts: `N_spur = 39`, `N_mirror = 10`, `N_far = 16`, `N_core = 35`; all-sky HEALPix-7 `N/S = 1.056`, `N_obs = 580` (N) vs `582` (S); median `RUWE = 1.009`.
  - Significance: `Z_mirror_raw = 6.90σ`, `Z_mirror_field_norm = 6.72σ`, `Z_far = 5.65σ`; 5,000-trial global look-elsewhere `p = 0.0030` (`Z_global = 2.75σ`).
  - `MWPotential2014` orbit-frame counts: `31` north vs `18` south vs `14` far (orbit passes `+0.18°` north of the `ibata2024` track at `φ1 = -6°`).
  - Distributions & dust: `KS(G_0) p = 0.371`, `KS((BP-RP)_0) p = 0.001` (slight blueward shift), `KS(Δμ_φ1*) p = 0.173`, `KS(Δμ_φ2) p = 0.173`, `KS(parallax) p = 0.778`; SFD98 `E(B-V) = 0.0263` (core), `0.0266` (N), `0.0260` (S), `ΔE(B-V)_NS = +0.0007 mag`.
  - Pan-STARRS1 DR2 sub-Gaia (`20.4 < g < 22.2`): `mc = 522 / cc = 1540` (`Z_core = +0.68σ`), `mn = 530 / cn = 1545` (`Z_north = +0.87σ`), `ms = 486 / cs = 1496`.
- **Euclid DR1 MER Coverage Check:** Verified `196,208` (`Mandovi`) and `293,323` (`Tarn-Garonne`) high-purity Euclid DR1 MER stars (`point_like_prob > 0.80`, `spurious_flag = 0`), plus coverage along `Duwamish`, `Lot`, and `NGC 1261`.

## Inferred

- **3D `galpy` (`MWPotential2014`) 1.5 Gyr Orbit Backtracking (50 Monte Carlo draws vs 223 baryonic perturbers):**
  - `Kshir` orbits at `r_peri = 14.43 kpc`, `r_apo = 15.30 kpc` (bar-immune); closest baryonic encounters are `NGC 2298` (`1.43 kpc = 95 r_h` at `-430 Myr`) and `Sagittarius` (`5.70 kpc` at `-1075 Myr`), leaving no known baryonic culprit if `Kshir-N1` is physical.
  - `AAU-ATLAS` orbits at `r_peri = 12.66 kpc`, `r_apo = 41.88 kpc` (bar-immune, `0` close baryonic flybys).
- **Population Conclusion:** Across 23 cold GC streams in Gaia DR4 (`G < 20.7`), confirmed global `>=4.5σ` off-track subhalo spurs remain rare (`GD-1` and `AAU-ATLAS`), and most naive `4.5–7σ` local triggers vanish once exact coverage geometry, continuous physical-orbit residuals, and global look-elsewhere trials are enforced.

## Confidence

- **Zero new confirmed `>=4.5σ` global discoveries:** High confidence (computed across all 23 streams with uniform strip geometry, physical orbit residuals, and 1,000–5,000 permutation trials; validated by blind recoveries of `GD-1` and `AAU-ATLAS`).
- **`Kshir-N1` as Tier-B provisional candidate:** Moderate / provisional confidence (not a confirmed discovery). Four explicit caveats prevent Tier-A promotion: (1) 5,000-trial single-stream look-elsewhere reduces local `6.72σ` to `Z_global = 2.75σ` (`p = 0.0030`); (2) shifting from the `ibata2024` track to the `MWPotential2014` orbit (`+0.18°` north at `φ1 = -6°`) reduces the north/south asymmetry from `39 vs 10` to `31 vs 18` (`~2.4σ` local); (3) `KS((BP-RP)_0) p = 0.001` shows a slight blueward color offset; (4) un-PM-filtered PS1 sub-Gaia photometry (`+0.87σ` vs `+0.68σ` core) is IMF-consistent but not an independent `>3σ` lock.

## Left out

- Outer scalloped edges of circular Gaia DR4 TAP query tiles (`|Δφ2| > y_max`) were strictly excluded to enforce 100%-uniform rectangular strip coverage.
- Known globular clusters and dwarf galaxies (`287` systems from Baumgardt and LVDB, plus stream progenitors such as `Pal 5`, `NGC 288`, `M30`, `NGC 1261`, `M2`, `M5`, `M92`, `NGC 5466`) were masked around their tidal radii.
- Sub-Gaia faint MSTO kinematics (`G > 20.7`) are not available in Gaia DR4; deep Euclid DR1 / Rubin LSST / spectroscopic follow-up is outside this Gaia DR4 sweep.

## Open questions

- **Decisive test for `Kshir-N1`:** Radial velocities (expected `v_rad ≈ -263 km/s`) and metallicities for the `39` Gaia DR4 `Kshir-N1` stars via **DESI DR2** or **WEAVE** spectroscopy to distinguish a genuine comoving stream spur from an orbit-frame fluctuation or blue halo field contamination.
- Deeper PM-selected photometry (Rubin LSST / Euclid wide) on `Kshir`, `Phoenix`, and `Severn` to test whether faint MSTO stars reveal subhalo gaps or spurs below Gaia DR4's `G = 20.7` limit.

## Reproduce

- Complete machine-readable results (positive controls, 23-stream sweep table, `Kshir-N1` metrics, hostile-veto rejections, and Euclid DR1 audit) are attached in `findings/code/gaia-dr4-23-stream-kinks-and-kshir-n1/results.json`.
- Inputs are public ESA Gaia DR4 TAP (`gaiadr4.gaia_source`), ESA Euclid DR1 TAP (`dr1.mer_catalogue_wide_survey`), Pan-STARRS1 DR2 MAST, IRSA SFD98/SandF, `galstreams`/Ibata+24 tracks, Baumgardt GCs, and Pace LVDB.

## Corrections

- 2026-12-15: First posted.
