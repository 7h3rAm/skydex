# Auditing the selection of the two 865.68 nm peaks

This is a conditional randomization analysis of Gaia DR4 6840450861648293504. It asks how often a search with a fixed number of possible repeats would produce at least one match if the measured peaks could be exchanged among visits. The observations have no confirmed particle labels.

## Reproduce

Run the following from this directory in a checkout of the Skydex repository. The adjacent [independent check](../independent-check-significance/README.md) supplies the small input tables. The default run verifies the hashes, fits the target and checks every row of [rates.csv](rates.csv). The simulations in the second command are a separate cross-check. The last command regenerates the rate table and figure.

```sh
uv run reproduce.py
uv run checks.py 400000
uv run reproduce.py --write
```

To check the complete target spectrum (about 300 MB), run the following in the same directory. The file can also be obtained from the [Gaia Golden Sample](https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/). The original file used here has SHA-256 e9c7fbc84be4faac0480d8deaa89cd440cf66e092109d5545e172248917bd2a8.

```sh
file=RvsEpochSpectrumGoldenSample_B313_001_005.parquet
curl -fL "https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/data/region=B313/sector_001/$file" -o "$file"
uv run reproduce.py --parquet "$file"
```

## Data and target

[Cameron Buccellato’s report](../../../../code/tyc-5808-328-1-gaia-dr4-865nm-transient/full_paper.md) describes the original search. [Craig Vander Galien’s follow-up](https://github.com/macrogrants/skydex/pull/1050) published the [comparison peaks, identifiers and target cutouts](https://github.com/macrogrants/skydex/tree/91822e7e65294c8c04271aad647499219a8c7451/findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data). This audit independently computes the statistics on those tables. It rechecks the target from ESA and reuses the comparison sample. It does not re-extract all 800 comparison files. The discovery file was excluded from that sample. Overlap with the original discovery survey is unknown.

[target.py](target.py) checks the 42 visits and 32 clean spectra. In the full run it compares all 111 samples per target cutout against ESA, checks the signal-to-noise requirement and searches the entire usable band. The offline run is limited to the cutouts. Both use the median clean spectrum followed by a 51-sample running median subtraction and an inverse-variance Gaussian filter with a width of 1.27 bins. The maximum scores are 5.254 and 5.977 at bins 784 and 783. Both local residual maxima are at 783. Combining the scores at those residual maxima (4.712 and 5.977) in quadrature gives 7.611. These are selection scores. A Gaussian tail interpretation would neglect reference noise and pixel correlations.

Both peaks pass the comparison survey's mask, isolation, calcium exclusion and shape cuts. The independent fixed-width fit gives a gap of 7.41064 pm. The code uses the full published cutoff of 7.41099 pm for direct comparison and verifies that both fits select the identical set of pairs. Each input position and score is read to the precision printed in the CSV. The code also verifies that moving the fixed boundaries by the rounding tolerance does not change membership. The five-bin core estimator in the comparison survey gives a 10.074 pm gap for TYC. The discovery report used a different core result (3.9 pm). Its full implementation and 72-event shape calibration remain unavailable here.

## What counts as a match?

There are 5,558 event records distributed among 5,066 stars with one qualifying event and 246 with two. We hold these counts fixed and uniformly permute the complete spectral records without replacement. Wavelength, score and shape travel together. The 246 same-star pairs are disjoint. The number of unordered pairings of all records is 15,442,903, including combinations drawn from different stars. Of the actual 246, 87 pass both shape flags, 50 also pass the combined score, and the smallest separation among those 50 is 401.45 pm. A close pair at 0.98 pm fails both shape flags.

- **Fixed** asks whether any same-star pair passes both shape flags and is at least as close and as strong as TYC. There are 1,970 qualifying combinations in the pool. The same-bin row also requires identical raw maximum bins, which is correlated with fitted separation. The two core rows at 4 pm apply the discovery report's thresholds to Vander Galien's core estimator. They show the effect of the rules even though TYC misses those thresholds under this implementation.
- **Rank within 50 pm** starts with both shape flags and the original report's 0.050 nm search window. For each possible pair in the window, count combinations with a gap no greater and a combined score no smaller than that pair’s. Count ties inclusively. TYC's count is 1,970. Of 24,100 possible combinations within the window that pass shape, 6,858 have a count at or below 1,970. The same rule now also recognizes a slightly weaker but closer pair, or a stronger but wider pair, when its joint count is just as small. The 12.5 and 25 pm rows restrict this comparison further.
- **Timing** uses [Gaia acquisition times](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_transit_description.html) from the transit IDs. Each tick after shifting right by 17 bits is 204,800 ns. The gap for TYC is 46.80436 days on this clock, versus 46.80002 days for the barycentric spectra. The 21st and 22nd sorted comparison gaps are 44.05 and 48.98 days. Both target clocks therefore give 21 of 246 pairs within the target gap, 15 of them under one day. These are times of recorded peaks across other stars. The denominator differs from the possible visit pairs for TYC alone.
- **Fixed time cut** restricts matches to those 21 pairs as if the time limit had been specified in advance. **Rank including time** instead attaches the actual time intervals to their 246 stars. Multiply each possible pair's spectral count by the number of intervals no longer than the interval at that star. Count a match if the product is at most 1,970 × 21. This calibrates that specific trade-off over the permutation distribution. No separate timing probability is multiplied into a spectral probability.
- **Noise and sample changes** restrict the permutation to the comparison survey’s signal-to-noise bands (8–12, 12–20, 20–40 and 40 or more) using the same global spectral rules. For separate checks we pair just the 492 records from two-event stars, or fill 246 pairs from the 5,066 single-event stars. The rows with the original pair counts hold the comparison data fixed and use 91 doubles and one triple, giving 94 pairs.

## Probability bounds

The lower and upper percentages in the table are mathematical bounds for the specified randomization, rounded outwards. Their narrow width describes numerical precision only. It does not capture uncertainty in sample selection or the statistical model.

Let N be the pool size. For a pair of positions belonging to the same star, the number of acceptable unordered assignments is K. The single-position-pair probability is K / C(N,2). Sum those probabilities to obtain S1. For two disjoint pairs of positions with nested eligible sets A and B, the number of ordered disjoint assignments is

```text
|A| |B| − sum_i degree_A(i) degree_B(i) + |A intersect B|.
```

The degree counts the acceptable pairings involving record i. The last term restores a pairing subtracted twice. Divide by C(N,2) C(N−2,2) and sum over pairs of tests to obtain S2. For triples of disjoint tests, using the product of the three set sizes without excluding overlap in the numerator gives an upper bound on S3 after division by C(N,2) C(N−2,2) C(N−4,2). The Bonferroni bounds are S1 − S2 and the smaller of S1 and S1 − S2 + upper(S3). The calculation allows nested sets of different sizes for the timing trade-off.

For the original multiplicities, the three pairs from one triple share vertices. Each of the three intersections has probability sum_i d_i(d_i−1) / [N(N−1)(N−2)]. The code substitutes this for the disjoint expression. It adds conservative bounds for third-order intersections containing those shared pairs. For independent permutations in separate noise bands, combine the complements by multiplication.

[checks.py](checks.py) exhaustively visits 8! permutations for each of three small examples, tests ties, and recomputes the eligibility counts directly with unsorted pairs. In 400,000 fresh full-size permutations (seed 3282026), the fixed rule gave 12,351 successes, the 50 pm rank gave 41,270, and the rank including time gave 18,893. The respective Monte Carlo standard errors were 0.027, 0.048 and 0.034 percentage points. The fixed time cut gave 1,092 successes for fixed spectral thresholds and 3,732 for the rank rule.

## Limits

The rank rules are exploratory and were chosen after seeing the discovery and comparison results. Other choices are possible. All estimates condition on the supplied events, shapes and star multiplicities. Permuting breaks links to stellar type, visit-specific masks, observation time and instrumental conditions. The timing calculation can be particularly sensitive to this. None of these rates estimates the odds of a particle hit, real emission or any particular source. A new sample with fixed rules and a check of the individual CCDs would address different parts of the problem.

Data from ESA’s Gaia mission, processed by the Gaia Data Processing and Analysis Consortium (DPAC). The analysis uses the Skydex contributions by Cameron Buccellato and Craig Vander Galien, with credit under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
