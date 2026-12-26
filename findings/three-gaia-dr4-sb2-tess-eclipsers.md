---
id: three-gaia-dr4-sb2-tess-eclipsers
name: "TESS eclipses of three Gaia DR4 double-lined binaries"
short_description: "Three new eclipsing-binary candidates among Gaia DR4 double-lined binaries, from TESS"
claim: "New eclipsing-binary candidates: TESS shows the Gaia DR4 double-lined binaries TIC 317250623, TIC 168995190 and TIC 344169276 dimming twice per orbit at the DR4 period; none of the catalogues checked lists them as eclipsing or variable."
claim_type: candidate
kind: eclipsing-binary
batch_count: 3
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/three-gaia-dr4-sb2-tess-eclipsers/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 122.992758
  dec_deg: -84.232323
identifiers:
  - "Gaia DR3 5193353340543454848"
  - "TIC 317250623"
  - "TYC 9506-00410-1"
  - "Gaia DR3 2072016404009186048"
  - "TIC 168995190"
  - "TYC 2681-00457-1"
  - "Gaia DR3 6413990570849818752"
  - "TIC 344169276"
  - "TYC 9458-02333-1"
summary_rows:
  - label: TIC 317250623
    value: "P 19.605 d, depths 9.7 and 2.0%"
    dim: "eclipse times shift by minutes; probably a triple"
  - label: TIC 168995190
    value: "P 13.8691 d, depths uncertain (11 to 29%)"
    dim: "bright pair 55 arcsec away; poor DR4 orbit fit"
  - label: TIC 344169276
    value: "P 10.8413 d, depths 5.5 and 4.7%"
    dim: "second eclipse at phase 0.555"
  - label: Minimum masses
    value: "0.98+0.90, 1.59+1.48, 1.37+1.33 solar masses"
    dim: "M sin^3 i from DR4; formal errors 0.02-0.06; the first two fits are poor"
reproduce:
  command: "cd findings/code/three-gaia-dr4-sb2-tess-eclipsers && python3 check.py cache && python3 pixels.py cache && python3 ripple.py cache"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP), saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST)"
  files:
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/stars.json
      label: DR4 orbits and G magnitude, TESS sectors and TIC contamination ratios
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/coords.json
      label: TIC positions of all three stars
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/pixels.py
      label: Difference images per eclipse
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/pixels.json
      label: Output of pixels.py
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/ripple.py
      label: Locates the 5.7 h ripple seen around TIC 168995190
    - path: findings/code/three-gaia-dr4-sb2-tess-eclipsers/ripple.json
      label: Output of ripple.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits); MIT QLP (light curves)"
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
  result: "No source above lists any of the three as variable or eclipsing. The DR4 SB2 orbits, the DR3 SB2 orbit of TIC 317250623 and the DR4 astrometric orbit are prior work and this entry claims none of them. SIMBAD was unreachable on 2026-12-26, so no star has been checked there; the checks listed here only partly substitute. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Three Gaia double-lined binaries eclipse in NASA's TESS data.

## Introduction

Gaia DR4 gives each a double-lined orbit, no eclipsing-binary solution.

## Methods

A box least squares search near the DR4 period found them (not in the code here). `check.py` fits trapezoids to QLP SAP_FLUX, overall and by sector (its KSPSAP keys hold the DET columns in later sectors). DR3 source numbers equal DR4's.

## Results

Time is BTJD; phase locates the other eclipse.

| TIC | G | P (d) | time | phase TESS / DR4 | depths (%) | duration (h) |
|---|---|---|---|---|---|---|
| 317250623 | 9.4 | 19.6052 +/- 0.0003 | 2040.628 | 0.594 / 0.589 +/- 0.005 | 9.7, 2.0 | 5.7, 4.9 |
| 168995190 | 10.5 | 13.86906 +/- 0.00004 | 2774.469 | 0.494 / 0.499 +/- 0.009 | 28.6, 23.8 (unreliable) | 14.3, 13.2 |
| 344169276 | 11.6 | 10.84126 +/- 0.00002 | 3149.642 | 0.555 / 0.556 +/- 0.005 | 5.5, 4.7 | 8.0, 8.0 |

- Period errors of 317250623 and 344169276: sector timing range over cycles spanned (formal ones are smaller).
- Periods agree with DR4 within 1.5 sigma, eclipse times within 1.7 sigma (0.21 d).
- Sectors: 11-13, 27, 38; 14, 41, 54, 55; 13, 39, 66, 67, 93, 94.
- Eclipses with data on both sides: 6+5, 6+8, 12+13.
- Difference images put eclipses within 0.25 pixel of the target; one 5-frame image gives 0.58, but sector 27 gives 0.09.

## Discussion

**TIC 317250623 is probably a triple.** DR4 also gives an 1815 d astrometric orbit. Between sectors the first eclipse moves by up to 10 minutes and the second by up to 16, and the spacing between the two eclipses changes by 26 minutes (errors under 1 minute). Light-travel delay cannot change the spacing; a changing orbit could. Nothing is modelled. The SB2 fit ignores the third body (goodness of fit 11), so its masses are less secure.

**TIC 168995190** sits 55 arcsec from two 8.5 mag stars (TIC contamination ratio 2.3). A 1% ripple of 5.74 h is strongest on those bright pixels and nearly absent on the target, while the eclipse light is lost at the target. Its depths are unreliable. The table gives QLP's default aperture (SAP_FLUX). The large-aperture fit fails in sector 41 (6.6% and 0.0%). In sector 55 the small and large apertures give 13 to 16%, about half the table values. Difference images give 13 and 11%, diluted by neighbour light. Its DR4 SB2 fit is also poor (goodness of fit 20.5; 25 good of 28 velocity points), so treat the masses 1.59 and 1.48 solar masses with caution.

**TIC 344169276:** depths differ between apertures in sectors 93 and 94. In sector 94 the small aperture gives 1.8% and 1.5%, the large one 5.6% and 5.0%. Cause unknown. The sector 94 difference images (4.7% and 4.3%, on target) support the larger values.

Limits: sub-pixel blends are not excluded; no light-curve model or smearing correction.
