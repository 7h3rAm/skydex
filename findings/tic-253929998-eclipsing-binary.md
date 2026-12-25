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
  date: "2026-12-24"
  sources:
    - "VizieR at the position: VSX, GCVS, SB9, WDS, TESS eclipsing binary catalogue, IJspeert OBAF eclipsing binaries, Gaia DR3 non-single stars, Hipparcos variability"
    - "arXiv and Zenodo (HD 213728, TIC 253929998, HIP 111397); Skydex findings"
    - "Gaia DR4 vari_summary, vari_classifier_result and nss_two_body_orbit (ESA archive)"
    - "SIMBAD and ADS: not yet checked"
  result: "No record of eclipses found in these. Gaia DR4 classes the star CP (0.94), with no eclipsing binary or other variability solution and no orbit. SIMBAD, its references and ADS have not been read."
reported_to: "not yet"
---

## Plain-language summary

A bright blue star dims a little twice every 27.5 hours, the pattern of two stars passing in front of each other. The bright star is too big and too round to be one of them, so the pair is probably a fainter one hiding in its light.

## Introduction

HD 213728 is a V = 6.7 star, catalogued as spectral type B7 to B8, classed CP (chemically peculiar) by Gaia DR4. It turned up in a search of 1219 such stars with only full-frame TESS data for one-sided dips.

## Methods

For each of six sectors we sum a 4x4 pixel aperture, subtract the background from the faintest fifth of the cut-out and remove the slow variation with a cubic spline that ignores both eclipses. Primary and secondary mid-times are then fitted apart in each sector. Depths are the median within 0.15 h of mid-eclipse, after shifting each sector to its own primary time, against the median 1.7 to 2.5 h away. Difference images give the position of the missing light. A fit outside eclipse, with a quadratic for each unbroken stretch of data, measures the orbital harmonics together with the 2.58 d wave and its first harmonic.

## Results

Both eclipses are present in all six sectors, 2018 to 2026, 0.60 and 0.20 per cent deep. A straight line through the primary times gives P = 1.147471 +/- 0.000001 d and epoch BTJD 3155.554, but it leaves 3 minutes rms: the sectors miss the line by -2.8 to +6.1 minutes, well beyond their errors of 0.2 to 0.8 minutes. The secondary moves with the primary, half a cycle later: their difference is under 2 sigma in five sectors and 2.6 sigma in sector 96. A rotating eccentric orbit would move them in opposite directions. In sectors 95 to 106 the secondary is 1.2 to 1.8 minutes late relative to the primary in all three, 3.6 sigma together with white-noise errors; correlated noise could do this, and we do not interpret it. It fits the light travel time of a pair orbiting a third body, or a changing period; six points cannot choose. Sector 68 pipeline photometry gives the same eclipses.

The missing light lies within 5.4 arcsec of the star in all six primary and five secondary difference images, scattered in direction. In sector 1 the secondary is too weak to place (26.5 arcsec). The star likely saturates the central pixels, so these positions exclude listed neighbours and nothing closer than a few arcsec. In the TESS band the brightest neighbour within 120 arcsec, 40.6 arcsec away, gives 1.6 per cent of the light; it would need to dim by over a third to make the primary, and the position excludes it.

The light also varies by about 0.7 per cent with a period of 2.58 d, unrelated to the orbit.

## Discussion

The parallax and V magnitude give the bright star a radius of 5.1 Rsun (TIC: 5.3). Its Roche lobe at this period, for a mass of about 4 Msun and a companion of 0.1 to 0.6 of that, is only 3.6 to 4.4 Rsun: the star does not fit. If it were much smaller, 2.7 Rsun, a companion of 0.1 of its mass or more would still distort it by 0.5 per cent or more at half the orbital period. We measure 0.06 to 0.07 per cent. A companion light enough to avoid that (under about 0.01 of its mass) emits almost nothing of its own. It could still make a secondary if it were large and lit by the B star: hiding a 0.4 Rsun body at 7.5 Rsun can remove up to 0.3 per cent. But an object that light is not that large, unless very young, and its day side would add a once-per-orbit wave of the order of 0.1 per cent, against 0.03 to 0.04 measured. So the bright star is very unlikely to be in the pair.

The harmonics that remain have the sign of a diluted close binary (distortion and reflection) in sectors 28 to 106. Sector 1 as a whole has a different phase, but this comes from its second orbit, where the errors are about 18 times larger; its first orbit agrees with the other sectors. The harmonic errors assume white noise. Clouds trapped by a magnetic field can also make two dips per turn of a peculiar B star, but the turning of one star cannot make mid-times that drift back and forth by minutes while depth and spacing stay fixed.

We therefore read the signal as a fainter eclipsing binary supplying of order a tenth of the light, perhaps bound to the B star in a triple system, perhaps behind it. High-resolution imaging or spectroscopy, which should show a second set of moving lines, can test this. The pair's true depths and masses are unknown.
