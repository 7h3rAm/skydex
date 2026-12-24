---
id: tic-81729154-roap-candidate
name: "TIC 81729154: an 18.8 minute pulsation in a chemically peculiar star candidate"
short_description: "A bright A-type star that Gaia flags as chemically peculiar pulsates every 18.8 minutes in two TESS sectors"
claim: "TIC 81729154, classed CP (chemically peculiar) by the Gaia DR4 variability classifier, shows a 76.767 cycles per day pulsation in two TESS sectors and is a roAp star candidate; no spectrum confirms it."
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
    dim: "period 18.8 min; TESS sectors 71 and 72"
  - label: Semi-amplitude
    value: "0.27 and 0.23 ppt"
    dim: "amplitude S/N 16.7 and 13.8"
  - label: Gaia XP delta-a
    value: "+33.9 mmag"
    dim: "3.6 sigma; higher than all 63 control stars"
  - label: Spectrum
    value: "none examined"
    dim: "no spectral type found; roAp status not confirmed"
reproduce:
  command: "cd findings/code/tic-81729154-roap-candidate && python3 check.py --cache cache --out results.json --figure ../../assets/tic-81729154-roap-candidate/fold.png"
  data_inputs:
    - "TESS QLP light curves, sectors 71 and 72 (MAST)"
    - "TESSCut pixel cutouts, sectors 71 and 72 (MAST)"
    - "Gaia DR3 XP sampled spectra and Gaia DR4 classifier table (ESA)"
  files:
    - path: findings/code/tic-81729154-roap-candidate/check.py
      label: Sector fits, spectra, alias test, pixel test, delta-a and figure
    - path: findings/code/tic-81729154-roap-candidate/results.json
      label: Output of check.py
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "MIT Quick-Look Pipeline (light curves); Gaia DPAC (XP spectra, CP classification)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 71 and 72 (QLP); Gaia DR3 and DR4"
  usage_rules: "Public archives; acknowledge TESS, QLP and ESA Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources:
    - "VSX, ASAS-SN, ATLAS, ZTF, TESS periodic-variable and eclipsing-binary catalogues"
    - "VizieR position search, with 100 journal catalogues queried by name"
    - "Gaia DR3 and DR4 variability tables"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
    - "SIMBAD"
    - "Skydex findings and pull requests"
  result: "No pulsation frequency or roAp listing found. Gaia DR4 classes the star CP (probability 0.95) without a period. The TESS OBAF catalogue (J/A+A/691/A242) lists it as a target. The VizieR reply to the all-catalogue search was cut short, so journal catalogues outside the 100 were not checked. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

This fairly bright, hot-white star flickers very slightly every 18.8 minutes. Its colours suggest unusual surface chemistry, which is what rapidly oscillating Ap (roAp) stars have.

## Introduction

roAp stars are magnetic, chemically peculiar A stars with pulsation periods of minutes. Gaia DR4 classes TIC 81729154 as CP and variable but gives no frequency.

## Methods

We fit one sinusoid per sector to the QLP detrended flux (200 s cadence) and repeat it on raw aperture flux with a 1 day median filter. We compare the two sector frequencies to test for reflection about the Nyquist frequency. A phase-locked amplitude image locates the signal in the pixels. From Gaia XP spectra we compute a synthetic delta-a index (5200 A depression) against 63 stars within 1 degree with similar colour.

## Results

The frequencies are 76.7675 and 76.7672 c/d, the strongest peak in each sector's spectrum from 0.5 c/d to Nyquist. Raw flux gives the same values. The difference, -0.0003 +/- 0.0022 c/d, fits a real sub-Nyquist frequency; a first-order reflection misses by at least 6 sigma (formal errors). The pulsating light sits 1.8 and 3.3 arcsec from the total-light centroid, under a quarter of a 21 arcsec pixel.

Delta-a is +33.9 mmag (3.6 sigma). Four published roAp stars measured the same way read +8 to +24 mmag. Gaia gives Teff 7790 K and [M/H] +0.6, both model-dependent.

## Discussion

Delta Scuti stars also reach 77 c/d, so frequency alone does not decide the class. The delta-a value is synthetic, from low-resolution spectra, and does not measure a magnetic field. The pixel test cannot separate a neighbour within a few arcsec. We did not test for rotation: QLP detrending suppresses slow signals, and a 0.19 ppt peak at 1.04 c/d in sector 72, absent in sector 71, is unexplained. A spectrum showing Sr, Cr or Eu enhancement would settle the peculiarity.
