---
id: tic-229071119-eclipsing-binary
name: "TYC 7515-662-1: eclipses in a Gaia DR4 double-lined binary"
short_description: "One TESS eclipse per 21.53 d orbit limits the tilt correction to Gaia's masses to about 3 per cent, for assumed radii"
claim: "Confirmation: TIC 229071119, classed ECL by Gaia DR4, eclipses every 21.52894 d in TESS, on the Gaia DR4 double-lined orbit; its stars have M sin^3 i of 1.11 and 1.07 solar masses (formal +/- 0.05)."
claim_type: confirmation
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Stellar masses
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/tic-229071119-eclipsing-binary/eclipses.png
  figure_caption: "TESS flux on the eclipse period. Top: the eclipse. Bottom: the other conjunction of the Gaia DR4 orbit, where none appears."
  crosshair: false
coords:
  ra_deg: 354.332438
  dec_deg: -31.950960
identifiers:
  - "TYC 7515-662-1"
  - "TIC 229071119"
  - "Gaia DR3 2325656762797819136"
summary_rows:
  - label: Eclipse period
    value: "21.528937 d"
    dim: "epoch BTJD 1369.3207; Gaia DR4: 21.5278 +/- 0.0012 d"
  - label: Depth
    value: "15 per cent"
    dim: "TESS pixel cutouts; one eclipse per orbit, 3.5 h long"
  - label: Masses
    value: "1.11 +/- 0.05 and 1.07 +/- 0.05 Msun (formal)"
    dim: "M sin^3 i from the DR4 orbit; true values about 3 per cent higher at most if R1 + R2 is 3 Rsun or less"
reproduce:
  command: "cd findings/code/tic-229071119-eclipsing-binary && python3 check.py cache"
  data_inputs:
    - "TESS QLP light curves, sectors 2, 29, 69 and 96 (MAST)"
    - "TESScut pixel cutouts, sectors 2, 69 and 96 (MAST)"
    - "Gaia DR4 nss_two_body_orbit (ESA archive; dr4.json)"
    - "Gaia DR3 nss_two_body_orbit (ESA archive; dr3.json)"
    - "TESS Input Catalog radius and contamination ratio (VizieR IV/39/tic82; tic.json)"
  files:
    - path: findings/code/tic-229071119-eclipsing-binary/check.py
      label: Eclipse fits, ephemeris, orbit comparison, masses and figure
    - path: findings/code/tic-229071119-eclipsing-binary/results.json
      label: Output of check.py
    - path: findings/code/tic-229071119-eclipsing-binary/dr4.json
      label: Gaia DR4 orbit rows
    - path: findings/code/tic-229071119-eclipsing-binary/dr3.json
      label: Gaia DR3 orbit row
    - path: findings/code/tic-229071119-eclipsing-binary/tic.json
      label: TESS Input Catalog row
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "MIT Quick-Look Pipeline; Gaia DPAC"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 2, 29, 69, 96; Gaia DR4"
  usage_rules: "Public archives; acknowledge TESS, MAST and Gaia DPAC"
known_check:
  date: "2026-12-26"
  sources:
    - "VizieR: VSX, ASAS-SN, ATLAS, ZTF, SuperWASP and the TESS eclipsing binary catalogues"
    - "Gaia DR3 and DR4 variability and non-single-star tables (ESA archive)"
    - "arXiv, OpenAlex and Zenodo by name and identifiers; ExoFOP; Skydex findings and pull requests"
    - "SIMBAD: unreachable on 2026-12-26, not read"
  result: "No published eclipse found. Gaia DR4 classes the star ECL, with no eclipsing binary solution, and marks it as part of that classifier's training set, so an earlier list that we did not find may call it eclipsing. Gaia DR3 gives a double-lined orbit of 3.106 d; TESS shows one eclipse in each of three 22 to 27 d sectors, not one every 3.1 d."
reported_to: "not yet"
---

## Plain-language summary

Two stars much like the Sun circle each other every 21.5 days, and once per orbit one passes in front of the other. So Gaia's measured speeds give the stars' masses, if the stars have ordinary sizes.

## Introduction

TYC 7515-662-1 (V about 10.5) has a Gaia DR4 combined astrometric and double-lined spectroscopic orbit, P = 21.5278 d and e = 0.498. DR4 also classes it as eclipsing, without an eclipsing solution. This entry adds the TESS eclipses.

## Methods

We flag dips below 3 per cent of the running median in QLP flux from four sectors and fit trapezoids. A line through the mid-times gives the ephemeris, compared with the DR4 conjunctions. Difference images from TESS pixel cutouts locate the dip. Mass errors combine the velocity amplitude and eccentricity errors, ignoring correlations.

## Results

Three eclipses (sectors 2, 69 and 96) fit P = 21.528937 +/- 0.000003 d (formal), epoch BTJD 1369.32066, 0.95 sigma from DR4. These times alone also allow 365.99/k d; the DR4 period selects k = 17. All 20 sector 29 frames at the predicted eclipse carry quality flags. Fits ignore exposure time.

The difference image is centred within 0.2 pixel of the star in each sector. Mid-eclipse depths in 3x3 pixels are 14.7, 15.0 and 15.0 per cent. QLP large apertures give 15.5 to 16.0 per cent; some smaller sector 96 apertures give as little as 8, unexplained. The TIC contamination ratio is 0.0002.

The eclipses fall within 0.001 orbit of the close conjunction, stars 0.50 semi-major axes apart. At the other, 1.50 apart, no 2 h bin within 0.75 d falls more than 0.04 per cent below the median in sectors 2, 29 and 69; sector 96 has little data there.

## Discussion

The orbit gives M sin^3 i = 1.114 +/- 0.049 and 1.066 +/- 0.047 Msun and a sin i = 42.2 Rsun. An eclipse needs |cot i| < (R1 + R2) / 21.2 Rsun. The parallax and V magnitude give M_V near 4.6 per star if equal, ignoring extinction, as for main-sequence stars a little above the Sun. The TIC radius of the combined light, 1.43 Rsun, implies a sum near 2.0 Rsun. For a sum of 3 Rsun or less, i exceeds 81.9 degrees and each mass is about 3.0 per cent at most above M sin^3 i. Gaia DR3 gave a double-lined orbit of 3.106 d for this star; TESS shows no eclipses at that spacing, and we take DR4 to supersede it.

The DR4 fit is not perfect: goodness of fit 4.8, 226 of 692 astrometric and 10 of 36 velocity points per star unused, and its own inclination is 93 +/- 19 degrees. Line blending could bias velocity amplitudes; the formal mass errors include neither that nor correlations.
