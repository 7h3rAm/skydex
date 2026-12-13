---
parent: tyc-5808-328-1-gaia-dr4-865nm-transient
id: detector-scatter-and-population-controls
title: Detector scatter and population controls for the 865.68 nm transient in TYC 5808-328-1
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-13
summary: Seven of 30 other strong Gaia peaks showed at least as much relative scatter as TYC. A wider search of 4,852 stars found no comparable repeat at the candidate wavelength, but recovered only about 41% of simulated pairs at the tested strengths.
images:
  figure: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/assets/detector-scatter-and-population-controls/scatter.webp
  figure_caption: Each point shows the residual scatter at a different star’s own peak divided by its continuum baseline. The line marks TYC’s ratio. Diamonds mark the seven controls above it. Both TYC visits contribute to one measurement.
evidence:
  - label: Estimated residual scatter
    value: 1.2824 times the continuum baseline at 865.68 nm in the stellar rest frame
  - label: Other peaks reaching that ratio
    value: 7 of 30 overall, 3 of 12 in nonvariable stars with matching CCD flags, 1 of 8 after also restricting noise
  - label: Wider search
    value: 109,749 usable visits to 4,852 other stars across seven sky regions
  - label: Recovery of two simulated peaks
    value: About 41% at a score threshold of 4 and 29% at 5, assuming both peaks occurred during eligible visits
reproduce:
  command: uv run findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/reproduce.py
  data_inputs: Gaia DR4 RVS epoch and mean spectra, velocities, CCD flags, astrometry, onboard detections and NIST atomic transition probabilities. Append --full to repeat the archive reduction.
  files:
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/README.md
      label: Methods, sample selection and limitations
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/reproduce.py
      label: Verify the results and regenerate the figure, with optional archive reduction
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/blind_variance.csv
      label: Per-peak scatter ratios and coverage decisions
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/variance_comparison.csv
      label: Comparison counts across selections and alignments
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/population.json
      label: Sample sizes and repeat counts in each wavelength frame
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/frames_population.csv
      label: Frequency at the three centers and 40 offsets per frame
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/pair_recovery.csv
      label: Recovery of simulated pairs at different strengths
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/drift.csv
      label: Projected motion and nearest neighbors in both fields
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/neon_branches.csv
      label: Neutral neon transition rates and predicted energy ratios
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/screened_peaks.csv
      label: Whole-band excursions with scores and detector flags
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/strong.csv
      label: Strong fits at the three fixed wavelengths
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/other_leads.csv
      label: Best three fits for TYC and two comparison stars
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/geometry.csv
      label: Local fits to acquisition positions
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/projected.csv
      label: Catalog positions at acquisition
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/onboard.csv
      label: Same-row RVS detections
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/results/drift_neighbours.csv
      label: Individual neighbor projections at each detector
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/population_data.py
      label: Gaia downloads, checksums and spectrum selection
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/population.py
      label: Visit subtraction and line fitting
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/population_report.py
      label: Frame comparisons and pair recovery
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/control_variance.py
      label: Control-star selection and scatter comparisons
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/scatter.py
      label: Interpolation and variance decomposition
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/archive.py
      label: Gaia source, transit IDs and detector counts
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/archive_checks.py
      label: Public Gaia metadata queries
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/geometry.py
      label: Two-field projection and across-scan drift
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/neon.py
      label: Atomic branching calculation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/figure.py
      label: Figure generation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/detector-scatter-and-population-controls/test_controls.py
      label: Consistency tests
---

## How unusual is the detector scatter?

My [first follow-up](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient#followup-dr3-uncertainty-and-dr4-controls) compared stars at the same wavelength. Here I asked how much scatter other stars show **at their own strong peaks**, anywhere in Gaia’s RVS band.

I used the [mean-spectrum errors](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_mean_spectrum.html) to estimate total scatter and subtracted the variation between visit averages. In a five-bin window around 865.68 nm, the remainder was **28.2% above** the median of 51 continuum windows in TYC. This estimate combines all 42 visits. It cannot identify which detector supplied either peak.

I searched each visit for its strongest positive and negative features across the RVS band. I required an absolute fit score of at least 5, a close match to the line profile and quiet flanks. Across 13 files, 30 of 65 other positive peaks passed the additional coverage and baseline checks. **Seven of those 30** reached TYC’s relative scatter. Linear, cubic and nearest-bin alignment all gave that count. Three of 12 reached it among nonvariable stars with matching CCD flags, falling to one of eight with a further noise cut. These subsets overlap. With linear alignment, none of 16 eligible negative dips reached the ratio.

The comparison peaks have unknown causes. Their scatter makes TYC’s excess less distinctive. These counts cannot measure the chance of two peaks agreeing in wavelength or validate the discovery report’s 0.38% false-alarm estimate.

## Would another star have stood out?

I excluded the discovery file and screened 109,749 visits to 4,852 other stars. For each visit I subtracted the median of other visits and fit a narrow Gaussian plus a constant at each fixed wavelength. Throughout this analysis the score is the fitted height divided by its nominal error. Correlated pixels and reference noise limit its interpretation.

No other star scored at least 4 twice at any of three fixed centers. The eligible visit counts were 97,036 at 865.680 nm in the stellar frame, 97,253 at 865.590 nm in the barycentric frame and 96,540 at 865.660 nm in the spacecraft frame. For comparison, both TYC peaks cleared 5 in the first two frames. Only one cleared 4 at the fixed spacecraft wavelength.

Simulated peaks 23.6% and 36.0% above the continuum cleared 4 together in **about 41%** of trials, averaging equally across stars. This assumes perfect centering and two observed visits, with masks, errors and reference spectra held fixed. The wider search could miss many such pairs. Its overlap with the original survey is unknown.

## Two further checks

- **Nearby sources.** I projected both fields of view from acquisition to the three RVS detectors using Gaia astrometry and [onboard detections](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_auxiliary/ssec_dm_onboard_detection_rvs.html). No other catalog star brighter than G = 16 fell within 90″ along scan and 5″ across scan in either event. This approximate geometry leaves diffuse stray light open, including the December background problem [Varun Mathur reported](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient#followup-865nm-spikes-match-documented-rvs-artefacts).
- **Selective neon excitation.** If the line is optically thin, spontaneous Ne I emission at 865.676 nm, two decays from the same upper level should carry about **10.3% at 794.537 nm** and **8.6% at 826.835 nm** of its integrated energy, using [NIST transition rates](https://physics.nist.gov/PhysRefData/ASD/lines_form.html). Both are outside RVS coverage. A simultaneous spectrum could test this prediction even if the level populations are nonthermal.

The most useful next check remains the individual RVS1, RVS2 and RVS3 spectra for each transit reported by Cameron Buccellato, **61549020668122675** and **64137114522928796**. Agreement across several detectors in each visit would weaken an isolated particle-hit explanation. A very brief optical flash could also affect just one detector.

This analysis uses ESA Gaia data processed by the Gaia Data Processing and Analysis Consortium (DPAC).
