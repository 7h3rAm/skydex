---
parent: sdss-j131232-einstein-spiral
id: desi-1p5arcsec-fiber-closes-lens
title: "DESI DR1 1.5\" fiber spectrum closes SDSS J131232+044329 as unlensed neighbor spillover (26.5σ rejection of θ_E = 0.63\" ring)"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "DESI DR1 (1.5\" fiber, TARGETID 39627902739810111) vs SDSS (3.0\") shows background z=0.2935 Hα drops 6x (0.167 +/- 0.021) and [O III] vanishes (0.8σ), rejecting a θ_E = 0.63\" Einstein ring at 26.5σ and proving spillover from the 1.62\" NE neighbor."
reproduce:
  command: "Inspect matched DESI DR1 1.5\" vs SDSS 3.0\" continuum-subtracted line fluxes, 2D PSF fiber forward model, and kinematics in push3_j1312_results.json"
  files:
    - path: findings/followups/sdss-j131232-einstein-spiral/code/desi-1p5arcsec-fiber-closes-lens/push3_j1312_results.json
      label: Exact DESI DR1 vs SDSS DR17 line fluxes, aperture ratios, and 2D PSF-convolved fiber spillover forward model
  data_inputs: "DESI DR1 iron coadd (main/bright, healpix 26410, TARGETID 39627902739810111, EXPID 136838, 1.5\" fiber); SDSS DR17 (plate 850, mjd 52338, fiber 113, 3.0\" fiber); Legacy Survey DR10 Tractor catalog."
images:
  figure: findings/followups/sdss-j131232-einstein-spiral/assets/desi-1p5arcsec-fiber-closes-lens/figure.webp
  figure_caption: "Direct comparison of SDSS 3.0\" vs DESI DR1 1.5\" continuum-subtracted spectra across [O II], Hβ, [O III] 5008, and Hα at z_s = 0.29348: Hα collapses 6x (F_DESI/F_SDSS = 0.167 +/- 0.021) and [O III] vanishes (0.8σ) inside the 1.5\" fiber, matching PSF spillover from the 1.62\" NE blue neighbor rather than a 0.63\" Einstein ring."
evidence:
  - label: DESI DR1 spectrum
    value: "TARGETID 39627902739810111 (main/bright, healpix 26410, 1.5\" fiber, seeing 1.07\")"
  - label: Background Hα & [O III] drop
    value: "Hα: 81.2 -> 13.5 (0.167 +/- 0.021, 6x drop) | [O III] 5008: 16.7 -> 1.6 (0.8σ, vanishes)"
  - label: Einstein-ring rejection
    value: "Combined F_DESI/F_SDSS = 0.179 +/- 0.018 vs 0.664 ring prediction (26.5σ rejection)"
  - label: Final disposition
    value: "CLOSED as unlensed projection / fiber spillover from 1.62\" NE galaxy (LS DR10 10995492196452324)"
---

## Findings
- **Direct `1.5"` vs `3.0"` fiber aperture test definitively closes the strong-lens hypothesis:** We retrieved the live public DESI DR1 `1.5"` fiber spectrum for `SDSS J131232.47+044329.4` (`TARGETID = 39627902739810111`, `main/bright`, `healpix = 26410`, `EXPID = 136838`, `exptime = 623.1 s`, `TSNR2_BGS = 1619.7`, `z = 0.143046 ± 4.1e-5`, inferred seeing `FWHM = 1.07"`). DESI and SDSS (`plate = 850, mjd = 52338, fiber = 113`) fiber centers agree to `0.095"`, while the extended blue NE neighbor (`LS DR10 10995492196452324`, `Re = 0.87"`, `n = 0.5`) lies `1.623"` from DESI (`1.551"` from SDSS).
- **Foreground baseline scaling (`z_L = 0.14305`):** Foreground continuum scales cleanly as `C_DESI / C_SDSS = 0.716` median (`0.66` at `4500–5000 Å` to `0.735` at `8000–9000 Å`), and extended foreground disk `Hα` (`7504 Å`) scales as `0.456`.
- **Dramatic collapse of background `z_s = 0.29348` emission lines inside `r < 0.75"` (units `10⁻¹⁷ erg/s/cm²`):**
  - **`Hα` (`8491 Å`):** SDSS `3.0"` = `81.2 ± 4.1` (`19.6σ`) → DESI `1.5"` = `13.5 ± 1.5` (`8.8σ`) ⇒ **`F_DESI / F_SDSS = 0.167 ± 0.021`** (a **6× collapse**; >83% of `Hα` lies outside `r = 0.75"`).
  - **`[O III] 5008` (`6478 Å`):** SDSS `3.0"` = `16.7 ± 2.2` (`7.7σ`) → DESI `1.5"` = `1.6 ± 2.0` (`0.8σ`, `3σ` upper `< 7.6`) ⇒ **`0.10 ± 0.12`** (vanishes inside `1.5"`).
  - **`[N II] 6585` (`8518 Å`):** `11.5 ± 3.4` → `3.3 ± 1.5` (`0.29 ± 0.16`).
  - **`Hβ` (`6290 Å`):** `14.8 ± 2.5` → `8.1 ± 2.3` (`0.55 ± 0.18`); **`[O II] 3727/3729`:** `25.1 ± 4.0` → `18.6 ± 3.8` (`0.74 ± 0.19`).
  - **Flux-weighted combined ratio across `[O II], Hβ, [O III] 5008, Hα`:** **`F_DESI / F_SDSS = 0.179 ± 0.018`** (`R_line / R_cont = 0.250`).
- **2D PSF-convolved fiber forward model (`26.5σ` rejection of Einstein ring):**
  - A `θ_E = 0.63"` Einstein ring predicts `F_DESI / F_SDSS = 0.664` (PSF-normalized; `0.535` raw) — **rejected at `26.5σ` combined (`23.9σ` from `Hα` alone)**.
  - PSF-convolved spillover from the extended `1.62"` NE neighbor (`Re = 0.87"`) naturally predicts `F_DESI / F_SDSS = 0.20–0.28` (`0.14–0.17` for a compact knot at `1.35"–1.40"`).
  - Inside `1.5"` vs `3.0"`, `Hα` narrows (`FWHM = 4.21 Å` vs `6.11 Å`), shifts redward by `+23.9 ± 13.1 km/s` (matched by `Hβ` at `+22.1 km/s`), and drops in reddening/excitation (`Hα/Hβ = 1.7` vs `5.5`, `[O III]/Hβ = 0.20` vs `1.13`), consistent with wider blue seeing plus a radial dust/excitation gradient across the receding SW disk edge of the `1.62"` NE neighbor spilling into the fiber.
- **Conclusion:** Combined with our prior dust-dipole & HSC DR3 `r`-band audit, `SDSS J131232.47+044329.4` is **definitively closed as an unlensed projected neighbor spillover** (no HST/AO follow-up warranted).
