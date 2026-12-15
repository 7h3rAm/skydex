---
id: gaia-dr4-apogee-nsc-and-cluster-ejecta
name: "UCAC4 626-045763"
batch_count: 9
short_description: "Three super-solar NSC halo ejecta, two outbound GC giants, and four 6D open-cluster runaways in Gaia DR4"
claim: "Nine newly identified dynamically ejected Milky Way stars from a dual-track Gaia DR4, SDSS-V DR20 APOGEE, and GALAH DR4 6D phase-space and chemical-tagging hunt: three super-solar APOGEE DR20 Nuclear Star Cluster (NSC) halo ejecta candidates (DESI-312 analogs) led by UCAC4 626-045763, two directly outbound inner-Galactic-Centre extreme-velocity giants, and four triple-lock 6D open-cluster runaways traced back to Ruprecht 147, Stephenson 1, CWNU 136, and Alessi 19, alongside a calibrated 20-sky scrambled-cluster null finding zero globular-cluster ejections."
claim_type: new discovery
kind: hypervelocity-and-runaway-stars
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
images:
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/gaia-dr4-apogee-nsc-and-cluster-ejecta/figure.webp"
  figure_caption: "3D Galactocentric backward tracebacks in (X, Y) (top) and (R_cyl, Z) (bottom) using McMillan17 (solid colored), MWPotential2014 (dashed black), and 80 Monte Carlo draws for the three APOGEE DR20 super-solar NSC halo ejecta (NSC-1/2/3), direct outbound inner-GC giant Gaia DR4 6236463526512162944, and blind positive control S5-HVS1."
coords:
  ra_deg: 146.57009
  dec_deg: 35.16826
identifiers:
  - "UCAC4 626-045763"
  - "Gaia DR4 794811568170240896"
  - "Gaia DR4 617423096651345152"
  - "UCAC4 586-053381"
  - "Gaia DR4 1316474963047554432"
  - "2MASS J15492715-2503445"
  - "Gaia DR4 6236463526512162944"
  - "UCAC4 363-074139"
  - "Gaia DR4 6249966697531448832"
  - "BD+49 3366"
  - "Gaia DR4 2168366504854687616"
  - "TYC 4230-2305-1"
  - "Gaia DR4 2239567476246760448"
  - "Gaia DR4 2174274558791777536"
  - "HD 213437"
  - "Gaia DR4 2704333721364429312"
summary_rows:
  - label: "Track 2a NSC ejecta"
    value: "3 super-solar APOGEE DR20 giants"
    dim: "[Fe/H] = +0.212 to +0.346, |Z| = 2.91–3.21 kpc, e = 0.92–0.97"
  - label: "Track 2b inner-GC giants"
    value: "2 outbound extreme-velocity stars"
    dim: "v_ej = 600–604 km/s, t_flight = 6.5–7.2 Myr; 0 unbound Sgr A* HVSs"
  - label: "Track 1-OC runaways"
    value: "4 triple-lock 6D cluster ejecta"
    dim: "Ruprecht 147, Stephenson 1, CWNU 136, Alessi 19 (P_hit = 99.4–100%)"
  - label: "Track 1-GC null"
    value: "0 / 66,944 stars pass FAP < 10⁻³"
    dim: "1,587 real vs 1,555.9 ± 40/sky scrambled (20 mock skies, 165 GCs)"
  - label: "positive controls"
    value: "3 / 3 blind recoveries"
    dim: "AE Aur (90.4%), μ Col (78.7%), S5-HVS1 (1,720.9 km/s, 100% unbound)"
reproduce:
  command: "Inspect derived tables under findings/code/gaia-dr4-apogee-nsc-and-cluster-ejecta/ and re-run 2,000-draw McMillan17 + MWPotential2014 orbit integrations from public Gaia DR4, SDSS-V DR20 APOGEE, GALAH DR4, Hunt & Reffert (2024), and Baumgardt & Vasiliev catalogs."
  files:
    - path: "findings/code/gaia-dr4-apogee-nsc-and-cluster-ejecta/results.json"
      label: "Complete vetted counts, positive controls, 9 primary + 3 Tier-2 candidates, GC null, and rejected contaminants"
    - path: "findings/code/gaia-dr4-apogee-nsc-and-cluster-ejecta/catalog.csv"
      label: "Summary table of the 9 primary dynamically ejected stars across Tracks 2a, 2b, and 1-OC"
  repo: null
  data_inputs: "ESA Gaia DR4 (gaiadr4.gaia_source, all_source_rvs, ap_xp, nss_*); SDSS-V DR20 APOGEE (aspcap_apogee_star); GALAH DR4 (galah_dr4.mainstartable); Hunt & Reffert (2024, J/A+A/686/A42) 2,917 clean 6D open clusters; Baumgardt & Vasiliev (2021/live) + Harris (2010) 165 Milky Way globular clusters."
credit:
  observed_by: "ESA Gaia; SDSS-V APOGEE; GALAH"
  measured_by: "Gaia DR4, SDSS-V DR20, and GALAH DR4 pipelines; 6D MC orbit integrations, chemical-tagging, and scrambled-sky FAP analysis by Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"
data:
  survey: "Gaia DR4; SDSS-V DR20 APOGEE; GALAH DR4; Hunt & Reffert (2024); Baumgardt & Vasiliev"
  release: "Gaia DR4; SDSS-V DR20; GALAH DR4"
  usage_rules: "All input catalogs are public archival datasets"
known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD TAP crossmatch for all 9 primary and 3 Tier-2 candidates"
    - "Internal Skydex findings/ crossmatch (0 overlaps)"
    - "Literature check against DESI-312 (Cavieres et al. 2026, arXiv:2611.02409) and published HVS/runaway lists"
  result: "None of the 9 primary stars appear in Skydex findings/ or published hypervelocity/NSC-ejecta/cluster-runaway catalogs. Two stars (Gaia DR4 617423096651345152 and Gaia DR4 2174274558791777536) are uncatalogued in SIMBAD; the remaining seven carry only generic catalog designations (UCAC4, 2MASS, BD, TYC, HD) with no dynamical-ejection classification."
reported_to: "not yet"
---

## Evidence
- **3/3 blind positive controls recovered:** Using bias-corrected Gaia DR4 parallaxes (`parallax_corr = parallax - tentative_parallax_bias`) with a `0.025 mas` systematic floor (`sigma_plx = sqrt(parallax_error^2 + 0.025^2)`) and 2,000-draw Monte Carlo 3D backward integration in both `McMillan17` and `MWPotential2014`:
  - **AE Aur** (`Gaia DR4 182071570715713024`) traces to ONC / `NGC_1980` at `d_min = 8.69 pc` (`8.67 pc` in `MW14`; `6.98 pc` to `NGC_1980`), `t_flight = 2.53 Myr`, `v_ej = 103.4 km/s`, `P_hit = 90.4%`.
  - **μ Col** (`Gaia DR4 2901155648586891648`) traces to ONC at `d_min = 11.38 pc` (`11.40 pc` in `MW14`), `t_flight = 2.44 Myr`, `v_ej = 113.2 km/s`, `P_hit = 78.7%`.
  - **S5-HVS1** (`Gaia DR4 6513109241989477504`) traces to Sgr A* with `v_GC = 1,720.9 km/s`, `P_unbound = 100.0%`, `|L_z| = 88.6 kpc km/s`, `r_min,GC = 0.432 kpc` (`McM17`) / `0.511 kpc` (`MW14`), `t_flight = 5.0 Myr`, and `d_min,LMC = 43.7 kpc`.
- **Track 2a (3 APOGEE DR20 super-solar NSC halo ejecta candidates):** From 18,849 APOGEE DR20 super-solar high-`|b|` stars, 34,657 GALAH DR4 stars, and 8,193 Gaia DR4 RVS super-solar halo stars (`|Z| > 1.5 kpc`, `[Fe/H] > +0.05`, `|L_z| < 400 kpc km/s`, `v_GC > 250 km/s`), 3 high-SNR (`SNR = 57.3–140.1`) APOGEE DR20 giants survive `nss_*` + `all_source_rvs` + chemical-artifact vetting. All three show super-solar `[Fe/H] = +0.212` to `+0.346`, solar `[α/M]` (`-0.020` to `+0.012`), elevated `[N/Fe]` (`+0.217` to `+0.448`) and `[Na/Fe]` (`+0.065` to `+0.383`), multi-visit APOGEE RV stability (`38–45 m/s` where multi-visit) agreeing with Gaia DR4 RVS to `<1.2 km/s`, `RUWE = 1.008–1.058`, `8.75–9.33σ` parallaxes, and `d_min,LMC = 46.2–48.7 kpc`.
- **Track 2b (2 outbound inner-GC giants + unbound HVS audit):** Strict `all_source_rvs` + `nss_*` vetting eliminated **624/641 (97.35%)** of raw Gaia DR4 low-`|L_z|` high-velocity candidates as template-mismatch/CCF/binary artifacts. Zero strictly unbound (`P_unbound > 50%`, `r_min,GC < 0.5 kpc`) new Sgr A* HVSs survive, while two clean, non-binary outbound inner-GC giants emerge with multi-transit RVS stability (`26–37` transits, `p_chisq = 0.114–0.754`).
- **Track 1-OC (4 triple-lock 6D open-cluster runaways):** Screened 52,497 clean 6D OB/A/F/G stars against 2,917 Hunt & Reffert (2024) open clusters. Four single stars satisfy kinematic traceback (`P_hit = 99.4–100.0%` within `2 r_t`, consistent across `McMillan17` and `MWPotential2014`), cluster-member Gaia DR4 metallicity lock (`|Δ[M/H]| = 0.050–0.110 dex`), CMD/age lock (`t_flight < age_cl`), RVS non-variability (`16–31` transits, `p_chisq = 0.417–0.858`), and conservative local (`±10°/±20°`) 20-sky scrambled-cluster `FAP_CMD/star <= 1.9 × 10⁻⁵`.
- **Track 1-GC (20-sky scrambled-sky null):** Across 66,944 clean high-velocity 6D stars (9,515 APOGEE DR20 + 8,673 GALAH DR4 + 48,756 Gaia DR4 RVS) traced back 100 Myr against 165 Baumgardt & Vasiliev globular clusters, real-sky kinematic encounters (`10,861` `<2 r_t`) match the 20-sky axisymmetric azimuth-scrambled mean (`10,846.5/sky`), and metallicity-matched encounters (`1,587` with `|Δ[Fe/H]| <= 0.20`) match the scrambled mean (`1,555.9 ± 40/sky`). Zero GC ejections survive the Triple Lock + `FAP < 10⁻³`.

## Measured

### Track 2a — Super-Solar APOGEE DR20 NSC Halo Ejecta Candidates (`n = 3`)

| Gaia DR4 `source_id` (SIMBAD) | RA, Dec (deg) | `d` (kpc) / `plx/σ` | `[Fe/H]` (APOGEE) | `[α/M]` / `[N/Fe]` / `[Na/Fe]` | `RV_APOGEE` / `RV_Gaia` (km/s) | Gaia DR4 RVS (`N`, `p_χ²`) / `RUWE` |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| **`794811568170240896`** (`UCAC4 626-045763`) | `146.57009, +35.16826` | `3.917` / `9.33` | `+0.331 ± 0.011` | `+0.012 / +0.321 / +0.242` | `+249.28` / `+248.09` | `36 tr., p=0.789` / `1.058` (`SNR=137.5`, 2 APOGEE visits `σ=0.045 km/s`) |
| **`617423096651345152`** *(Uncatalogued)* | `143.41153, +13.45880` | `4.314` / `8.75` | `+0.212 ± 0.012` | `-0.020 / +0.448 / +0.383` | `+333.37` / `+333.13` | `36 tr., p=0.709` / `1.035` (`SNR=57.3`, `MAD=1.88 km/s`) |
| **`1316474963047554432`** (`UCAC4 586-053381`) | `239.89519, +27.00078` | `4.276` / `8.75` | `+0.346 ± 0.011` | `-0.014 / +0.217 / +0.065` | `-233.46` / `-234.12` | `69 tr.` / `1.008` (`SNR=140.1`, 6 APOGEE visits `σ=0.038 km/s`) |

### Track 2b — Direct Outbound Inner-GC Extreme-Velocity Giants (`n = 2`)

| Gaia DR4 `source_id` (SIMBAD) | RA, Dec (deg) | `d` (kpc) / `plx/σ` | `[Fe/H]` or `[M/H]` | `v_GC` (km/s) | `|L_z|` (kpc km/s) | RVS Stability / `RUWE` |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| **`6236463526512162944`** (`2MASS J15492715-2503445`) | `237.36303, -25.06235` | `5.973` / `6.43` | `-0.138` (Gaia) | `464.2` | `194.8` | `37 tr., RV=-143.59±0.24, MAD=0.98, p=0.754, SNR=77.8` / `1.034` |
| **`6249966697531448832`** (`UCAC4 363-074139`) | `239.94684, -17.47160` | `7.406` / `4.83` | `-0.973` (GALAH) | `499.8` | `43.6` | `26 tr., RV_GALAH=-124.7 vs Gaia -123.5, MAD=5.27, p=0.114` / `1.146` |

### Track 1-OC — Triple-Lock 6D Open-Cluster Runaways (`n = 4`)

| Gaia DR4 `source_id` (SIMBAD) | RA, Dec (deg) | Parent Cluster (`Age`, `r_t`) | `T_eff` (K) / `M_G` | Star vs. Cluster DR4 `[M/H]` (`Δ`) | Gaia DR4 RVS (`N`, `MAD`, `p_χ²`, `SNR`) |
| --- | --- | --- | :---: | :---: | --- |
| **`2168366504854687616`** (`BD+49 3366`) | `311.29041, +50.14787` | `Ruprecht_147` (`888.7 Myr`, `15.2 pc`) | `6465` / `3.69` | `-0.023` vs `+0.033` (`-0.056`) | `16 tr., 0.48 km/s, p=0.466, SNR=158.1` (`NON_VARIABLE`) |
| **`2239567476246760448`** (`TYC 4230-2305-1`) | `292.12161, +60.04374` | `Stephenson_1` (`26.6 Myr`, `9.85 pc`) | `6890` / `2.52` | `+0.176` vs `+0.286` (`-0.110`) | `31 tr., 1.16 km/s, p=0.804, SNR=126.8` (`NON_VARIABLE`) |
| **`2174274558791777536`** *(Uncatalogued)* | `325.03938, +53.95269` | `CWNU_136` (`9.3 Myr`, `12.74 pc`) | `6501` / `3.90` | `+0.095` vs `+0.145` (`-0.050`) | `20 tr., 1.69 km/s, p=0.417, SNR=51.2` (`VARIABLE`) |
| **`2704333721364429312`** (`HD 213437`) | `337.81094, +4.25450` | `Alessi_19` (`36.5 Myr`, `30.09 pc`) | `7855` / `2.53` | `-0.027` vs `+0.032` (`-0.059`) | `22 tr., 0.40 km/s, p=0.858, SNR=158.9` (`NON_VARIABLE`) |

## Inferred
- **Track 2a NSC ejecta orbits (`McMillan17` / `MWPotential2014`):**
  - `UCAC4 626-045763` (`794811568170240896`): `Z = +3.03 kpc`, `v_GC = 276.5 km/s`, `|L_z| = 231.8 kpc km/s`, currently outbound from `r_min,GC = 0.509 kpc` (`<100 Myr`; MC `0.573 kpc` `McM17` / `0.813 kpc` `MW14`, `P(<1 kpc) = 80.6%`) `28.8 Myr` ago at `v_ej = 561.7 km/s`; `e = 0.966`, `r_apo = 24.07 kpc`, `d_min,LMC = 46.2 kpc`.
  - `Gaia DR4 617423096651345152`: `Z = +2.91 kpc`, `v_GC = 262.1 km/s`, `|L_z| = 261.0 kpc km/s`, currently outbound from `r_min,GC = 0.675 kpc` (`<100 Myr`; MC `0.623 kpc` `McM17` / `0.941 kpc` `MW14`, `P(<1 kpc) = 89.1%`) `30.0 Myr` ago at `v_ej = 543.2 km/s`; `e = 0.948`, `r_apo = 22.54 kpc`, `d_min,LMC = 46.8 kpc`.
  - `UCAC4 586-053381` (`1316474963047554432`): `Z = +3.21 kpc`, `v_GC = 273.6 km/s`, `|L_z| = 63.1 kpc km/s`, inbound after reaching `z_max = 14.57 kpc` / `r_apo = 15.12 kpc`, `e = 0.920`, `<500 Myr` MC `r_min,GC = 0.918 kpc` (`McM17`) / `1.002 kpc` (`MW14`), `d_min,LMC = 48.7 kpc`.
- **Track 2b outbound inner-GC orbits:**
  - `2MASS J15492715-2503445` (`6236463526512162944`): outbound from `r_min,GC = 0.449 kpc` (`McM17`) / `0.391 kpc` (`MW14`; MC `0.626 kpc`, `P(<0.5 kpc) = 29.7%`, `P(<1.0 kpc) = 88.9%`) `7.2 Myr` ago at `v_ej = 604.4 km/s`, `e = 0.977–0.989`, `P_unbound = 3.4%` (`McM17`) / `14.2%` (`MW14`), `d_min,LMC = 46.0 kpc`.
  - `UCAC4 363-074139` (`6249966697531448832`): marginally unbound (`P_unbound = 16.7%` `McM17` / `33.5%` `MW14`), outbound from `r_min,GC = 0.980 kpc` (`McM17`, `P(<0.5 kpc) = 31.6%`) `6.5 Myr` ago at `v_ej = 600.2 km/s`, `d_min,LMC = 31.4 kpc`.
- **Track 1-OC ejection parameters:**
  - `BD+49 3366` → `Ruprecht_147`: `d_min = 4.47 / 4.50 pc` (`McM17 / MW14`), `P_hit(<2 r_t) = 100.0%`, `t_flight = 2.08 Myr`, `v_ej = 133.1 km/s`, local CMD bg `0.00/sky` (`FAP_CMD/star < 4.8 × 10⁻⁶`).
  - `TYC 4230-2305-1` → `Stephenson_1`: `d_min = 4.96 / 4.96 pc`, `P_hit = 99.4%`, `t_flight = 2.10 Myr`, `v_ej = 66.2 km/s`, local CMD bg `0.25/sky` (`FAP_CMD/star = 4.76 × 10⁻⁶`).
  - `Gaia DR4 2174274558791777536` → `CWNU_136`: `d_min = 13.52 / 13.53 pc`, `P_hit = 100.0%`, `t_flight = 2.19 Myr`, `v_ej = 257.6 km/s`, local CMD bg `0.50/sky` (`FAP_CMD/star = 9.52 × 10⁻⁶`).
  - `HD 213437` → `Alessi_19`: `d_min = 7.42 / 8.05 pc`, `P_hit = 100.0%`, `t_flight = 8.92 Myr`, `v_ej = 57.3 km/s`, local CMD bg `1.00/sky` (`FAP_CMD/star = 1.9 × 10⁻⁵`).

## Confidence
- **High for chemical/kinematic reality of all 9 stars; candidate-level for specific ejection mechanisms:** All 9 stars have vetted single-star astrometry and radial velocities across independent epochs/surveys, and both gravitational potentials agree closely. For Track 2a, bound radial orbits (`e = 0.92–0.97`) with `[Fe/H] > +0.21` and elevated N/Na at `|Z| ≈ 3 kpc` strongly point to inner-bulge/NSC dynamical ejection (analogous to `DESI-312`), though secular bar/resonant scattering from the inner Galactic bulge cannot be fully excluded without tighter chemical-clock ages and barred-potential modeling. For Track 1-OC, all four pass the 20-sky scrambled-cluster null (`FAP <= 1.9 × 10⁻⁵`), while `Gaia DR4 2174274558791777536` (`CWNU_136`, `v_ej = 257.6 km/s`) sits 0.4 mag bluer than reddened cluster members and has `phot_variable_flag = VARIABLE`, requiring high-resolution spectroscopy to confirm cluster-matched abundances and extinction.

## Left out
- **Track 2a rejections (11/14 initial candidates):** 3 `nss_two_body_orbit` binaries (`2150039501435520896`, `2666151805700710016`, `2405511264370697216`), 6 noisy/variable Gaia RVS sources, halo carbon star `HE 1339-3016` (`6174924135577850112`, whose C₂/CN bands fooled Gaia GSP-Phot into `[M/H] = +0.425`), and 1 potential-divergent star (`1640980117583928320`).
- **Track 2b rejections (624/641 raw candidates + 1 APOGEE YSO):** 97.35% failed `all_source_rvs` / `nss_*` vetting; `Gaia DR4 3219119189974545024` was rejected via SIMBAD as the eruptive YSO `V* V1647 Ori` (McNeil's Nebula, spurious APOGEE RV `+632 km/s`).
- **Track 1-OC rejections & Tier-2 holdouts:** Rejected old GALAH field giants violating cluster age locks (`4082239288130387328`, `6.15 Gyr` vs `UPK_16`; `5947085054071773568`, `3.11 Gyr` vs `Collinder_140`), metallicity mismatch `HD 153998` (`4127631178267497984`, `Δ[M/H] = +0.91` vs `HSC_131`), and spurious Pleiades RVS artifact (`251603895779867136`). Three additional Tier-2 kinematic-lock OC runaways (`TYC 4280-1246-1` / `RSG_8`, `TYC 7653-2529-1` / `Collinder_132`, and `TYC 3632-1410-1` / `UBC_6` at `v_ej = 333.8 km/s`) with `P_hit = 96.4–100%` and `|Δ[M/H]| = 0.21–0.25` are preserved in `results.json` rather than promoted into the primary batch.
- **Track 1-GC:** All 1,587 metallicity-matched GC encounters were rejected as consistent with the 20-sky scrambled background (`1,555.9 ± 40/sky`).

## Open questions
- High-resolution optical spectroscopy of the 4 Track 1-OC runaways (especially `Gaia DR4 2174274558791777536` / `CWNU_136`) and the 3 Tier-2 kinematic OC runaways to test multi-element chemical tagging (`[Fe/H]`, `[α/Fe]`, `[Ba/Fe]`) and `v sin i` against parent cluster members.
- High-resolution spectroscopy and barred-potential (`Portail+2017`) orbit integration for the 3 Track 2a NSC candidates and `Gaia DR4 6236463526512162944` to distinguish Hills-mechanism / NSC ejections from inner-bar dynamical scattering.

## Reproduce
- Derived counts, positive controls, all 9 primary candidates, 3 Tier-2 OC runaways, GC null statistics, and rejected contaminants are packaged in [`results.json`](findings/code/gaia-dr4-apogee-nsc-and-cluster-ejecta/results.json) and [`catalog.csv`](findings/code/gaia-dr4-apogee-nsc-and-cluster-ejecta/catalog.csv).
- All source inputs are publicly queryable via ESA Gaia DR4 TAP, SDSS-V DR20 (`aspcap_apogee_star`), GALAH DR4, Hunt & Reffert (2024, `J/A+A/686/A42`), and Baumgardt & Vasiliev's globular-cluster table.

## Corrections
- 2026-12-15: Initial Skydex entry packaged from hunt `galactic-centre-cluster-hvs`.
