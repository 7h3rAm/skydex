---
id: tic-81729154-roap-candidate
name: "TIC 81729154: an 18.8 minute pulsation and a roAp candidate"
short_description: "A G=10.5 star of A-type temperature pulsates every 18.8 minutes in TESS data"
claim: "TIC 81729154, classed CP (chemically peculiar) by the Gaia DR4 variability classifier, shows a 76.767 cycles per day pulsation in TESS data and is a roAp star candidate; no spectrum confirms chemical peculiarity."
claim_type: candidate
kind: variable-star-candidate
uat:
  - Variable stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/tic-81729154-roap-candidate/fold.png
  figure_caption: "TESS QLP amplitude spectra (left) and light curves folded on each sector's frequency (right), binned means with standard errors."
  crosshair: false
coords:
  ra_deg: 92.669155
  dec_deg: 27.486048
identifiers:
  - "TIC 81729154"
  - "Gaia DR3 3436264279671339392"
  - "2MASS J06104059+2729099"
summary_rows:
  - label: Frequency
    value: "76.767 c/d"
    dim: "period 18.8 min; TESS sectors 71 and 72, reflected in 43 to 45"
  - label: Semi-amplitude
    value: "0.27 and 0.23 ppt"
    dim: "formal amplitude S/N 16.7 and 13.8"
  - label: Gaia XP delta-a
    value: "+33.9 mmag"
    dim: "3.6 sigma of the control scatter; higher than all 63 control stars"
  - label: Spectrum
    value: "A7V (LAMOST DR7)"
    dim: "g-band S/N 4; spectrum not inspected; roAp status not confirmed"
reproduce:
  command: "cd findings/code/tic-81729154-roap-candidate && python3 check.py --cache cache --out results.json --figure ../../assets/tic-81729154-roap-candidate/fold.png"
  data_inputs:
    - "TESS QLP light curves, sectors 43 to 45, 71 and 72 (MAST)"
    - "TESSCut pixel cutouts, sectors 71 and 72 (MAST)"
    - "Gaia DR3 sources and XP sampled spectra, Gaia DR4 classifier table (ESA)"
    - "LAMOST DR7 low-resolution catalogue (VizieR V/156)"
  files:
    - path: findings/code/tic-81729154-roap-candidate/check.py
      label: Sector fits, spectra, alias test, 600 s replication, empty-aperture test, pixel and neighbour tests, delta-a, LAMOST record and figure
    - path: findings/code/tic-81729154-roap-candidate/results.json
      label: Output of check.py
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "MIT Quick-Look Pipeline (light curves); Gaia DPAC (XP spectra, CP classification); LAMOST (spectral class)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS; Gaia; LAMOST"
  release: "TESS sectors 43 to 45, 71 and 72 (QLP); Gaia DR3 and DR4; LAMOST DR7"
  usage_rules: "Public archives; acknowledge TESS, QLP, ESA Gaia/DPAC and LAMOST"
known_check:
  date: "2026-12-23"
  sources:
    - "VSX, ASAS-SN, ATLAS, ZTF, TESS periodic-variable and eclipsing-binary catalogues"
    - "VizieR position search, with 100 journal catalogues queried by name"
    - "Gaia DR3 and DR4 variability tables"
    - "Ap, Am and LAMOST chemically peculiar star catalogues (III/260, J/A+A/640/A40, J/ApJS/242/13, J/ApJS/259/63) and LAMOST DR7 (V/156)"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
    - "SIMBAD"
    - "Skydex findings and pull requests"
  result: "No pulsation frequency or roAp listing found. Gaia DR4 classes the star CP (probability 0.95) without a period. LAMOST DR7 classes it A7V, and the four chemically peculiar star catalogues do not list it. The TESS OBAF catalogue (J/A+A/691/A242) lists it as a target. The VizieR reply to the all-catalogue search was cut short, so journal catalogues outside the 100 were not checked. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

This star flickers every 18.8 minutes. One colour measurement hints at unusual surface chemistry, as in rapidly oscillating Ap (roAp) stars.

## Introduction

roAp stars are magnetic, chemically peculiar A stars with pulsation periods of minutes. TIC 81729154 (G = 10.48, Gaia GSP-Phot Teff 7790 K) is classed CP and variable by Gaia DR4, without a frequency. That is not a chemical measurement. LAMOST DR7 gives class A7V (g-band S/N 4, fibre offset 4 arcsec). It is one lead from our fast-pulsation search of Gaia DR4 CP and ACV stars, written up because its delta-a is high, so treat that value as optimistic.

## Methods

We fit one sinusoid per sector to QLP detrended flux (200 s cadence), repeated on raw aperture flux with a 1 day median filter, and search the 600 s data of sectors 43 to 45. A phase-locked, background-subtracted TESSCut image locates the signal, and equal apertures away from the star test for an instrumental one. For each Gaia star within 63 arcsec we compare its scatter between Gaia observations with the variation needed to produce the diluted signal. From Gaia XP spectra we compute a synthetic delta-a index (5200 A depression) against 63 stars within 1 degree with G 10 to 12, similar colour and RUWE below 1.2.

## Results

Sectors 71 and 72 give 76.7675 and 76.7672 c/d, the strongest detrended-flux peak from 0.5 c/d to Nyquist. Raw flux agrees. For a stable frequency, a first-order Nyquist reflection misses the sector difference by at least 6 sigma (formal errors). At 600 s the signal lies above Nyquist: sectors 43 to 45 each have their strongest 20 to 72 c/d peak near its expected reflection (67.225 to 67.235 c/d), at 0.09 to 0.13 ppt. These sit 0.007 to 0.014 c/d above the prediction, 2 to 3 formal sigma each.

The pulsating light sits 1.7 and 1.0 arcsec from the star's position (21 arcsec pixels), measured in a window that biases it towards the star. Its offset from the total-light centroid is 3.2 arcsec (noise scatter 1.7) and 2.7 (scatter 2.8). The star's aperture reads 2.2 and 2.1 e/s; the largest of 70 apertures elsewhere reads 0.34 and 0.17. All 42 other Gaia stars within 63 arcsec vary too little to produce the signal, assuming steady pulsation and G-band scaling.

Delta-a is +33.9 mmag, 3.6 times the control scatter. Gaia's model [M/H] is +0.6.

## Discussion

Delta Scuti stars also reach 77 c/d, so frequency alone is not decisive. A metal-rich or Am-type delta Scuti could raise delta-a. An unresolved companion could supply the pulsation; RUWE 0.97 does not exclude one. The 2021 frequency offset suggests a change or unresolved close modes; either would weaken the Nyquist test. The delta-a value is synthetic and not on the classical system. The pixel test cannot exclude a source within a few arcsec. We did not inspect the LAMOST spectrum or test for rotation, and a 0.19 ppt peak at 1.04 c/d in sector 72, absent in sector 71, is unexplained. Sr, Cr or Eu enhancement in a spectrum would settle the peculiarity.
