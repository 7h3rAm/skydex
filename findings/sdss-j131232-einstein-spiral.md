---
id: sdss-j131232-einstein-spiral
name: "SDSS J131232.47+044329.4"
short_description: "Candidate edge-on Einstein spiral (z=0.1431) with 4-line z=0.2935 source and 0.52\" minor-axis blue residual"
claim: "A systematic spectroscopic scan of 10,004 inclined disk galaxies in SDSS-V DR20 identifies a new Grade-A candidate Einstein spiral—edge-on disk SDSS J131232.47+044329.4 (z_L = 0.14307, σ_v = 210.8 km/s, b/a = 0.367)—superposed on a 4-line z_s = 0.293479 ± 0.000023 star-forming background galaxy (22.4σ matched filter) with Hα/Hβ = 5.28 disk-plane reddening and a 0.52\" minor-axis Legacy DR10 blue residual matching θ_E,SIS = 0.632\"."
claim_type: new discovery
kind: einstein-spiral-strong-lens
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
  blink_surveys: ["legacy", "ps1", "dss2"]
  scale_label: "5\" (~12.6 kpc at z=0.1431)"
  figure: "findings/assets/sdss-j131232-einstein-spiral/figure.webp"
  figure_caption: "Top: 18\" Legacy Survey DR10 image, Tractor model residual (revealing the compact minor-axis blue source at r = 0.52\"), HSC PDR3 r-band image, and full SDSS spectrum (plate 850, mjd 52338, fiber 113) with foreground z_L = 0.1431 model. Bottom: Continuum-subtracted zoom-ins confirming all four z_s = 0.2935 background emission lines ([O II] 3726/3729 doublet, Hβ 4863, [O III] 5008, and Hα 6565)."

coords:
  ra_deg: 198.13534
  dec_deg: 4.72483
  epoch_mjd: null

identifiers:
  - "SDSS J131232.47+044329.4"
  - "SDSS SpecObj 957046021244872704"

summary_rows:
  - label: deflector disk
    value: "z_L = 0.14307"
    dim: "σ_v = 210.8 km/s, b/a = 0.367, fracDeV_r = 0.493"
  - label: background source
    value: "z_s = 0.293479 ± 0.000023"
    dim: "4 lines ([O II] doublet, Hβ, [O III], Hα; 22.4σ MF)"
  - label: disk reddening
    value: "Hα / Hβ = 5.28"
    dim: "E(B-V) ≈ 0.54 mag vs Case B 2.86 (BPT SF galaxy)"
  - label: lensing geometry
    value: "r = 0.52\" blue residual"
    dim: "LS DR10 minor-axis (g 6.7σ, r 10.4σ) vs θ_E = 0.632\""
  - label: survey sweep
    value: "10,004 disk spectra"
    dim: "SWELLS J2141-0001 #1 control; 0 FP in Waves 2–3"

reproduce:
  command: null
  files:
    - path: "findings/code/sdss-j131232-einstein-spiral/results.json"
      label: "Scrubbed Track C scan summary, positive control recovery, and exact 4-line Gaussian spectral fits"
  repo: null
  data_inputs: "SDSS-V DR20 SpecObj & PhotoObj (plate=850, mjd=52338, fiber=113, specObjID=957046021244872704); DESI Legacy Imaging Surveys DR10 (Tractor image & residual); Subaru HSC PDR3 r-band."

credit:
  observed_by: "Sloan Digital Sky Survey (SDSS), DESI Legacy Imaging Surveys (DR10), and Subaru Hyper Suprime-Cam (HSC PDR3)."
  measured_by: "Joshua Wolk (@woshuajolk)"
  found_by: "Joshua Wolk (@woshuajolk)"

data:
  survey: "SDSS-V DR20 + DESI Legacy Survey DR10 + Subaru HSC PDR3"
  release: "SDSS DR20; Legacy Survey DR10; HSC PDR3"
  usage_rules: "Public open-access SDSS, NOIRLab Legacy Surveys, and HSC-SSP PDR3 archives."

known_check:
  date: "2026-12-15"
  sources:
    - "lenscat strong-lens meta-catalog (32,838 systems; nearest 652.1 arcsec)"
    - "SLACS and SWELLS published spiral-lens catalogs"
    - "SIMBAD (listed only as plain galaxy 'G' at z=0.14307)"
    - "NED, arXiv literature, and Skydex existing findings catalog"
  result: "Zero prior strong-lens, compound-spectrum, or background-redshift reports in lenscat, SLACS, SWELLS, SIMBAD, NED, arXiv, or Skydex."

reported_to: "not yet"
---

## Evidence

- **Blind Rank #1 positive-control recovery and zero-false-positive sweep calibration.** To find edge-on spiral/disk gravitational lenses systematically excluded by early-type-only searches (`SLACS`/`BELLS` cuts `fracDeV_r > 0.8`), we scanned `10,004` SDSS-V DR20 optical spectra of massive inclined disks (`fracDeV_r < 0.65`, `expAB_r < 0.62`, `σ_v = 135–360 km/s`) across three waves (`1,504 + 3,500 + 5,000`). Wave 1 blindly recovered the known spiral lens **`SWELLS SDSS J2141-0001`** (`z_fg = 0.1380 → z_bg = 0.7128`, 3-line `[O II]` + `[O III]` doublet) at **Rank #1 / 1,504** while exposing foreground `[Ar III] 7136` / `[O I] 6365` and OH sky-line failure modes. After adding dynamic OH sky-line and complete foreground-line masking, Wave 2 (`3,500` spectra, `σ_v = 209–360 km/s`) yielded `1` flagship 4-line discovery (`SDSS J131232.47+044329.4`) and `0` false positives, and Wave 3 (`5,000` spectra, `σ_v = 160–209 km/s`) yielded `0` hits.
- **Unambiguous 4-line background spectroscopic confirmation (`22.35σ` matched filter).** Continuum-subtracted SDSS spectrum `850-52338-113` shows four clean, sky-line-free, foreground-line-free emission lines at a common redshift **`z_s = 0.293479 ± 0.000023`**: resolved `[O II] 3726/3729` doublet (physical ratio `3729/3726 = 1.07`), `Hβ 4863`, `[O III] 5008`, and `Hα 6565`.
- **Physical dust-reddening signature of background light traversing the foreground disk.** The background Balmer decrement is strongly elevated at **`Hα / Hβ = 5.28`** (vs. Case B `2.86`), corresponding to `E(B-V) ≈ 0.54 mag` of dust extinction as light from the star-forming background galaxy (`log([O III]/Hβ) = +0.11`, `log([N II]/Hα) = -1.09`, BPT star-forming branch) passes through the foreground inclined disk.
- **Independent Legacy Survey DR10 Tractor residual matching the predicted Einstein radius.** Subtracting the smooth disk model in DESI Legacy Survey DR10 exposes a compact blue off-plane residual sitting directly along the disk minor axis at `dx = +0.00"`, `dy = +0.52"` (`r = 0.52"`, `g S/N = 6.7`, `r S/N = 10.4`, `z S/N = 0.6`), matching the predicted SIS Einstein radius **`θ_E,SIS = 0.632"`** computed from `z_L = 0.14307`, `z_s = 0.29348`, and `σ_v = 210.8 km/s`. Subaru HSC PDR3 `r`-band (`0.168"/px`) independently confirms the clean edge-on disk morphology.

## Measured

- **Foreground deflector (`SDSS J131232.47+044329.4`):**
  - Position: `RA = 198.13534°`, `Dec = +4.7248299°` (ICRS)
  - Spectrum: SDSS `plate = 850`, `mjd = 52338`, `fiber = 113`, `specObjID = 957046021244872704`
  - Redshift & kinematics: `z_L = 0.14307`, `σ_v = 210.8 km/s`
  - Photometry & morphology: `modelMag_r = 17.41`, `fracDeV_r = 0.493`, `expAB_r (b/a) = 0.367`
- **Background emission lines (`z_s = 0.293479 ± 0.000023`, `combSN_MF = 22.35σ`):**

| Line | `λ_obs` (Å) | Fitted `z` | Flux (`10⁻¹⁷ erg s⁻¹ cm⁻²`) | Gaussian S/N (MF S/N) | FWHM (Å) |
|---|---:|---:|---:|---:|---:|
| **`[O II] 3726/3729`** | `4821 / 4825` | `0.293585 ± 0.000059` | `23.13` (doublet ratio `1.07`) | resolved doublet | — |
| **`Hβ 4863`** | `6289.73` | `0.293471 ± 0.000083` | `14.63 ± 4.50` | `3.25σ` | `4.15` |
| **`[O III] 5008`** | `6477.87` | `0.293442 ± 0.000051` | `19.00 ± 3.92` | `4.85σ` (`7.7σ` MF) | `3.92` |
| **`Hα 6565`** | `8491.09` | `0.293464 ± 0.000031` | `77.27 ± 8.18` | `9.44σ` (`19.3σ` MF) | `5.89` |

- **Legacy DR10 residual:** compact blue off-plane source at `dx = +0.00"`, `dy = +0.52"` (`r = 0.52"`), `g S/N = 6.7`, `r S/N = 10.4`, `z S/N = 0.6`.

## Inferred

- Assuming a singular isothermal sphere (SIS) mass profile with `σ_v = 210.8 km/s`, `z_L = 0.14307`, and `z_s = 0.29348` under flat $\Lambda$CDM, the predicted Einstein radius is `θ_E,SIS = 0.632"`, placing the observed `0.52"` minor-axis blue residual squarely in the strong-lensing regime.
- Assuming intrinsic Case B recombination `Hα / Hβ = 2.86`, the measured Balmer decrement `5.28` implies `E(B-V) ≈ 0.54 mag` along the line of sight through the foreground disk, reinforcing that the `z = 0.2935` source lies behind the disk rather than in front of it.
- Because the inner counter-image at `< 0.5"` is not yet individually resolved in ground-based `~0.6"–1.0"` seeing (HSC PDR3 / Legacy DR10), `SDSS J131232.47+044329.4` is classified as a **Grade-A strong-lens / Einstein spiral candidate** (spectroscopically confirmed compound alignment with matching minor-axis blue residual, pending space-based resolution of the counter-image).

## Confidence

Very high confidence in the background galaxy redshift (`z_s = 0.293479 ± 0.000023`, four independent emission lines at `22.35σ` combined matched-filter S/N) and the disk-plane alignment (`0.52"` minor-axis Legacy DR10 residual vs. `θ_E,SIS = 0.632"`). Definitive confirmation of multiple imaging (as opposed to a singly imaged, moderately magnified close projection behind the disk) requires sub-`0.15"` space-based imaging or adaptive-optics IFU spectroscopy.

## Left out

- Wave 1 raw candidates caused by foreground `[Ar III] 7136`, `[O I] 6365`, or OH sky-line residuals were pruned once dynamic OH and complete foreground-line masking were enforced in Waves 2–3.
- Known spiral lens `SWELLS SDSS J2141-0001` was held out as our Rank #1 positive control.
- The four Euclid DR1 NISP double-source-plane spectroscopic confirmations from Track A of the same hunt are packaged separately in `euclid-dr1-four-dspl-nisp-redshifts`.

## Open questions

- High-resolution space imaging (HST/WFC3, Euclid VIS, or JWST/NIRCam) or AO-assisted IFU spectroscopy (VLT/MUSE, Keck/OSIRIS) is required to resolve the counter-image on the opposite side of the disk plane, map the exact arc morphology, and decompose the disk vs. dark-matter halo mass profile.

## Reproduce

The scrubbed Track C survey statistics, positive-control recovery (`SWELLS SDSS J2141-0001`), and exact Gaussian line fits for `SDSS J131232.47+044329.4` are attached in `findings/code/sdss-j131232-einstein-spiral/results.json`. The raw 1D spectrum is publicly accessible via SDSS DR20 (`plate=850, mjd=52338, fiber=113`), and the imaging cutouts via DESI Legacy Survey DR10 and Subaru HSC PDR3 at `RA = 198.13534°, Dec = +4.72483°`.

## Corrections

- 2026-12-15: Initial Skydex submission.
