# Code for Gaia DR4 5931796001411431808 (stripped giant + candidate dark companion)

Everything was run on 2026-12-15 with Python 3.13, numpy, scipy, pandas, astropy 8.0.3, astroquery 0.4.12 and pyvo.
Run scripts from the directory they live in (relative paths). Large raw inputs are not committed; the fetch
scripts below re-download them from public archives.

## 1. Main search (this directory)
Pre-registered cuts: `PREREGISTERED_RULES.md` (first section, plus Amendment 1).

| Step | Script | Output |
|---|---|---|
| Gaia TAP helper | `q.py` | — |
| Parent sample: vcc x gaia_source x all_source_rvs x ap_xp, mMMR_3σ > 0.5 | `parent.py` | `parent_vcc_mmmr3gt0p5.ecsv` (890 KB, not committed) |
| Auxiliary joins (NSS, RVS orbits, EB, classifier, BH) | `aux.py` | `vcc_*.ecsv` (only the small `vcc_rvsorb.ecsv`, `vcc_bh.ecsv` committed) |
| Epoch RVs from DataLink | `python3 fetch.py ids_main.txt` (also `ids_null.txt`, `ids_bench.txt`) | `epochrv/<source_id>.csv` (target file committed) |
| Benchmark cone search | `bench.py` | printed |
| RV orbit fits + frozen cuts C1-C5, real and null controls | `fit.py` (library), `python3 run.py ids_main.txt` etc. | `results_ids_*.csv`, `*_pass_C1to5.csv` |
| Blind RV periodogram | `globalpg.py` | printed |
| Light/RV phase, colour amplitude, unequal minima | `phasecheck.py`, `colamp.py`, `minima.py` (need `epochphot/`, target committed) | printed / figure |
| Roche consistency (first pass) | `geom.py` | printed |
| Independent RV refit (separate code, written for the submission check) | `python3 rv_fit_independent.py epochrv/5931796001411431808.csv` | printed |

## 2. Follow-ups (`followup/`)
Rules written before each round: `PREREGISTERED_RULES.md` (second and third sections).

| Test | Script | Notes |
|---|---|---|
| Control giants: epoch RVS spectra + RVs | `python3 fetchctrl.py control_ids.txt` | writes `ctrl/` (not committed) |
| Target epoch RVS spectra loader | `rvsload.py` | expects `rvs_epoch/` from DataLink `EPOCH_SPECTRUM_RVS` (not committed) |
| SkyMapper / photometry vs controls | `phot.py` | uses the CfA VizieR mirror; output `phot_lead_controls.csv` |
| Roche light-curve model and grid | `roche.py`, `rochegrid.py` | grid saved as .npy (not committed) |
| CCF / SB2 search and injections | `ccf.py`, `synth.py`, `sb2.py`, `sb2inj.py` | `sb2.py` loads `E_lead.npy`, the target's epoch spectra as returned by `rvsload.load_epochs`, saved in an interactive step that was not kept as a script (not committed; .npy is not allowed in the repo) |
| CaT / Paschen stack vs controls | `stackew.py` | |
| vsini (two stacking methods) + calibration | `vsini.py`, `vsini2.py`, `vsini3.py` | |
| Joint (vsini, amplitude, q) Roche grid | `qgrid.py` | |
| Light-curve stability across 3 time blocks | `seasons.py` | reads `../epochphot/` |
| Parallax zero-point sign check on quasars | (query result) `qso_bias.txt` | |
| X-ray / radio / archival-spectra catalogue checks | `xr.py` | CfA VizieR mirror |
| TESS FFI light curve and dips (negative result: contaminated) | `tess_lc.py`, `dips.py` | need TESSCut FITS in `tess/` (not committed) |
| Swift/UVOT aperture photometry | `uvot/uvphot.py` | needs UVOT `*_sk.img.gz` from HEASARC for the 4FGL J1615.5-5434 field (not committed) |
