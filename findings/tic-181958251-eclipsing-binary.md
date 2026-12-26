---
id: tic-181958251-eclipsing-binary
name: "TYC 4984-292-1: eclipses in a Gaia DR4 double-lined binary"
short_description: "TESS shows a Gaia DR4 double-lined binary eclipsing twice every 4.05 d"
claim: "Confirmation: TESS shows TIC 181958251, which Gaia DR4 classes ECL (a training-set star, not a new candidate), dimming twice every 4.045826 d (formal +/- 0.000023), the period of its DR4 double-lined orbit; DR4 velocities give M sin^3 i near 0.99 and 0.91 solar masses (formal +/- 0.05, possibly biased)."
claim_type: confirmation
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/tic-181958251-eclipsing-binary/eclipses.webp
  figure_caption: "Both eclipses in TESS sector 51 pixel photometry, folded on the TESS period."
  crosshair: false
coords:
  ra_deg: 218.157125
  dec_deg: -0.793115
identifiers:
  - "TYC 4984-292-1"
  - "BD-00 2837"
  - "TIC 181958251"
  - "Gaia DR3 3652999431915754112"
  - "Gaia DR4 3652999431915754112"
summary_rows:
  - label: Eclipse period
    value: "4.045826 d (formal +/- 0.000023)"
    dim: "Gaia DR4: 4.04588 +/- 0.00013 d"
  - label: Depths
    value: "9.4 and 8.1 per cent"
    dim: "3x3 pixel aperture; one sector, three usable eclipses of each kind"
  - label: Minimum masses
    value: "0.99 and 0.91 solar masses"
    dim: "M sin^3 i from DR4 velocities; formal +/- 0.05, DR4 goodness of fit 33; no light-curve model"
reproduce:
  command: "cd findings/code/tic-181958251-eclipsing-binary && python3 check.py cache && python3 pixels.py cache"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP), saved in stars.json"
    - "TESScut image cutout, sector 51 (MAST)"
  files:
    - path: findings/code/tic-181958251-eclipsing-binary/check.py
      label: Aperture photometry, eclipse fit and comparison with DR4
    - path: findings/code/tic-181958251-eclipsing-binary/stars.json
      label: The DR4 orbit
    - path: findings/code/tic-181958251-eclipsing-binary/coords.json
      label: Position used for the cutout
    - path: findings/code/tic-181958251-eclipsing-binary/results.json
      label: Output of check.py, for 3x3 and 5x5 apertures
    - path: findings/code/tic-181958251-eclipsing-binary/pixels.py
      label: Difference image for each eclipse
    - path: findings/code/tic-181958251-eclipsing-binary/pixels.json
      label: Output of pixels.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbit, ECL classification)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "Gaia DR4; TESS full-frame images"
  release: "Gaia DR4; TESS sector 51"
  usage_rules: "Public archives; acknowledge ESA Gaia/DPAC and TESS"
known_check:
  date: "2026-12-26"
  sources:
    - "VSX, Gaia DR3 variable classes (I/358/vclassre), ASAS-SN (II/366), ATLAS (J/AJ/156/241), ZTF (J/ApJS/249/18), SuperWASP false positives (J/MNRAS/488/4905)"
    - "TESS variable and eclipsing-binary catalogues: J/ApJS/268/4, J/ApJS/258/16, J/ApJS/276/57, J/A+A/652/A120, J/A+A/691/A242, J/ApJS/279/50"
    - "Gaia DR4 vari_summary"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
    - "By position on the CfA VizieR mirror, 10 arcsec: the Gaia DR3 cross-match of known variables used for training (J/A+A/674/A22), ASAS-3, SB9, GCVS and NSV"
    - "Web search for the TYC and TIC names"
    - "SIMBAD (object type and reference list)"
  result: "Gaia DR4 vari_summary lists the star (classifier label ECL; it also flags it in the DR4 rotation-modulation and short-timescale variability tables). The Skydex entry gaia-dr4-sb2-tess-eclipses, by the same author, names it only as held back for lack of usable light-curve points and claims no eclipses for it. No other source above lists it as eclipsing. The DR4 SB2 orbit and ECL label are prior work and this entry claims neither. The star was in the DR4 classifier's training set; the source of that training label was not found, including in the DR3 training cross-match, so an earlier classification may exist that these searches missed. SIMBAD lists it as BD-00 2837, object type star, with no variable type; its 2 references are stellar-diameter catalogues. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

A Gaia double-lined binary eclipses twice per orbit in NASA's TESS images.

## Introduction

Gaia DR4 gives this star (G 10.39, TIC radius 1.34 solar radii and Teff 5976 K, both from the combined light of two stars) a double-lined orbit and the variability class ECL (probability 0.98; the star was in the classifier's training set, so this is not an independent test). It has no DR4 eclipsing-binary table entry and no DR3 orbit. This entry adds a TESS eclipse ephemeris.

## Methods

The MIT QLP light curve has few usable points in eclipse under its quality flags, so `check.py` sums a 3x3 pixel aperture of the TESScut cutout of sector 51, the only sector listed for this position, subtracting each frame's sky level (20th percentile). It fits a trapezoid to each eclipse after dividing by a line fitted on both sides. A 5x5 aperture is the control. `pixels.py` builds difference images from the frames next to each eclipse.

## Results

- Period 4.045826 d (formal error 0.000023; eclipse-to-eclipse scatter suggests about twice that), -0.4 sigma from DR4.
- The deeper eclipse, with fitted reference time BTJD 2705.24363 (itself in a data gap), is at omega + nu = 90 deg on the DR4 orbit (primary behind); the other is at phase 0.5001.
- Depths 9.4 and 8.1 per cent (5x5: 9.3 and 8.0), each 3.0 h. Of the predicted eclipses in the sector, three of each have unflagged frames; the others have none (`results.json`, frame_counts).
- The six eclipses agree: depths 9.3 to 9.5 and 8.0 to 8.1 per cent, times within 0.4 min.
- TESS minus DR4 conjunction times: -0.07 and +0.03 d (DR4 uncertainty near 0.065 d).
- Difference images peak on the star; their centroids lie within 0.03 pixel of its direct image. Their depths (8.6 and 7.4) are lower, mostly because their in-eclipse window includes part of ingress and egress.

## Discussion

DR4 puts the second eclipse at phase 0.475 +/- 0.014 because it finds e = 0.040 +/- 0.023. TESS finds 0.500, 1.8 formal sigma away, so e cos(omega) is near zero and the orbit may be circular.

The DR4 goodness of fit is 33, far from a good fit, so its formal errors, including those on the masses, are probably too small. Line blending, activity or a third body could cause this; none is tested here. Blending of the two line sets would bias the velocity amplitudes and masses low.

The masses are minimum masses. With a sin i = 13.2 solar radii, eclipses need cos i below (R1 + R2)/a; if R1 + R2 is at most 2.7 solar radii (assumed, twice the TIC radius, a generous bound), true masses are at most about 6 per cent higher. Radii and inclination need a light-curve model.

Limits: one TESS sector; TESS errors are formal lower limits; a blend within the same pixel is not excluded (TIC contamination ratio 0.005).
