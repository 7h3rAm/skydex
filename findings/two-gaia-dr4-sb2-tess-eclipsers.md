---
id: two-gaia-dr4-sb2-tess-eclipsers
name: "TESS eclipses of two Gaia DR4 double-lined binaries"
short_description: "TESS shows two Gaia DR4 double-lined binaries eclipsing twice per orbit"
claim: "Confirmation: TESS shows two Gaia DR4 double-lined binaries dimming twice per orbit at the DR4 period: TIC 141819874, which Gaia DR4 classes ECL (an eclipsing candidate), and TIC 310162648, a new eclipsing-binary candidate that the catalogues checked do not list."
claim_type: confirmation
kind: eclipsing-binary
batch_count: 2
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/two-gaia-dr4-sb2-tess-eclipsers/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 206.160777
  dec_deg: 54.180885
identifiers:
  - "Gaia DR3 1561057441995578752"
  - "TIC 141819874"
  - "TYC 3851-00254-1"
  - "Gaia DR3 261951532852809856"
  - "TIC 310162648"
  - "TYC 3371-00253-1"
summary_rows:
  - label: TIC 141819874
    value: "P 4.42676 d, depths 7.5 and 7.5%"
    dim: "DR4 ECL class; DR4 also has a 249 d astrometric orbit"
  - label: TIC 310162648
    value: "P 7.66761 d, depths 1.7 and 1.7%"
    dim: "no DR4 variability label"
  - label: Minimum masses
    value: "0.93+0.74 and 1.29+1.28 solar masses"
    dim: "M sin^3 i from DR4 velocities; the first pair is unreliable"
reproduce:
  command: "cd findings/code/two-gaia-dr4-sb2-tess-eclipsers && python3 check.py cache && python3 pixels.py cache"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP), saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST)"
  files:
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/stars.json
      label: DR4 orbits, class and G magnitude, TESS sectors and TIC contamination ratios
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/coords.json
      label: TIC positions
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/pixels.py
      label: Difference images per eclipse
    - path: findings/code/two-gaia-dr4-sb2-tess-eclipsers/pixels.json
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
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches; arXiv and Zenodo searches on the TYC names"
  result: "Gaia DR4 vari_summary classes TIC 141819874 as ECL, with no eclipsing-binary solution; no other source above lists it as eclipsing. No source above lists TIC 310162648 as variable or eclipsing. The DR4 SB2 orbits, the astrometric orbit and the ECL label are prior work and this entry claims none of them. SIMBAD was unreachable on 2026-12-26, so neither star has been checked there; the checks listed here only partly substitute. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Two Gaia double-lined binaries eclipse in NASA's TESS data.

## Introduction

Gaia DR4 gives both stars a double-lined orbit but no eclipsing-binary solution. This entry adds TESS eclipse ephemerides.

## Methods

Both stars come from a box least squares search of QLP light curves near the DR4 SB2 period. `check.py` fits a trapezoid to each eclipse of the locally normalised QLP SAP_FLUX, then refits depth and time sector by sector. `pixels.py` makes difference images for the last sector of each star. DR3 uses the same source numbers.

## Results

Time is the BTJD of the fitted reference eclipse (`t_first_btjd`, near the middle of the data). Phase is the position of the other eclipse.

| TIC | G | P (d) | time | phase TESS / DR4 | depths (%) | duration (h) |
|---|---|---|---|---|---|---|
| 141819874 | 10.65 | 4.42676 +/- 0.00002 | 1953.237 | 0.500 / 0.506 +/- 0.014 | 7.5, 7.5 | 3.0 |
| 310162648 | 11.57 | 7.66761 +/- 0.00001 | 2931.973 | 0.498 / 0.500 +/- 0.008 | 1.7, 1.7 | 3.8 |

- Periods agree with DR4 within 1.3 sigma, and eclipse times within 0.08 d of the DR4 conjunctions.
- TIC 141819874: 17 eclipses of each kind in sectors 16, 22, 23 and 49.
- TIC 310162648: sectors 19, 59 and 73. Only eclipses with data on both sides are fitted (3 of one kind, 9 of the other); the rest lack good data on both sides. Its six sector times agree with one period within 2.5 sigma.
- Difference images put all four eclipses within 0.25 pixel of the target.

## Discussion

**TIC 141819874 is probably a triple.** DR4 also gives it an astrometric orbit of 249.4 d (significance 81). Its SB2 fit ignores that orbit and is poor (goodness of fit 24), so the minimum masses 0.93 and 0.74 solar masses are unreliable. The equal eclipse depths suggest two similar stars, which does not fit that mass ratio.

Its eclipse times also move: between sectors they span 7 minutes, with errors of 0.1 to 0.2 minutes (`results.json`), so one constant period does not fit them. The period uncertainty above is a rough figure, that spread divided by the roughly 200 cycles covered, and the reference time is uncertain by about 0.005 d. The formal errors in `results.json` are far too small for this star. The spacing between the two eclipses also changes, by up to 2.5 minutes, which a light-travel delay alone cannot do. A tug from the third body, starspots or underestimated errors could cause this; none is modelled.

TIC 310162648 has equal minimum masses and equal depths. Its second eclipse sits at phase 0.498. DR4's velocities (e = 0.002 +/- 0.013) do not fix that phase better than about 0.008. Its shallow eclipses are probably grazing; no light-curve model fixes radii or inclination.

Limits: QLP's large aperture gives depths a few per cent deeper than its small one, and the 3x3 difference-image depths are shallower than QLP's. Blends inside one TESS pixel are not excluded (TIC contamination ratios 0.03 and 0.10). Exposure smearing is not modelled.
