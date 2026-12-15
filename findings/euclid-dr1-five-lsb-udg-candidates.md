---
id: euclid-dr1-five-lsb-udg-candidates
name: "Skydex-UDG-1 + 6 Euclid DR1 & ALFALFA LSB Dwarf Candidates"
batch_count: 7
short_description: "Five dual-survey Euclid and Legacy Survey ultra-diffuse dwarf candidates plus two narrow-HI ALFALFA LSB disks"
claim: >-
  Discovery of five previously uncatalogued low-surface-brightness / ultra-diffuse galaxy
  candidates (Skydex-UDG-1, Skydex-UDG-2, Skydex-UDG-3, Skydex-LSB-4, Skydex-UDG-5) independently
  confirmed in both DESI Legacy Surveys DR10/DR9 (g, r, z) and native 0.1"/pix Euclid DR1 VIS
  imaging, plus two Tier-2 ALFALFA narrow-HI-line (W50 = 22-26 km/s) gas-rich LSB disk candidates
  (AGC 749502, AGC 323196) meriting resolved HI kinematics. None of the five Tier-1 systems shows
  a statistically significant DF2-like globular-cluster excess in Euclid VIS, and all five lack
  spectroscopic redshifts.
claim_type: new discovery
kind: ultra-diffuse-galaxy-candidate
moving: false
hunt: lsb-dwarf-galaxies
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys: ["legacy", "dss2"]
  scale_label: "10\" (~3.7 kpc at 77.2 Mpc)"
  figure: "findings/assets/euclid-dr1-five-lsb-udg-candidates/figure.webp"
  figure_caption: >-
    Master 5-row dual-survey gallery of all five Tier-1 Euclid DR1 VIS (0.1"/px) + DESI Legacy
    Survey DR10/DR9 discoveries (top to bottom: Skydex-UDG-1 / A2_BLIND_07, Skydex-UDG-2 / A2W3_15,
    Skydex-UDG-3 / A2W3_08, Skydex-LSB-4 / A2W3_19, Skydex-UDG-5 / B1_ISO_421306), showing LS RGB,
    masked+smoothed LS g, Euclid VIS 0.1"/px, VIS residual + GC apertures, and joint Sérsic radial
    profiles. Note: for row 3 (A2W3_08), the initial 63" cutout annotation (N_GC=11, bg=0.5) was
    superseded by a 191" x 191" 20-aperture blank-sky control confirming no GC excess (N_GC=19 vs
    bg=19.75, p=0.60; VIS Re=15.37", n=0.70, <mu>e=26.26).

coords:
  ra_deg: 64.653768
  dec_deg: -60.572547

identifiers:
  - "Skydex-UDG-1"
  - "Skydex-UDG-2"
  - "Skydex-UDG-3"
  - "Skydex-LSB-4"
  - "Skydex-UDG-5"
  - "AGC 749502"
  - "AGC 323196"

summary_rows:
  - label: cleanest new UDGs
    value: "Skydex-UDG-1 (1.69 kpc) · Skydex-UDG-2 (1.25 kpc)"
    dim: "Blind LS DR10 + Euclid VIS 0.1\"/px · mu0,g = 25.24-25.25 · g-r = 0.48-0.51"
  - label: ultra-faint & void
    value: "Skydex-UDG-3 (mu0,g 26.70) · LSB-4 · UDG-5 (void)"
    dim: "Dual-survey confirmed · E(B-V) <= 0.0304 · no DF2-like GC excess (p >= 0.35)"
  - label: narrow-HI LSB disks
    value: "AGC 749502 (W50=22 km/s) · AGC 323196 (26 km/s)"
    dim: "Re = 6.45-6.72 kpc · log M_HI = 9.43-9.47 · naive M_dyn/M_bar ~ 0.07-0.21"
  - label: controls
    value: "DF2, DF4 & Zangetsu recovered · 0/87 inverted FPs"
    dim: "100% VIS-only stray-light artifacts eliminated by dual-survey confirmation"

reproduce:
  command: "Inspect derived Sérsic fits, controls, and GC counts in findings/code/euclid-dr1-five-lsb-udg-candidates/results.json and catalog.csv"
  files:
    - path: findings/code/euclid-dr1-five-lsb-udg-candidates/results.json
      label: Complete search scope, positive/negative controls, 5 Tier-1 dual-survey UDGs, and 2 Tier-2 ALFALFA narrow-HI candidates
    - path: findings/code/euclid-dr1-five-lsb-udg-candidates/catalog.csv
      label: Machine-readable catalog of all 7 LSB/UDG candidates
  repo: null
  data_inputs: >-
    ESA Euclid DR1 VIS mosaics (10,990 indexed, 9,547 WIDE; 0.1"/px SAS cutouts; 135 tiles in
    Track A1 and ~672 void tiles in Track B1), DESI Legacy Surveys DR10/DR9 (74 blind 4.5' x 4.5'
    tiles in Track A2), ALFALFA alpha.100 (31,502 HI sources; top 80 narrow-line screened), SMUDGes
    V, NED, SIMBAD, VizieR LSB catalogs, Gaia DR3, GALEX AIS, and IRSA S&F11 dust maps.

credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1 VIS); DESI Legacy Imaging Surveys (DR10/DR9); ALFALFA Consortium (Arecibo)"
  measured_by: "Joshua Wolk (@woshuajolk), dual-survey blind SEP+Gaussian detector, 2D Sérsic modeling, and Euclid VIS GC-excess audit"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt lsb-dwarf-galaxies"

data:
  survey: "Euclid DR1 VIS; DESI Legacy Imaging Surveys DR10/DR9; ALFALFA alpha.100"
  release: "Euclid DR1; Legacy Surveys DR10/DR9; ALFALFA alpha.100"
  usage_rules: "Public archival data; no proprietary data used."

known_check:
  date: "2026-12-15"
  sources:
    - "NED"
    - "SIMBAD"
    - "SMUDGes V (7,070 UDGs)"
    - "VizieR: DES LSBG (Tanoglidis+21), FDS (Venhola+18), ELVES (Carlsten+22), Paudel+23 ([PYY2023]), Bautista+23, GALEX AIS"
    - "DESI/SDSS SPARCL spectra"
    - "Mancera Pina+19/20/24 HI-rich UDG lists and MeerKAT MALS literature"
    - "Existing Skydex findings/"
  result: >-
    All 5 Tier-1 candidates are 100% uncatalogued across NED (only unrelated WISEA sources at
    4.4"-23" where noted), SIMBAD, SMUDGes V, Tanoglidis+21, Venhola+18, Carlsten+22, Paudel+23,
    Bautista+23, GALEX AIS, SPARCL, and Skydex findings/. Blind recoveries of known [PYY2023]
    J121937+754352 and ALFALFA UDGs AGC 110319, LSBC F638-04, and VCC 1916 were properly excluded.

reported_to: "not yet"
---

## Evidence

- **Blind positive-control recovery:**
  - *NGC 1052-DF2:* blindly recovered (`SNR = 27.0`, `0` negative-image triggers), LS `R_e = 22.10"`, `n = 0.60`, `mu0,g = 26.14`, `g - r = 0.64` (matching van Dokkum+18 `R_e = 22.6"`, `n = 0.60` to 2%).
  - *NGC 1052-DF4:* blindly recovered (`SNR = 52.6`, `0` triggers), LS `R_e = 16.48"`, `n = 0.85`, `mu0,g = 25.66`, `g - r = 0.66` (matching van Dokkum+19 `R_e = 16.5"`, `n = 0.79` to <1%).
  - *Zangetsu (`arXiv:2505.14073`):* blindly recovered (`SNR = 9.3`, `0` triggers), LS `R_e = 10.54"`, `n = 0.32`, `mu0,g = 26.80`, `g - r = 0.72` AND Euclid DR1 VIS `R_e = 10.02"` (5% cross-survey match).
  - *SMDG 0416071-552212:* LS `R_e = 15.25"` (`mu0,g = 25.21`) vs Euclid VIS `R_e = 15.02"` (1.5% match).
  - *Blind known-object recoveries excluded by literature audit:* `[PYY2023] J121937+754352` (NGC 4386 group UDG, LS `R_e = 9.81"`, VIS `9.11"`, `mu0,g = 25.63`) and `AGC 110319` (known MeerKAT MALS narrow-HI UDG, `W50 = 21 km/s`, `log M_HI = 9.22`, `R_e = 4.69 kpc`).
- **Negative controls (`0 / 87` sign-inverted false triggers):** Running the identical source-masked, multi-scale Gaussian (`2.5"`, `4.5"`) blind detector on sign-inverted (`-img`) Legacy Survey images across all `87` fields (`74` Track A2 tiles + `8` random high-`|b|` blank fields + `5` control fields) produced **`0 / 87` false detections**.
- **Dual-survey artifact rejection:** Requiring independent morphology and radial-profile agreement between Legacy Survey DR10/DR9 and native `0.1"/px` Euclid DR1 VIS eliminated `100%` of VIS-only CCD stray-light strips and bright-galaxy halo artifacts. All 5 Tier-1 candidates have low Galactic dust (`E(B-V) <= 0.0304`), no Gaia DR3 bright-star PSF contamination, and no GALEX UV emission.

## Measured

### Tier-1 Dual-Survey Discoveries (LS DR10/DR9 + Euclid DR1 VIS `0.1"/px`)

| Skydex ID (Internal) | RA, Dec (J2000) | Environment / Host | LS $R_e$ (`"`) / VIS $R_e$ (`"`) | LS $n$ / VIS $n$ | LS $\mu_{0,g}$ / $\langle\mu\rangle_{e,g}$ | VIS $\langle\mu\rangle_e$ | $g-r$ | LS SNR ($g, r$) | $N_{\rm GC}$ (`bg`, $p$) | $E(B{-}V)$ |
|---|---|---|---:|---|---:|---:|---:|---|---|---:|
| **Skydex-UDG-1** (`A2_BLIND_07`) | `64.653768, -60.572547` | `2MASX J0418-6040` (`77.2 Mpc`, `152 kpc`) | `4.27` / `4.76` | `0.66 / 0.83` | `25.25` / `25.82` | `25.19` | `0.48` | `45.2, 52.6` | `3` (`2.15`, `0.364`) | `0.0157` |
| **Skydex-UDG-2** (`A2W3_15`) | `67.695285, -29.865998` | `MCG-05-11-012` (`57.7 Mpc`, `198 kpc`) | `5.06` / `3.87` | `1.01 / 1.06` | `25.24` / `26.37` | `25.45` | `0.51` | `30.8, 33.6` | `2` (`2.05`, `0.607`) | `0.0184` |
| **Skydex-UDG-3** (`A2W3_08`) | `188.791887, +74.083444` | `NGC 4589` (`27.9 Mpc`, `89 kpc`) | `11.52` / `15.37` | `0.52 / 0.70` | `26.70` / `27.08` | `26.26` | `1.14` | `42.1, 52.6` | `19` (`19.75`, `0.597`) | `0.0263` |
| **Skydex-LSB-4** (`A2W3_19`) | `186.150490, +75.346139` | `NGC 4386` (`24.5 Mpc`, `78 kpc`) | `3.99` / `3.67` | `0.38 / 0.63` | `25.90` / `26.11` | `25.58` | `0.25` | `27.8, 16.0` | `0` (`1.55`, `1.000`) | `0.0304` |
| **Skydex-UDG-5** (`B1_ISO_421306`) | `219.605980, +71.842131` | Isolated `>2.53 Mpc` (`z<0.025`); spiral `25"` SE | `4.07` / `7.31` | `0.56 / 0.69` | `25.40` / `25.84` | `25.13` | `0.99` | `37.0, 49.5` | `5` (`3.90`, `0.352`) | `0.0214` |

### Tier-2 ALFALFA Narrow-Line ($W_{50} < 45$ km/s) Gas-Rich LSB Disk Candidates

| Skydex ID (AGC) | RA, Dec (J2000) | $D$ (Mpc) | $W_{50}$ (km/s) | $\log M_{\rm HI}$ | $\log M_{\rm bar}$ | LS $R_e$ (`"`, kpc) | $q$ / $n$ | $\mu_{0,g}$ / $\langle\mu\rangle_{e,g}$ | $g-r$ | Naive $V_{\rm rot}$ / $M_{\rm dyn}/M_{\rm bar}$ | $E(B{-}V)$ |
|---|---|---:|---:|---:|---:|---|---|---|---|---|---:|
| **Skydex-HIUDG-1** (`AGC 749502`) | `238.82001, +24.44139` | `106.1` | `22.0` | `9.47` | `9.69` | `12.53"` (`6.45 kpc`) | `0.69` / `1.42` | `22.75` / `24.62` | `0.40` | `9.4 km/s` / `0.07` | `0.0452` |
| **Skydex-HIUDG-2** (`AGC 323196`) | `339.20792, +18.42917` | `96.2` | `26.0` | `9.43` | `9.65` | `14.40"` (`6.72 kpc`) | `0.87` / `1.32` | `23.05` / `24.73` | `0.32` | `15.9 km/s` / `0.21` | `0.0335` |

Search scope: Track A1 (`135` Euclid DR1 WIDE tiles, `29.7 deg²` around `35` nearby elliptical/S0 hosts); Track A2 (`74` blind `4.5' × 4.5'` LS DR10/DR9 tiles, `0.411 deg²`); Track B1 (`~672` void Euclid WIDE tiles, `~147 deg²`); Track B2 (`80` narrow-HI ALFALFA sources examined, `63` fitted on LS cutouts).

## Inferred

- **Physical sizes assuming host association (no spectroscopic redshifts for Tier 1):**
  - `Skydex-UDG-1` at `D = 77.2 Mpc` (`2MASX J04182887-6040194` group): `R_e = 1.69 kpc` (`1.60–1.78 kpc`), `M_g = -13.46` — a canonical UDG missed by automated Euclid MER, SMUDGes V, and DES LSBG pipelines.
  - `Skydex-UDG-2` at `D = 57.7 Mpc` (`MCG-05-11-012` group): `R_e = 1.25 kpc` (`1.08–1.42 kpc`), `M_g = -12.67` — quenched extreme LSB / borderline UDG.
  - `Skydex-UDG-3` at `D = 27.9 Mpc` (`NGC 4589` group, `R_proj = 89 kpc`): `R_e = 1.82 kpc`, `M_g = -12.27`, ultra-faint `mu0,g = 26.70`. Caveat: a faint spiral sits `~18"` SE, so background tidal debris is an alternative.
  - `Skydex-LSB-4` at `D = 24.5 Mpc` (`NGC 4386` group, `R_proj = 78 kpc`): `R_e = 0.45–0.46 kpc`, `M_g = -9.72` (ultra-faint blue dwarf satellite missed by Paudel+23; if instead background at `D ~ 80 Mpc`, `R_e ~ 1.5 kpc`).
  - `Skydex-UDG-5`: located `> 2.53 Mpc` from any bright `z < 0.025` galaxy with zero GALEX UV and zero ALFALFA HI (`g - r = 0.99`), but Euclid VIS reveals an uncatalogued spiral `~25"` SE with a tentative diffuse extension, so a background-group tidal/satellite origin is plausible alongside an isolated *Zangetsu*-class interpretation.
- **Globular cluster populations:** Using 20-aperture blank-sky controls in Euclid VIS `0.1"/px`, **none of the five Tier-1 systems exhibits a statistically significant DF2-like GC excess** (`p_GC = 0.352–1.000`; note that at `D = 77.2 Mpc` for `Skydex-UDG-1`, the GCLF turnover `m_VIS ~ 26.9` lies below the VIS point-source limit).
- **Tier-2 ALFALFA dynamical mass ratios:** Naive single-dish inclination estimates yield `M_dyn/M_bar ~ 0.07` for `AGC 749502` (`q = 0.69`, `i ~ 48°`, barred central core giving `mu0,g = 22.75`) and `~0.21` for `AGC 323196` (`q = 0.87`, nearly face-on with large `sin i` uncertainty). Both require resolved HI interferometry before claiming dark-matter deficiency.

## Confidence

- **Detection & astrophysical reality of the 5 Tier-1 LSB galaxies:** High (`SNR = 16–53` in Legacy Survey `g/r` plus independent morphological and Sérsic confirmation in Euclid DR1 VIS `0.1"/px`, with `0/87` sign-inverted false triggers).
- **Physical UDG classification & host membership:** Moderate (judgment call) because all 5 Tier-1 systems lack spectroscopic redshifts, and `Skydex-UDG-3` and `Skydex-UDG-5` have nearby faint spirals (`18"` and `25"` SE) that could indicate background association.
- **Dark-matter deficiency of Tier-2 ALFALFA disks:** Low / candidate-only until resolved HI rotation curves test inclination and non-circular motions.

## Left out

- Known LSB/UDG systems blindly recovered during the search (`[PYY2023] J121937+754352`, `AGC 110319`, `LSBC F638-04`, `VCC 1916`) were excluded from the discovery count and documented as controls in `results.json`.
- All Euclid VIS-only stray-light strips (`A1_843364`, `B1_ISO_895716`) and bright-galaxy outer-halo fragments (`A1_948121`, `B1W3_679666`, `B1W3_758405`, `A2W3_01`) were rejected by dual-survey visual inspection.
- `SMDG 0351463-373626` failed the automated VIS fit (`re_arcsec_vis = 1.5`, corrupted `sbf_var_ratio`) due to VIS cutout edge/artifact behavior and is recorded transparently in `results.json`.

## Open questions

- **Spectroscopic redshifts** (e.g., Keck/KCWI, VLT/MUSE, or deep multi-object spectroscopy) for `Skydex-UDG-1` through `Skydex-UDG-5` to confirm host-group vs background distances and test whether `Skydex-UDG-3` and `Skydex-UDG-5` are tied to their nearby SE spirals.
- **VLA / MeerKAT resolved HI 21 cm interferometry** of `AGC 749502` and `AGC 323196` to measure true inclination, resolved rotation curves, and dark-matter fractions.
- **Deeper space imaging** (HST / JWST) for `Skydex-UDG-1` and `Skydex-UDG-2` to reach past the GCLF turnover (`m ~ 26.9`) and test globular-cluster specific frequency.

## Reproduce

- Derived machine-readable outputs are attached in `findings/code/euclid-dr1-five-lsb-udg-candidates/results.json` and `findings/code/euclid-dr1-five-lsb-udg-candidates/catalog.csv`.
- Public inputs: query Euclid DR1 WIDE MER/morphology tables around `35` nearby ellipticals (`135` tiles) and `~672` high-`|b|` void tiles, run SEP-masked multi-scale Gaussian detection on `74` Legacy Survey DR10/DR9 tiles (plus `-img` null controls), cross-verify on `0.1"/px` Euclid DR1 VIS cutouts with 2D Sérsic + 20-aperture GC counts, and fit LS cutouts of the top `80` narrow-line ALFALFA `alpha.100` sources.

## Corrections

- 2026-12-15: first posted.
