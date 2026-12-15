---
id: gaia-dr4-5931796001411431808-stripped-giant-dark-companion
name: Gaia DR4 5931796001411431808
short_description: "Stripped red giant on a 22-day orbit around an unseen ~2 Msun companion (candidate)"
subtitle: "Ellipsoidal K giant · P = 22.22 d · K1 = 83-84 km/s · f(M) = 1.30-1.38 Msun · companion >= 1.5 Msun, no light detected"
claim: >-
  Candidate dark compact companion (most likely 1.8-2.2 Msun; >= ~1.5 Msun at 2 sigma) orbiting the
  stripped (0.26-0.54 Msun), nearly Roche-filling red giant Gaia DR4 5931796001411431808 every 22.22 d,
  from Gaia DR4 epoch radial velocities plus a Roche model of its 0.11 mag ellipsoidal light curve; a single
  luminous main-sequence companion is excluded by archival Swift/UVOT, but a hierarchical inner binary or a
  faint subgiant companion is not, so the companion is NOT confirmed dark.
claim_type: new discovery
status: candidate
kind: dark-companion
moving: false
discoverer: "Joshua Wolk (@woshuajolk)"
discovered_date: "2026-12-15"
viewer: data-plot
coords:
  ra_deg: 243.870731
  dec_deg: -54.661153
  epoch_mjd: 57388.0
identifiers:
  - Gaia DR4 5931796001411431808
  - Gaia DR3 5931796001411431808
  - Gaia DR2 5931796001411431808
  - TIC 1224551460
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: "10\" (~26,000 AU at 2.6 kpc)"
summary_rows:
  - label: orbit (Gaia DR4 RVS)
    value: "P = 22.22 d · K1 = 82.6-84.2 km/s"
    dim: "27 valid epoch RVs over 1374 d · extra ~9-10 km/s RV jitter unexplained"
  - label: mass function
    value: "f(M) = 1.30-1.38 Msun"
    dim: "2 sigma lower bound 1.07 Msun (jitter-inflated errors)"
  - label: giant
    value: "K giant, R = 10.4 ± 0.9 Rsun, M1 = 0.26-0.54 Msun (stripped)"
    dim: "parallax radius + Roche filling; d = 2.56 kpc"
  - label: companion
    value: "M2 ≈ 1.8-2.2 Msun (best), >= ~1.5 Msun (2 sigma floor)"
    dim: "dark if real: heavy NS or mass-gap object"
  - label: luminous companion?
    value: "single MS star >= 1.7 Msun excluded (Swift/UVOT)"
    dim: "inner dwarf binary or faint subgiant NOT excluded"
  - label: status
    value: "candidate — needs high-resolution spectroscopy"
    dim: "unpublished as of 2026-12-15"
viewer_data:
  export_pill: "P = 22.22 d · K1 ≈ 84 km/s · f(M) ≈ 1.3 Msun · stripped giant"
  plot:
    mode: phase
    x_label: "Orbital phase (P = 22.2227 d; phase 0 = RV maximum)"
    y_label: "Gaia DR4 epoch radial velocity (km/s)"
    series:
      - label: "Gaia DR4 RVS epoch RVs (errors include 8.9 km/s fitted jitter)"
        points: [[0.0043, -18.0, 9.6], [0.0077, -16.1, 11.7], [0.0687, -10.4, 11.2], [0.3070, -127.3, 12.8], [0.4529, -174.8, 10.4], [0.4780, -186.3, 12.9], [0.5428, -182.3, 10.1], [0.5431, -184.0, 10.3], [0.5461, -166.7, 10.0], [0.5541, -163.1, 12.7], [0.5574, -172.5, 11.1], [0.5594, -178.1, 10.1], [0.6493, -145.4, 10.4], [0.6527, -142.5, 10.7], [0.6639, -138.8, 9.7], [0.6719, -136.8, 11.3], [0.6752, -169.0, 10.8], [0.6888, -129.3, 12.4], [0.6921, -117.6, 11.9], [0.7034, -121.0, 12.0], [0.7090, -101.7, 10.5], [0.7113, -122.4, 10.4], [0.7131, -105.4, 12.5], [0.7202, -109.5, 9.7], [0.7315, -116.2, 9.4], [0.7427, -74.4, 14.2], [0.8126, -64.7, 10.3]]
reproduce:
  command: "cd findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion && python3 rv_fit_independent.py epochrv/5931796001411431808.csv"
  files:
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/README.md
      label: Run order, script-by-script map of every test, and which raw inputs are re-fetched rather than committed
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/PREREGISTERED_RULES.md
      label: Frozen selection cuts, the post-benchmark amendment, and both follow-up rule sets (written before each test)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/epochrv/5931796001411431808.csv
      label: Gaia DR4 epoch RVs for the target (DataLink EPOCH_PARAMETERS_RVS_SINGLE, unmodified)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/epochphot/5931796001411431808.csv
      label: Gaia DR4 epoch photometry for the target (DataLink EPOCH_PHOTOMETRY, unmodified)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/rv_fit_independent.py
      label: Independent circular-orbit fit with jitter, blind periodogram, split-half test
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/parent.py
      label: Parent-sample TAP query (vcc x gaia_source x all_source_rvs x ap_xp)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/aux.py
      label: Auxiliary Gaia DR4 joins (NSS, RVS orbits, EB, classifier, BH tables)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/fetch.py
      label: Epoch-RV download from Gaia DataLink
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/fit.py
      label: RV orbit fitting library (vectorised periodogram, LSQ, bootstrap)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/run.py
      label: Frozen cuts C1-C5 on real data and null controls
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/bench.py
      label: Benchmark cone search for known dark-companion ellipsoidals
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/globalpg.py
      label: Blind global RV periodogram
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/phasecheck.py
      label: Light-curve vs RV phase test
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/colamp.py
      label: BP/RP ellipsoidal amplitude ratio (colour dilution)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/minima.py
      label: Unequal-minima / companion-eclipse check
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/geom.py
      label: First-pass Roche-geometry consistency
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/q.py
      label: Gaia TAP helper
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/results_ids_main_real.csv
      label: RV fits, main sample (real data)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/results_ids_main_shuffle.csv
      label: RV fits, main sample, shuffled-time null
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/results_ids_main_wrongP.csv
      label: RV fits, main sample, wrong-period null
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/results_ids_null_real.csv
      label: RV fits, low-mass-ratio control sample
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/main_sample_pass_C1to5.csv
      label: The 3 main-sample stars passing C1-C5
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/low_mmr_control_pass_C1to5.csv
      label: The 4 low-mass-ratio control stars that also pass C1-C5
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/roche.py
      label: Roche light-curve model (gravity + limb darkening)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/rochegrid.py
      label: Roche grid over M1, i, R, f(M)
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/qgrid.py
      label: Joint vsini / amplitude / q Roche grid
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/vsini.py
      label: vsini from RVS stacks, calibrated on control giants
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/stackew.py
      label: CaT / Paschen line-strength stacks vs controls
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/sb2.py
      label: Second-line-system (CCF) search in epoch RVS spectra
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/sb2inj.py
      label: Companion injection-recovery for the CCF search
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/phot.py
      label: SkyMapper photometry of target and 30 control giants
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/seasons.py
      label: Ellipsoidal amplitude/phase stability across 3 time blocks
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/xr.py
      label: X-ray / radio / archival-spectra catalogue checks
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/uvot/uvphot.py
      label: Swift/UVOT aperture photometry
    - path: findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/followup/tess_lc.py
      label: TESS FFI light curve (negative result, contaminated by the 26 arcsec neighbour)
  repo: null
  data_inputs: >-
    Gaia DR4 TAP (gea.esac.esa.int): vari_compact_companion joined to gaia_source, all_source_rvs, ap_xp with
    mod_min_mass_ratio_three_sigma > 0.5; DataLink EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_PHOTOMETRY and
    EPOCH_SPECTRUM_RVS for the target and 30 blind-selected control giants; SkyMapper DR4; HEASARC Swift/UVOT
    images of the 4FGL J1615.5-5434 field (2019-2022).
credit:
  observed_by: "ESA Gaia (DPAC, DR4); Neil Gehrels Swift Observatory UVOT (archival, PI programmes targeting 4FGL J1615.5-5434); SkyMapper Southern Survey"
  measured_by: "Joshua Wolk (@woshuajolk), analysis run by Claude Code AI agents (Anthropic) as directed by Joshua Wolk"
  found_by: "Joshua Wolk (@woshuajolk), with Claude Code AI agents, in response to the Skydex hunt 'Ellipsoidal variable stars with dark compact companions' (requested by Tharindu Jayasinghe)"
data:
  survey: "Gaia; Swift/UVOT; SkyMapper; TESS (unusable here)"
  release: "Gaia DR4 (vari_compact_companion, epoch RVs, epoch photometry, epoch RVS spectra); Gaia DR3; SkyMapper DR4; Swift archive"
  usage_rules: "All public archival data; no proprietary data used."
known_check:
  date: "2026-12-15"
  sources:
    - "SIMBAD (CfA mirror TAP; CDS Strasbourg endpoints unreachable from our environment): no object within 15\" (nearest entries are unrelated neighbours; IRAS 16114-5431 at 38\" is far too bright in the mid-IR to be this star)"
    - "VizieR CfA mirror (VSX, GCVS, Gaia DR3 variability tables, ASAS-SN, GALEX AIS, eRASS1): only Gaia DR3 classifier label 'RS' (score 0.25, no period)"
    - "AAVSO VSX (via scripts/check_finding.py): only the Gaia DR3 classifier entry 'RS' at 0.1\""
    - "Gaia DR3: no nss_two_body_orbit, nss_acceleration_astro, nss_non_linear_spectro, vari_compact_companion, vari_eclipsing_binary or vari_long_period_variable entry"
    - "Gaia DR4: no nss_two_body_orbit and no bh_two_body_orbit entry"
    - "OpenAlex (search + fulltext) by Gaia ID and TIC ID: 0 hits (same query path returns 16 works for Gaia BH1's source ID)"
    - "arXiv API by Gaia ID and coordinate designations: 0 hits (caveat: arXiv ID search also returns 0 for Gaia BH1's ID, so this check is weak)"
    - "Zenodo by Gaia ID: 0 hits (also 0 for Gaia BH1, so uninformative)"
    - "ExoFOP-TESS (TIC 1224551460): no TOI/CTOI, no spectroscopy, imaging or notes"
    - "Rowan et al. 2024 (arXiv:2401.09531) high-f(M) ellipsoidal list: not included (IDs checked in the PDF)"
    - "Skydex repo (commit 9d776d62) and llms.txt: no entry for this source ID or position"
    - "eRASS1 (field covered): no X-ray source within 30\""
  result: "No prior report of this star as a binary or compact-object candidate found; the 22.2 d orbit first appears in Gaia DR4 data. Several catalogue services were down or rate-limited, so this is 'not found in these sources on this date'."
reported_to: "not yet"
---

## Summary

A K giant at 2.6 kpc in the southern Galactic plane (l = 329.7°, b = −2.8°, G = 14.0) shows a 0.11 mag
ellipsoidal light curve in Gaia DR4 and a 22.22-day radial-velocity orbit with K1 ≈ 83–84 km/s in the Gaia DR4
epoch RVs, giving a mass function f(M) ≈ 1.3–1.4 Msun. The giant's radius (10.4 ± 0.9 Rsun from the
bias-corrected parallax) and the large ellipsoidal amplitude together require a low-mass, nearly Roche-filling,
**stripped** giant (0.26–0.54 Msun). The companion must then be at least ~1.5 Msun (2 sigma) and is most likely
1.8–2.2 Msun. No light from it is detected in Swift/UVOT UV images, SkyMapper colours, the Gaia RVS spectra, or
the light curve.

**This is a candidate, not a detection of a compact object.** A stripped giant with an apparently dark,
heavier companion is exactly the configuration of earlier claims (the "Unicorn" and "Giraffe") that turned out
to hide luminous companions. A single luminous main-sequence companion is now excluded, but a hierarchical inner
pair of ~0.9 Msun dwarfs or a faint ~1.8 Msun subgiant could still mimic it. High-resolution spectroscopy is
needed. The full analysis, including the weak points and negative results, is laid out below.

## How it was found

This came out of the Skydex hunt "Ellipsoidal variable stars with dark compact companions". We tested the
photometric mass ratios in Gaia DR4 `vari_compact_companion` (vcc) against the Gaia DR4 per-transit (epoch)
radial velocities, which earlier Skydex work on vcc does not use.

| Stage | Stars |
|---|---|
| All vcc candidates in Gaia DR4 | 6,224 |
| Photometric modified minimum mass ratio (mMMR) 3-sigma lower bound > 1 | 366 |
| ≥ 6 RVS transits | 112 |
| ≥ 6 *valid* epoch RVs (most are too faint) | 23 |
| Pass frozen cuts C1–C5 | 3 |
| Survive vetting | 1 (this star) |

Frozen cuts (written before any fit; full text in `PREREGISTERED_RULES.md`): C1 Δχ² ≥ 30 and K/σK ≥ 5 at the
photometric period; C2 f(M) ≥ 0.5 Msun with bootstrap 16th percentile ≥ 0.3; C3 K ≥ 0.6 × K predicted from mMMR;
C4 not SB2; C5 RUWE < 1.4 and ipd_frac_multi_peak ≤ 5.

**Amendment made after seeing data:** after the benchmark (and before any main-sample fit), we added a local
period refinement around the photometric period, because a 1e-4 d period error destroys phase coherence across
~2000 d of RVS epochs. After the null controls (below) showed that C1 alone does not reject long-period
large-amplitude stars, we **added** a blind RV periodogram and a light-curve/RV phase test. Those two tests were
not pre-registered for the main search.

The other two survivors: 6769626438624892288 (K giant, P = 22.0 d, f(M) = 0.67 Msun) is a weaker lead whose
blind periodogram peak is not unique (Δχ² 831 vs 814 at 29.0 d); 4089735513582395776 (F star, P = 0.768 d) was
rejected as unconstrained with only 7 RVs and is a known eclipsing binary.

## Evidence

**Benchmark (RV half of the pipeline only).** Two known dark-companion ellipsoidals with Gaia DR4 epoch RVs are
recovered blind at their literature periods: LAMOST J2354+3356 (f = 0.57 vs ~0.50 Msun published) and 2MASS
J1527+3536 (f = 0.125 vs 0.131 Msun). **The photometric (vcc) half could not be benchmarked blind**: none of the
classic quiescent BH/NS ellipsoidals (A0620-00, V404 Cyg, Cen X-4, GRO J1655-40, XTE J1118+480, V4641 Sgr, 2MASS
J0521+4359, J1527+3536, J2354+3356) is in Gaia DR4 vcc.

**Orbit.** Blind 1–200 d RV periodogram: top peak at 22.21–22.23 d, well ahead of the next distinct peak
(Δχ² 2153–2164 vs 1666–1679 at ~16.2 d). It matches the independent vcc photometric period (22.222 d). Odd and
even epochs give consistent amplitudes (K = 85.6 ± 5.1 and 81.7 ± 5.3 km/s). Split by time, the first half gives
K = 101 ± 21 and the second half 84.1 ± 4.1 km/s (consistent within 1 sigma; the first half is poorly
constrained).

**Ellipsoidal, not spots.** In the RV-defined phase, the Gaia G light curve is dominated by the cos 2φ term
(+0.1089 ± 0.0027) with light maxima at RV quadrature (sin 2φ = 0.006 ± 0.003). The cos φ / sin φ terms are small
(A2/A1 ≈ 6–9), and the deeper minimum falls at the giant's superior conjunction, as gravity darkening predicts.
Split into three blocks over ~5 years (Gaia time 2014–2019), A2 = 0.107 ± 0.008, 0.107 ± 0.002 and
0.104 ± 0.004, with phase stable to ≤ 0.021 P. Spots would evolve and sit mostly in the cos φ term. The Gaia DR3
classifier label "RS" (score 0.25) is therefore most likely a misclassification. The BP/RP amplitude ratio is
1.11 ± 0.09 (no colour dilution).

**The giant is stripped.**
- Parallax: DR4 parallax corrected with DR4's `tentative_parallax_bias` (−0.061 mas; sign checked on 2,000 DR4
  quasars, median corrected parallax −0.006 mas) gives 0.391 ± 0.020 mas, d = 2.56 kpc, consistent with
  GSP-Phot's 2.61 kpc.
- With A_G = 1.30 ± 0.10, Teff = 4800 ± 100 K and BC_G = −0.25 ± 0.06: R = 10.35 (9.5–11.3) Rsun, L ≈ 51 Lsun.
- A synchronous Roche model (gravity darkening β = 0.08, linear limb darkening u = 0.65) fitted to the G-band
  ellipsoidal semi-amplitude 0.1075 ± 0.003, over M1 = 0.2–1.6 Msun, i = 40–90°, three radii and three f(M)
  values: all 77 acceptable models (2 sigma, 15% model systematic allowed) have M1 = 0.3–0.4 Msun and
  R/R_L = 0.88–0.97. The predicted unequal-minima depth (0.014–0.068) brackets the observed 0.032.
- Roche-lobe density argument (Paczyński): for the parallax radius, M1 ≈ 0.26–0.54 Msun. A normal 0.9 Msun giant
  would need R = 13.6 Rsun, i.e. a parallax of 0.283 mas, 5 sigma below the corrected value.

**No luminous companion detected.**

| Test | Result | What it can and cannot rule out |
|---|---|---|
| Swift/UVOT archive (field of unassociated Fermi source 4FGL J1615.5-5434, 2019–2022; target 4.9′ from the 4FGL position, outside its 95% ellipse) | UVM2 not detected (3σ > 19.3); UVW2 0.054 ± 0.023 c/s (2.4σ, 3σ limit 20.3); U = 17.7 ± 0.2 | Giant alone predicts U ≈ 17.2, i.e. no U excess. A 2.0 Msun A0–A1 MS star predicts UVW2 ≈ 17.1 (excluded overwhelmingly); a 1.7 Msun A7 star predicts UVW2 ≈ 19.2 (~6σ above the measured flux; ±0.5–0.7 mag systematic from intrinsic colours and the UV extinction law). The G = 12.9 neighbour 26″ away is strongly detected in all filters, validating the photometry. |
| SkyMapper u−g, v−g vs 30 blind-selected control giants (same Teff, logg, [M/H]; l = 300–350°, \|b\| < 6°; constant RVs) | u−g residual −0.14 ± 0.19 (z = −0.7); v−g −0.04 ± 0.15 | Blackbody estimates: 2.0 Msun MS disfavoured at ~3.6σ, 1.7 Msun at ~2.1σ. Crude (blackbody colours). |
| Second line system in 27 Gaia RVS epoch spectra (CCF in companion frame, mass ratios 0.1–1; unphysical negative ratios as null) | max S/N 1.0–1.4; null gives 0.7–1.3 | Injection: a Giraffe-like cool companion with ≥ 25% of RVS light would give S/N ≈ 5. A faint hot star is poorly constrained by RVS alone. |
| CaT equivalent-width dilution and Paschen index vs controls | EW 0.865 vs 0.851 ± 0.043 nm (z = +0.3); Pa14 0.008 vs 0.011 ± 0.023 | Weak: a 20% hot-star injection changes EW by only −1.3σ. |
| Eclipse when the companion passes behind the giant (expected for i ≳ 75° if luminous) | No extra dip; that minimum is 3–4% shallower | Gaia epoch photometry only. |
| Gaia flags | fraction_double_lined = 0, rv_assumed_sb2 = false, no emission lines, RUWE 1.02, ipd_frac_multi_peak 0 | — |
| X-ray / radio | eRASS1 and 2RXS cover the field: no source. 2SXPS, 4XMM, Chandra, SUMSS, RACS, GLEAM: no row within 10′ (coverage not verified) | Non-detection is not informative at 2.6 kpc for a quiescent compact object. |

## Measured

- Gaia DR4 5931796001411431808; RA 243.870731, Dec −54.661153 (ICRS); G = 14.03 (DR3), BP−RP = 1.81; RUWE 1.02.
- Epoch RVs: 35 RVS transits in the Gaia DR4 DataLink product; 28 have `rv_validity_flag` true, of which one is
  flagged as an outlier (`outlier_status` 3) and excluded, leaving 27 used, spanning 1374 d. Median formal error 6.1 km/s; rms about the orbit 10.6–11.4 km/s (χ²_red = 3.1 without
  jitter).
- Orbit (circular), two independent fits:
  - Hunt pipeline (local period refinement, bootstrap): P = 22.208 d, K1 = 82.6 ± 2.6 km/s, f(M) = 1.30 Msun
    (bootstrap 16th percentile 1.21).
  - Independent refit (`rv_fit_independent.py`; 8.9 km/s jitter fitted so χ²_red = 1): P = 22.2227 ± 0.0071 d,
    K1 = 84.2 ± 3.6 km/s, γ = −96.4 ± 3.2 km/s, f(M) = 1.38 Msun (16–84%: 1.21–1.56; 2.5%: 1.07).
  - The two periods differ by ~2σ; the vcc photometric period is 22.222 d.
- Ellipsoidal G-band flux semi-amplitude A2 = 0.1075 ± 0.003 (≈ 0.11 mag); unequal-minima depth 0.032.
- vsini (projected rotation), measured by us from stacked Gaia RVS spectra calibrated on 30 control giants:
  21 (+14/−9) km/s with the stack aligned on the epoch RVs; 38–41 km/s with the stack aligned on the orbit model
  (see Weak points). Gaia DR4 has no valid vbroad for this star.
- Gaia GSP-Phot (XP): Teff 4803 K, logg 2.38, [M/H] −0.14, A_G 1.30, d 2.61 kpc.
- Gaia GSP-Spec (RVS): Teff 5180 K, logg 2.43, [M/H] −1.57 (uncalibrated logg 5.26; considered unreliable, and the
  low [M/H] is reproduced by orbital smearing of the combined spectrum).
- Corrected parallax 0.391 ± 0.020 mas.
- Swift/UVOT: U = 17.7 ± 0.2; UVW2 0.054 ± 0.023 c/s; UVM2 3σ > 19.3 mag (Vega).

## Inferred

All masses below assume a circular, synchronised, tidally locked binary and a single companion.

- Giant: R = 10.35 (9.5–11.3) Rsun from parallax + extinction + bolometric correction; M1 = 0.26–0.54 Msun from
  Roche filling, assuming the GSP-Phot extinction and Teff are right. Single-star masses from FLAME/GSP-Phot
  (~1.0 Msun) assume normal evolution and do not apply to a stripped star.
- Companion: M2 ≥ 1.48 Msun for the most conservative combination (f(M) 2.5th percentile 1.07, M1 = 0.26,
  i = 90°); M2 ≥ 1.70 Msun at the 1σ f(M) floor (1.21); best estimate 1.8–2.2 Msun at i = 80–90° from the Roche
  amplitude fit (2σ range 1.7–3.6 Msun).
- Mass ratio q = M2/M1 ≈ 4–7 from parallax + Roche geometry. The measured vsini (21 km/s, giving q ≈ 6 in the
  joint vsini/amplitude Roche grid) agrees, but its 1σ range alone (q ≈ 2.5 to the Roche limit) cannot exclude a
  normal giant.
- If the companion is a single dark object, a mass of 1.5–2.2 Msun makes it a heavy neutron star or a low-mass
  object in the neutron-star/black-hole mass gap. It is above the white-dwarf maximum (~1.4 Msun) in all cases
  quoted here, but only marginally (~1.5 Msun) at the most conservative 2σ floor.

## Weak points and negative results

- **The mMMR selection barely enriches for heavy companions.** A control sample of low-mass-ratio vcc stars
  (mMMR_3σ < 0.7; 73 fitted) passes the same cuts at 4/73 (5.5%), against 3/23 (13%) in the main sample
  (p ≈ 0.2). All 4 control passes are giants with P = 18–39 d, one of them the sibling of a previously refuted
  Skydex candidate. High-f(M) ellipsoidal giants are common in vcc regardless of mMMR, and most such systems in
  the literature turned out to be luminous-companion impostors. This star stands out because of the follow-up
  tests, not because of its selection.
- **Population result: vcc mass ratios are overstated for short periods.** Of 18 short-period (P < 2 d)
  main-sample stars with RV fits, 8 have K < 0.6 K_pred (median K/K_pred = 0.64, against 1.17 for the
  low-mMMR comparison sample). For most of them the large photometric mass ratio is not supported by the RVs.
- **Null controls on the RV fit.** Wrong period (1.37P + 0.11 d): 2/23 pass C1–C3. Shuffled time stamps (10 per
  star): 2/230 pass. In every case the star that passes is one of the two long-period giants (including this
  one), at a much worse fit (χ²_red 37 and 17 vs 3.0 and 4.4 at the true period). C1 alone is therefore not a
  sufficient control for large-K stars. The blind periodogram and the light/RV phase test were added afterwards
  to cover this.
- **Unexplained RV jitter.** The epoch RVs scatter about the orbit by ~10.6–11.4 km/s rms against 6.1 km/s
  formal errors (controls show χ²_red ≈ 1.1). Possible causes include deblending (57 of 95 RVS CCD spectra were
  deblended; brightest neighbour G = 12.9 at 26″), line-profile distortion, or a third body. We cannot
  distinguish these.
- **Two vsini methods disagree** (21 vs ~40 km/s). The orbit-aligned stack is likely smeared by the jitter above.
  40 km/s with synchronous rotation would need R ≥ 17.5 Rsun, which conflicts with the parallax radius at > 6σ,
  so we prefer 21 km/s, but this is an argument, not a measurement.
- **Phase coverage is uneven.** No RV epoch falls between phases 0.07 and 0.31, and only one between 0.81 and 1.0;
  the RV-maximum side of the orbit rests on 3 epochs. K, and hence f(M) ∝ K³, could shift with better coverage.
- **The giant's mass rests on the parallax distance and extinction.** The GSP-Phot logg (2.38) implies ~0.9 Msun.
  We argue this logg is driven by single-star isochrone priors and is not an independent gravity, but we could not
  retrieve the independent XP catalogues (Andrae+2023, Zhang+2023) because VizieR/CDS were unreachable.
- **The UV and colour limits use approximate intrinsic colours and blackbody spectra**, with ±0.5–0.7 mag
  systematic uncertainty in the UVOT predictions.
- **Light curve from Gaia only.** TESS (7 sectors) is unusable: its 21″ pixels are dominated by the G = 12.9
  eclipsing binary 26″ away (2.97/5.93 d) and by scattered light. ASAS-SN, VVV/VVVX and DECaPS light curves were
  not attempted.
- **Close neighbours.** Gaia DR3 lists a G = 17.05 star at 2.5″ (~3 mag fainter, ~6% of the target's G flux) and
  a G = 16.14 star at 8.6″. Gaia's per-source photometry should separate the 2.5″ star, but it may enter the RVS
  window and the SkyMapper/UVOT apertures. Leakage into the photometry would dilute the ellipsoidal amplitude,
  which would make the true amplitude, and the case for a stripped giant, stronger rather than weaker. It could
  also contribute to the excess RV jitter. Not modelled.
- **Not excluded:** (1) a hierarchical inner binary of two ~0.85–1.0 Msun dwarfs (~6% of the RVS light, faint in
  the UV); (2) a ~1.8 Msun star in the Hertzsprung gap or a subgiant at ≲ 15% of the RVS light; (3) an exotic
  double white dwarf.
- **No Fermi association claimed.** The UVOT data exist because Swift tiled the unassociated source 4FGL
  J1615.5-5434, but the target lies outside its 95% error ellipse.

## Confidence

**Judgement call, not computed:** roughly 25–50% that high-resolution spectroscopy confirms a single dark
companion. In favour: the stripped giant is well constrained by parallax + Roche geometry; the companion is well
above 1.4 Msun in the best-fit range; archival UV data exclude a single luminous main-sequence companion (the
explanation for earlier impostors); the light curve is stably ellipsoidal; no prior report exists. Against: most
published dark-companion candidates around giants turned out to be impostors; an inner dwarf binary or faint
subgiant cannot be excluded with archival data; the RVs show unexplained extra scatter and uneven phase
coverage; the vsini measurement is too uncertain to help on its own.

## Left out

- 6769626438624892288 (weaker lead, non-unique period) and 4089735513582395776 (unconstrained, known EB): listed
  in `main_sample_pass_C1to5.csv`, not claimed.
- TESS photometry: dropped as unusable (contaminated by the neighbouring eclipsing binary).
- 8 of 35 RVS transits: 7 with `rv_validity_flag` false (`rv_invalid_reason` 512; values range from −399 to
  +690 km/s, two of them also flagged as outliers) and 1 valid transit flagged `outlier_status` 3 (−17.4 km/s,
  which lies close to the other RVs near phase 0). All are kept in the attached file and excluded by the fit
  script's filter.
- Raw bulk inputs are not committed (repo size limits, and .npy/FITS are not allowed): the 890 KB parent table,
  the other vcc join tables, epoch RVs and RVS spectra of the other stars and the 30 control giants, TESSCut and
  Swift/UVOT images, and intermediate .npy grids. `README.md` in the code folder lists which script re-fetches
  each. One intermediate (`E_lead.npy`, the target's epoch spectra) was saved in an interactive step that was not
  kept as a script.

## Open questions

- **Decisive test:** 2–3 epochs of high-resolution (R ≳ 40,000), high-S/N (≳ 100) optical spectra near opposite
  quadratures (P = 22.2227 d), e.g. UVES, FEROS or HARPS. This would (1) search for a second or third line system
  down to ~2–3% of the light, testing the inner-binary and subgiant scenarios; (2) measure vsini to ~±1 km/s,
  giving q independently of distance; (3) look for the CNO/Li signatures of a stripped giant; (4) fill the RV
  phase gap and test the excess jitter.
- A dedicated Swift/UVOT UVW2/UVM2 observation would tighten the hot-companion limit.
- A light curve that resolves the 26″ neighbour (VVV/VVVX Ks, DECaPS, ground-based imaging) would firm up the
  ellipsoidal amplitude that the mass estimates depend on.
- Gaia DR5 epoch RVs would extend phase coverage.

## Reproduce

- All analysis code is attached under `findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion/` (main search at the top level, follow-ups in
  `followup/`), with `README.md` giving the run order and which script produced each number.
- Quick check: `cd findings/code/gaia-dr4-5931796001411431808-stripped-giant-dark-companion && python3 rv_fit_independent.py epochrv/5931796001411431808.csv` reproduces the
  independent orbit, f(M) percentiles and split-half amplitudes quoted above from the attached Gaia DR4 file.
- The search itself: `python3 parent.py`, `python3 aux.py`, `python3 fetch.py ids_main.txt` (and `ids_null.txt`,
  `ids_bench.txt`), then `python3 run.py ids_main.txt`. Pre-registered rules: `PREREGISTERED_RULES.md`.
- Analysis performed 2026-12-15 with Python 3.13, numpy, scipy, pandas, astropy 8.0.3, astroquery 0.4.12, pyvo.
  Scripts were written by AI agents during the search and are research code, not a polished package.

## Corrections

- 2026-12-15: first posted.
