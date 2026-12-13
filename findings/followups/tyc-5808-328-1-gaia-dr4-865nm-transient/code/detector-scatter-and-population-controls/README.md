# Detector scatter at strong Gaia DR4 peaks

This follow-up to [Cameron Buccellato's report](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient) asks two different questions. How often does a strong spectral peak elsewhere have as much excess scatter as TYC 5808-328-1? How often does another star repeat at the candidate wavelength? The first test selects peaks across the spectrometer band. The second fixes the wavelength before counting visits.

## Reproduction

Run from this directory with [uv](https://docs.astral.sh/uv/). The script pins Python 3.12 and the required packages. The first command checks the included tables, tests the fitting code and redraws the figure. The second repeats the reductions using public ESA and NIST data. It downloads roughly 16 GB on a first run and needs several GB of local cache space.

```sh
uv run reproduce.py
uv run reproduce.py --full
```

Use `--cache DIRECTORY` for a separate cache. The default is `~/.cache/skydex-tyc-controls`. Intermediate spectra, row subsets and scores are reused. Start with an empty cache when changing input files or selection rules. Keep source and transit identifiers as strings or 64-bit integers. The data tables in [results](results/) contain derived measurements. Slight floating-point variation is possible, especially in the astrometric fits.

## The two samples

- **Population search.** From the [Gaia DR4 Golden Sample](https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/) I used sector 001 of B313, files 1–12, and files 1, 3, 5 and 7 in each of 000, 1130, 3221, 803, A300 and 51203. I set aside the entire discovery file B313_001_005 for this count. The other 35 files contained 1,527,786 visits before cuts. This convenience sample could overlap the original survey. The archive checksum manifest verifies each downloaded epoch file.
- **Scatter comparison.** I used the 12 B313 files, including other stars in the discovery file, plus 3221_001_005 to check a strong isolated spacecraft-frame peak. This exploratory subset requires the full visit histories and matching Gaia mean spectra. Of 65 other positive peaks scoring at least 5 and 34 dips scoring at most −5, 30 peaks and 16 dips passed the linear-alignment coverage and baseline checks below. The additional file contains the spacecraft-frame candidate but its five-bin window lacks full coverage. Excluding the discovery file from the scatter comparison leaves six of 26 positive controls reaching TYC's ratio.

## Selecting peaks

[population_data.py](population_data.py) retrieves spectra and velocity tables. [population.py](population.py) keeps three-detector visits with no deblending, no contamination flag and normalization method 3. For identical observation times within one source it keeps the lowest transit ID. A star needs at least eight usable visits, at least three finite velocity values and a median velocity within ±700 km/s.

The scored visits require a finite barycentric correction, a finite G_RVS of at least 7.25 and a median interior flux error of 0.015–0.125. Each center needs 25 good bins on either side, full three-detector coverage there and a mean reference level of 0.95–1.05 over 11 bins. At each fitted bin I subtract the median of at least seven other clean visits with usable flux there. The reference can include visits outside the scoring noise range. I fit a Gaussian of width 1.27 bins plus a constant using inverse-variance weights from the released visit. The score is fitted height divided by its nominal error. Reference noise, correlated bins and selection affect its distribution.

For the whole-band search I retain at most one candidate of each sign per visit. I refine the strongest eligible integer-bin excursion of each sign on a 0.05-bin grid over ±0.5 bins. I require a fixed-profile fit statistic of at most 1.5 (weighted residual sum of squares divided by nine), with at most one absolute residual above 3.5 times its reported error in the flanks 6–20 bins from the center. The fitted center was optimized, so the statistic serves as a shape cut. [Screened peaks](results/screened_peaks.csv) lists both signs down to absolute score 4.5, including flags from [Gaia transit descriptions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_transit_description.html) and Gaia variability classifications retrieved by [archive_checks.py](archive_checks.py).

## Residual scatter

[scatter.py](scatter.py) uses the same estimator as the [earlier analysis](../dr3-uncertainty-and-dr4-controls/README.md). For each [mean spectrum](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_mean_spectrum.html) with combination method 1, [control_variance.py](control_variance.py) checks that the total numbers of visits and CCD spectra agree with the epoch file. All visits need finite velocities. I shift the [visit averages](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_spectroscopy/ssec_dm_rvs_epoch_spectrum.html) onto the rest grid using the individual visit velocities and fit one scale per star.

For N contributing CCD spectra, published mean-flux error e, visit counts nᵢ, aligned averages fᵢ and count-weighted mean μ, I estimate the residual sum of squares per bin as

```text
R = (N e)² − Σ nᵢ (fᵢ − μ)²
```

Summing R over five bins at the nearest rest-frame bin to a fitted peak gives the numerator. The denominator is the median sum at comparison centers more than ten bins away. Each window must have full detector counts, valid flux and a mean between 0.95 and 1.05. I require at least 20 comparison windows and a positive baseline. The windows can overlap. The estimator approximates within-visit scatter because Gaia combines individual spectra and the public visit averages require a second resampling and normalization. Peak selection can also inflate scatter.

[Individual results](results/blind_variance.csv) include rejected windows, marked by `complete=False`. TYC has two qualifying peaks, both mapped to the same rest-frame window, so its scatter ratio counts once. [Comparisons](results/variance_comparison.csv) use full-precision ratios. One comparison is very close to TYC, 1.28176 versus 1.28239. The matched subset requires the Gaia NON_VARIABLE classification and the same status triplet as TYC, 2097152 on each CCD. The additional noise cut is 0.045–0.100. The groups overlap.

The supplementary fraction columns divide excess scatter above baseline by the expected excess if a noiseless fitted profile of mean height d per bin were confined to one of three CCDs, summed as 6d² across the window. For TYC I sum both predicted contributions before dividing. This scale depends strongly on fitted heights. It cannot assign a signal to a detector or yield a probability of a particle hit.

## Repeats and sensitivity

[population_report.py](population_report.py) counts scores at fixed wavelengths, without the whole-band peak ranking or shape cuts. [The offsets table](results/frames_population.csv) covers 40 control wavelengths per frame in steps of 0.125 nm to ±2.5 nm. I use the median stellar velocity for the rest frame and the visit's barycentric correction for the spacecraft frame. Each is converted to Gaia's barycentric grid using the factor 1 + v/c. The spacecraft center is a representative wavelength for the pair. The denominators vary because masks and continua differ by wavelength.

[Strong fixed-center fits](results/strong.csv) include both signs from absolute score 3.5. [Selected stars](results/other_leads.csv) include TYC and the strongest isolated barycentric and spacecraft cases. [Population totals](results/population.json) exclude the discovery file. A score is a ranking measure, with no claim of Gaussian tail probabilities.

[Pair recovery](results/pair_recovery.csv) uses the linear response of the fit at fixed center, width, errors, masks and reference. Adding height h increases the score by h divided by the nominal fitted error. I evaluate all ordered pairs of different eligible visits to each star, then average equally across stars with at least two visits. The 0.236 and 0.360 profiles approximate the observed strengths. The resulting recovery fraction assumes the signals already occurred during observed visits. It omits extra photon noise, processing losses and scheduling gaps.

## Neighbor projection and neutral neon

[geometry.py](geometry.py) fits a local affine map from sky offsets to acquisition time and across-scan position for each Gaia field and detector row. It uses the [onboard RVS logs](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_auxiliary/ssec_dm_onboard_detection_rvs.html), AF/XP logs and Gaia catalog positions propagated with available proper motions. I use 60 arcsec/s along scan, 0.1768 arcsec per pixel across scan and 0.9828 ms per RVS offset unit. The along-scan screen is ±90 arcsec. I use the target's astrometric rate and the median rate of opposite-field astrometric traces in the same row within 10.24 seconds of acquisition. These traces come from the row groups containing sources 2968937929099373184 and 1614697941389954560 in the respective fields.

The relative motion over 71–80 seconds matters. For example, source 2968937993521809792 begins 1.45 arcsec away across scan in November and projects to 15.8–18.1 arcsec away at RVS. The [drift summary](results/drift.csv) and [neighbor table](results/drift_neighbours.csv) assume constant relative rates and approximate detector geometry. The catalog magnitude column is G, while the onboard table uses the onboard RVS magnitude estimate. These proxies cannot determine exact sample overlap or quantify diffuse stray light.

[neon.py](neon.py) queries the [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/lines_form.html). For optically thin spontaneous emission the [integrated line energy](https://physics.nist.gov/Pubs/AtSpec/node17.html) from a common upper level scales with transition probability A divided by wavelength. The [branch table](results/neon_branches.csv) gives intrinsic energy ratios and NIST accuracy codes. Separate cascade rows assume that each atom left in the lower level decays radiatively through the listed channels. Optical depth, extinction and collisional quenching can change observed ratios. These are predictions for a future simultaneous spectrum.

Data credit goes to ESA's Gaia mission and the Gaia Data Processing and Analysis Consortium (DPAC). The source, transit pair and initial hypothesis come from Cameron Buccellato. Varun Mathur's [scan analysis](https://skydex.org/tyc-5808-328-1-gaia-dr4-865nm-transient#followup-865nm-spikes-match-documented-rvs-artefacts) addresses the December background separately.
