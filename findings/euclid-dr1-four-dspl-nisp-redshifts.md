---
id: euclid-dr1-four-dspl-nisp-redshifts
name: "Euclid DR1 J020712.75-314638.3"
batch_count: 4
short_description: "First opposing-grism NISP spectroscopic redshifts (z=1.19–2.32) for 4 Euclid DR1 double-source-plane strong lenses"
claim: "Individual-dither opposing-grism (RGS000 vs. RGS180) vetting of all 84 ECLIPSE Euclid DR1 double-source-plane strong lenses (arXiv:2611.20166) yields the first spectroscopic source redshifts for four systems—led by Silver #9 (Euclid DR1 J020712.749-314638.30, 102.7σ Hα twin-peaked ring at z_s2 = 1.26766 ± 0.00015), Silver #44 (z_s2 = 1.19230), Silver #40 (z = 2.31829), and Gold #10 candidate (z = 1.37204)—while rejecting six single-grism false positives."
claim_type: confirmation
kind: double-source-plane-strong-lens-spectroscopy
moving: false
hunt: einstein-spirals-multiply-lensed
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"

viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 24
  survey: legacy
  blink_surveys: ["legacy", "dss2"]
  scale_label: "5\" (~42 kpc at z=1.27)"
  figure: "findings/assets/euclid-dr1-four-dspl-nisp-redshifts/figure.webp"
  figure_caption: "Legacy DR10 cutouts (left), combined Euclid DR1 NISP 1D spectra (center), and opposing-grism RGS000 (blue) vs. RGS180 (red) emission-line zoom-ins (right) for all four vetted ECLIPSE DR1 DSPLs from top to bottom: Silver #9 (J020712-314638, 102.7σ Hα), Silver #44 (J050312-301125, 11.4σ Hα), Silver #40 (J043302-495131, 13.1σ [O III] 5008), and EDF-N Gold #10 (J181422+670816, 11.1σ Hα candidate)."

coords:
  ra_deg: 31.8031
  dec_deg: -31.7773
  epoch_mjd: null

identifiers:
  - "Euclid DR1 J020712.749-314638.30"
  - "WISEA J020712.73-314638.2"
  - "Euclid DR1 J050312.533-301125.81"
  - "2MASS J05031253-3011257"
  - "Euclid DR1 J043302.910-495131.42"
  - "Euclid DR1 J181422.716+670816.26"

summary_rows:
  - label: lead DSPL (Silver #9)
    value: "z_s2 = 1.26766 ± 0.00015"
    dim: "Hα 102.7σ (000=79.2σ, 180=72.9σ, Δλ=+2.5 Å) + [S II]"
  - label: ring proof (Silver #9)
    value: "110–120 Å twin peak"
    dim: "matches 2θ_E ≈ 2.4\" (~107 Å at 44.7 Å/\") in both grisms"
  - label: Silver #44 (A-)
    value: "z_s2 = 1.19230 ± 0.00021"
    dim: "Hα 11.4σ (000=4.5σ, 180=13.8σ, Δλ=+0.9 Å) + [N II]"
  - label: Silver #40 (B+)
    value: "z = 2.31829 ± 0.00051"
    dim: "[O III] 5008 13.1σ + 4960 6.5σ + [O II] 5.6σ (3.98\" S)"
  - label: Gold #10 (B, EDF-N)
    value: "z = 1.37204 ± 0.00022"
    dim: "30 dithers, Hα 11.1σ, Δλ = -24 Å (0.27\" E-arc shift)"
  - label: grism veto
    value: "6 / 10 FP rejected"
    dim: "incl. Gold #1 & Silver #66; DES J0248-3955 ctrl 23.5σ"

reproduce:
  command: null
  files:
    - path: "findings/code/euclid-dr1-four-dspl-nisp-redshifts/results.json"
      label: "Scrubbed Track A NISP opposing-grism confirmations, rejected single-grism contaminants, positive control, and Track B Roman summary"
  repo: null
  data_inputs: "ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mer_catalogue_deep_survey, SPE, spectra_source) & 1D COMBSPEC/individual-dither NISP FITS (RGS000, RGS180); ECLIPSE DR1 84 DSPL catalog (arXiv:2611.20166); NASA Roman WFI commissioning skycells (P1060, P1061, P1023, P1089)."

credit:
  observed_by: "ESA Euclid mission (DR1 NISP & VIS), ECLIPSE DR1 DSPL discovery team (arXiv:2611.20166), DESI Legacy Surveys DR10, and NASA Roman Space Telescope (WFI commissioning)."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "ESA Euclid DR1 NISP Slitless Spectroscopy + Legacy Survey DR10 (+ Roman WFI)"
  release: "Euclid DR1 (2026); Legacy Survey DR10; Roman WFI Commissioning"
  usage_rules: "Public ESA Euclid Science Archive, NOIRLab Legacy Surveys, and STScI MAST Roman data."

known_check:
  date: "2026-12-15"
  sources:
    - "ECLIPSE DR1 84-DSPL catalog (arXiv:2611.20166; 0 published spectroscopic source redshifts)"
    - "ESA Gaia DR3/DR4 and Euclid DR1 MER/SPE archives"
    - "NED, SIMBAD, lenscat, and Skydex existing findings catalog"
  result: "All four systems are published imaging-only DSPL candidates in arXiv:2611.20166 with zero prior published spectroscopic redshifts in arXiv:2611.20166, NED, SIMBAD, lenscat, or Skydex."

reported_to: "not yet"
---

## Evidence

- **Blind positive-control recovery (`DES J0248-3955` / `EUCL-DR1-L002027`).** Starting from all `84` Euclid DR1 DSPLs (`11` Gold + `73` Silver, none with published spectroscopic source redshifts) extracted directly from `arXiv:2611.20166`, our 2-step Euclid DR1 TAP query (`82` in MER, `67` with `SPE` within `8"`, `12` downloaded as full individual-dither 1D `COMBSPEC` FITS splitting `RGS000` vs. `RGS180`) blindly recovered positive control `DES J0248-3955` (`S2.2`/`S2.3`) at **`z = 2.23022`** (literature `2.23`) with `[O III] 5008` `COMB = 23.5σ` and Planck 2018 cosmological scaling factor $\beta_{\rm GR} = 0.6725$ (vs. Urcelay+2025 $\beta_{\rm SIE} = 0.63 \pm 0.06$).
- **Opposing-grism (`RGS000` vs. `RGS180`) contamination veto eliminates 6/10 initial candidates.** Slitless grism spectra routinely suffer single-orientation zeroth-order or neighboring-spectrum contamination; checking individual `RGS000` and `RGS180` dithers cleanly rejected `6` false positives—including `Gold #1` (`J035815-505648`: `RGS000 = 5.7σ` vs. `RGS180 = 0.9σ`), `Silver #66` (`J175229+610937`: `RGS180 = 25.9σ` vs. `RGS000 = 0.0σ`), `Silver #11`, `Silver #62`, `Silver #26`, and `Silver #68`.
- **Direct morphological-dispersion proof in Flagship `Silver #9` (`Euclid DR1 J020712.749-314638.30`, SVI 2-plane model `DS_05`).** Four lines confirm **`z_s2 = 1.26766 ± 0.00015`** across both opposing grisms: `Hα` (`COMB = 102.7σ`, `RGS000 = 79.2σ`, `RGS180 = 72.9σ`, `Δλ = +2.5 Å`), `[N II] 6585` (`77.3σ`), and `[S II] 6718/6732` (`18.1σ / 19.6σ`, each `> 12.9σ` in both grisms). Crucially, `Hα` displays a **twin-peaked `~110–120 Å` wide profile in BOTH `RGS000` and `RGS180`**, matching the `2 θ_E ≈ 2.4"` (`~107 Å` at NISP dispersion `44.7 Å/"`) Einstein ring diameter and proving the emission originates from the lensed ring rather than the round red elliptical deflector (`VIS = 19.42, H = 18.00, ell = 0.065`).
- **Three additional vetted DSPL redshifts across `Silver #44`, `Silver #40`, and EDF-N `Gold #10`.** `Silver #44` (`J050312-301125`, SVI model `T2_55`) is confirmed in both opposing grisms in `Hα` (`11.4σ`, `Δλ = +0.9 Å`) and `[N II] 6585` (`8.2σ`); `Silver #40` (`J043302-495131`) is confirmed in three lines (`[O III] 5008` `13.1σ`, `[O III] 4960` `6.5σ`, `[O II] 3727` `5.6σ`) at `3.98"` S; and 30-dither EDF-N `Gold #10` (`J181422+670816`) shows `11.1σ` combined `Hα` with an opposing-grism shift `Δλ = -24 Å` consistent with a `~0.27"` East-arc spatial offset (graded **B** candidate pending 2D SIR frame inspection).

## Measured

| ECLIPSE Tier | Object | Grade | RA, Dec (deg) | Euclid `oid` | `sep` (") | `z_spec` | Lines Confirmed (`COMB` / `RGS000` / `RGS180`) | `Δλ` (Å) |
|---|---|---|---|---|---:|---|---|---:|
| **`Silver #9`** *(Lead)* | `Euclid DR1 J020712.749-314638.30` | **A** | `31.8031, -31.7773` | `-318031227317773070` | `0.074` | **`1.26766 ± 0.00015`** | `Hα` `102.7σ` (`79.2`/`72.9`), `[N II]` `77.3σ` (`63.1`/`59.5`), `[S II]` `18.1`/`19.6σ` (`>12.9σ` both) | `+2.5` |
| **`Silver #44`** | `Euclid DR1 J050312.533-301125.81` | **A−** | `75.8022, -30.1905` | `-758022249301905034` | `0.079` | **`1.19230 ± 0.00021`** | `Hα` `11.4σ` (`4.5`/`13.8`), `[N II] 6585` `8.2σ` (`4.6`/`7.1`) | `+0.9` |
| **`Silver #40`** | `Euclid DR1 J043302.910-495131.42` | **B+** | `68.2621, -49.8587` | `-682623420498597938` | `3.978` | **`2.31829 ± 0.00051`** | `[O III] 5008` `13.1σ` (`9.7`/`12.6`), `[O III] 4960` `6.5σ`, `[O II] 3727` `5.6σ` | `+2.6` |
| **`Gold #10`** | `Euclid DR1 J181422.716+670816.26` | **B** | `273.5947, +67.1379` | `2735946299671379033` | `0.099` | **`1.37204 ± 0.00022`** | `Hα` `11.1σ` (30 dithers; widebox `4.1`/`2.0`, `prob=1.000`, `rel=0.440`) | `-24.0` |

### Companion Track B Roman WFI Commissioning Summary (Honest Separate Accounting)

| Track | Object / Scope | Grade | RA, Dec (deg) | Key Measurement & Caveat |
|---|---|---|---|---|
| **Track B1** | 11 known lenses in `P1060/P1061/P1023/P1089` | Null | — | `0` vetted new outer-annulus Roman DSPLs (automated flags on `DESI-055.6917-47.2155` and `Roman J032255-372302` visually rejected). |
| **Track B2** | **`Roman J033108.23-523050.4`** (`P1061`, `054m53x60y62`, 527 disks in 80 skycells) | **B−** *(cand.)* | `52.78428, -52.51401` | Smooth edge-on disk (`q=0.35`, `F158=19.87`, `F062-F158=+1.95`) straddled across minor axis by 2 matching-SED blue knots in all 5 bands (`Image A`: `r=1.50"`, `F062=26.03 [21.9σ]`, `F062-F158=+0.81`; `Image B`: `r=1.98"`, `F062=27.63 [7.8σ]`, `F062-F158=+0.66`), confirmed in `5/5` individual `wfi01` L2 exposures (`0` persistence). Graded **B−** because both images are only mildly elongated (`L/W = 1.3–1.5`) and a third blue field galaxy sits at `(+2.1", +1.9")`. |

## Inferred

- **Source-plane assignment under Planck 2018 flat $\Lambda$CDM:**
  - **`Silver #9` (`J020712-314638`):** With inner ring `r_1 ≈ 0.85"` and outer ring `r_2 ≈ 1.20"` ($\eta \approx 1.41$), `z = 1.26766` is identified as the outer source plane **`z_s2`**, predicting an inner source plane `z_s1 ≈ 0.71–0.83` for `z_L = 0.35–0.45` (assigning `z_s1 = 1.268` would require `z_s2 > 5.7` or unphysical geometry for `z_L < 0.43`).
  - **`Silver #44` (`J050312-301125`):** With `r_1 ≈ 1.25"`, `r_2 ≈ 2.1"` ($\eta \approx 1.68$) around a bright red elliptical (`VIS = 18.69, H = 17.27`, `z_L ~ 0.30–0.45`), Planck 2018 requires `z = 1.19230` to be **`z_s2`**, predicting `z_s1 ≈ 0.54–0.76` (placing `z_s1 = 1.192` exceeds the cosmological ceiling $\eta_{\max} \le 1.59$).
  - **`Gold #10` (`J181422+670816`):** Using `arXiv:2611.20166` Table 0 `z_L = 0.59 +0.02/-0.09`, `θ_E1 = 0.65"`, and $\eta_{\rm SVI} = 1.19$, Planck 2018 predicts `z_s2 = 1.853` (if `z_s1 = 1.37204`) or `z_s1 = 1.129` (if `z_s2 = 1.37204`).

## Confidence

Very high confidence for `Silver #9` (Grade **A**: four lines, `102.7σ` `Hα`, `>12.9σ` in both opposing grisms, twin-peaked ring dispersion proof) and `Silver #44` (Grade **A−**: opposing-grism `Hα` + `[N II]`, `Δλ = +0.9 Å`). High spectroscopic confidence (`13.1σ` three-line `[O III]` + `[O II]`) for `Silver #40` (Grade **B+**, physical DSPL association of the `3.98"` S emitter pending VIS astrometry), and moderate confidence for `Gold #10` (Grade **B**, `11.1σ` combined `Hα` with `-24 Å` grism shift pending 2D SIR verification of the narrow `RGS180` spike). Track B2 `Roman J033108-523050` is explicitly held outside the 4-object batch as a Grade **B−** imaging candidate pending spectroscopy.

## Left out

- Six single-grism or continuum-ripple false positives (`Gold #1`, `Silver #66`, `Silver #11`, `Silver #62`, `Silver #26`, `Silver #68`) were rejected and are documented in `results.json`.
- `Roman J033108.23-523050.4` is discussed transparently above and retained in `results.json` but excluded from `batch_count: 4`, which counts strictly the four Euclid DR1 NISP DSPL redshifts.
- Track C (`SDSS J131232.47+044329.4`) is packaged as its own standalone finding (`sdss-j131232-einstein-spiral`).

## Open questions

- Optical slit/IFU spectroscopy (VLT/MUSE or X-shooter, Magellan/LDSS3, Keck/LRIS) is needed to measure the exact deflector redshifts `z_L` and the second (inner or outer) source-plane redshifts `z_s1`/`z_s2` for `Silver #9`, `Silver #44`, and `Gold #10` to unlock cosmological $\beta$-ratio constraints.
- High-resolution VIS astrometry on `Silver #40` will determine whether the `3.98"` South `z = 2.3183` emitter is a group-scale outer lensed arc or an unlensed projected galaxy.
- Direct 2D NISP SIR frame inspection of `Gold #10` will confirm whether the `-24 Å` opposing-grism offset traces the East inner arc or a narrow `RGS180` artifact.

## Reproduce

All Track A NISP opposing-grism S/N measurements, rejected single-grism contaminants, positive-control recovery (`DES J0248-3955`), and Track B Roman WFI audit results are attached in `findings/code/euclid-dr1-four-dspl-nisp-redshifts/results.json`. Individual `RGS000` and `RGS180` 1D spectra can be downloaded directly from the ESA Euclid DR1 archive using the exact `euclid_oid` values tabulated above.

## Corrections

- 2026-12-15: Initial Skydex submission.
