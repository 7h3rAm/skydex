---
parent: tyc-5808-328-1-gaia-dr4-865nm-transient
id: dr3-uncertainty-and-dr4-controls
title: Gaia DR3 shows elevated flux uncertainty near 865.68 nm in TYC 5808-328-1
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-13
summary: The six highest interior DR3 flux uncertainties fall at 865.66–865.71 nm. Both DR4 peaks stand out against 250 same-scan comparisons. The releases share observations, so the origin of the two peaks remains open.
images:
  figure: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/assets/dr3-uncertainty-and-dr4-controls/spectra.webp
  figure_caption: The upper panel shows DR3 flux uncertainty relative to its interior median. The lower panels show the two DR4 visit spectra with their published errors. Shading marks the nine DR3 bins tested in the stellar rest frame.
evidence:
  - label: DR3 uncertainty at 865.68 nm
    value: 1.57 times the interior median across nine bins
  - label: Other DR3 stars reaching that ratio
    value: 0 of 1,220 in the same window and 19 of 1,220 anywhere in the interior
  - label: DR4 visits within three minutes
    value: 250 comparison visits to 236 stars, including 65 visits on the same CCD row
  - label: Search for another event
    value: No convincing third peak in 30 other clean visits or 10 lower-quality visits
reproduce:
  command: uv run findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/reproduce.py
  data_inputs: ESA Gaia DR3 RVS mean spectra, DR4 Golden Sample RVS epochs, DR4 mean spectra, epoch velocities, transit descriptions and NIST ASD transition data
  files:
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/README.md
      label: Methods, assumptions and guide to the results
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/reproduce.py
      label: Reproduce the analysis, tests and figure with Python 3.12
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/events.csv
      label: Event spectra and rest-frame wavelengths shown in the figure
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/dr3.json
      label: DR3 comparison counts and wavelength ranks
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/dr3_controls.csv
      label: DR3 fixed-window and sliding-window measurements
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/summary.json
      label: Scan comparisons and exploratory CCD dispersion estimates
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/scan_controls.csv
      label: Individual scores, timing offsets and CCD rows
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/comparison_stars.csv
      label: DR4 dispersion controls at the same rest wavelength
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/line_tests.csv
      label: Predicted and fitted companion strengths
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/line_recovery.csv
      label: Recovery of simulated companion lines
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/followup.json
      label: Repeat search, added signals and field controls
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/recurrence.csv
      label: Scores in the other clean visits
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/results/frames.csv
      label: Wavelength fits in two reference frames
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/archive.py
      label: Gaia data retrieval and CCD verification
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/previous_release.py
      label: DR3 window tests
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/scan.py
      label: Contemporaneous stars in the same field of view
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/scatter.py
      label: Within-visit dispersion estimate
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/alignment.py
      label: Sensitivity to interpolation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/followup.py
      label: Recurrence and field comparisons
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/transitions.csv
      label: Selected atomic data and NIST references
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/build_lines.py
      label: Optional refresh of the NIST data
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/exclusions.py
      label: Companion line fits and sensitivity tests
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/recovery.py
      label: Paired line injections
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/frame.py
      label: Wavelength stability tests
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/figure.py
      label: Figure generation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/test_followup.py
      label: Tests for the DR3 and DR4 controls
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/test_exclusions.py
      label: Tests for wavelength and line fits
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/dr3-uncertainty-and-dr4-controls/test_scatter.py
      label: Tests for detector scatter and resampling
---

## What the two releases show

The two peaks reported by Cameron Buccellato are visible in the public DR4 spectra of Gaia source `6840450861648293504`. At 865.575 nm on the barycentric grid, the normalized flux was **1.249 ± 0.068** on 14 November 2016 and **1.352 ± 0.088** on 31 December 2016.

In DR3, the striking feature is in the **uncertainty of the mean spectrum**. Its six highest interior errors all lie between 865.66 and 865.71 nm in the stellar rest frame. The mean error across 865.64–865.72 nm is 1.57 times the interior median. Among 1,220 other usable stars in the same file, none reached that ratio there. Nineteen reached it somewhere when the nine-bin window moved across the spectrum.

The [DR3 error](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_spectroscopic_tables/ssec_dm_rvs_mean_spectrum.html) depends on both the scatter and the number of contributing detector readings. The DR3 observing period includes both event dates. The earlier result weakens an explanation unique to DR4 processing. It supplies **no independent third detection**. These comparisons use a known wavelength and cannot establish a survey-wide false-alarm rate.

## What the controls narrow down

- **A widespread disturbance during either scan looks less likely.** At 865.590 nm barycentric the two target fits scored 4.90 and 5.27. The highest comparison scores were 2.62 and 2.61. The score is the fitted line height divided by its nominal error. The 250 comparison visits come from one archive file, within three minutes in the same field of view, including 65 on the corresponding detector row.
- **No convincing third event emerged.** Adding a simulated line at the known wavelength to one clean visit at a time cleared a nominal score of 4 in 22 of 30 trials for a 25% peak and 30 of 30 for a 35% peak. This tests sensitivity in the released data with noise and masks held fixed.
- **The detector evidence is inconclusive.** After subtracting estimated variation between visits, the residual sum of squares near the line was 28–31% above the median of 51 continuum windows, depending on interpolation. Two of 18 comparison stars reached at least the target's relative excess in the linear fit. This exploratory estimate combines all 42 visits and cannot identify which CCD recorded either peak.

## What remains open

The missing companion lines weigh against the tested optically thin S I and N III models. Each pair shares an upper level. The neutral neon test depends more strongly on excitation. At 10,000 K, a simple thermal model for Ne I 865.676 nm predicts a companion at 849.769 nm with a height of 39% of the continuum. The two-visit fit gives 3.7 ± 4.5%. These lines have different upper levels, so selective excitation remains possible. The [NIST transition data](https://physics.nist.gov/PhysRefData/ASD/lines_form.html) and fitted strengths accompany this analysis.

The most informative next measurement is the flux and uncertainty on RVS1, RVS2 and RVS3 separately for transits `61549020668122675` and `64137114522928796`. The [released averages](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html) leave both localized detector events and incoming light possible. A sufficiently short flash could also appear on a single CCD.

Data from ESA’s Gaia mission, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and the NIST Atomic Spectra Database.
