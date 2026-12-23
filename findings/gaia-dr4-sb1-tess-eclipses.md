---
id: gaia-dr4-sb1-tess-eclipses
name: "TESS eclipses of one Gaia DR4 single-lined spectroscopic binary (TIC 48755017)"
short_description: "TESS sees a Gaia DR4 spectroscopic binary eclipse at the times its orbit predicts"
claim: "TESS independently confirms that Gaia DR4 ECL candidate TIC 48755017 eclipses: a TESS-only search finds its period, which matches the DR4 spectroscopic orbit."
claim_type: confirmation
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Light curves
moving: false
discoverer: "Ankur Tyagi (@7h3rAm)"
discovered_date: "2026-12-23"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-sb1-tess-eclipses/fold_gallery.webp
  figure_caption: "TESS fold of TIC 48755017 at the DR4 period, with each eclipse enlarged on its own depth scale. Dashed lines: DR4 conjunctions."
  crosshair: false
coords:
  ra_deg: 100.433682
  dec_deg: -20.227350
identifiers:
  - "Gaia DR3 2927196619424959744"
  - "TIC 48755017"
  - "Gaia DR4 2927196619424959744"
summary_rows:
  - label: Stars in this entry
    value: "1"
    dim: "of 96 of the 109 inputs that pass every cut; the others have earlier listings"
  - label: TESS-only period
    value: "5.751175 d"
    dim: "DR4 spectroscopic period 5.751259 +/- 0.000095 d"
  - label: Primary eclipse signal position
    value: "1.4 to 3.0 arcsec from the star"
    dim: "TESS difference images; pixels are 21 arcsec"
  - label: DR4 eclipsing-binary solution
    value: "none"
    dim: "the star carries the classifier label ECL"
reproduce:
  command: "cd findings/code/gaia-dr4-sb1-tess-eclipses && python3 sb1_eclipses.py stars.csv --out out --cache cache && python3 sb1_eclipses.py parent.csv --out parent --cache cache && python3 figure.py out/catalog.csv --cache cache --out ../../assets/gaia-dr4-sb1-tess-eclipses/fold_gallery.webp && python3 null.py parent/catalog.csv && python3 check_star.py --cache cache --catalog out/catalog.csv --out check_star.json"
  data_inputs:
    - "Gaia DR3 gaia_source; Gaia DR4 gaia_source, nss_two_body_orbit, vari_classifier_result, vari_eclipsing_binary (ESA TAP)"
    - "TESS QLP light curves (MAST HLSP), TESScut sector list and pixel cutouts"
    - "Gaia DR3 gaia_source within 45 arcsec (bright stars within 60 arcsec) and Gaia DR4 G and RUWE for those sources (ESA TAP)"
  files:
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/sb1_eclipses.py
      label: Orbit query, light-curve fold, timing test, event count, width cut and random-phase control
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/figure.py
      label: Draws the figure from the catalogue
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/stars.csv
      label: The 109 input stars
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/parent.csv
      label: The screened parent sample
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/parent_catalog.csv
      label: The same measurements for every parent star
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/null.py
      label: Expected accidental passes over the parent sample
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/catalog.csv
      label: One row per input star with every measured value and the accepted flag
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/prior_art.csv
      label: Which earlier source lists each passing star (compiled from catalogue searches, not written by the command)
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/control.json
      label: Counts for the input stars
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/check_star.py
      label: TESS-only period search, difference-image centroid and Gaia neighbours for the claimed star
    - path: findings/code/gaia-dr4-sb1-tess-eclipses/check_star.json
      label: Output of check_star.py
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits, ECL classification); MIT QLP (light curves)"
  found_by: "Ankur Tyagi (@7h3rAm)"
data:
  survey: "Gaia DR4; TESS QLP"
  release: "Gaia DR4; TESS QLP HLSP"
  usage_rules: "Public archives; acknowledge ESA Gaia/DPAC, TESS and QLP"
known_check:
  date: "2026-12-23"
  sources:
    - "VSX (11 arcsec)"
    - "VizieR: Prsa et al. 2022 and IJspeert et al. 2021 and 2024 TESS EB catalogues, ASAS-SN, ATLAS, Kostov et al. 2025 tables 1-4, Gaia DR3 eclipsing binaries, Kruse et al. 2019 and Barros et al. 2016 K2, Kepler EBs, ZTF"
    - "Eclipses by Appointment (systems.csv), OEJV 2026-0284, Wallner 2026, ASTRA-EXO"
    - "Zenodo DR3 and DR4 eclipse-candidate records (including those of S. Dmitriev), file contents matched by TIC and Gaia id"
    - "Skydex findings/ on main and all pull requests"
    - "arXiv, OpenAlex, Zenodo and ExoFOP exact-identifier searches"
    - "Web search by TIC"
    - "VizieR journal tables (J/*), 12 journal prefixes and J/other, 10 arcsec; Schanche et al. 2019 SuperWASP false positives (J/MNRAS/488/4905)"
  result: "None of these lists TIC 48755017 as eclipsing. The other 95 inputs that pass the same cuts are not claimed; each has a firm or tentative listing in at least one of these sources. Gaia DR4 labels this star ECL with a supervised classifier and publishes its SB1 orbit; Gaia DR3 already published an SB1 orbit for it (VizieR I/357, P 5.751 d). Prior work on this star includes the DR3 SB1 orbit, the DR4 SB1 orbit, the DR4 ECL label, two automated TESS variable candidates near the position with no class or period (J/A+A/704/A317) and a TESS compact-companion search with score 0 (J/MNRAS/522/29) and a Zenodo table of synchronized binaries (record 25397634) listing a TESS rotation period of 6.61 d against the 5.75 d orbit. This entry claims none of them. SIMBAD was unreachable on 2026-12-23 (no response from the CfA mirror, HTTP 404 from Strasbourg), so it has not been checked for this star; the checks listed here only partly substitute. ADS full text was not searched."
reported_to: "not yet"
---

## Plain-language summary

Gaia saw a star's velocity swing every 5.75 days, with one star in the spectra. NASA's TESS sees it dim twice per orbit, as predicted.

## Introduction

Gaia DR4 gives it a single-lined (SB1) orbit and an ECL (eclipsing) label, but no eclipsing solution.

## Methods

The 109 inputs come from an earlier screen, outside this code, of DR4 ECL-class stars (probability at least 0.8, G<13) not found in VSX or a smaller first catalogue set, where earlier TESS folds showed two DR4-timed dips. QLP light curves are folded at the DR4 period. A star passes when the dip spacing matches the DR4 eccentricity and periastron argument (3 sigma plus 0.01), both match the DR4 conjunction phases (tolerance: 3 times the phase drift from the period error at the data epoch, at least 0.03, binding here), each dip is seen twice at SNR 3, the second dip is at least 1.5 times any other, both are narrower than 0.18, there is no DR4 eclipsing solution and fewer than half of random orbit phases pass, given the observed dip spacing. 96 of the 109 pass. The other 95 each have an earlier listing (firm or tentative, tagged in prior_art.csv). The unlisted TIC 48755017 is therefore more likely than the others to be a false positive.

## Results

G=11.45, DR4 period 5.751259 +/- 0.000095 d (DR3: 5.75099 d), e=0.0108 +/- 0.0080. Depths 20.6% and 2.5%, widths 0.020 and 0.024, offsets from DR4 phases 0.003 and 0.004, events 11/11 and 11/11 (both in sectors 6, 7, 33; no sector 87 QLP file).

Checks without any Gaia orbit value (check_star.py):

- A 0.5 to 30 d search finds 5.751175 d, primary eclipse at BJD 2458469.0091.
- The flux lost in primary eclipse is centred 1.4 to 3.0 arcsec from the star (secondary untested).
- The brightest other Gaia DR3 source with a G magnitude within 45 arcsec (G=16.06, 1.4% of the target's G flux) cannot make a 20.6% dip. One source 14.5 arcsec away has no DR3 G magnitude (DR4 G=20.48), and a G=10.52 star lies 57 arcsec away; the primary centroid argues against both. A closer companion is not excluded (RUWE: DR3 1.76, DR4 1.06).

## Discussion

With e consistent with zero, dip spacing adds little; the narrow widths carry the eclipse claim. Timing preselected the inputs, so their pass rate is not evidence. The control screens 349 stars, inputs included, without a timing cut; 321 could be folded. 168 pass, including 72 outside the inputs, neither claimed nor re-checked for novelty. 7 of 175 stars passing the other cuts miss the DR4 phases, suggesting about 1.3 accidental passes in 168 (30 if all were unrelated). The model-dependent estimate, mostly from one star, ignores a real eclipse paired with a systematic second dip. For this star 11% of random orbit phases pass, given the observed dip spacing. Limits: white-noise depth errors, no minimum event fraction, a noise floor against flux 1 and weak sinusoids can pass the width cut.
