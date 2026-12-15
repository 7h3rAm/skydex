---
id: jwst-38-fields-z14-frontier-null
name: "Calibrated z > 14.44 Galaxy Frontier Null Across 38 JWST NIRCam Fields & 80.4k NIRSpec Spectra"
short_description: "Calibrated null search past z = 14.44 across 38 JWST NIRCam fields and 80,367 public NIRSpec spectra"
claim: >-
  Calibrated null search for galaxies beyond MoM-z14 (z_spec = 14.44, arXiv:2505.11263) across 38
  public multi-band JWST NIRCam fields (1,689.8 arcmin^2 = 0.4694 deg^2; 1,082,673 sources) combining
  27 DJA v7 catalogs (1,568.11 arcmin^2, 1,038,364 sources) with 11 freshly public May-December 2026
  Cycle 4 VENUS (GO-6882) 10-band lensing clusters (121.69 arcmin^2, 44,309 SEP detections), plus all
  80,367 public DJA v4.4 JWST NIRSpec spectra (34,949 PRISM). Calibrated by blind recovery of MoM-z14
  (Delta chi^2 = +16.14 in DJA v7 at 0.002" and sole z_best > 14.44 in DJA v4.4 NIRSpec) and
  JADES-GS-z14-0 (Delta chi^2 = +86.35), rejection of CEERS-93316 (Delta chi^2 = -4.11; 50 sigma
  [O III] and 45 sigma H-alpha in PRISM), and 0 physical-PSF false triggers across 26,056 sign-inverted
  VENUS negative-image detections, zero new z > 14.44 galaxy candidates survive all 5 impostor-destruction
  gates, setting a 95% CL surface-density upper limit Sigma_95(z > 15, m_UV <= ~28.0 AB) < 1.78e-3 arcmin^-2
  (< 6.39 deg^-2).
claim_type: null-result
kind: high-redshift-galaxy-null
moving: false
hunt: redshift-frontier-z14
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
coords: null
identifiers:
  - "MoM-z14"
  - "JADES-GS-z14-0"
  - "CEERS-93316"
images:
  figure: "findings/assets/jwst-38-fields-z14-frontier-null/figure.webp"
  figure_caption: "Gate 2 SED and minimum-chi^2(z) calibration controls for the z > 14.44 frontier audit: blind positive-control passes for MoM-z14 (z_spec = 14.44, Delta chi^2 = +16.14) and JADES-GS-z14-0 (z_spec = 14.32, Delta chi^2 = +86.35), contrasted with decisive rejection of the classic z = 4.91 line-emitter impostor CEERS-93316 (Delta chi^2 = -4.11)."
summary_rows:
  - label: JWST NIRCam area
    value: "1,689.8 arcmin² (38 fields, 1.08M sources)"
    dim: "27 DJA v7 fields (1,568.1 arcmin²) + 11 fresh 2026 VENUS GO-6882 10-band clusters (121.7 arcmin²)"
  - label: JWST NIRSpec audit
    value: "80,367 spectra (34,949 PRISM, DJA v4.4)"
    dim: "MoM-z14 sole z_best > 14.44 (14.48); 0/10 ungraded photometric-dropout PRISM spectra survive"
  - label: calibrated 95% limit
    value: "Σ_95 < 1.78 × 10⁻³ arcmin⁻² (< 6.39 deg⁻²)"
    dim: "z > 15, S/N >= 6 in >= 2 LW bands, m_UV <= ~28.0 AB; 0 vetted new candidates"
  - label: controls
    value: "MoM-z14 (+16.1) · GS-z14 (+86.4) · CEERS-93316 (−4.1)"
    dim: "0 physical-PSF false triggers across 26,056 sign-inverted VENUS negative-image detections"
reproduce:
  command: "Run track_a_dja_sweep.py, track_b_venus_sweep.py, sed_vetter.py, vet_gates_1_5.py, and audit_track_b_and_controls.py (summary in results.json)"
  files:
    - path: findings/code/jwst-38-fields-z14-frontier-null/results.json
      label: Machine-readable 38-field footprint, SED/negative-image controls, DJA NIRSpec/v7 audits, and 11-cluster VENUS 2026 audit
  repo: null
  data_inputs: >-
    DAWN JWST Archive (DJA) NIRSpec v4.4 (dja_msaexp_emission_lines_v4.4.csv.gz, 80,367 spectra +
    s3.amazonaws.com/msaexp-nirspec SPEC1D FITS); DJA v7 (grizli-v7.0 to v7.5 _phot_apcorr.fits across
    27 multi-band fields); MAST Cycle 4 JWST VENUS (GO-6882, 11 10-band clusters observed May-Dec 2026)
    Stage-3 i2d SCI+ERR HDUs and GO-2561 Stage-2 *_cal.fits dithers.
credit:
  observed_by: "NASA/ESA/CSA JWST (NIRCam & NIRSpec); DAWN JWST Archive (DJA); VENUS Cycle 4 team (GO-6882)"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted streaming photometry and SED-vetting scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt redshift-frontier-z14 (ref. Naidu et al. 2025, arXiv:2505.11263)"
data:
  survey: "JWST NIRCam & NIRSpec (DJA v7, DJA v4.4, MAST VENUS GO-6882)"
  release: "DJA v7.0-v7.5; DJA NIRSpec v4.4; MAST public Cycle 4 GO-6882 (May-Dec 2026)"
  usage_rules: "All public archival data (zero-proprietary VENUS GO-6882 and public DJA/MAST releases)."
known_check:
  date: "2026-12-15"
  sources:
    - "MoM-z14 (z_spec = 14.44, Naidu et al. 2025, arXiv:2505.11263)"
    - "JADES-GS-z14-0 (z_spec = 14.32, Carniani et al. 2024)"
    - "CEERS-93316 (z_spec = 4.91, Arrabal Haro et al. 2023)"
    - "SIMBAD, NED, MAST, and Skydex cross-checks in vet_gates_1_5.py"
  result: >-
    Calibrated null across 38 JWST NIRCam fields and 80,367 DJA v4.4 NIRSpec spectra; MoM-z14 remains
    the highest-redshift confirmed galaxy recovered in the audited public releases as of 2026-12-15.
reported_to: "not yet"
---

## Evidence

- **Positive, Impostor, and Negative-Image Controls:**
  - **Positive Control 1 (`MoM-z14`, `z_spec = 14.44`):** Blindly recovered in DJA v7 `primer-cosmos-west` (`id = 54761`) at `0.0016"`, passing the blue veto (`F090W/F115W/F150W/HST` all `< 1.03σ`, blue-stack `+0.63σ`; `F277W = 28.28 AB` at `11.49σ`, `F356W = 28.48 AB` at `10.18σ`, `F200W = 6.06σ`, `F277W - F356W = -0.20`), yielding `z_hi = 15.15` (`χ²_hi = 6.68`) vs low-`z` dusty+ELG (`χ²_lo = 22.82`, `Δχ² = +16.14`) and brown dwarf (`χ²_BD = 89.88`). Independently recovered as the sole `z_best > 14.44` spectrum across all `80,367` DJA v4.4 NIRSpec entries (`capers-cos07-v4_prism-clear_6368_102896.spec.fits`, `z_best = 14.480`, `grade = 1.0`).
  - **Positive Control 2 (`JADES-GS-z14-0`, `z_spec = 14.32`):** Recovered at `z_hi = 14.40` (`χ²_hi = 2.51`) vs low-`z` (`χ²_lo = 88.86`, `Δχ² = +86.35`) and brown dwarf (`χ²_BD = 432.93`).
  - **Impostor Control (`CEERS-93316`, `z_spec = 4.91`):** Rejected by Gate 2 SED vetting (`χ²_lo = 14.86` at `z = 4.25` vs `χ²_hi = 18.97`, `Δχ² = -4.11`) and directly killed in DJA v4.4 PRISM by `50σ` `[O III]` (`2.964 μm`) and `45σ` `Hα` (`3.879 μm`).
  - **Negative-Image Null Control (Track B VENUS):** Running identical blind `SEP` extraction on sign-inverted LW stacks across all `11` VENUS clusters (`26,056` negative detections) produced `10` raw triggers — all sub-PSF negative hot-pixel residuals — leaving **`0` physical-PSF false triggers**.
- **Track A1 (`80,367` Public DJA v4.4 NIRSpec Spectra; `34,949` PRISM):** Screening all ungraded PRISM entries via matched photometry yielded `10` ungraded dropout spectra, all fetched as 1D `SPEC1D` FITS and directly killed: `1` known `z = 4.91` (`CEERS-93316`), `7` with genuine `0.8–1.8 μm` blue continuum (`3.4–18.0σ`) or `z ~ 4.8–5.3` Balmer breaks/lines, `1` negative sky-subtraction artifact (`S/N = -81` to `-106`), and `1` (`rubies-uds43_43280`) with truncated PRISM trace and `~0.15"`-offset `F150W/F200W` imaging continuum.
- **Track A2 (`27` Multi-Band DJA v7 Fields, `1,568.11 arcmin²`, `1,038,364` Sources):** From `376` raw dropouts (`350` `F200W`-drop, `24` `F277W`-drop, `2` near-frontier) -> `83` after `flag == 0`, physical PSF radius (`1.2–12 px`), and `F444W >= 3σ` -> `7` rows (`5` unique non-`CEERS-93316`) after SED vetting (`Δχ² >= 9`). Every survivor (plus top `4 <= Δχ² < 9` leads) was killed by visual inspection and Stage-2/3 MAST dither verification: `ceers-par_28962` (SW detector edge), `smacs0723_1061` (`-3.6σ` `F200W` dip in arc), `primer-cosmos_34013/64485` (galaxy wing, `F410M = -0.27σ`, MIRI `F770W = -1.84σ`), `abells1063_1271` (diffraction spike), `macs0647_2450` (BCG halo oversubtraction), and `abell2744par_15728` (killed by Gate 1 MAST `GO-2561` Stage-2 `*_cal.fits` dithers: `F277W = -0.18σ, +0.28σ`, `F356W < 0.7σ`, `F444W < 1.5σ`, `DQ_DO_NOT_USE = True` pixels).
- **Track B (`11` Fresh May–Dec 2026 Cycle 4 VENUS `GO-6882` 10-Band Clusters, `121.69 arcmin²`):** Using 500-blank-aperture empirical correlated-noise RMS (`4.5–7.6 nJy`, `6σ ~ 27.6–28.2 AB`) in all `10` bands (`F090W, F115W, F150W, F200W, F210M, F277W, F300M, F356W, F410M, F444W`), `44,309` `SEP` detections yielded `242` raw 10-band triggers, of which `197` (`81.4%`) were repeating sub-PSF LW hot pixels (`FWHM = 0.059"–0.078"` vs JWST `F444W` diffraction limit `0.155"`), `9` were `< 2"` mosaic edges, and `33/36` physical-PSF sources showed `3–18σ` `F090W–F150W` detections once outer-sky (`0.70"–1.80"`) annuli prevented extended-disk self-subtraction. All `3` outer-sky blue-clean sources failed Gate 2 + medium-band vetting: `MACSJ1206-0847_POS_61` (`F277W = 9.1σ`, `F300M = 0.6σ`, `Δχ² = -14.3`), `MACSJ1206-0847_POS_601` (single-band `F356W = 7.3σ` residual, `Δχ² = -17.7`), and `MACSJ0940+0744_POS_2824` (extended `FWHM = 0.41"–0.74"` `z_phot = 4.65` dusty disk, `Δχ² = -8.1`).

## Measured

- **Combined Survey Footprint:** `38` multi-band JWST NIRCam fields (`27` DJA v7 = `1,568.11 arcmin²`, `1,038,364` sources; `11` VENUS 2026 clusters = `121.69 arcmin²`, `44,309` positive / `26,056` negative `SEP` detections), totaling **`1,689.80 arcmin²` (`0.4694 deg²`)** and **`1,082,673` sources**, plus **`80,367` NIRSpec spectra (`34,949` PRISM)**.
- **VENUS 11-Cluster Empirical `1σ` Noise Floor:** `4.46–7.64 nJy` across `F150W–F444W` (e.g., deepest cluster `RXCJ0600-2007` observed 2026 Dec 4 at `5.5 / 5.2 / 5.2 / 5.3 / 4.5 nJy` over `14.85 arcmin²`, and `PLCKG287+32.9` at `5.6 / 5.8 / 5.2 / 5.1 / 5.2 nJy` over `15.76 arcmin²`).
- **Final Vetted `z > 14.44` Candidates:** **`0`**.

## Inferred

- **95% CL Surface-Density Upper Limit:** For `0` vetted detections over `1,689.8 arcmin²` (Poisson `3.0` upper bound at 95% CL), the calibrated surface-density limit at `z > 15` (`S/N >= 6` in `>= 2` LW bands, `m_UV <= ~28.0 AB`) is:
  - **`Σ_95 < 3.0 / 1,689.8 = 1.78 × 10⁻³ arcmin⁻²` (`< 6.39 deg⁻²`)**.
- **Instrumental Systematics Lesson for JWST High-`z` Searches:** Identical 4-point LW dither patterns across 5 filters in VENUS cause unflagged `NRCALONG/NRCBLONG` hot pixels to stack coherently into `30–380σ` sub-PSF fake `F200W`-dropouts (`81.4%` of raw triggers), making physical PSF width (`FWHM_356 >= 0.105"`, `FWHM_444 >= 0.115"`), outer-sky annuli, medium-band (`F300M/F410M`) checks, and Stage-2 `*_cal.fits` dither verification essential before claiming any `z > 15` dropout.

## Confidence

- **Calibrated null (`0` surviving new candidates) and `Σ_95 < 1.78 × 10⁻³ arcmin⁻²`:** High confidence within the audited photometric depth (`m_UV <= ~28.0 AB`) and `z ≳ 15.5` primary `F200W`-dropout selection window, validated by blind recovery of `MoM-z14`, `JADES-GS-z14-0`, rejection of `CEERS-93316`, Stage-2 dither checks, and `0` physical-PSF false positives across `26,056` negative-image detections.
- **Depth & magnification caveat:** The quoted `Σ_95` is an observed image-plane limit across heterogeneous field depths (DJA v7 plus 11 lensing clusters without source-plane magnification correction), and `MoM-z14`-like `z = 14.4–15.0` galaxies still retain `F200W` flux (`F200W - F277W = +0.37`), so primary `F200W - F277W >= 1.5` cuts cleanly probe `z ≳ 15.5`.

## Left out

- Public JWST programs lacking full 5-band core NIRCam coverage were audited and excluded from the `38`-field footprint: `COSMOS-3D` (`GO-5893`, 3 bands only `F115W/F200W/F356W`) and `NEXUS` (`GO-5105`, missing `F277W`); `GLIMPSE` (`GO-3293`, already in `abells1063-v7.5`) and `CAPERS` (`GO-6368`, overlapping EGS/COSMOS/UDS) were already covered in Track A.
- `9` of `36` DJA v7 catalogs lacked full `F150W + F200W + F277W + F356W (+ F444W)` coverage and were excluded from the `27`-field multi-band area total.
- Faint ultra-deep lensed galaxies below `m_UV ~ 28.0 AB` (`< 6σ` in VENUS/DJA LW bands) and proprietary Cycle 4/5 JWST imaging are outside this public audit.

## Open questions

- Deeper (`m_UV ~ 29.5–30.5 AB`) multi-band NIRCam + medium-band (`F210M/F300M/F410M`) surveys and full lensing source-plane reconstructions across the remaining Cycle 4 VENUS clusters as they become public.
- Deep NIRSpec PRISM spectroscopy targeting faint `F200W`- and `F277W`-dropouts near `m ~ 29–30 AB` where `MoM-z14`-like UV luminosity functions predict `< 1` galaxy per `1,700 arcmin²` at `m_UV <= 28.0`.

## Reproduce

- Complete machine-readable results (38-field totals, `MoM-z14` / `JADES-GS-z14-0` / `CEERS-93316` SED controls, `abell2744par_15728` Stage-2 dither receipts, DJA NIRSpec/v7 audits, and per-cluster VENUS 10-band noise and impostor tables) are attached in `findings/code/jwst-38-fields-z14-frontier-null/results.json`.
- Inputs are public DJA v4.4 NIRSpec, DJA v7 NIRCam catalogs, and MAST public JWST `GO-6882` / `GO-2561` FITS products.

## Corrections

- 2026-12-15: First posted.
