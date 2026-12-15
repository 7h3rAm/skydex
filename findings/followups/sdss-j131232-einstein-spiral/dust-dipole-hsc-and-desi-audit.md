---
parent: sdss-j131232-einstein-spiral
id: dust-dipole-hsc-and-desi-audit
title: "Legacy DR10 blue residual is a disk dust-lane dipole; downgrade SDSS J131232.47+044329.4 to Grade-B pending DESI DR1"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Multi-band Legacy DR10 and Subaru HSC DR3 residual audits show the +0.52\" blue feature is an inclined-disk dust-lane dipole rather than a resolved lensed arc, downgrading SDSS J131232 to Grade-B while identifying an existing 1.5\" DESI DR1 spectrum."
images:
  figure: "findings/followups/sdss-j131232-einstein-spiral/assets/dust-dipole-hsc-and-desi-audit/figure.webp"
  figure_caption: "Top: 6\"×6\" Legacy DR10 g, r, z and Subaru HSC DR3 r (0.168\"/px) cutouts of SDSS J131232.47+044329.4 (green '+' at +0.52\", red '+' at -0.52\", cyan circle at θ_E,SIS = 0.632\"). Bottom: Tractor g, r, z residuals showing the strong South dust-lane over-subtraction dipole (-62.8σ in g, -34.4σ in r) and HSC DR3 r 2D-Sérsic residual resolving spiral arms and a stronger South core (+10.8σ vs +5.5σ N)."
  crosshair: false
evidence:
  - label: Dust-lane dipole (LS DR10)
    value: "g−z centroid shifts +0.104\" N (dE = +0.043\"); Tractor South over-subtraction −62.8σ in g, −34.4σ in r, +20.6σ in z at −0.52\"."
  - label: Subaru HSC DR3 r (0.168\"/px)
    value: "Resolves spiral arms (Re = 2.41\", n = 1.00, q = 0.448); South core residual (+10.8σ at −0.45\") beats North (+5.5σ at +0.45\") with no resolved arc."
  - label: Rotation-bias lensing MC
    value: "Conditional P(multiply imaged | no S counter > 0.33×) drops to 64.6% (σ_SIE/σ_SDSS = 0.85±0.15) and 50.5% (0.75±0.15)."
  - label: Archival DESI DR1 spectrum
    value: "Already observed in DESI DR1 main/bright (TARGETID 39627902739810111, 1.5\" fiber, z = 0.143046 ± 0.000041) for immediate archival testing."
reproduce:
  command: "Inspect multi-band Legacy DR10 residual/centroid measurements, HSC DR3 r-band 2D-Sérsic profile, SIS/SIE rotation-bias MC probabilities, and DESI DR1 zpix crossmatch in findings/followups/sdss-j131232-einstein-spiral/code/dust-dipole-hsc-and-desi-audit/audit_summary.json."
  files:
    - path: "findings/followups/sdss-j131232-einstein-spiral/code/dust-dipole-hsc-and-desi-audit/audit_summary.json"
      label: "Scrubbed Legacy DR10 dust-dipole, HSC DR3 r-band Sérsic profile, SIS/SIE MC, and DESI DR1 audit summary"
  data_inputs: "DESI Legacy Imaging Surveys DR10 (cutouts, Tractor model/residual, ls_dr10.tractor); Subaru HSC SSP DR3 r-band (0.168\"/px); DESI DR1 zpix (TARGETID 39627902739810111)."
---

## Findings

**Classification downgrade: Grade-A imaging-confirmed → Grade-B spectroscopic disk-lens candidate.** While the 4-line SDSS spectroscopic detection of the background `z_s = 0.293479` star-forming galaxy (`[O II]`, `Hβ`, `[O III]`, `Hα`) and its `Hα/Hβ = 5.28` reddening remain intact, independent red-team imaging checks invalidate the parent claim that Legacy Survey DR10 resolves a compact `+0.52"` lensed arc.

### 1. Legacy DR10 `+0.52"` Blue Residual Is a Classic Inclined-Disk Dust-Lane Dipole
- **Multi-band centroid shift:** Individual Legacy DR10 `g`, `r`, `z` data-minus-model centroid shifts show a monotonic chromatic shift toward the North side (`g`: `dN = +0.063"`, `r`: `+0.054"`, `z`: `−0.006"`), giving a **`g − z` color centroid shift of `dE = +0.043"`, `dN = +0.104"`** — the textbook signature of an inclined near-side dust lane extinguishing the South side of the disk.
- **Extreme South over-subtraction in Tractor residuals:** At `(dx = 0, dy = −0.52")`, the symmetric `SER` Tractor model (`ls_id = 10995492196452312`, `n = 1.946`, `shape_r = 3.39"`, `rchisq_g/r/z = 5.88 / 6.10 / 3.46`) heavily over-subtracts the dust-obscured South side at **`−62.8σ` in `g`** (`flux = −0.4657`) and **`−34.4σ` in `r`** (`−0.7345`), while under-subtracting in dust-penetrating **`z` (`+20.6σ`, `+1.0142`)**.
- **Color mismatch at `+0.52"`:** At `(0, +0.52")`, Tractor residual fluxes give `g = +3.93σ` (`26.34 AB`), `r = +33.85σ` (`22.85 AB`), and `z = +8.09σ` (`23.50 AB`) — i.e., `g − r = +3.49`, inconsistent with an isolated blue lensed arc and instead driven by the model's dipolar tilt across the dust lane (`180°` asymmetry SNR `+24.7` in `g`, `−25.7` in `r`, `−90.9` in `z`).

### 2. Subaru HSC SSP DR3 (`0.168"/px`) Resolves Spiral Arms, Not a Lensed Arc
- HSC DR3 covers the target in `r` band (`0.168"/px`; `g` and `z` have zero coverage at this position). A 2D Sérsic fit (`Re = 2.41"`, `n = 1.00`, `q = 0.448`, `PA = 15.8°`) reveals resolved outer spiral structure in the host disk and **no resolved tangential arc or counter-image** near `θ_E = 0.632"`.
- Along the minor axis (`dx = 0`), the HSC `r`-band Sérsic residual is actually **stronger on the South side (`+10.8σ` at `dy = −0.45"`, `+8.4σ` at `−0.60"`) than on the North side (`+5.5σ` at `+0.45"`, `+3.5σ` at `+0.60"`)**, with `180°` asymmetry `+12.6σ` South vs. `−13.4σ` North — opposite to the claimed North-only blue image.

### 3. SIS/SIE Rotation-Bias Multiple-Image Probability
- Because `SDSS J131232.47+044329.4` is an inclined disk (`b/a = 0.367`), rotational broadening inside the `3"` SDSS fiber can inflate `σ_SDSS = 210.8 km/s` above the true isothermal velocity dispersion `σ_SIE`.
- If `σ_true = 210.8 km/s` (`θ_E,SIS = 0.632"`), an image at `+0.52"` (`0.823 θ_E`) would lie *inside* the Einstein ring and demand a `1.42×` brighter South image at `−0.74"`, which is not seen. Accounting for disk rotation bias in Monte Carlo SIS modeling yields a conditional multiple-image probability (given no South counter-image `> 0.33×` primary) of **`64.6%`** for `σ_SIE/σ_SDSS = 0.85 ± 0.15` (`8.2%` singly imaged) and **`50.5%`** for strong rotation bias `0.75 ± 0.15` (`23.4%` singly imaged).

### 4. Immediate Archival Next Step: DESI DR1 (`1.5"` Fiber)
- Astro Data Lab `desi_dr1.zpix` reveals that **DESI DR1 already observed this galaxy** (`TARGETID 39627902739810111`, `main/bright`, `z = 0.143046 ± 0.000041`, `zwarn = 0`, `mean_fiber_ra = 198.13532°`, `mean_fiber_dec = +4.72481°`).
- Comparing the `z_s = 0.2935` emission-line fluxes inside DESI's `1.5"` diameter fiber (`r <= 0.75"`) versus SDSS's `3.0"` fiber (`r <= 1.50"`) provides an immediate, zero-telescope-time archival test of whether the `z_s = 0.2935` source lies inside the `~0.63"` Einstein radius (`DESI/SDSS` flux ratio `~ 1`) or outside it (`< 0.5`), prior to space-based or AO-IFU imaging.
