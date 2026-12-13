---
parent: tyc-5808-328-1-gaia-dr4-865nm-transient
id: pair-selection-audit
title: How the match criteria change the chance of finding a pair like TYC 5808-328-1
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: 2026-12-13
summary: Direct counting confirms the earlier 3.11% shuffle result at 3.09%. A rule allowing stronger but wider pairs or weaker but closer ones gives about 10.3%. Including time in that ranking gives 4.73%. All three rates depend on how the search defines a match.
images:
  figure: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/assets/pair-selection-audit/pairs.webp
  figure_caption: Each dot is a possible pairing of two comparison peaks. Purple pairs meet both fixed thresholds. Green pairs also qualify when strength and wavelength agreement can trade off. The orange diamond marks TYC. The dots include peaks from different stars.
evidence:
  - label: Observed comparison pairs
    value: "246 stars with two selected peaks. Of 50 pairs passing the shape and score cuts, the closest was 401.45 pm apart. TYC measured 7.41 pm."
  - label: Fixed spectral criteria
    value: "1,970 of 15,442,903 possible pairings qualify. Chance of at least one match across 246 pairs is 3.09%."
  - label: Allowing a trade-off within the original 50 pm search window
    value: "6,858 possible pairings qualify. The survey chance is between 10.33% and 10.36%."
  - label: Timing sensitivity
    value: "21 of 246 observed intervals are as short as TYC’s or shorter. Ranking on time as well as strength and wavelength gives 4.73%."
reproduce:
  command: uv run findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/reproduce.py
  data_inputs: Gaia DR4 RVS target spectra and Craig Vander Galien’s event tables in PR 1050. The default check uses the files in this repository. The README describes the full target check and 400,000 fresh shuffles.
  files:
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/README.md
      label: Methods, assumptions and replication instructions
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/rates.csv
      label: Probability bounds for 16 selection rules and sensitivity checks
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/reproduce.py
      label: Count possible pairings and bound survey probabilities
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/target.py
      label: Independent fit and full target validation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/checks.py
      label: Exhaustive small examples and independent simulation
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/pair-selection-audit/figure.py
      label: Rebuild the figure
---

## Which pairs would have caught our attention?

[Craig Vander Galien’s audit](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient#followup-independent-check-significance) asked how often a survey would find two peaks on one star **at least as close in wavelength and at least as strong** as the pair Cameron Buccellato reported. I get **3.09%** by direct counting, consistent with Craig’s 3.11% from 50,000 shuffles.

I checked all 42 TYC visits against [Gaia’s original file](https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/region=B313/sector_001/RvsEpochSpectrumGoldenSample_B313_001_005.parquet). The two peaks pass the selection across the full band. My fixed-width fits put them 7.41 picometers apart, with a combined score of 7.61 at their common peak bin. I reused Craig’s [comparison tables](https://github.com/macrogrants/skydex/pull/1050). Of 246 actual same-star pairs, 50 pass the shape and strength tests. The closest of those 50 was 401.45 pm apart.

## What changes if a stronger pair could be farther apart?

The 5,558 comparison peaks can form 15,442,903 distinct pairs. Only **1,970** meet both TYC thresholds and pass the shape tests. For each hypothetical pair passing shape within the discovery report’s 50 pm window, I counted how many combinations would be at least as close and as strong as that pair. A smaller count means a rarer combination.

**6,858** pairs have a count of 1,970 or fewer. This includes very close pairs with a slightly weaker signal and stronger pairs separated by a little more. Under that rule the chance of finding at least one match rises to **about 10.3%**. Restricting the window to 25 pm gives 8.4%, and to 12.5 pm gives 6.4%. Keeping peaks within similar signal-to-noise groups during reassignment barely changes the 50 pm result.

## Does the 46.8-day gap change the picture?

I kept the [actual observation intervals](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_transit_description.html) of the 246 two-peak stars. Only 21 intervals were as short as TYC’s or shorter, including 15 under a day.

If we had specified all three thresholds in advance, requiring a match in those 21 intervals gives **0.27%**. We already knew the gap when choosing that test. I also let a shorter interval compensate for a less unusual spectral pair. I multiplied each pair’s spectral count by the number of observed intervals that short or shorter, then tested the resulting ranking across all 246 stars. This gives **4.73%**. I checked the calculations with 400,000 new shuffles.

These are exploratory ways to define a match. The narrow numerical bounds in the table apply only to the stated reassignment model. It breaks associations with stellar type, observing conditions and detector history. The original survey’s event list and 72 calibration examples remain unavailable here, so its 0.38% estimate remains a separate question.

**The peaks reproduce. Their cause is still open.** None of these rates gives the probability that either peak came from a particle. The useful physical check is still whether a single CCD dominates each visit or several detectors agree.

This analysis used ESA Gaia data processed by DPAC. OpenAI Codex assisted with the analysis, code and writing.
