---
id: tic-360528858-roap-candidate
name: "HD 304690: a 13 minute pulsation (or a shorter alias) and a roAp candidate"
short_description: "A G=10.5 star listed as possibly metallic-lined pulsates every 13 minutes, or faster, in TESS data"
claim: "HD 304690 (TIC 360528858), listed as a doubtful Am star and classed CP (chemically peculiar) by the Gaia DR4 variability classifier, shows a TESS pulsation at 111.25 cycles per day (or a higher reflected frequency such as 320.75) and is a roAp star candidate; we know of no spectrum confirming Ap peculiarity."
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
  figure: findings/assets/tic-360528858-roap-candidate/fold.png
  figure_caption: "TESS QLP amplitude spectra (left) and light curves folded on each sector's frequency (right), binned means with standard errors."
  crosshair: false
coords:
  ra_deg: 142.54395
  dec_deg: -61.30197
identifiers:
  - "HD 304690"
  - "TIC 360528858"
  - "Gaia DR3 5299090143987041664"
  - "2MASS J09301056-6118074"
summary_rows:
  - label: Frequency
    value: "111.25 c/d or a reflection"
    dim: "period 12.9 min, or 4.5 min or less if reflected; TESS sectors 64, 89 and 90"
  - label: Semi-amplitude
    value: "0.15 to 0.23 ppt"
    dim: "as observed; smearing lowers it 1.1 times at 111.25 c/d and 3.2 times at 320.75; formal amplitude S/N 7.0, 11.4 and 7.6"
  - label: Gaia XP delta-a
    value: "+30.4 mmag"
    dim: "4.9 sigma of the control scatter; higher than all 40 control stars"
  - label: Prior listing
    value: "Am, doubtful (III/260)"
    dim: "no spectrum seen by us"
reproduce:
  command: "cd findings/code/tic-360528858-roap-candidate && python3 check.py --cache cache --out results.json --figure ../../assets/tic-360528858-roap-candidate/fold.png"
  data_inputs:
    - "TESS QLP light curves, sectors 9, 10, 36, 37, 64, 89 and 90 (MAST)"
    - "TESSCut pixel cutouts, sectors 64, 89 and 90 (MAST)"
    - "Gaia DR3 sources and XP sampled spectra, Gaia DR4 classifier table (ESA)"
    - "Renson et al. Ap and Am catalogue (VizieR III/260)"
  files:
    - path: findings/code/tic-360528858-roap-candidate/check.py
      label: Sector fits, alias test, longer-cadence fits, pixel localisation, neighbour test, delta-a, catalogue record and figure
    - path: findings/code/tic-360528858-roap-candidate/results.json
      label: Output of check.py
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "MIT Quick-Look Pipeline (light curves); Gaia DPAC (XP spectra, CP classification)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 9, 10, 36, 37, 64, 89 and 90 (QLP); Gaia DR3 and DR4"
  usage_rules: "Public archives; acknowledge TESS, QLP and ESA Gaia/DPAC"
known_check:
  date: "2026-12-25"
  sources:
    - "VSX, ASAS-SN, ATLAS, ZTF, TESS periodic-variable and eclipsing-binary catalogues"
    - "Gaia DR3 and DR4 variability tables"
    - "Ap and Am catalogue III/260"
    - "arXiv and OpenAlex searches, including the HD number; Zenodo and ExoFOP exact-identifier searches"
    - "SIMBAD record of HD 304690 and the titles of its 7 references"
    - "Skydex findings and pull requests"
  result: "No pulsation frequency or roAp listing found. III/260 lists the star with spectral type 'A -' (Am) with its doubtful-nature flag, and SIMBAD gives spectral type Am. Gaia DR4 classes it CP (probability 0.97) without a period. By title, the 7 references SIMBAD links are catalogues of stellar diameters, open clusters, Am stars and positions and two Strömgren photometry surveys; none is a pulsation study. We did not read their full text or search ADS full text."
reported_to: "not yet"
---

## Plain-language summary

This star flickers every 13 minutes, or possibly every 4.5 minutes or less; the data favour 13 but do not settle it. Ordinary pulsating A stars are rarely that fast.

## Introduction

roAp stars are magnetic peculiar A stars pulsating in minutes. HD 304690 (G = 10.5) is in the III/260 catalogue with spectral type 'A -' (the dash marks an Am star, a different, usually non-magnetic kind of peculiar star), flagged '?' as doubtful and detected by Strömgren photometry, not classical spectroscopy (note 'C: Str.'). SIMBAD gives Am. We claim only the pulsation and candidacy. We found it searching Gaia DR4 CP and ACV stars.

## Methods

We fit one sinusoid per sector to QLP flux (detrended, and raw with a 1 day median filter), including 600 s and 1800 s sectors. A pixel-integrated Gaussian PSF is fitted to the signal in TESSCut images of the three sectors. We compare the Gaia scatter of each star within 63 arcsec with what would produce the signal. From Gaia XP spectra we compute a synthetic delta-a index (5200 A depression) against 40 stars within 1 degree with G 10 to 12, similar colour and RUWE below 1.2.

## Results

Sectors 64, 89 and 90 give 111.247, 111.253 and 111.261 c/d, each the strongest detrended-flux peak from 0.5 c/d to 216 c/d. One sector cannot separate reflections (320.75, 543.25 c/d and up), but the sampling rate differs between sectors, so only the right choice stays constant: chi2 (2 dof) is 13.6 for 111.25, 40.7 for 320.75, 26.4 for 543.25 and 79 or more for the next two (raw flux 8.4, 28.5, 14.5 and 47 or more). This favours 111.25, but no choice fits within the formal errors. Near the known frequency, the 600 s sectors 36 and 37 show the signal weakly (formal S/N 3.6 and 3.8, not independent detections); the 1800 s sectors do not (2.1 and 2.8). A weaker peak near 113.33 c/d (not localised) recurs in all three.

The best PSF position is within 2 arcsec of the star (95 per cent region to 4.5 arcsec; 21 arcsec pixels). Assuming steady pulsation and G-band scaling, all but three neighbours vary too little to produce the signal; those three lie 41 to 57 arcsec away, outside that region.

Delta-a is +30.4 mmag, 4.9 times the control scatter.

## Discussion

Delta Scuti pulsation, possible in Am stars, rarely reaches 111 c/d, but frequency alone does not establish roAp. An unresolved pulsating companion within a few arcsec is not excluded (RUWE 0.85). Delta-a is synthetic, not on the classical system and untested on known Am or Ap stars. We computed it for three scan leads with XP spectra (+33.9, +30.4 and +11.3 mmag) and wrote up the two high values, so treat it as optimistic. We saw no spectrum and did not test for rotation (peaks near 1.29 c/d in two sectors are unexplained). A spectrum and faster-cadence photometry would settle this.
