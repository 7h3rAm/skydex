---
id: gaia-dr4-desi-corbor-serpens-stream
name: "CorBor-Serpens: Provisional 35.6° Outer-Halo Stream Candidate & 28.6k-Star 6D Sweep"
short_description: "Provisional 36-degree metal-poor halo stream candidate CorBor-Serpens from a 28,632-star Gaia DR4 + DESI sweep"
claim: >-
  All-sky 6D outer-halo stellar stream search combining 28,632 unique metal-poor giants and BHBs from
  DESI DR1 MWS (23,176) and SDSS-V DR20 (5,922) paired with official 66-month ESA Gaia DR4 astrometry,
  plus 16,585 clean Gaia DR4 RR Lyrae and 38,593 hold-out SDSS DR18 stars, blindly recovers 13 known
  outer-halo streams with 0/200 >= 4.5-sigma global shifted-orbit false positives; finds zero Tier-A
  novel streams clearing Z_OOS >= 4.0 sigma in blind Gaia DR4 field stars; and identifies one clean
  Tier-B provisional novel outer-halo stream candidate, CorBor-Serpens (DEEP_05 / LB_05 core): a
  35.6-deg-long, thin (sigma_phi2 = 0.49 deg, core 0.38 deg), very metal-poor ([Fe/H] = -2.16,
  IQR = 0.32) prograde stream at d = 20.2 +/- 2.6 kpc (10 DESI DR1 members: 8 RGB + 2 BHB; core
  ON = 7/0, Z_emp = +6.49 sigma, Z_RV = +7.35 sigma, sigma_v = 2.8 km/s) with suggestive blind
  non-DESI Gaia DR4 excess (OOS = 2/0 BHB stars, Z_OOS = +2.32 sigma; 0/120 OOS nulls >= 4 sigma).
claim_type: new discovery
kind: stellar-stream
moving: false
hunt: new-stellar-streams
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
coords:
  ra_deg: 236.71
  dec_deg: 21.55
identifiers:
  - "CorBor-Serpens"
  - "DEEP_05"
  - "LB_05"
images:
  figure: "findings/assets/gaia-dr4-desi-corbor-serpens-stream/figure.webp"
  figure_caption: "Tier-B provisional outer-halo stream candidate CorBor-Serpens (DEEP_05 / LB_05): (a) 35.6-deg sky track and MWPotential2014 orbit (alignment 0.85 deg); (b) official 66-month Gaia DR4 proper-motion tracks; (c) DESI DR1 heliocentric RV track and [Fe/H] (median -2.16); (d) dereddened Gaia DR4 CMD (RGB MAD = 0.039 mag, 2 discovery BHBs + 2 blind non-DESI OOS BHBs) with 120-trial DR4 OOS null histogram."
summary_rows:
  - label: 6D halo sample
    value: "28,632 spec + 16,585 RRL (Gaia DR4)"
    dim: "23,176 DESI DR1 + 5,922 SDSS-V DR20 (5,682 BHBs, 2,548 South); 38,593 SDSS DR18 hold-out"
  - label: controls & nulls
    value: "13 known streams · 0/200 global nulls"
    dim: "max min(Z_emp, Z_RV) = 2.58σ ex-known; 0/120 DR4 OOS nulls >= 4σ"
  - label: Tier-B candidate
    value: "CorBor-Serpens (35.6°, d = 20.2 ± 2.6 kpc)"
    dim: "10 DESI (8 RGB + 2 BHB), [Fe/H] = -2.16, core 7/0 (Z_emp = 6.49σ, Z_RV = 7.35σ, σ_v = 2.8 km/s)"
  - label: blind Gaia DR4 OOS
    value: "ALL 6/1 (+3.07σ) · OOS 2/0 (+2.32σ)"
    dim: "Both blind non-DESI OOS stars sit on the d = 20 kpc BHB locus; sub-4σ -> Tier-B provisional"
reproduce:
  command: "Run fetch_novelty.py, stream_desi_mp_giants.py, dr4_desi_deep_finder.py, sdss5_dr20_gaia_dr4_hunt.py, fetch_and_search_rrl.py, and run_null_suite_and_audit.py (summary in results.json)"
  files:
    - path: findings/code/gaia-dr4-desi-corbor-serpens-stream/results.json
      label: Machine-readable catalog totals, 13 positive controls, 200/120 null suites, CorBor-Serpens metrics, and rejected candidates
  repo: null
  data_inputs: >-
    DESI DR1 MWS (rvpix-main-{dark,bright,backup}.fits via NERSC) crossmatched with official 66-month
    ESA Gaia DR4; SDSS-V DR20 (BOSS + APOGEE) x Gaia DR4; all-sky Gaia DR4 RR Lyrae; hold-out SDSS
    DR18 sppParams; novelty database of 252 known streams (galstreams 217, Wayfinding Ferguson+26 21,
    Euclid DR1 Pelissier+26 10, Serpens-24, Tian+24, Cocytos Aganze+25, Cetus-North Yuan+19) and 690
    LVDB dwarfs/GCs.
credit:
  observed_by: "ESA Gaia (DPAC, DR4); DESI Collaboration (DR1 MWS); SDSS-V (DR20); SDSS (DR18)"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted 6D search and null-calibration scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt new-stellar-streams (ref. Rohan Naidu, arXiv:2405.19410)"
data:
  survey: "Gaia DR4; DESI DR1 MWS; SDSS-V DR20; SDSS DR18"
  release: "Gaia DR4 (66-month); DESI DR1; SDSS-V DR20; SDSS DR18"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "galstreams (217 streams, Mateu 2023)"
    - "Ferguson et al. (2026, arXiv:2612.11672v2) Wayfinding (21 streams)"
    - "Pelissier et al. (2026, arXiv:2612.13301) Euclid DR1 (10 streams)"
    - "Serpens-24, Tian+24, Cocytos (Aganze+25), Cetus-North (Yuan+19) + 690 LVDB dwarfs and globular clusters"
    - "6D galpy +/-2 Gyr orbit integration and (L, E) angular-momentum separation check"
  result: >-
    CorBor-Serpens (DEEP_05 / LB_05) is separated by Delta L_min = 1,289.2 kpc km/s from the nearest
    known stream in angular momentum (Phoenix.shipp2019), and sits 6.0-10.4 deg on sky and >100 km/s in
    v_GSR (+155 vs +50 km/s) from Hermus (r_peri = 14.45 kpc, e = 0.22 vs Hermus r_peri = 4 kpc,
    e = 0.62). No prior match found across 252 known streams and 690 LVDB systems on 2026-12-15.
reported_to: "not yet"
---

## Evidence

- **Blind Positive Controls (13 Known Outer-Halo Streams Recovered Across Both Hemispheres):** Our vectorized 36-angle great-circle + pairwise RANSAC 6D stream finder (using empirical footprint normalization `α_emp = N_all,ON / N_all,OFF` to prevent survey-edge artifacts) blindly recovered `Orphan-Chenab` (`Z_emp = 15.16σ`, `Z_RV = 16.91σ`), `Serpens-24` (`9.17σ / 10.63σ`), `Cocytos` (`9.57σ / 8.20σ`), `Scamander / GD-1` (`9.53σ / 11.12σ`), `Pal 5` (`5.52σ / 12.07σ`), `Gaia-5` (`7.32σ / 8.46σ`), `Tian+24` retrograde (`6.78σ / 14.63σ`), `AAU-ATLAS` South (`5.62σ / 7.22σ` in SDSS-V DR20 & `6.56σ` in RRLs), `Cetus-North` (`5.51σ / 8.00σ`), `Cetus-Palca` (`4.88σ / 5.73σ`), `LMS-1 / Wukong` (`4.94σ / 6.77σ`), `Sagittarius` (`9.36σ / 7.10σ`), and `Tucana III` (`4.53σ` in Gaia DR4 RRLs).
- **Null Control Calibration:**
  - **200-trial global 6D shifted-orbit / rotated-pole null suite** across all 28,632 stars: **`0/200 >= 5σ`** and **`0/200 >= 4.5σ`** ex-known-streams (`max min(Z_emp, Z_RV) = 2.58σ`).
  - **120-trial Gaia DR4 2D PM-offset and shifted-sky-track nulls** on `DEEP_05`: **`0/120 >= 5σ`** and **`0/120 >= 4σ`** on strict out-of-sample (OOS) stars (`max Z_OOS = 2.69σ`; 1/120 ALL null at `10.79σ` is known `LMS-1 / Serpens-24 / Pal 5` crossing the strip at shifted PM). On the `LB_05` core: **`0/119 >= 5σ`** and **`0/119 >= 4σ`** on both ALL (`max = 3.80σ`) and OOS (`max = 1.98σ`).
- **Evidence for `CorBor-Serpens` (`DEEP_05` / `LB_05` core):**
  - **6D Spectroscopic Coherence:** `10` DESI DR1 MWS members (`8` RGB + `2` BHB) spanning `35.6°` (`Z_emp = +4.92σ`, `Z_RV = +5.30σ`), anchored by an ultra-cold core (`LB_05`: `ON = 7`, `OFF = 0`, `side = 0`, `Z_emp = +6.49σ`, `Z_RV = +7.35σ`, `σ_v = 2.8 km/s`, `σ_φ2 = 0.38°`).
  - **CMD & Extinction Uniformity:** Tight metal-poor RGB sequence (`CMD MAD = 0.039 mag` full arc; `0.0134 mag` core) with flat extinction (`ΔE(B-V) = -0.0011 mag` full arc; `-0.0081 mag` core).
  - **Suggestive Independent Out-of-Sample Excess:** Official 66-month Gaia DR4 metal-poor field selection yields `ALL = 6/1` (`Z = +3.07σ`) and strict non-DESI `OOS = 2/0` (`Z_OOS = +2.32σ`, `α = 0.429`) — both blind non-DESI OOS stars sit squarely on the `d = 20 kpc` BHB locus (`(BP-RP)_0 = +0.01..+0.07`, `M_G0 = +1.0`), doubling the BHB count from `2` to `4`. Hold-out SDSS DR18 raw sky+RV (no PM cut) yields a mild excess (`37` in vs `187` sideband, `Z_RV = +1.94σ`).

## Measured

- **Parent Catalogs:**
  - DESI DR1 MWS × official Gaia DR4: `23,176` clean outer-halo stars (`4,197` BHBs + `18,979` VMP RGBs; `12–65 kpc`, `|b| > 20°`, `RUWE < 1.3`, `ϖ_DR4,corr - 2σ_ϖ < 0.09`, `[Fe/H] < -1.40`).
  - SDSS-V DR20 (BOSS + APOGEE) × official Gaia DR4: `5,922` stars (`1,697` BHBs + `4,225` VMP RGBs, including `2,361` at `δ < -15°`; `12–68 kpc`, `|b| > 20°`, `RUWE < 1.35`, `[Fe/H] < -1.25`).
  - Combined deduplicated 6D master: `28,632` unique stars (`5,682` BHBs + `22,950` RGBs; `2,548` at `δ < -15°`), with `690` LVDB dwarfs/GCs + LMC/SMC + Sgr masked.
  - All-sky Gaia DR4 RR Lyrae: `16,585` clean outer-halo stars (`31,717` total; `6,157` at `δ < -20°`; `11.5–75 kpc`, `|b| > 20°`).
  - Hold-out SDSS DR18 `sppParams`: `38,593` stars (`7,275` BHBs + `31,318` metal-poor giants).
- **`CorBor-Serpens` (`DEEP_05` Full Arc / `LB_05` Core) Measured Properties:**
  - Footprint: `RA ∈ [229.75°, 247.64°]`, `Dec ∈ [-3.12°, +35.15°]` (median `RA = 236.71°`, `Dec = +21.55°`, `b_med = +49.7°`), arc length `L = 35.6°`, Gaussian width `σ_φ2 = 0.49°` (core `0.38°`).
  - Distance & metallicity: `d = 20.16 ± 2.62 kpc` (MAD; core `~19.0 kpc`), median `[Fe/H] = -2.16` (`IQR = 0.32`; core `-2.24`).
  - Kinematics: Gaia DR4 median `μ_α* = -0.940 mas/yr`, `μ_δ = -3.057 mas/yr`; DESI heliocentric `v_rad = +37.4 ± 11.9 km/s` (MAD; core `σ_v = 2.8 km/s`).
  - Gaia DR4 OOS counts: metal-poor cut `ALL = 6/1` (`Z = +3.07σ`), `OOS = 2/0` (`Z = +2.32σ`); standard cut `ALL = 15/15` (`Z = +2.29σ`), `OOS = 7/14` (`Z = +0.33σ`, `α = 0.429`).

## Inferred

- **Galactic Orbit (`galpy` `MWPotential2014`):** Prograde outer-halo orbit with `L = (+269.2, +3162.8, -1613.3) kpc km/s`, `E = -7451.6 km²/s²`, `r_peri = 14.45 kpc`, `r_apo = 22.65 kpc`, eccentricity `e = 0.22`.
- **Potential-Mass Stability:** Orbit-to-stream alignment remains tight across `0.75×–1.25×` Milky Way halo mass: `0.87°` (`r_peri = 17.25`, `r_apo = 26.69 kpc`) at `0.75×`, `0.85°` at `1.00×`, and `0.85°` (`r_peri = 13.55`, `r_apo = 20.62 kpc`) at `1.25×` (core `LB_05` alignment `0.55°–0.56°`).
- **Luminosity & Nature:** The thin width (`0.38°–0.49°`), low velocity dispersion (`2.8 km/s` in core), and very low metallicity (`[Fe/H] = -2.16`) point toward a low-luminosity globular-cluster or ultra-faint dwarf stream roughly `~3×` less luminous than `Serpens-24`, explaining why Gaia DR4 RGB/BHB stars alone fall below `4σ` out-of-sample.

## Confidence

- **Zero Tier-A confirmed discoveries (`Z_OOS >= 4.0σ`):** High confidence across the searched DESI DR1, SDSS-V DR20, and all-sky Gaia DR4 RR Lyrae footprints.
- **`CorBor-Serpens` as Tier-B provisional candidate:** Moderate / provisional confidence. It clears every spectroscopic 6D, CMD-width, extinction, orbit-alignment, novelty, and global/OOS null-control gate (`0/200` global, `0/120` DR4 OOS), and adds 2 blind non-DESI BHB stars on the `20 kpc` locus (`Z_OOS = +2.32σ`), but falls below our pre-set `Z_OOS >= 4.0σ` Tier-A confirmation bar in Gaia DR4 field stars alone.

## Left out

- **Rejected Novel Candidates (all audited and explicitly excluded):**
  - `ALLSKY6D_19` (`b = +75.1°`, 7 DESI + 1 SDSS-V): failed blind Gaia DR4/IRSA OOS (`OOS = 1/5`, `Z_OOS = 0.00σ`), broad RGB CMD (`MAD = 0.099 mag`), and SDSS DR18 RV (`Z = 0.66σ`).
  - `ALLSKY6D_09` (`b = +28.7°`, 5 BHB + 1 RGB): compact `4°` clump plus 1 outlier, `Z_SDSS = 0.00σ`.
  - `ALLSKY6D_13`: lies `1.4°` on the known `Hermus.grillmair2014` photometric track (`d = 19.6 kpc`); excluded conservatively.
  - `SDSS5DR4_03 / ALLSKY6D_12`: `6.9°` from SMC / `14.0°` from LMC with Magellanic kinematics (`v_rad = +176 km/s`, `μ = (+1.39, -1.00)`); Magellanic Bridge/SMC debris.
  - `DEEP_14, DEEP_20, DEEP_19, DEEP_11, DEEP_12, LB_10`: failed blind IRSA Gaia OOS (`Z_OOS = 0.00–0.76σ`) and SDSS DR18/DR20 checks.
  - `RRL_22, RRL_21, RRL_10` (top PM-aligned Gaia DR4 RRL arcs): failed blind Gaia field-giant OOS (`Z_OOS = 0.00–1.44σ`; `0/54` nulls `>= 4σ`).
- Low-latitude regions (`|b| <= 20°`) and stars within masked radii of `690` LVDB dwarfs/GCs, LMC, SMC, and Sagittarius were excluded.

## Open questions

- **Decisive confirmation tests for `CorBor-Serpens`:**
  1. Radial velocities and metallicities of the `2` blind non-DESI Gaia DR4 BHB candidates and fainter stream turnoff/subgiant stars via **DESI DR2** or **WEAVE** spectroscopy.
  2. Deep main-sequence turnoff matched-filter imaging (`r ~ 21–24`) along the `35.6°` track in **Rubin LSST** or archival **DECam/CFHT** imaging to test for a `>5σ` MSTO overdensity below Gaia's magnitude limit.

## Reproduce

- Complete machine-readable results (catalog counts, 13 blind positive controls, 200-trial global and 120-trial DR4 null suites, `CorBor-Serpens` metrics, and rejected candidates) are attached in `findings/code/gaia-dr4-desi-corbor-serpens-stream/results.json`.
- All inputs are public ESA Gaia DR4, DESI DR1 MWS (`rvpix-main-{dark,bright,backup}.fits`), SDSS-V DR20, SDSS DR18 `sppParams`, `galstreams`, Wayfinding, Euclid DR1 stream tables, and LVDB.

## Corrections

- 2026-12-15: First posted.
