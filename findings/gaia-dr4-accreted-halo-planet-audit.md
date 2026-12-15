---
id: gaia-dr4-accreted-halo-planet-audit
name: "TOI-6342.01 + 3 Gaia DR4 Audits of Accreted-Halo Planet Candidates"
batch_count: 4
short_description: "Gaia DR4 refutes three accreted-halo planet candidates as eclipsing binaries while clearing EPIC 211407755.01"
claim: >-
  Targeted Gaia DR4 epoch-RV, epoch-photometry, and astrometric audit of accreted-halo planet
  candidates yields three smoking-gun binary/triple refutations (TOI-6342.01 as a 9.357 d eccentric
  EB plus 835 d astrometric orbit; TIC 239541449 / TOI-5962.01 / Ross 236 as a bound hierarchical
  halo triple with a +125.2 mmag eclipse on its 1.705" companion B; and ExoFOP APC TOI-6235.01 as a
  phase-locked 7.814 d SB1 EB with K = 33.74 km/s) while clearing Sun et al. (2026) headline
  candidate EPIC 211407755.01 of its spurious 1335 km/s catalog RV amplitude. Across 183 high-velocity
  hosts (49 clean accreted-halo), 0 confirmed extragalactic-origin planets survive; four unconfirmed
  Gaia DR4 substellar candidates (led by ultra-metal-poor Wukong SB1 Gaia-RVOI-00044 and three
  single-subdwarf ASOI brown dwarfs) remain for high-resolution RV follow-up.
claim_type: refutation
kind: exoplanet-candidate-refutation
moving: false
hunt: extragalactic-origin-host-planets
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: "10\" (~3,260 AU at 326 pc)"
  figure: "findings/assets/gaia-dr4-accreted-halo-planet-audit/figure.webp"
  figure_caption: >-
    Gaia DR4 epoch audit of four accreted-halo transit candidates: (top left) +125.2 mmag Gaia DR4
    eclipse on the bound 1.705" companion B of TIC 239541449 (Ross 236 / TOI-5962.01) at TESS
    phase +0.0073; (top right) TOI-6342.01 primary (+50.7 mmag, phase -0.0009) and eccentric
    secondary (+29.1 mmag, phase +0.3603) eclipses; (bottom left) TOI-6235.01 phase-locked 34-epoch
    Gaia DR4 SB1 RV curve (K = 33.74 km/s, M2 sin i = 0.340 Msun); (bottom right) EPIC 211407755.01
    audit showing 29/37 invalid low-S/N RVS transits and constant clean RVs matching GALAH and BOSS.

coords:
  ra_deg: 33.349076
  dec_deg: 36.521983

identifiers:
  - "TOI-6342.01"
  - "TIC 184739529"
  - "Gaia DR4 331112742681453440"
  - "LSPM J0213+3631"
  - "TOI-6235.01"
  - "TIC 150902766"
  - "Gaia DR4 2797852476706070272"
  - "TOI-5962.01"
  - "TIC 239541449"
  - "Ross 236"
  - "Gaia DR4 1887706880428475520"
  - "Gaia DR4 1887706884726268928"
  - "EPIC 211407755.01"
  - "Gaia DR4 598958585569477120"
  - "Gaia-RVOI-00044"
  - "Gaia DR4 1488224554820860288"
  - "Gaia-ASOI-05725"
  - "Gaia-ASOI-01243"
  - "Gaia-ASOI-05352"

summary_rows:
  - label: 3 smoking-gun refutations
    value: "TOI-6342.01 · TOI-6235.01 · TIC 239541449 (Ross 236)"
    dim: "Gaia DR4 eclipses, phase-locked SB1 RVs (K = 14.3-33.7 km/s), and bound 1.705\" NEB"
  - label: cleared by Gaia DR4
    value: "EPIC 211407755.01 (Sun+26 #1, Retro-GSE)"
    dim: "29/37 invalid low-S/N RVs; 8 clean RVs flat (p_perm = 0.88), match GALAH & BOSS"
  - label: surviving candidates
    value: "Gaia-RVOI-00044 (11.4 M_Jup sin i) + 3 ASOI BDs"
    dim: "Wukong [Fe/H] = -2.49 (53 RVs, H1/H2 cos = +0.979) · ASOI-05725, -01243, -05352"
  - label: bottom line
    value: "0 confirmed extragalactic-origin planets"
    dim: "183 high-velocity hosts audited (49 clean accreted-halo) · 4/4 controls passed"

reproduce:
  command: "Inspect audited refutations, controls, and surviving Gaia DR4 candidates in findings/code/gaia-dr4-accreted-halo-planet-audit/results.json and catalog.csv"
  files:
    - path: findings/code/gaia-dr4-accreted-halo-planet-audit/results.json
      label: Complete kinematic funnel, 4 control benchmarks, Sun+26/TOI refutations, top surviving Gaia DR4 candidates, and prior-batch audit
    - path: findings/code/gaia-dr4-accreted-halo-planet-audit/catalog.csv
      label: Machine-readable table of the audited transit refutations and surviving Gaia DR4 candidates with ICRS coordinates
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP & DataLink (gaia_exoplanet_candidates: 9,572 unique sources; nss_masses;
    nss_two_body_orbit; EPOCH_PARAMETERS_RVS_SINGLE; EPOCH_PHOTOMETRY; EPOCH_ASTROMETRY), NASA
    Exoplanet Archive pscomppars (4,549 matched) and k2pandc (1,539 matched), ExoFOP-TESS TOIs
    (7,624 matched), SDSS-V DR20 ASPCAP/BOSS, GALAH DR4, LAMOST DD-Payne, and PASTEL.

credit:
  observed_by: "ESA Gaia (DPAC, DR4); NASA TESS; NASA Kepler/K2; SDSS-V; LAMOST; GALAH"
  measured_by: "Joshua Wolk (@woshuajolk), 6D galpy MC orbit integration, spectroscopic chemistry gate, and Gaia DR4 epoch vetting"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt extragalactic-origin-host-planets"

data:
  survey: "Gaia DR4; ExoFOP-TESS; NASA Exoplanet Archive / K2; SDSS-V DR20; LAMOST; GALAH DR4"
  release: "Gaia DR4; SDSS-V DR20; GALAH DR4; ExoFOP-TESS / NEA (2026-12-15 snapshot)"
  usage_rules: "Public archival data; no proprietary data used."

known_check:
  date: "2026-12-15"
  sources:
    - "Sun et al. (2026) accreted-halo transit candidate list"
    - "Bashi et al. (2026) halo transit benchmark (TIC 263176654)"
    - "ExoFOP-TESS TOI dispositions and NASA Exoplanet Archive / K2 tables"
    - "SIMBAD TAP and Gaia DR4 NSS / gaia_exoplanet_candidates"
    - "Existing Skydex findings/ (including independent audit of gaia-dr4-extragalactic-lp-730-23.md and eggr-199-orbit-interpretation.md)"
  result: >-
    First Gaia DR4 epoch-photometry, epoch-RV, and astrometric refutations for TOI-6342.01 (Sun+26
    #4), TIC 239541449 / TOI-5962.01 companion B (Sun+26 #2), and ExoFOP APC TOI-6235.01, plus
    Gaia DR4 transit-level clearance of EPIC 211407755.01 (Sun+26 #1). Surviving candidates
    Gaia-RVOI-00044, Gaia-ASOI-05725, Gaia-ASOI-01243, and Gaia-ASOI-05352 are not in prior Skydex
    findings/.

reported_to: "not yet"
---

## Evidence

- **Control benchmarks (4/4 passed):** Using exact ESA Gaia DR4 parallax zero-point correction ($\varpi_{\rm corr} = \varpi - \texttt{tentative\_parallax\_bias}$, mean `-0.0586 mas`), `galpy` `MWPotential2014` (`ro = 8.122 kpc`, `vo = 229.0 km/s`, `zo = 0.0208 kpc`, Schönrich+10 solar motion) with 500 full-covariance Monte Carlo draws, and verified Gaia `transit_id` bit-15 FoV1/FoV2 splitting (100% flip across 49 exact 106.5-min scan pairs):
  - `TOI-561` (thick disk): `V_tot = 79.9 km/s`, `Lz = +1395.4`, `e = 0.308`, `P_acc = 0.000`, SDSS-V ASPCAP `[Fe/H] = -0.37, [Mg/Fe] = +0.23, [Al/Fe] = +0.17` → **PASS (`THICK_DISK`)**.
  - `51 Peg` (thin disk): `V_tot = 29.0 km/s`, `Lz = +1718.7`, `e = 0.082`, `P_acc = 0.000`, PASTEL `[Fe/H] = +0.20` → **PASS (`THIN_DISK`)**.
  - `Kapteyn's Star` (halo): `V_tot = 281.0 km/s`, `Lz = -378.6`, `e = 0.804`, `P_acc = 1.000`, PASTEL `[Fe/H] = -0.99` → **PASS (`ACCRETED_RETRO_GSE`)**.
  - `TIC 263176654` (Bashi+26 refuted halo SB1): independently recovered `K = 32.83 km/s`, `M2 sin i = 0.245 Msun` (`256.2 M_Jup`, `43` clean RVs, `p = 3.7e-241`) → **PASS**.
- **Three novel smoking-gun Gaia DR4 refutations (plus Sun+26 #2 `TIC 293432942`):**
  1. **`TOI-6342.01` (`TIC 184739529`, `Gaia DR4 331112742681453440`, Sun+26 #4, ExoFOP `APC`):** Triple-lock refutation as a hierarchical retrograde-halo triple (`V_tot = 419.7 km/s`, `Lz = -1163.7`, LAMOST `[Fe/H] = -1.67`): (i) `+50.7 mmag` Gaia DR4 primary eclipse at phase `-0.0009` of the TESS `9.357 d` ephemeris; (ii) `+29.1 mmag` eccentric secondary eclipse at phase `+0.3603`; (iii) `23` clean Gaia DR4 epoch RVs (`p_const = 6.1e-19`, `K = 14.35 ± 3.01 km/s`, `M2 sin i = 0.123 Msun`, falling crossing `+0.0208` cycles); AND (iv) an `835.05 d` NSS outer astrometric orbit (`a0 = 0.496 mas`, `AF cos = 0.997`, `FoV cos = 0.997`, `p_perm = 0.002`).
  2. **`TIC 239541449` / `TOI-5962.01` (`Ross 236`, `Gaia DR4 1887706880428475520`, Sun+26 #2):** While the primary's 21 clean RVs are constant (`p_const = 0.892`, `K = 0.14 km/s`, `M2,95 < 6.9 M_Jup`), its **bound `1.705"` co-moving M-subdwarf companion B (`Gaia DR4 1887706884726268928`, `RUWE = 3.022`, `VARIABLE`) exhibits a `+125.2 mmag` Gaia DR4 eclipse at phase `+0.0073`** of the `1.9260 d` TESS transit ephemeris — proving a hierarchical halo triple (`A + BaBb` NEB).
  3. **`TOI-6235.01` (`TIC 150902766`, `Gaia DR4 2797852476706070272`, ExoFOP `APC`, GSE `e = 0.988`, `[Fe/H] = -2.23`):** `34` clean Gaia DR4 epoch RVs blindly recover `P = 7.8137 d` (`FAP = 6.3e-9`, matching TESS `7.8210 d` and NSS `SB1 7.8157 d`) with `K = 33.74 ± 2.24 km/s` (`M2 sin i = 0.340 Msun`, `R^2 = 0.777`, `p = 4.95e-44`, falling crossing `-0.0143` cycles).
  4. **`TIC 293432942` (`Gaia DR4 2560480320135497216`, Sun+26 #2):** Known SIMBAD `SB*` (`BD+02 263`) with Gaia DR4 `JerkColour` astrometric acceleration (`sig = 6.57`, `NO_ASTROMETRY` parallax).
- **Clearance of `EPIC 211407755.01` (`Gaia DR4 598958585569477120`, Sun+26 #1):** Its alarming catalog `rv_amplitude = 1335 km/s` is proven to be a faint-star (`G = 14.41`) low-S/N artifact (`29/37` invalid transits with `SNR = 0.6–1.7`); the 8 valid RVs show no phase-locked binary at `36.09 d` (`p_perm = 0.88`), and Gaia (`338.2 km/s`), GALAH (`338.6 km/s`), and SDSS-V BOSS (`341.2 km/s`) systemic RVs agree. Still requires high-resolution RVs and a check of the `G = 17.91` neighbor `4.80"` away inside K2's aperture.

## Measured

### Key Audited Transit Candidates & Surviving Gaia DR4 Accreted-Halo Candidates

| Group | Target (`Gaia DR4`) | RA, Dec (deg) | $G$ | $V_{\rm tot}$ / $L_z$ / $e$ | Chem (`[Fe/H]`, src) | Gaia DR4 Epoch Signal | Verdict |
|---|---|---|---:|---|---|---|---|
| **Refuted** | **TOI-6342.01** (`331112742681453440`) | `33.349076, +36.521983` | `13.15` | `419.7` / `-1163.7` / `0.190` | `-1.67` (LAMOST) | `+50.7` & `+29.1 mmag` eclipses; `K=14.35 km/s` (`N=23`); `835.05 d` orbit | **REFUTED: Halo Triple (9.357 d EB + 835 d star)** |
| **Refuted** | **TIC 239541449 / TOI-5962.01** (`1887706880428475520`) | `341.770055, +29.851962` | `11.44` | `370.1` / `-733.5` / `0.760` | `-1.12` (LAMOST) | Comp B (`1.705"`, `RUWE=3.02`) `+125.2 mmag` eclipse at phase `+0.0073` | **REFUTED: Hierarchical Halo Triple (`A+BaBb` NEB)** |
| **Refuted** | **TOI-6235.01** (`2797852476706070272`) | `4.219144, +20.432706` | `13.36` | `277.5` / `+10.4` / `0.988` | `-2.23` (GSP-Spec) | `34` RVs: blind `P=7.8137 d`, `K=33.74 km/s` (`0.340 Msun`), phase `-0.014` | **REFUTED: Phase-Locked SB1 EB** |
| **Cleared** | **EPIC 211407755.01** (`598958585569477120`) | `132.303595, +11.758876` | `14.41` | `375.1` / `-353.8` / `0.919` | `-0.89` (BOSS) | `29/37` invalid RVs; `8` clean RVs flat (`p_perm=0.88`), match GALAH/BOSS | **UNREFUTED by DR4 (needs hi-res RV + `4.80"` blend check)** |
| **Survivor** | **Gaia-RVOI-00044** (`1488224554820860288`) | `218.911354, +40.383341` | `11.56` | `269.7` / `+607.1` / `0.506` | `-2.49, [Al/Fe]=-0.19` (ASPCAP) | `53` RVs: blind `P=2.95177 d` (`FAP=2.94e-7`), `K=1.884±0.426`, `H1/H2 cos=+0.979` | **CANDIDATE: Wukong SB1 `M2 sin i = 11.4 M_Jup`** |
| **Survivor** | **Gaia-ASOI-05725** (`6811096443806874368`) | `324.863550, -26.582553` | `16.24` | `283.0` / `-303.4` / `0.852` | `-1.14` (XP only) | `P=1219.1 d`, `a0=0.593 mas`, `AF cos=0.86`, `FoV cos=0.92`, `p_perm=0.002` | **CANDIDATE: Retro-GSE BD `M2_dark = 21.1 M_Jup`** |
| **Survivor** | **Gaia-ASOI-01243** (`342920741647542656`) | `29.316662, +37.903665` | `13.75` | `235.7` / `+385.8` / `0.698` | `-1.02` (GSP-Spec) | `P=450.6 d`, `a0=0.148 mas`, `AF cos=0.99`, `FoV cos=0.97`, `p_perm=0.002` | **CANDIDATE: Wukong BD `M2_dark = 27.7 M_Jup`** |
| **Survivor** | **Gaia-ASOI-05352** (`5271408014597150720`) | `122.939843, -67.133498` | `15.78` | `230.1` / `+295.8` / `0.875` | `-0.83` (BOSS) | `P=1502.3 d`, `a0=0.328 mas`, `AF cos=0.97`, `FoV cos=0.93`, `p_perm=0.002` | **CANDIDATE: GSE BD `M2_dark = 32.3 M_Jup`** |

Search funnel: `9,572` unique Gaia DR4 `gaia_exoplanet_candidates` (`62` high-velocity) + `4,549` NEA `pscomppars` (`24`) + `7,624` ExoFOP TOIs (`52`) + `1,539` K2 candidates (`47`) + explicit controls/Sun+26/Bashi+26 → **`183` unique high-velocity sources** → `52` accreted-halo kinematic survivors (`49` clean RV + `3` spurious faint RV flagged) → `41` deep-vetted survivors → **`0` confirmed extragalactic-origin planets**.

## Inferred

- **Status of published accreted-halo planet claims:** Three of four Sun et al. (2026) candidates (`TOI-6342.01`, `TIC 239541449`, `TIC 293432942`) plus ExoFOP `APC` `TOI-6235.01` and `TOI-324.01` (`K = 43.8 km/s`) are stellar binaries or hierarchical triples, leaving `EPIC 211407755.01` as the sole Sun+26 candidate unrefuted by Gaia DR4.
- **Surviving Gaia DR4 candidates are unconfirmed and mostly in the brown-dwarf / inclination-uncertain regime:**
  - `Gaia-RVOI-00044` (`TYC 3039-527-1`, `TIC 68016328`) is an ultra-metal-poor Wukong halo turnoff star (`[Fe/H] = -2.486`, `[Al/Fe] = -0.185`, `z_max = 10.13 kpc`) with a coherent `2.9514 d` SB1 signal across 5.3 yr (654 cycles, `H1/H2 cos = +0.9791`, `0/500` empirical shuffles). Four sectors of TESS-SPOC photometry (`S16, S23, S50, S77`, `N = 7,359`) show no transit (`< 221 ppm`) and no strong ellipsoidal modulation (`A2 = 20 ± 15 ppm`, `A1 = 41 ± 15 ppm`). Gaia DR4 `FLAME` models its `-0.75 mag` CMD offset naturally as a single `12.2 Gyr` MSTO star (`R = 1.32 R_sun, logg = 4.08, Teff = 6584 K`), though ASPCAP (`Teff = 6020 K, logg = 4.32`) remains in mild radius tension. Because `M2 sin i = 11.4 M_Jup` sits on the planet/brown-dwarf boundary, a near-face-on (`i ~ 1.5°–3°`) stellar binary or brown dwarf is not excluded without high-resolution optical spectroscopy (`v sin i`, SB2 check, and precision RVs).
  - `Gaia-ASOI-05725` (`LP 874-11`, retrograde GSE guaranteed by `V_tan = 287.5 km/s` for any `RV ∈ [-100, +100] km/s`), `Gaia-ASOI-01243`, and `Gaia-ASOI-05352` are all in the brown-dwarf mass regime (`21.1–32.3 M_Jup`), and photocenter-cancelled equal-mass twins must still be excluded with spectroscopy.
- **Independent audit cautions on prior Skydex halo findings (`gaia-dr4-extragalactic-lp-730-23.md` and `eggr-199-orbit-interpretation.md`):**
  - 5 of 6 Barber+26 `Gaia-ASOI` M-subdwarfs (`LP 730-23`, `G 17-27`, `WT 697`, `LP 888-25`, `LP 719-26`) sit `-0.43` to `-1.42 mag` overluminous relative to metallicity-matched empirical Gaia DR4 halo subdwarfs, and `G 17-27` and `LP 888-25` show significant RVS scatter (`p_const = 0.0012` and `2.6e-16`), warning of equal-mass binary photocenter cancellation.
  - The 6th (`LP 576-37` / `Gaia-ASOI-02496`) has `0/32` individually valid Gaia DR4 RVS transits (`med_snr = 0.91`, scatter `485 km/s`); if its catalog `RV = -327 km/s` is spurious, `RV = 0` gives a prograde thick-disk orbit (`V_tot = 176.8 km/s`, `Lz = +971`).
  - `EGGR 199` (`Gaia-ASOI-02222`) fails our FoV1 vs FoV2 consistency check (`FoV cos = 0.252`, `AF early/late cos = 0.529`).

## Confidence

- **Refutations of `TOI-6342.01`, `TIC 239541449`, `TOI-6235.01`, and `TIC 293432942`:** Very high (computed directly from phase-locked Gaia DR4 eclipses, `p < 1e-18` RV orbits, and `AF/FoV cos = 0.997` astrometry).
- **Clearance of `EPIC 211407755.01` from the spurious Gaia catalog RV amplitude:** High (29/37 flagged invalid low-S/N transits; cross-survey RV agreement), though it does **not** confirm planetary nature.
- **Planetary/substellar nature of surviving Gaia DR4 candidates (`Gaia-RVOI-00044`, 3 `ASOI` BDs):** Low-to-moderate candidate status; high-resolution spectroscopy is mandatory.

## Left out

- Additional non-planet rejections recorded in `summary.md`/`results.json` but not counted in the 4-target headline audit: `TOI-324.01` (stellar EB, `K = 43.8 km/s`, `dMG = -0.92`), `TOI-7019.01` (known `61 M_Jup` brown dwarf), 4 evolved K2 RGB giants (`EPIC 211106187`, `213408445`, `211308899`, `212844216` where short-period orbits graze/enter the stellar envelope), and 6 chemically *in-situ* Splash stars (`[Fe/H] = -0.64` to `-0.18`, `[Mg/Fe] = +0.23` to `+0.52`, `[Al/Fe] = +0.16` to `+0.34`).
- Three `gaia_exoplanet_candidates` with spurious faint-star RVs were flagged and separated from the 49 clean accreted-halo kinematic survivors.

## Open questions

- **High-resolution RV + adaptive-optics transit follow-up of `EPIC 211407755.01`** to measure the companion mass and verify that the `36.09 d` K2 transit originates on the target rather than the `G = 17.91` neighbor `4.80"` away.
- **High-resolution optical/NIR spectroscopy (`R >= 40,000`) of `Gaia-RVOI-00044` (`G = 11.56`)** across its `2.9518 d` orbit to verify `K = 1.88 km/s`, check for SB2 lines, and constrain `v sin i` / inclination.
- **Optical/NIR spectroscopy of `Gaia-ASOI-05725`, `-01243`, and `-05352`** (plus independent ground-based RV for `LP 576-37`) to measure `[Fe/H]`/`[Al/Fe]` and rule out equal-mass subdwarf twins.

## Reproduce

- Derived machine-readable outputs are attached in `findings/code/gaia-dr4-accreted-halo-planet-audit/results.json` and `findings/code/gaia-dr4-accreted-halo-planet-audit/catalog.csv`.
- Public inputs: cross-match Gaia DR4 `gaia_exoplanet_candidates`, `nss_masses`, NEA `pscomppars`, ExoFOP-TESS TOIs, and K2 `k2pandc` against Gaia DR4 astrometry/RVs, apply `parallax_corr = parallax - tentative_parallax_bias`, integrate 500-draw covariance MC orbits in `galpy` `MWPotential2014`, apply spectroscopic `[Fe/H]`/`[Mg/Fe]`/`[Al/Fe]` chemistry gates, and audit Gaia DR4 epoch RVs, photometry, and AF/FoV astrometry.

## Corrections

- 2026-12-15: first posted.
