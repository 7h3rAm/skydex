---
id: two-more-gaia-dr4-sb2-tess-eclipsers
name: "TESS eclipses of two more Gaia DR4 double-lined binaries"
short_description: "Two more eclipsing-binary candidates among Gaia DR4 double-lined binaries, from TESS"
claim: "New eclipsing-binary candidates: TESS shows the Gaia DR4 double-lined binaries TIC 352400180 and TIC 33065877 dimming twice per orbit at the DR4 period; none of the catalogues checked lists either as eclipsing or variable."
claim_type: candidate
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
  figure: findings/assets/two-more-gaia-dr4-sb2-tess-eclipsers/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 301.123660
  dec_deg: -68.709911
identifiers:
  - "Gaia DR3 6423915381276810752"
  - "TIC 352400180"
  - "TYC 9307-01006-1"
  - "Gaia DR3 2910877118083564416"
  - "TIC 33065877"
  - "TYC 6499-01165-1"
  - "CD-27 2586"
  - "CPD-27 1009"
  - "SAO 170995"
summary_rows:
  - label: TIC 352400180
    value: "P 26.45530 d, depths 4.6 and 3.2%"
    dim: "agrees with DR4 within 0.6 sigma"
  - label: TIC 33065877
    value: "P 30.09202 d, depths 33 and 28%"
    dim: "long second eclipse; spacing residuals near 1 min may be systematic"
  - label: Minimum masses
    value: "1.09+1.09 and 1.14+1.01 solar masses"
    dim: "M sin^3 i from DR4; formal errors 0.02-0.03"
reproduce:
  command: "cd findings/code/two-more-gaia-dr4-sb2-tess-eclipsers && python3 check.py cache && python3 pixels.py cache"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP) and DR3 G magnitudes, saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST)"
  files:
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/stars.json
      label: DR4 orbits, TESS sectors and TIC contamination ratios
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/coords.json
      label: Positions of both stars
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/pixels.py
      label: Difference images per eclipse
    - path: findings/code/two-more-gaia-dr4-sb2-tess-eclipsers/pixels.json
      label: Output of pixels.py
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
    - "SIMBAD (object types and reference lists)"
    - "VSX, Gaia DR3 variable classes (I/358/vclassre), ASAS-SN (II/366), ATLAS (J/AJ/156/241), ZTF (J/ApJS/249/18), SuperWASP false positives (J/MNRAS/488/4905)"
    - "TESS variable and eclipsing-binary catalogues: J/ApJS/268/4, J/ApJS/258/16, J/ApJS/276/57, J/A+A/652/A120, J/A+A/691/A242, J/ApJS/279/50"
    - "Gaia DR4 vari_summary"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches; the same literature services and Skydex on the TYC names and on CD-27 2586, CPD-27 1009 and SAO 170995 (from a position match to CD, CPD and SAO; no HD match in IV/25)"
  result: "No source above lists either star as variable or eclipsing. The DR4 orbits and the DR3 SB2 orbit of TIC 33065877 are prior work and this entry claims none of them. ATLAS and ZTF do not reach the declination of TIC 352400180, so their silence says nothing about it. SIMBAD lists TYC 9307-1006-1 (TIC 352400180) as a star with 3 references, all RAVE data releases, and CD-27 2586 (TIC 33065877) as a spectroscopic binary with 3 references (two stellar-diameter catalogues and a Gaia DR3 multiplicity paper), with no variable type for either. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Two Gaia double-lined binaries eclipse in NASA's TESS data.

## Introduction

Gaia DR4 gives each a double-lined orbit, no eclipsing-binary solution. G magnitudes: 11.52 and 9.77.

## Methods

A box search near the DR4 period found them (code not included). `check.py` fits trapezoids to QLP SAP_FLUX (KSPSAP keys hold the DET columns in later sectors). DR3 and DR4 source numbers agree. TIC contamination ratios: 0.048 and 0.0087.

## Results

Time is BTJD; phase locates the other eclipse.

| TIC | P (d) | time | phase TESS / DR4 | depths (%) | duration (h) | eclipses |
|---|---|---|---|---|---|---|
| 352400180 | 26.45530 +/- 0.00006 | 4109.405 | 0.2835 / 0.284 +/- 0.005 | 4.6, 3.2 | 7.9, 8.0 | 8+7 |
| 33065877 | 30.09202 +/- 0.00003 | 3656.944 | 0.4152 / 0.416 +/- 0.004 | 33, 28 | 5.8, 19.3 | 3+3 |

- Period errors: range of sector times over cycles spanned, rounded up.
- DR4 differences: periods 0.6 and 2.1 sigma, times at most 0.2 and 2.2 sigma (TIC 352400180 first). For TIC 33065877 these two are one discrepancy: carried back to the DR4 epoch, the conjunction times agree to 0.02 d.
- Sectors fitted: 13, 27, 67, 94, 101 to 104; 32, 33, 87. Sector 6 has a 28% second eclipse of TIC 33065877, with too little baseline to fit.
- M sin^3 i (solar masses): 1.09+1.09 and 1.14+1.01; a sin i 48 and 53 solar radii.
- DR4's astrometric solution for TIC 33065877 gives inclination 92.5 +/- 3.5 deg, consistent with eclipses.
- Difference images put each eclipse within 0.17 pixel of the target (sector 98: 0.28).

## Discussion

Depths rise from the SML to the SAP to the LAG aperture of QLP, by about 10% of the depth on TIC 33065877; the SAP first depth of TIC 352400180 ranges from 4.2 to 5.1% across sectors. Sector times scatter by several times their formal errors.

**TIC 352400180.** The eclipse spacing is 4.3 and 3.0 minutes longer than the model in sectors 27 and 103, and 2.7 minutes shorter in sector 104; cause unknown. The small detrended aperture reads low in sectors 101 to 104 and high in sector 94.

**TIC 33065877.** The eclipse spacing differs from the model by +1.0, +0.6 and -1.0 minutes in sectors 32, 33 and 87; apsidal motion, a third body or systematics could cause this. The large aperture loses the second eclipse in sector 32. Sector 98 is left out of the fit: its default QLP light curve gives a second eclipse of 20% against 28 to 29% elsewhere, but pixel photometry gives 27% against 28% in sectors 33 and 87, so the light-curve reduction is the likely cause.

DR4 formal errors (masses 0.02 to 0.03) ignore correlations and goodness of fit (4.4 and 7.8; 23 good velocities of 33 for TIC 33065877).

Limits: sub-pixel blends are not excluded; no light-curve model; the joint fit weights all cadences equally, so formal errors are lower limits.
