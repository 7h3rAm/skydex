---
id: tic-253929998-eclipsing-binary
name: "HD 213728: a 1.15 day eclipsing binary hidden in a bright B star"
short_description: "Two eclipses per 1.147 days in six TESS sectors; the bright B star is too undistorted to share that orbit"
claim: "Candidate: the light of HD 213728 (TIC 253929998, classed CP by Gaia DR4) contains an eclipsing binary with a period of 1.14747 d, probably a fainter pair unresolved from the bright B star."
claim_type: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-24"
viewer: figure
images:
  figure: findings/assets/tic-253929998-eclipsing-binary/eclipses.png
  figure_caption: "TESS flux of six sectors. Top: folded on the period, slow variation removed. Bottom: the primary eclipse, one line per sector."
  crosshair: false
coords:
  ra_deg: 338.521791
  dec_deg: -32.142176
identifiers:
  - "HD 213728"
  - "HIP 111397"
  - "TIC 253929998"
  - "Gaia DR3 6601089375009046528"
summary_rows:
  - label: Period
    value: "1.14747 d"
    dim: "epoch BTJD 3155.554; mid-times leave up to 6 minutes"
  - label: Depths
    value: "0.60 and 0.20 per cent"
    dim: "secondary at phase 0.5"
  - label: Status
    value: "candidate"
    dim: "host of the eclipses not resolved"
reproduce:
  command: "cd findings/code/tic-253929998-eclipsing-binary && python3 check.py cache"
  data_inputs:
    - "TESScut 15x15 pixel full-frame cut-outs, sectors 1, 28, 68, 95, 96 and 106 (MAST)"
    - "TESS-SPOC light curve of TIC 253929998, sector 68 (MAST)"
    - "TESS Input Catalog temperature, parallax, radius and T magnitudes (VizieR IV/39/tic82)"
    - "Gaia DR3 sources within 63 arcsec (VizieR I/355/gaiadr3)"
    - "Gaia DR4 vari_classifier_result, vari_summary and nss_two_body_orbit (ESA archive; dr4.json)"
  files:
    - path: findings/code/tic-253929998-eclipsing-binary/check.py
      label: Light curves, ephemeris, depths, centroids, distortion test and figure
    - path: findings/code/tic-253929998-eclipsing-binary/results.json
      label: Output of check.py
    - path: findings/code/tic-253929998-eclipsing-binary/dr4.json
      label: Gaia DR4 rows for the star
credit:
  observed_by: "NASA TESS"
  measured_by: "TESS SPOC; TESScut (STScI)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS"
  release: "TESS sectors 1, 28, 68, 95, 96, 106"
  usage_rules: "Public archives; acknowledge TESS, MAST and CDS"
known_check:
  date: "2026-12-25"
  sources:
    - "VizieR at the position: VSX, GCVS, SB9, WDS, TESS eclipsing binary catalogue, IJspeert OBAF eclipsing binaries, Gaia DR3 non-single stars, Hipparcos variability"
    - "arXiv and Zenodo (HD 213728, TIC 253929998, HIP 111397); Skydex findings"
    - "Gaia DR4 vari_summary, vari_classifier_result and nss_two_body_orbit (ESA archive)"
    - "SIMBAD entry for HD 213728 and the titles of its 23 references"
    - "ADS full text: not searched"
  result: "No record of eclipses found in these. Gaia DR4 classes the star CP (0.94), with no eclipsing binary or other variability solution and no orbit. SIMBAD lists type B7III; none of its 23 reference titles concerns variability or eclipses. The papers and ADS full text were not read."
reported_to: "not yet"
---

## Plain-language summary

A bright blue star dims slightly twice every 27.5 hours, as eclipsing stars would. The bright star is too big and round to be one of them, so the pair is probably a fainter one hidden in its light.

## Introduction

HD 213728 is a V = 6.7 star of type B7III, classed CP (chemically peculiar) by Gaia DR4. A search of 1219 such stars with only full-frame TESS data found its dips.

## Methods

For six sectors we sum a 4x4 pixel aperture, subtract background and remove slow variation with a spline that ignores both eclipses. Eclipse times are fitted apart in each sector. Difference images locate the missing light. A fit outside eclipse measures orbital harmonics together with the 2.58 d variation.

## Results

Both eclipses, 0.60 and 0.20 per cent deep, appear in all six sectors (2018 to 2026). Primary times give P = 1.147471 +/- 0.000001 d, epoch BTJD 3155.554, but the sectors miss that line by -2.8 to +6.1 minutes, beyond errors of 0.2 to 0.8 minutes. The secondary follows half a cycle later, within 2 sigma of the primary in five sectors and 2.6 sigma in sector 96. It is 1.2 to 1.8 minutes late in sectors 95 to 106 (3.6 sigma together, white-noise errors), which we do not interpret.

The missing light lies within 5.4 arcsec in all six primary and five secondary difference images; the sector 1 secondary is too weak to place. The star likely saturates the central pixels, so nothing closer than a few arcsec is excluded. The brightest neighbour within 120 arcsec is 40.6 arcsec away and excluded by position.

The light also varies by about 0.7 per cent with a 2.58 d period, unrelated to the orbit.

## Discussion

The bright star's radius is about 5.1 Rsun (TIC: 5.3). For about 4 Msun and a companion of 0.1 to 0.6 of that, its Roche lobe is only 3.6 to 4.4 Rsun. Even at 2.7 Rsun such a companion would distort it by at least 0.5 per cent at half the orbital period; we measure 0.06 to 0.07 per cent. A much lighter object (under 0.01 of its mass) could fit and, lit by the B star, make a secondary. It would need about 0.4 Rsun, unlikely at that mass unless very young, and a once-per-orbit wave near 0.1 per cent, against 0.03 to 0.04 measured.

Harmonics in sectors 28 to 106 look like a diluted close binary. Sector 1 has a different phase, driven by its noisier second orbit, and the harmonic errors assume white noise. Magnetically trapped clouds can also give two dips per turn, but would not make eclipse times drift by minutes at fixed depth and spacing.

We read the signal as a fainter eclipsing binary, giving of order a tenth of the light, bound to the B star or behind it. High-resolution imaging or spectroscopy can test this. The pair's true depths and masses are unknown.
