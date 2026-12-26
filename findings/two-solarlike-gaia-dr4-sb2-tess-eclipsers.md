---
id: two-solarlike-gaia-dr4-sb2-tess-eclipsers
name: "TESS eclipses of two Gaia DR4 binaries classed as solar-like variables"
short_description: "TESS shows two Gaia DR4 double-lined binaries, classed SOLARLIKE, eclipsing"
claim: "New eclipsing-binary candidates: TESS shows TIC 229608810 and TIC 22863205, double-lined binaries that Gaia DR4 classes SOLARLIKE (not eclipsing), dimming twice per orbit at the DR4 period."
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
  figure: findings/assets/two-solarlike-gaia-dr4-sb2-tess-eclipsers/eclipses.webp
  figure_caption: "Both eclipses of each star in TESS QLP light curves, folded on the TESS period; one row per star."
  crosshair: false
coords:
  ra_deg: 274.471316
  dec_deg: 75.130620
identifiers:
  - "Gaia DR3 2268820189260319360"
  - "TIC 229608810"
  - "TYC 4570-01722-1"
  - "Gaia DR3 5589373858091282176"
  - "TIC 22863205"
  - "TYC 7115-01791-1"
summary_rows:
  - label: TIC 229608810
    value: "P 7.085212 d, depths 2.7 and 2.6%"
    dim: "period agrees with DR4 within 0.2 sigma"
  - label: TIC 22863205
    value: "P 5.558043 d, depths 2.4 and 2.4%"
    dim: "period agrees with DR4 within 0.1 sigma"
  - label: Minimum masses
    value: "1.30+1.24 and 0.96+0.93 solar masses"
    dim: "M sin^3 i from DR4; poor orbit fits, so the formal errors are probably too small"
reproduce:
  command: "cd findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers && python3 check.py cache && python3 pixels.py cache && python3 neighbours.py"
  data_inputs:
    - "Gaia DR4 nss_two_body_orbit (ESA TAP) and DR3 G magnitudes, saved in stars.json"
    - "TESS QLP light curves and TESScut image cutouts (MAST)"
  files:
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/check.py
      label: Fits both eclipses and compares period, spacing, times and masses with DR4
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/stars.json
      label: DR4 orbits, G magnitudes, TESS sectors and TIC contamination ratios
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/coords.json
      label: Positions of both stars
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/results.json
      label: Output of check.py, with per-sector depths and timing
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/neighbours.py
      label: Gaia neighbour query
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/neighbours.json
      label: Output of neighbours.py
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/pixels.py
      label: Difference images per eclipse
    - path: findings/code/two-solarlike-gaia-dr4-sb2-tess-eclipsers/pixels.json
      label: Output of pixels.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits, SOLARLIKE classification); MIT QLP (light curves)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "Gaia DR4; TESS QLP"
  release: "Gaia DR4; TESS QLP HLSP"
  usage_rules: "Public archives; acknowledge ESA Gaia/DPAC, TESS and QLP"
known_check:
  date: "2026-12-26"
  sources:
    - "SIMBAD (object types and reference lists)"
    - "Gaia DR3 nss_two_body_orbit"
    - "VSX, Gaia DR3 variable classes (I/358/vclassre), ASAS-SN (II/366), ATLAS (J/AJ/156/241), ZTF (J/ApJS/249/18), SuperWASP false positives (J/MNRAS/488/4905)"
    - "TESS variable and eclipsing-binary catalogues: J/ApJS/268/4, J/ApJS/258/16, J/ApJS/276/57, J/A+A/652/A120, J/A+A/691/A242, J/ApJS/279/50"
    - "Gaia DR4 vari_summary"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
  result: "Gaia DR4 vari_summary classes both stars SOLARLIKE, a variability class that says nothing about eclipses; that label, the DR4 SB2 orbits and the DR3 SB2 orbit of TIC 22863205 (2.5394 d) are prior work and this entry claims none of them. No other source above lists either star as variable or eclipsing. SIMBAD lists TYC 4570-01722-1 (TIC 229608810) as a star with no references and TYC 7115-01791-1 (TIC 22863205) as a spectroscopic binary with 3 references (Gaia DR3 multiplicity, red-clump calibration and open clusters), with no variable type for either. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Two Gaia double-lined binaries, listed by Gaia as spotted-star type variables, also eclipse in NASA's TESS data.

## Introduction

Gaia DR4 gives each a double-lined orbit and the variability class SOLARLIKE, with no eclipsing-binary solution (`stars.json`, dr4_vari_summary). Gaia DR3 also had an SB2 orbit for TIC 22863205, at 2.5394 d; TESS agrees with the 5.558 d of DR4, not with DR3. DR3 lists no orbit for TIC 229608810. G magnitudes: 11.25 and 11.10.

## Methods

A box search found them (code not included). `check.py` fits trapezoids to QLP SAP_FLUX (KSPSAP keys hold the DET columns in later sectors). DR3 and DR4 source numbers agree.

## Results

Time is BTJD; phase locates the other eclipse.

| TIC | P (d) | time | phase TESS / DR4 | depths (%) | duration (h) | eclipses |
|---|---|---|---|---|---|---|
| 229608810 | 7.085212 +/- 0.000013 | 3355.681 | 0.5000 / 0.5005 +/- 0.0044 | 2.7, 2.6 | 3.9, 3.9 | 131+127 |
| 22863205 | 5.558043 +/- 0.000002 | 3669.401 | 0.5000 / 0.502 +/- 0.010 | 2.4, 2.4 | 2.2, 2.3 | 23+23 |

- Period errors: range of sector times over cycles spanned, rounded up.
- DR4 differences: periods 0.1 and below 0.1 sigma; conjunction times within 0.25 of the DR4 error.
- All QLP sectors served (74 to 79 as version 2 files): 41 (14 to 86) and 5 (33, 34, 61, 87, 88); both eclipses appear in each.
- M sin^3 i (solar masses): 1.30+1.24 and 0.96+0.93; a sin i 21 and 16 solar radii.
- Difference images (one sector per star) put each eclipse within 0.27 pixel of the target. `neighbours.json` lists no other Gaia star to G 16 within 45 arcsec of TIC 229608810. TIC 22863205 has four: G 15.3 and 15.4 at about 20 arcsec (too faint), 12.3 at 31 arcsec and 14.7 at 41 arcsec; only the difference images reject the last two.

## Discussion

Both orbits are circular within errors. Matched to the DR4 conjunctions, the slightly deeper eclipse of TIC 229608810 has its more massive star in front; for TIC 22863205 the deeper one has it behind. The first case needs the lighter star to give more light per unit area, or unequal radii with limb darkening; neither is modelled.

TIC contamination ratios are 0.29 (TIC 22863205) and 0.015; QLP's correction is not checked. Both DR4 orbits fit poorly (goodness of fit 18.2 for TIC 22863205 and 4.3, where a good fit is near 0), so formal mass errors are probably too small.

Depths rise by up to 10% from small to large QLP aperture, even without a listed neighbour (TIC 229608810). In its sector 26 both small and large apertures give 0.9% and 2% for the two eclipses, unlike SAP. In sector 80 both of its eclipses come about 3 minutes late, unexplained.

The strongest argument against a blend is that period, phase and times match each star's own SB2 orbit.

No light-curve model; sub-pixel blends are not excluded.
