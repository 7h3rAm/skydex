---
id: tic-81729154-roap-candidate
name: "TIC 81729154: an 18.8 minute pulsation and a roAp candidate"
short_description: "A G=10.5 star of A-type temperature pulsates every 18.8 minutes in two TESS sectors"
claim: "TIC 81729154, classed CP (chemically peculiar) by the Gaia DR4 variability classifier, shows a 76.767 cycles per day pulsation in two TESS sectors and is a roAp star candidate; no spectrum confirms chemical peculiarity."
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
    - "TESS QLP light curves, sectors 71 and 72 (MAST)"
    - "TESSCut pixel cutouts, sectors 71 and 72 (MAST)"
    - "Gaia DR3 sources and XP sampled spectra, Gaia DR4 classifier table (ESA)"
    - "LAMOST DR7 low-resolution catalogue (VizieR V/156)"
  files:
    - path: findings/code/tic-81729154-roap-candidate/check.py
      label: Sector fits, spectra, alias test, pixel and neighbour tests, delta-a, LAMOST record and figure
    - path: findings/code/tic-81729154-roap-candidate/results.json
      label: Output of check.py
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "MIT Quick-Look Pipeline (light curves); Gaia DPAC (XP spectra, CP classification); LAMOST (spectral class)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS; Gaia; LAMOST"
  release: "TESS sectors 71 and 72 (QLP); Gaia DR3 and DR4; LAMOST DR7"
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

This star flickers very slightly every 18.8 minutes. One colour measurement hints at unusual surface chemistry, as in rapidly oscillating Ap (roAp) stars. We have not inspected a spectrum for it.

## Introduction

roAp stars are magnetic, chemically peculiar A stars with pulsation periods of minutes. TIC 81729154 (G = 10.48, Gaia GSP-Phot Teff 7790 K) is classed CP and variable by Gaia DR4, without a frequency. That is a variability class, not a chemical measurement. LAMOST DR7 gives class A7V (g-band S/N 4, fibre offset 4 arcsec).

## Methods

We fit one sinusoid per sector to the QLP detrended flux (200 s cadence) and repeat it on raw aperture flux with a 1 day median filter. The two sector frequencies test for Nyquist reflection. A phase-locked TESSCut amplitude image locates the signal. For each Gaia star within 63 arcsec we compare its scatter between Gaia observations with the variation it would need to produce the diluted signal. From Gaia XP spectra we compute a synthetic delta-a index (5200 A depression) against 63 stars within 1 degree with G 10 to 12, similar colour and RUWE below 1.2.

## Results

The frequencies, 76.7675 and 76.7672 c/d, are the strongest peak in each sector's spectrum from 0.5 c/d to Nyquist. Raw flux agrees within errors. The difference, -0.0003 +/- 0.0022 c/d, fits a real sub-Nyquist frequency; a first-order reflection misses by at least 6 sigma (formal white-noise errors).

Within a window centred on the star, the pulsating light sits 1.9 and 1.0 arcsec from its catalogue position (21 arcsec pixels). Its offset from the total-light centroid is 1.8 arcsec (noise scatter 0.4) in sector 71, which is unexplained, and 3.3 (scatter 2.6) in sector 72. All 42 other Gaia stars within 63 arcsec vary too little to produce the signal, assuming they pulsate steadily and scaling by G-band brightness. Farther stars were not tested this way.

Delta-a is +33.9 mmag, 3.6 times the control scatter. Four published roAp stars (TIC 394860395, 429251527 and 275642037, arXiv 2312.04199; TIC 72392575, arXiv 2407.16453) read +8 to +24 mmag, only 0.9 to 2.5 sigma against the same controls, so the index often misses known roAp stars. Gaia also gives a model-dependent [M/H] +0.6.

## Discussion

Delta Scuti stars also reach 77 c/d, so frequency alone does not decide the class. A metal-rich or Am-type delta Scuti could raise delta-a without being an Ap star. An unresolved companion could supply the pulsation while the other star supplies the colour signal; RUWE 0.97 does not exclude one. The delta-a value is synthetic, uses low-resolution spectra and is not on the classical photometric system. The pixel test is not a sharp position measurement and cannot exclude a source hidden within a few arcsec. We did not inspect the LAMOST spectrum or test for rotation, and a 0.19 ppt peak at 1.04 c/d in sector 72, absent in sector 71, is unexplained. Sr, Cr or Eu enhancement in a good spectrum would settle the peculiarity.
