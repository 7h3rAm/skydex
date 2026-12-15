---
id: gaia-dr4-tess-self-lensing-bh-null
name: "Calibrated Null Search for Self-Lensing Compact Binaries in Four Gaia DR4 × TESS Blind Spots"
short_description: "Calibrated null search for self-lensing compact binaries across 578 Gaia DR4 stars in four TESS blind spots"
claim: >-
  End-to-end search for gravitational self-lensing pulses across 578 unique TESS targets selected
  from 24,175 raw Gaia DR4 rows covering all four unsearched blind spots of Kawahara et al. (2026,
  arXiv:2612.16695) yields a calibrated NULL (0 new confirmed self-lensing black hole, neutron star,
  or white dwarf binaries). The pipeline blindly recovers both positive controls SLB5 (10.72 sigma
  2-sided, 10/10 cycles) and SLB6 (15.36 sigma 2-sided, 36/38 cycles, plus -87 ppm secondary WD
  eclipse at delta_phi = 0.5012), empirically calibrates Gaia DR4's t_periastron epoch (J2017.5 =
  BJD 2457936.875) and conjunction sign (nu + omega = 90 deg), and shows that despite sum(P_lens *
  P_obs) = 88.36 geometrically lensing conjunctions inside TESS sectors, TESS is photometrically
  limited beyond G ~ 13 (median 6-sigma floor 6,700 ppm; only 19 stars reach h_SL >= 6 sigma, giving
  effective 6-sigma expectancy N_eff = 0.99). Auditing the 100 unnamed bh_two_body_orbit rows also
  flags TIC 205598225 (Gaia DR4 6907829587034411520, conf=2, highest P_lens = 0.608) for a 34x
  discrepancy between mass_function_astro (2.56 Msun) and mass_function_spectro (0.0746 Msun) at
  i = 88.0 deg, pointing to a photocentre-perturbed triple/binary rather than a 4.46 Msun black hole.
claim_type: null-result
kind: self-lensing-binary-null
moving: false
hunt: self-lensing-bh-tess
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: figure
coords: null
identifiers:
  - "TIC 205598225"
  - "Gaia DR4 6907829587034411520"
  - "TIC 272090787"
  - "TIC 382044802"
images:
  figure: "findings/assets/gaia-dr4-tess-self-lensing-bh-null/figure.webp"
  figure_caption: "Calibrated null summary across 578 Gaia DR4 x TESS blind-spot targets: (A) 2-sided matched-filter SNR distribution vs sign-flipped and off-phase negative controls with recovered positive controls SLB5 (10.7 sigma) and SLB6 (15.4 sigma); (B) predicted central self-lensing pulse height h_SL vs empirical TESS 6-sigma noise floor; (C) target counts, 6-sigma-detectable subset (19 stars), and effective expectancy N_eff = 0.99 across all four blind spots."
summary_rows:
  - label: targets screened
    value: "578 TESS stars (from 24,175 DR4 rows)"
    dim: "795 geometrically selected (100% TIC v8.2 matched) across 4 Kawahara+26 blind spots"
  - label: positive controls
    value: "SLB5 10.72σ · SLB6 15.36σ (2-sided)"
    dim: "10/10 & 36/38 cycles; confirms J2017.5 epoch & nu+omega = 90° conjunction sign"
  - label: calibrated null
    value: "0 new SLBs · Σ(P_lens·P_obs) = 88.36"
    dim: "Median 6σ floor 6,700 ppm; 19 stars have h_SL >= 6σ -> N_eff = 0.99 (photometrically limited)"
  - label: Spot 1 audit
    value: "TIC 205598225: 34× astro/spec f(M) mismatch"
    dim: "f(M)_astro = 2.56 vs f(M)_spec = 0.0746 Msun at i = 88.0°; 0/3 TESS sectors cover conjunction"
reproduce:
  command: "Run 01_positive_controls.py through 09_calibrate_and_summarize.py (summary and audit receipts in results.json)"
  files:
    - path: findings/code/gaia-dr4-tess-self-lensing-bh-null/results.json
      label: Machine-readable positive controls, 4-spot sensitivity breakdown, negative controls, Spot 1 audits, and false-positive taxonomy
  repo: null
  data_inputs: >-
    ESA Gaia DR4 TAP across 8 tables (24,175 raw rows: bh_two_body_orbit, nss_two_body_orbit
    Orbital/AstroSpectroSB1/SB1, supplementary NSS, non_single_star=0 high-RV scatter,
    vari_compact_companion); TIC v8.2; TESS SPOC / TESS-SPOC PDCSAP_FLUX and QLP SAP_FLUX light
    curves via MAST (strictly excluding KSPSAP_FLUX); SIMBAD/VSX/GALEX.
credit:
  observed_by: "ESA Gaia (DPAC, DR4); NASA TESS (SPOC / TESS-SPOC / MIT QLP)"
  measured_by: "Joshua Wolk (@woshuajolk), with AI-assisted TESS screening and forensic vetting scripts"
  found_by: "Joshua Wolk (@woshuajolk), in response to Skydex hunt self-lensing-bh-tess (ref. Kawahara et al. 2026, arXiv:2612.16695)"
data:
  survey: "Gaia DR4; TESS (SPOC, TESS-SPOC, QLP)"
  release: "Gaia DR4; TESS Sectors 1-92 public light curves; TIC v8.2"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "Kawahara et al. (2026, arXiv:2612.16695) Gaia DR4 + TESS self-lensing discoveries (SLB5, SLB6)"
    - "Gaia DR4 bh_two_body_orbit (26 named BHs excluded; 100 unnamed rows audited)"
    - "Skydex finding gaia-bh4-self-lensing-times.md"
    - "SIMBAD, AAVSO VSX, and GALEX cross-checks on all forensic finalists"
  result: >-
    Zero new confirmed self-lensing binaries found across the four unsearched Kawahara+26 blind spots;
    TIC 205598225's 34x astrometric/spectroscopic mass-function discrepancy is documented from the
    public Gaia DR4 bh_two_body_orbit table on 2026-12-15.
reported_to: "not yet"
---

## Evidence

- **End-to-End Positive Controls (`SLB5` & `SLB6`):** Using TESS `SPOC`/`TESS-SPOC` `PDCSAP_FLUX` and `QLP` `SAP_FLUX` (strictly excluding `KSPSAP_FLUX`), Lomb-Scargle starspot + orbital-harmonic (`P, P/2, P/3`) pre-whitening, and an Agol (2003) symmetric inverted-top-hat matched filter, the pipeline blindly recovered both Kawahara et al. (2026) self-lensing white dwarf binaries:
  - **`SLB5` (`TIC 272090787`, `Gaia DR4 5213080743808714112`, 28 sectors):** `SNR_emp = 10.79` (1-sided) / `10.72` (2-sided), `SNR_LOO = 10.67 / 9.67`, pulse height `+922 ± 86 ppm` (`4.0 h` duration), `11/11` (`10/10` 2-sided) positive cycles, `Δt_conj90 = -3.40 h`, `ΔBIC_A-F = -53.9`, `ΔBIC_A-HB = -32.1`, after removing `14,000 ppm` starspot modulation cleanly.
  - **`SLB6` (`TIC 382044802`, `Gaia DR4 4763604543604790272`, 42 sectors):** `SNR_emp = 15.08` (1-sided) / `15.36` (2-sided), `SNR_LOO = 14.83 / 11.03`, pulse height `+293 ± 19 ppm` (`4.0 h`), `43/43` (`36/38` 2-sided) positive cycles, `Δt_conj90 = +1.74 h`, `ΔBIC_A-F = -44.1`, `ΔBIC_A-HB = -4.0`, plus the `-87 ppm` (`4.57σ`) WD secondary eclipse at `Δφ = 0.5012`.
  - This empirically verified Gaia DR4's `t_periastron` reference epoch **J2017.5 = BJD 2457936.875 (`BTJD 936.875`)** and conjunction sign (**self-lensing at `ν + ω = 90°`**, secondary eclipse at `ν + ω = 270°`).
- **Negative Controls & Two-Pass Artifact Suppression:** Upgrading from 1-sided boxcar (`0.12 d` trim) to a 2-sided symmetric filter `min(mean_in - mean_L, mean_in - mean_R)` with `0.85 d` QLP / `0.25 d` SPOC orbit-edge trimming preserved `SLB5` and `SLB6` with zero sensitivity loss while cutting off-phase `+0.25/+0.75` false triggers among `399` astrometric targets to `10–17/399` (`2.5–4.3%`). Targeted `+` (`80/399`) and sign-flipped `-` (`75/399`) triggers match nearly 1:1 because edge-on (`75°–105°`) astrometric binaries contain many main-sequence eclipsing binaries whose deep `-1%` to `-35%` eclipses create detrending overshoot ridges.
- **Forensic Vetting of All Surviving `S/N >= 6` Candidates:** Every multi-cycle or Agol-preferred candidate was audited across all TESS sectors (`MOM_CENTR1/2` centroids, `SAP_BKG`, gap distance, raw vs detrended contact sheets, SIMBAD/VSX/GALEX) and rejected into five clean artifact classes: QLP orbit-edge Earthshine ramps (`6` TICs), eclipsing binaries/heartbeats (`8` TICs, `ΔBIC_A-HB >> +100`), blended scattered-light centroid shifts (`TIC 434112113`: `cx = -13.4σ, -26.7σ`, `SAP_BKG = +6.3σ, +3.9σ`), single-sector flares/asteroids (`5` TICs, including `TIC 239670329` with 3 points and `+3.9σ cy` shift in Sec 19, absent in Sec 43/71/86), and QLP step discontinuities/oscillations (`3` TICs).

## Measured

- **Four Blind Spots Audited (578 unique TESS targets from 24,175 raw Gaia DR4 rows; 795 geometrically selected, 100% TIC v8.2 matched):**
  - **Spot 1 (100 unnamed `bh_two_body_orbit` rows):** `36` selected, `23` TESS-screened, `7` with `h_SL >= 6σ_emp`, median `6σ` floor `5,924 ppm`, `Σ(P_lens·P_obs) = 3.36`, `N_eff = 0.52`, `0` confirmed SLBs.
  - **Spot 2 (Fainter `13.0 <= G <= 15.5` NSS + 197 short-`P <= 120 d`, `86° <= i <= 94°` twins):** `17,952` raw rows, `515` selected, `333` TESS-screened, `11` with `h_SL >= 6σ_emp`, median `6σ` floor `6,898 ppm`, `Σ(P_lens·P_obs) = 61.78`, `N_eff = 0.45`, `0` confirmed SLBs.
  - **Spot 3 (Subgiants & giants `log g < 3.5`, `G < 14.5`, `M_2 >= 2 Msun` or `f(M) > 0.8`):** `4,606` raw rows, `114` selected, `111` TESS-screened, `0` with `h_SL >= 6σ_emp`, median `6σ` floor `5,445 ppm`, `Σ(P_lens·P_obs) = 7.81`, `N_eff = 0.00`, `0` confirmed SLBs.
  - **Spot 4 (Non-NSS high-RV scatter `non_single_star = 0`, `rv_amp > 100` + `vari_compact_companion`):** `1,491` raw rows, `130` selected, `111` TESS-screened, `1` with `h_SL >= 6σ_emp`, median `6σ` floor `9,504 ppm`, `Σ(P_lens·P_obs) = 15.41`, `N_eff = 0.03`, `0` confirmed SLBs.
  - **Combined Unique Total:** `24,175` raw -> `795` selected -> `578` screened, `19` with `h_SL >= 6σ_emp`, median `6σ` floor `6,700 ppm`, `Σ(P_lens·P_obs) = 88.36`, `N_eff = 0.99`, **`0` confirmed SLBs**.
- **Notable Spot 1 (`bh_two_body_orbit`) Individual Audits:**
  - **`Gaia DR4 6907829587034411520` (`TIC 205598225`, `conf=2`, `refute=None`):** `G = 11.06`, `P = 125.112 d`, `e = 0.712`, `i = 88.0°`, `M_2,astro = 4.46 Msun`, `P_lens,90 = 0.608`, `h_90 = 974 ppm`. None of its `3` TESS sectors (`54, 81, 92`) covered conjunction, **and** `mass_function_astro = 2.56 Msun` exceeds `mass_function_spectro = 0.0746 Msun` by **34×** at `i = 88.0°`.
  - **`Gaia DR4 1375023957225438976` (`TIC 283857539`, `conf=2`):** `G = 14.22`, `P = 417.675 d`, `e = 0.990`, `i = 88.12°`, `significance = 5.35`, `P_lens,90 = 1.00`, `h_90 = 604 ppm` (extreme eccentricity places `conj90` at `0.036 AU`; likely spurious eccentric fit; `0/5` TESS sectors cover `conj90`).
  - **`Gaia DR4 166309345680003328` (`TIC 239670329`, `conf=3`, `refute=inconsistent with RV`):** `G = 11.72`, `P = 36.86 d`; single-sector 3-cadence glitch in Sec 19 (`+3.9σ cy`), absent in Sec 43, 71, 86.

## Inferred

- **Photometric vs Geometric Bottleneck:** Across all 578 TESS targets, `88.36` geometrically lensing conjunctions fell inside TESS observations, yet only `19` targets had predicted central lensing amplitudes exceeding TESS's empirical `6σ` noise floor (`~5,400–9,500 ppm` for faint QLP stars and giants vs `114–516 ppm` for bright SPOC dwarfs like `SLB5/SLB6`). The effective `6σ` expectancy assuming 100% compact companions is `N_eff = 0.99` total (`0.60` for `M_2 >= 1.4 Msun`, `0.58` for `M_2 >= 3.0 Msun`), so the 95% Poisson upper limit on compact-companion fraction remains unconstrained (`f_compact,UL95 = 1.0`) — proving that TESS is **photometrically, not geometrically, limited** beyond `G ~ 13`.
- **Nature of `TIC 205598225`:** The `34×` discrepancy between astrometric (`2.56 Msun`) and spectroscopic (`0.0746 Msun`) mass functions at `i = 88°` implies `M_2,spec ≈ 0.65 Msun` and indicates a photocentre-perturbed triple or binary rather than a genuine `4.46 Msun` black hole.

## Confidence

- **Calibrated null in TESS across the 578 screened targets:** High confidence (computed empirically from real TESS light curves, calibrated by blind recovery of `SLB5` and `SLB6`, 2-sided + off-phase negative controls, and sector-by-sector forensic vetting of all `S/N >= 6` candidates).
- **Photometric-limit conclusion (`N_eff = 0.99`):** Computed directly from each star's empirical TESS noise floor, geometric lensing probability `P_lens`, and TESS sector window overlap `P_obs`.

## Left out

- The `26` named black holes in `gaiadr4.bh_two_body_orbit` plus `SLB5` and `SLB6` were explicitly excluded from the blind-spot search (with `SLB5` and `SLB6` used strictly as positive calibration controls).
- `217` of the `795` geometrically selected TIC targets had no public TESS SPOC, TESS-SPOC, or QLP light curve available at query time (`578/795` screened).
- QLP `KSPSAP_FLUX` was deliberately excluded because its spline detrending suppresses 4–12 h self-lensing pulses; `0.85 d` QLP and `0.25 d` SPOC orbit-edge cadences were trimmed in Pass 2 to eliminate Earthshine ramps.

## Open questions

- Targeted space-based or precision ground-based photometric monitoring (**PLATO**, **Roman**, or 2–4 m high-cadence photometry) of the `~88` geometrically lensing faint-NSS (`13 <= G <= 15.5`) and giant conjunctions whose predicted pulses (`~150–1,000 ppm`) sit below TESS's QLP noise floor.
- High-resolution spectroscopic follow-up of `TIC 205598225` (`Gaia DR4 6907829587034411520`) to test the triple/photocentre-perturbation explanation for its `34×` astrometric-to-spectroscopic mass-function discrepancy.

## Reproduce

- Complete machine-readable results (positive-control fits, 4-blind-spot breakdown, Pass 1 & Pass 2 negative controls, 95% Poisson limits, Spot 1 audits, and false-positive taxonomy) are attached in `findings/code/gaia-dr4-tess-self-lensing-bh-null/results.json`.
- Inputs are public ESA Gaia DR4 TAP tables, TIC v8.2, and MAST TESS SPOC / TESS-SPOC / QLP light curves.

## Corrections

- 2026-12-15: First posted.
