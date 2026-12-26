---
id: gaia-dr4-sb2-tess-eclipses
name: "TESS eclipses of five Gaia DR4 double-lined binaries"
short_description: "TESS shows five Gaia DR4 double-lined binaries eclipsing twice per orbit"
claim: "TESS confirms eclipses in five Gaia DR4 ECL candidate stars with double-lined (SB2) orbits: each dims twice per orbit at or near the DR4 period."
claim_type: confirmation
kind: eclipsing-binary
batch_count: 5
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-25"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-sb2-tess-eclipses/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 238.300282
  dec_deg: -7.655344
identifiers:
  - "Gaia DR3 4396221944577423744"
  - "TIC 54772170"
  - "Gaia DR3 1734057522087144448"
  - "TIC 467005980"
  - "Gaia DR3 4921805957398695296"
  - "TIC 156063724"
  - "Gaia DR3 5287089661748542208"
  - "TIC 348961777"
  - "Gaia DR3 6309325035342916224"
  - "TIC 432236734"
summary_rows:
  - label: Stars in this entry
    value: "5"
    dim: "DR4 SB2 orbit, ECL class, two TESS eclipses per orbit"
  - label: TESS periods
    value: "4.80 to 20.42 d"
    dim: "two differ from DR4 by more than its formal errors"
  - label: Minimum masses
    value: "1.04 to 1.62 solar masses"
    dim: "M sin^3 i from the DR4 velocity amplitudes; no light-curve model"
  - label: DR4 eclipsing-binary solution
    value: "none"
    dim: "the stars carry the classifier label ECL"
reproduce:
  command: "cd findings/code/gaia-dr4-sb2-tess-eclipses && python3 check.py cache && python3 pixels.py cache"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP), saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST)"
  files:
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/stars.json
      label: The five DR4 orbits, TESS sectors and TIC contamination ratios
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/coords.json
      label: TIC positions
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/pixels.py
      label: Difference images per sector and eclipse
    - path: findings/code/gaia-dr4-sb2-tess-eclipses/pixels.json
      label: Output of pixels.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits, ECL classification); MIT QLP (light curves)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "Gaia DR4; TESS QLP"
  release: "Gaia DR4; TESS QLP HLSP"
  usage_rules: "Public archives; acknowledge ESA Gaia/DPAC, TESS and QLP"
known_check:
  date: "2026-12-26"
  sources:
    - "VSX, Gaia DR3 variable classes (I/358/vclassre), ASAS-SN (II/366), ATLAS (J/AJ/156/241), ZTF (J/ApJS/249/18), SuperWASP false positives (J/MNRAS/488/4905)"
    - "TESS variable and eclipsing-binary catalogues: J/ApJS/268/4, J/ApJS/258/16, J/ApJS/276/57, J/A+A/652/A120, J/A+A/691/A242, J/ApJS/279/50"
    - "Gaia DR4 vari_summary"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
    - "arXiv and Zenodo searches on TYC and 2MASS names"
  result: "For the five stars, only Gaia DR4 vari_summary (the ECL class) lists them; no other source above lists them as eclipsing. The DR4 SB2 orbits and ECL labels are prior work and this entry claims neither. SIMBAD was unreachable on 2026-12-26, so it has not been checked for any of these stars; the checks listed here only partly substitute. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Five Gaia double-lined binaries eclipse in NASA's TESS data.

## Introduction

Gaia DR4 gives the orbits and ECL (eclipsing) class, but no eclipsing-binary solution. This entry adds ephemerides.

## Methods

Of 2154 DR4 ECL-class stars not found in VSX, 31 have an SB2 orbit and 17 match nothing in further variability catalogues. Ten show two eclipses in QLP data and have a usable orbit. Excluding two with Skydex entries, a triple and a Gao+ 2025 eclipser (TIC 323434013) leaves six. TIC 181958251 is held back: QLP leaves it too few in-eclipse points. `check.py` fits trapezoids to locally normalised QLP SAP_FLUX (detrending erases long eclipses). `pixels.py` makes difference images. DR3 uses the same source numbers.

## Results

Time: BTJD of the omega+nu = 90 deg conjunction for TIC 54772170 and 156063724, and 270 deg for the others. Phase: position of the other eclipse, TESS / DR4. TESS errors are formal lower limits.

| TIC | P (d) | time | phase | depths (%) | M sin^3 i (solar) |
|---|---|---|---|---|---|
| 54772170 | 4.95121 | 3792.0579 | 0.482 / 0.482 | 11.1, 10.1 | 1.47, 1.18 |
| 467005980 | 7.620545 | 3515.2451 | 0.500 / 0.504 | 14.2, 7.7 | 1.39, 1.24 |
| 156063724 | 7.579928 | 2077.8712 | 0.514 / 0.500 | 6.4, 5.7 | 1.10, 1.07 |
| 348961777 | 20.419380 | 3138.8327 | 0.514 / 0.514 | 18.5, 8.8 | 1.62, 1.54 |
| 432236734 | 4.798671 | 3792.6227 | 0.525 / 0.518 | 30.3, 28.8 | 1.05, 1.04 |

Mass errors are 0.01 to 0.08 solar masses. For TIC 54772170, 467005980 and 348961777, periods agree with DR4 within 1.9 sigma and times within 0.09 d. All 22 pixel checks (four of 37 sectors for TIC 348961777) show net flux loss on the target, centroid within 0.44 pixel.

## Discussion

Against DR4's formal errors, TIC 156063724 has a longer period (8.9 sigma) and times 0.36 to 0.48 d late, and TIC 432236734 a longer period (8.6 sigma) and times 0.06 to 0.10 d late. DR4 goodness of fit is 7 to 29 for these five and its errors are not inflated here, so these sigmas overstate the tension, perhaps several-fold. Mass errors likewise.

Spacing differs for TIC 156063724 and 432236734. DR4's omega errors are implausibly small for near-circular orbits, understating phase errors.

TIC 348961777 is not strictly periodic: between sectors 1 and 98 the secondary drifts from about 21 minutes late to 12 early and the primary from 8 early to 6 late. Opposite signs suit apsidal motion (untested), so its period error is too small. Depths also vary (15.6 to 19.4% and 7.5 to 9.5%), low in sectors 94 to 98. In sector 98 TESScut also gives a low secondary but a deep primary (18.2%); the cause is unresolved.

Sub-pixel blends remain possible (TIC contamination 0.001 to 0.031). TIC 54772170's DR4 OrbitalAlternative solution has the same period: no third body indicated.
