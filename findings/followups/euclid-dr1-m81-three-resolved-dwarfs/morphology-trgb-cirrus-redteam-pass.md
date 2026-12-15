---
parent: euclid-dr1-m81-three-resolved-dwarfs
id: morphology-trgb-cirrus-redteam-pass
title: "Red-Team Audit Pass: All 3 M81 Dwarf Candidates Clear Morphology, TRGB, and WISE/IRIS Cirrus Tests"
kind: follow-up
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "All 3 M81 candidates pass strict VIS star-galaxy separation (MUMAX_MINUS_MAG<=-2.65: TS=73.3, 42.2, 93.2 vs TS=0.0 for extended galaxies), clean TRGB pile-up checks (0 bright stars <24.2 in 1 r_h for UFD1/UFD2), and WISE 12 μm / IRIS 100 μm cirrus nulls."
reproduce:
  files:
    - path: findings/followups/euclid-dr1-m81-three-resolved-dwarfs/code/morphology-trgb-cirrus-redteam-pass/redteam_m81_dwarfs_audit.json
      label: Path-scrubbed VIS MUMAX_MINUS_MAG morphology, TRGB luminosity function, IRSA dust, and WISE/IRIS cirrus audit
  data_inputs: "ESA Euclid DR1 MER Wide catalogs (MUMAX_MINUS_MAG, FWHM, POINT_LIKE_PROB, VIS/Y/H photometry), IRSA Dust Extinction (S&F/SFD), WISE 12 μm (W3), IRIS 100 μm, unWISE NEO7"
evidence:
  - label: Star-galaxy separation
    value: "Strict point-source cut MUMAX_MINUS_MAG <= -2.65 (I_E=24.2–26.0): UFD1 TS=73.3 (15 vs 0.49 bg, 31x), UFD2 TS=42.2 (10 vs 0.47, 21x), UDG1 TS=93.2 (41 vs 5.54, 7.4x); extended galaxies (> -2.30) show TS=0.0 deficit in all 3"
  - label: M81 TRGB pile-up
    value: "Zero bright point-like stars (I_E,0 < 24.2) inside 1 r_h for UFD1 (0 total) and UFD2 (0 stars; 1 extended plp=0.0 object at 23.95); excess turns on sharply below I_E,0 > 24.2 (M81 TRGB)"
  - label: WISE 12 μm & IRIS 100 μm
    value: "Cirrus null across all 3 candidates: WISE 12 μm excess -0.11σ to +0.66σ (-0.08σ UFD1, +0.66σ UFD2, -0.11σ UDG1); IRIS 100 μm excess -0.83σ to +0.66σ (-0.38σ, +0.66σ, -0.83σ)"
  - label: Caveats retained
    value: "UDG1 (ε=0.74, r_h=1.28') remains ambiguous between bound ultra-diffuse dwarf and M81 tidal debris (between d0944+71 and Holmberg I); UFD2 diffuse VIS light sits 21\" from a masked G=15.66 star"
---

## Findings

All three M81 Group resolved-star dwarf candidates (`Euclid-M81-UFD1`, `Euclid-M81-UFD2`, `Euclid-M81-UDG1`) **pass** an independent red-team audit testing for high-redshift (`z ~ 0.5–1.5`) background galaxy clusters, Milky Way foreground contamination, and Galactic cirrus reflection:

| Candidate | Point-Like RGB (`MUMAX_MINUS_MAG <= -2.65`, `24.2–26.0`) | Overdensity Ratio | Extended Galaxies (`> -2.30`, ALL) | Bright Stars `<24.2` in `1 r_h` | WISE `12 μm` Excess | IRIS `100 μm` Excess |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| **`Euclid-M81-UFD1`** (`J0934+6924`) | `15` on vs. `0.49` bg (**`TS = 73.3`**) | **30.6×** | `3` vs. `6.15` bg (`TS = 0.0`) | `0` | `-0.08σ` | `-0.38σ` |
| **`Euclid-M81-UFD2`** (`J0918+7217`) | `10` on vs. `0.47` bg (**`TS = 42.2`**) | **21.3×** | `4` vs. `6.02` bg (`TS = 0.0`) | `0` (1 extended `plp=0.0`) | `+0.66σ` | `+0.66σ` |
| **`Euclid-M81-UDG1`** (`J0945+7119`) | `41` on vs. `5.54` bg (**`TS = 93.2`**) | **7.4×** | `62` vs. `71.56` bg (`TS = 0.0`) | `2` (`plp>0.5`, vs `2.2` bg) | `-0.11σ` | `-0.83σ` |
| Positive control `d0944+69` (`POS1`) | `9` on vs. `0.33` bg (`TS = 42.2`) | 27.3× | `8` vs. `5.9` bg | `0` | `-0.21σ` | `+0.84σ` |

**Key red-team verification results:**
- **Strict morphological star-galaxy separation rules out `z ~ 0.5–1.5` galaxy clusters:** Because Euclid DR1 `POINT_LIKE_PROB` degrades toward `0.2–0.5` at `I_E = 24.5–26.0` (verified on known M81 dwarf `d0944+69`, where `0/9` RGB stars have `plp > 0.8` yet median `MUMAX_MINUS_MAG = -3.00`), we calibrated the VIS PSF star locus directly from `133–182` bright field stars per tile (`median MUMAX_MINUS_MAG = -2.944` to `-3.009`, 90th percentile `-2.831` to `-2.878`). Applying the strict point-source threshold **`MUMAX_MINUS_MAG <= -2.65`** yields `31×`, `21×`, and `7.4×` stellar overdensities (`TS = 73.3, 42.2, 93.2`), while extended background galaxies (`MUMAX_MINUS_MAG > -2.30`) show a **`TS = 0.0` deficit** in all three apertures (`3 vs 6.15`, `4 vs 6.02`, `62 vs 71.56`).
- **Clean M81 TRGB onset:** Inside `1 r_h`, both `UFD1` and `UFD2` contain **zero** bright point-like stars with `I_E,0 < 24.2` (`UFD1`: `0` objects of any type; `UFD2`: `0` stars and `1` extended `plp = 0.0, ell = 0.354` galaxy at `23.95`), and `UDG1`'s bright star count (`2` with `plp > 0.5` at `I_E,0 < 24.0` vs. `2.23` expected background) is consistent with field stars while the resolved RGB excess turns on cleanly at `I_E,0 > 24.2`, matching the M81 Group TRGB (`DM ~ 27.8–28.1`).
- **Mid-/far-IR cirrus null:** Aperture-vs.-annulus photometry on WISE `12 μm` (`W3`) and IRIS `100 μm` maps plus IRSA S&F dust queries (`E(B-V) = 0.102`, `0.052`, `0.041 mag`, local scatter `0.0025–0.0044 mag`) show **zero local cirrus enhancement** (`WISE 12 μm`: `−0.11σ` to `+0.66σ`; `IRIS 100 μm`: `−0.83σ` to `+0.66σ`).

**Retained caveats:**
- **`Euclid-M81-UDG1` (`ε = 0.74`, `r_h = 1.28'`):** While its resolved stellar overdensity (`41` point-like RGB stars vs. `5.54` background, `TS = 93.2`) is unambiguously real, its extreme ellipticity and location between `d0944+71` (`11.1'`) and `Holmberg I` (`25.7'`) leave open whether it is a bound ultra-diffuse dwarf or a stripped M81 Group tidal-debris clump.
- **`Euclid-M81-UFD2` (`21"` foreground star):** The resolved point-source overdensity (`TS = 42.2`, `0` bright stars `<24.2` in `1 r_h`) is unaffected, but the parent's `3.13σ` diffuse VIS light measurement sits `21"` from a masked `G = 15.66` foreground star and requires deeper follow-up imaging to isolate its unresolved surface brightness.
