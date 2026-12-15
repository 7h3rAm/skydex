---
id: gaia-dr4-low-lat-skydex-pup1-and-rrl-null
name: "Skydex-Pup1 (GDR4 J0752.7-4804) Cluster Candidate & Gaia DR4 Satellite Sweep"
short_description: "Compact low-latitude star cluster candidate Skydex-Pup1 and all-sky Gaia DR4 RR Lyrae satellite limits"
claim: >-
  Multi-track Milky Way satellite search combining (A) all 246,306 Gaia DR4 VariRrlyrae stars
  (30,873 clean d >= 23 kpc halo RRLs), (B) 281.96 million Gaia DR4 stars across 9,437 deg^2 at low
  Galactic latitude (10 < |b| < 25 deg), and (C) 21 Euclid DR1 Wide tiles (10.5 deg^2), calibrated
  against 8,800 cataloged systems and 65 blind positive controls (22 MW dwarfs + 14 GCs in Track A;
  43 systems including Centaurus I and Laevens 3 in Track B). Track A rules out uncataloged bright or
  intermediate-luminosity (M_V <= -3) dwarfs with >= 2 Gaia DR4 RRLs outside the Sgr/MC planes (0/75
  novel pairs exceed TS = 10 in Gaia DR4/PS1/SkyMapper/LS DR10). Track B identifies one uncataloged
  Tier-2 compact low-latitude outer-disk/halo star cluster candidate, GDR4 J0752.7-4804 (Skydex-Pup1;
  RA = 118.1799 deg, Dec = -48.0676 deg, l = 262.03 deg, b = -10.50 deg; blind TS = 32.9, refined
  TS = 22.55 with 16 vs 3.64 stars inside 1.2', Plummer r_h = 0.80', mu = (-1.562, +2.836) mas/yr,
  plx_corr = +0.0611 +/- 0.0208 mas, zero dust-window offset), requiring deep r ~ 24 DECam/LSST
  imaging to overcome the ~10^8-trial survey look-elsewhere factor.
claim_type: new discovery
kind: halo-star-cluster-candidate
moving: false
hunt: milky-way-satellites
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
coords:
  ra_deg: 118.17992
  dec_deg: -48.06761
identifiers:
  - "GDR4 J0752.7-4804"
  - "Skydex-Pup1"
  - "Gaia DR4 5518282219378319872"
images:
  figure: "findings/assets/gaia-dr4-low-lat-skydex-pup1-and-rrl-null/figure.webp"
  figure_caption: "Six-panel diagnostic for Tier-2 compact cluster candidate GDR4 J0752.7-4804 (Skydex-Pup1): SkyMapper color cutout with 20 Gaia DR4 PM members (top left), 20'x20' PM+parallax spatial map (top center), Gaia DR4 vector-point PM diagram (top right), Plummer radial density profile r_h = 0.80' vs off-PM control (bottom left), dereddened Gaia DR4 CMD at E(B-V) = 0.209 (bottom center), and 400-trial offset/PM-scrambled negative-control TS distribution (bottom right)."
  fov_arcsec: 240
  survey: auto
summary_rows:
  - label: Gaia DR4 sweep
    value: "281.96M stars (9,437 deg²) + 246k RRLs"
    dim: "10° < |b| < 25° (20.46M halo-PM stars) + all-sky VariRrlyrae + 21 Euclid DR1 tiles"
  - label: blind recoveries
    value: "22 MW dwarfs (RRL) · 43 systems (low-|b|)"
    dim: "Includes Centaurus I (116 kpc, TS = 62.9), Laevens 3 (67 kpc, TS = 58.9), 5/5 UFD controls"
  - label: Tier-2 candidate
    value: "GDR4 J0752.7-4804 (Skydex-Pup1)"
    dim: "TS = 32.9 blind / 22.55 refined (16 vs 3.64 in 1.2'); r_h = 0.80'; ΔE(B-V) = 0.000"
  - label: kinematics & dist
    value: "μ = (−1.562, +2.836) mas/yr · d_plx = 16.4 kpc"
    dim: "ϖ_corr = +0.0611 ± 0.0208 mas (12.2–24.8 kpc); bright RGB RV = +100.9 ± 8.6 km/s"
reproduce:
  command: "Run build_references.py, track_a_fof.py, track_a_followup_v2.py, track_b_lowb_sweep.py, track_b_part2.py, characterize_discovery.py, and track_c_euclid_sweep.py (summary in results.json)"
  files:
    - path: findings/code/gaia-dr4-low-lat-skydex-pup1-and-rrl-null/results.json
      label: Machine-readable Track A/B/C summary, positive controls, vetoed peaks, and GDR4 J0752.7-4804 metrics
  repo: null
  data_inputs: >-
    ESA Gaia DR4 VariRrlyrae (246,306 stars across 1,788 Parquet files) + GAVO gaia.dr4lite; ESA Gaia
    DR4 GaiaSource (288 HEALPix regions, 281.96M stars with tentative_parallax_bias); SkyMapper DR4;
    Pan-STARRS1 DR2; Legacy Survey DR10; ESA Euclid DR1 Wide (21 tiles); LVDB (1,630 entries) +
    Eridanus VI (arXiv:2612.10813) + Hunt & Reffert (2024, 7,167 clusters).
credit:
  observed_by: "ESA Gaia (DPAC, DR4); SkyMapper (DR4); Pan-STARRS1 (DR2); DESI Legacy Imaging Surveys (DR10); ESA Euclid (DR1)"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted multi-track sweep and vetting scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt milky-way-satellites"
data:
  survey: "Gaia DR4; SkyMapper DR4; Pan-STARRS1 DR2; Legacy Survey DR10; Euclid DR1"
  release: "Gaia DR4 (VariRrlyrae + GaiaSource); SkyMapper DR4; PS1 DR2; LS DR10; Euclid DR1"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "Local Volume Database (LVDB, 1,630 entries including 2025-2026 Aquarius IV, Eridanus V, Fornax-7, Carina IV, Phoenix III, DELVE 7/8, Leo VI)"
    - "Eridanus VI (Euclid J0420-3249, arXiv:2612.10813)"
    - "Hunt & Reffert (2024, J/A+A/686/A42; 7,167 clusters; nearest to Skydex-Pup1 is 71.8')"
    - "SIMBAD (15'), NED (5'), Harris, Baumgardt, Bica+2019, and 22 VizieR cluster catalogs"
  result: >-
    GDR4 J0752.7-4804 (Skydex-Pup1) is uncataloged across all 8,800 reference systems, SIMBAD (15'),
    NED (5'), Bica+2019, and 22 VizieR cluster catalogs as of 2026-12-15.
reported_to: "not yet"
---

## Evidence

- **Track A Positive & Negative Controls (All-Sky Gaia DR4 Distant RR Lyrae):**
  - Across `246,306` Gaia DR4 `VariRrlyrae` stars (`30,873` clean `d >= 23 kpc` halo RRLs outside LMC/SMC/Sgr-core), 3D + PM linking blindly recovered **`22` unique known MW dwarf galaxies** and **`14` halo GCs** at `r_proj < 500 pc, Δμ < 2.5σ` (`19` MW dwarfs at `r_proj < 200 pc`).
  - Fifty Monte Carlo PM-scrambled + sky-jittered null runs yielded `77` real vs `25.2 ± 4.8` MC compact isolated groups (`|B_Sgr| >= 15°`, `d >= 25 kpc`, `r_link < 200 pc`, `ΔG <= 0.35`, `rχ²_PM <= 3.0`; `+10.8σ`) and `2` vs `0.26 ± 0.44` triplets.
  - Deep Gaia DR4 PM+isochrone matched-filter follow-up recovered **5/5 UFD positive controls** (`Reticulum II TS = 148.8`, `Boötes I 86.9`, `Coma Berenices 50.8`, `Tucana II 15.3`, `Ursa Major II 13.7`; shifted-PM nulls `TS = 0.0–6.5`), while **0/75 novel compact isolated RRL pairs/triplets** exceeded `TS = 10` (`max TS = 8.3` for `RRL_72` at `92.7 kpc`, median `TS = 0.13`, matching shifted-PM nulls `max TS = 6.5`; `0` confirmed in PS1 DR2 / LS DR10 / SkyMapper DR4 / Euclid DR1).
- **Track B Positive Controls & Artifact Vetoes (`10° < |b| < 25°`, `9,437 deg²`, `281.96M` Gaia DR4 Stars):**
  - Blindly recovered **`43` known systems** inside the low-`|b|` band, including ultra-faint dwarf **Centaurus I** (`d = 116 kpc`, `b = +21.9°`, `TS = 62.9`), ultra-faint halo GC **Laevens 3** (`67 kpc`, `b = -21.2°`, `TS = 58.9`), `Palomar 1` (`TS = 346.8`), `Sagittarius dIrr` (`TS = 33.9`), `Carina dSph` (`1553.0`), `Ruprecht 106` (`2231.4`), `NGC 3109`, `IC 4662`, `11` Harris GCs, and `22` Hunt & Reffert clusters.
  - Cleanly vetoed dust-window and resolved-galaxy false positives: `(28.388°, +73.226°)` (`TS = 40.6`, dust hole `ΔE(B-V) = -0.122 mag`, `fg_ratio = 1.24`, flat PS1), `(196.326°, -49.504°)` (`TS = 58.7`, resolved knots in `NGC 4945`), and `(10.3–11.6°, +41.1–42.2°)` (`TS = 45–164`, outer disk of `M31`).
- **Evidence for Tier-2 Candidate `GDR4 J0752.7-4804` (`Skydex-Pup1`):**
  - Blind compact-kernel discovery `TS = 32.9` (`13` vs `1.5` in `1.0'`, `G < 20.5, plx < 0.15 mas`); refined `TS = 22.55` (`16` vs `3.64` in `1.2'`, `G < 21, plx < 0.25 mas`; `20` PM-coherent core stars within `1.5'`).
  - **400 local negative controls:** `200` offset fields (`max TS = 5.55`) and `200` PM-scrambled runs (`max TS = 11.23`) are both well below `TS = 22.55`.
  - **Dust & foreground controls:** Zero dust-window signature (`E(B-V)_SF11 = 0.209` at center vs `0.209` in `10'` ring, `ΔE(B-V) = 0.000`); `fg_ratio = 0.84`, `offpm_ratio = 0.00` in the `1.0'` core; sharp `9.4×` proper-motion density excess within `dPM <= 0.15 mas/yr`.
  - **SkyMapper DR4 independent bright-core check:** Recovers the Gaia-bright core excess (`18.8` vs `12.2 stars/arcmin²` at `r < 0.7'`), though too shallow beyond `G = 20.5` (`1` vs `6.2` non-Gaia stars) to test the faint main sequence.
- **Track C Euclid DR1 Wide Check:** Screened `44` high-`|b|` RRL pairs + `21` covered Wide tiles (`~10.5 deg²`, `28,630` point sources with `point_like_prob ∈ [0.85, 1.0]`, positive controls `Eridanus VI` & `Fornax-7`); two initial `TS = 27.0` peaks at `(263.528°, +64.177°)` and `(267.363°, +59.994°)` were vetoed as tile-edge masks (`Q1 = 0`, matching `1.53–1.70×` galaxy excess).

## Measured

- **Track A:** `246,306` `VariRrlyrae` scanned -> `50,188` high-`|b|` distant (`G > 16.8`, `|b| > 10°`) -> `30,873` clean `d >= 23 kpc` -> `9,631` isolated uncataloged ex-Sgr RRLs -> `77` compact groups (`75` followed up deeply; `max TS = 8.3`).
- **Track B:** `288` Gaia DR4 HEALPix regions (`~9,437 deg²` in `10° < |b| < 25°`), `281,957,467` total Gaia DR4 stars scanned, `20,462,887` halo-cut stars analyzed (`14.5 <= G <= 20.5`, `RUWE < 1.3`, `plx - tentative_parallax_bias < 0.15 mas`, `|μ| < 5 mas/yr`): Part 1 (`140` regions, `6,553 deg²`, `134.1M` stars, `1.5'–5.5'` kernels, `TS >= 35`) + Part 2 (`148` regions, `2,884 deg²`, `147.8M` stars, compact `0.9'/1.0'` kernel, `TS >= 28`).
- **`GDR4 J0752.7-4804` (`Skydex-Pup1`) Measurements:**
  - Position: `RA = 118.17992°`, `Dec = -48.06761°` (`l = 262.03°`, `b = -10.50°`).
  - Proper motion (Gaia DR4): `μ_α* = -1.562 ± 0.011 mas/yr`, `μ_δ = +2.836 ± 0.012 mas/yr`.
  - Bias-corrected parallax (Gaia DR4): `ϖ_corr = +0.0611 ± 0.0208 mas`.
  - Bright RGB member RV (Gaia DR4 `source_id = 5518282219378319872`): `RV = +100.9 ± 8.6 km/s`.
  - Structure & photometry: Plummer half-light radius `r_h = 0.80'`, `E(B-V)_SF11 = 0.209 mag` (`Δ = 0.000`), integrated observed `G_0 = 15.05`, median `BP - RP = 1.06`.

## Inferred

- **Distance, Size & Luminosity of `Skydex-Pup1`:** The bias-corrected parallax implies `d_plx = 16.4 kpc` (`1σ` range `12.2–24.8 kpc`, with CMD isochrones consistent with `~8–16.4 kpc`), corresponding to Galactocentric radius `R_GC ≈ 15.8–19.3 kpc`, vertical height `Z ≈ -2.3 to -3.0 kpc`, physical half-light radius `r_h = 2.9–3.8 pc` (at `12.5–16.4 kpc`), and absolute magnitude `M_V ≈ -0.8 to -1.5`. Together with `RV = +100.9 ± 8.6 km/s`, this is consistent with an ultra-faint outer-disk/warp or inner-halo star cluster if real.
- **Track A Satellite Limit:** No undiscovered bright or intermediate-luminosity (`M_V <= -3`) dwarf galaxy hosting `>= 2` Gaia DR4 RR Lyrae hides outside the masked Sagittarius and Magellanic planes; the `77 vs 25.2` compact RRL pair excess is consistent with diffuse halo streams/substructure (Virgo/HAC/Sgr wings) or ultra-faint systems (`M_V > -2`) below Gaia/PS1 RGB depth.

## Confidence

- **Track A RRL null (`M_V <= -3`, `>= 2` RRLs):** High confidence (22 known MW dwarfs blindly recovered; 5/5 UFD follow-up controls recovered at `TS = 13.7–148.8` vs `0/75` novel `> 10`).
- **`GDR4 J0752.7-4804` (`Skydex-Pup1`) as Tier-2 candidate:** Moderate / provisional confidence. While it passes every local dust, foreground, off-PM, and 400-trial null test (`max null TS = 11.23`), two major caveats prevent confirmation: (1) across `~9,437 deg² × PM cells` (`~10⁸` effective trials), a local `TS = 22.5–32.9` (`4.7–5.7σ`) sits near the ~1-per-survey Poisson tail; (2) its proper motion `(-1.56, +2.84) mas/yr` and color overlap the outer Galactic disk/warp field (`KS p = 0.40`), despite the sharp `9.4×` core PM concentration.

## Left out

- Large known systems were masked out: LMC (`12°`), SMC (`8°`), Sgr dSph core (`10°`) + Sgr stream plane (`|B_Sgr| < 15°` in Track A), M31 (`3°`), M33 (`1.5°`), and major nearby resolved spirals (`NGC 4945`, `Cen A`).
- Track B did not search the heavy-extinction Galactic midplane (`|b| <= 10°`) or high latitudes (`|b| >= 25°`, already heavily searched by DES/DECaLS/PS1/UNIONS).
- Track C Euclid DR1 Wide check covered `21` tiles (`~10.5 deg²`) and `44` high-`|b|` RRL pair locations, not the full Euclid DR1 footprint.

## Open questions

- **Decisive test for `Skydex-Pup1`:** Deep `g, r` imaging (`r ~ 24`, e.g. **DECam** or **Rubin LSST**) at `(118.1799°, -48.0676°)` to detect or rule out a coherent faint main sequence and turnoff below Gaia's `G = 20.5` limit.
- Multi-star radial velocities (e.g. **4MOST** or **Magellan/IMACS**) for the `20` Gaia DR4 core stars to test velocity coherence around the bright RGB star (`RV = +100.9 ± 8.6 km/s`).

## Reproduce

- Complete machine-readable results (reference catalog totals, Track A/B/C counts, positive controls, vetoed artifacts, and `GDR4 J0752.7-4804` metrics) are attached in `findings/code/gaia-dr4-low-lat-skydex-pup1-and-rrl-null/results.json`.
- Inputs are public ESA Gaia DR4 (`VariRrlyrae` & `GaiaSource`), GAVO `gaia.dr4lite`, SkyMapper DR4, PS1 DR2, Legacy Survey DR10, ESA Euclid DR1, LVDB, and Hunt & Reffert (2024).

## Corrections

- 2026-12-15: First posted.
