# Frozen selection & test rules (written 2026-12-15 before inspecting any epoch-RV fit result)

Parent sample: gaiadr4.vari_compact_companion with mod_min_mass_ratio_three_sigma > 1 (N=366).
RV sub-sample: gaia_source.rv_nb_transits >= 6 (N=112); epoch RVs from DataLink EPOCH_PARAMETERS_RVS_SINGLE.
Epoch cleaning: keep rv_validity_flag == true, radial_velocity finite, outlier_status == 0 (if all flagged, keep valid).
Need >= 6 clean epochs.

Test (kinematic test of the photometric mMMR):
 - Fit v(t) = gamma + K cos(2pi(t-T)/P) with P fixed to the vcc photometric period, gamma, K, T free
   (circular; ellipsoidal systems are tidally circularised). Grid in phase + linear LSQ.
 - Error-scaled: report chi2 of constant vs sinusoid; Delta-chi2 significance; K uncertainty by bootstrap (200).
 - f(M) = P K^3 / (2 pi G).
 - Predicted K for a companion of mass q_min*M1 at i=90 deg, M1 = FLAME mass if present else 1.0 Msun.

Candidate (dark compact companion) criteria, all required:
 C1  Delta-chi2(sinusoid vs const) >= 30 AND K/sigma_K >= 5 at the photometric period
 C2  f(M) >= 0.5 Msun (lower 16th percentile of bootstrap >= 0.3 Msun)
 C3  K_obs >= 0.6 * K_pred(q = mmmr3, i=90)   (kinematics consistent with heavy companion)
 C4  rv_assumed_sb2 false and no SB2 solution in nss_two_body_orbit
 C5  RUWE < 1.4 and ipd_frac_multi_peak <= 5 (no resolved blend)
Then per-survivor vetting: SIMBAD/VSX/arXiv, CMD position, TESS/ZTF period check if feasible,
check vs Skydex llms.txt.

Null control: repeat the identical fit on the same epoch RVs at (a) shuffled time stamps (10 shuffles per star)
and (b) a wrong period P*1.37+0.11 d; count how many pass C1-C3. Also compare with a period-folded
null on vcc stars with mmmr3 < 0.7 (low-q ellipsoidals; expected to pass C2/C3 rarely).

Benchmark: apply the epoch-RV fit to known dark-companion ellipsoidal systems with Gaia DR4 epoch RVs
(none of the classic quiescent BH/NS ellipsoidals is in DR4 vcc; cone search done) and compare K, f(M)
to literature.

## Amendment 1 (2026-12-15, after benchmark J2354 only, before any main-sample fit)
The benchmark showed that a period error of ~1e-4 d de-phases ~2000 d of Gaia RV epochs (J2354: K=61 at
literature P=0.4795 vs K=225 at P=0.479917 from a local search). Therefore: for each star, P is refined by a
local sinusoid periodogram on the RVs within P_vcc +/- max(5 sigma_P, 2e-4 P) [grid step 1/(20 T)];
the RV-best period must stay inside that window. All criteria C1-C5 are then applied at that refined P.
The null control uses the same local search around the wrong period / on shuffled times (same trials factor).
Strict epoch cleaning (rv_validity_flag true) is primary; a "relaxed" variant (any finite RV with
error < 25 km/s) is reported separately and never alone qualifies a candidate.


---

# Follow-up decision rules for Gaia DR4 5931796001411431808 (written before running any follow-up test)
Luminous-companion impostor favoured if ANY of:
 L1 SED: a two-component (giant + hot star) fit improves chi2 by >= 25 (dof 2) over a single giant and
    the hot component contributes >= 10% of flux at 450 nm; or UV/blue (SkyMapper u/v, XP <450nm) excess > 3 sigma.
 L2 RVS epoch spectra: a second CCF/broadening-function peak moving in anti-phase, or a residual line system
    after shifting to the giant's rest frame, at >= 5 sigma.
 L3 vbroad >> synchronised value (2 pi R sin i / P), or vbroad varying in phase with RV (blending signature).
 L4 TESS/ground light curve: an eclipse-like dip at the companion-behind-giant conjunction deeper than 1%.
Dark-companion case strengthened (not proven) if none of L1-L4 trigger AND Roche model needs M2 >= 1.4 Msun
over the allowed (M1, i) range. Any detection in X-ray/radio is noted but non-detection is not evidence at 3 kpc.
Controls: apply identical SED and RVS-CCF analysis to a comparison single red-clump/RGB giant of similar G,
colour and sky region with constant Gaia RVs (selected blind by query), and to benchmark J2354 (known SB1, dark companion).


---

# Second follow-up: pre-registered predictions & rules (written before measuring vsini or seasonal splits)
Observables: K1 = 82.6 +/- 2.6 km/s, P = 22.2078 d, G-band ellipsoidal flux semi-amplitude A2 = 0.1075 +/- 0.003.
Synchronised rotation: vsini = K1 (R1/a)(1+q)/q  (circular, synchronous, aligned spin).
Predictions (Roche model, i ~ 85 deg):
  stripped giant (M1 0.3-0.4, q 5-6, R1/a ~ 0.22-0.23): vsini ~ 21-23 km/s AND A2 ~ 0.10-0.11
  normal giant (M1 0.9, q ~ 2.6, needs R1/a ~ 0.27+ to reach A2) : vsini ~ 30 km/s (R1/a=0.27) ; if R1/a~0.20 (R=9.9) then vsini~22 but A2~0.03
=> vsini alone only discriminates if precision <= ~15%. Rule: report q constraint from joint (vsini, A2) Roche grid; if the
vsini 1-sigma interval spans both predictions, declare the test non-discriminating.
Calibration: identical stacking/fitting on 30 control giants, with injected rotational broadening (0,10,20,30,40 km/s)
and per-epoch velocity jitter equal to the lead's RV-residual rms. Lead vsini derived from the calibration curve.
Spot test: Gaia G epoch photometry split into 3 time blocks; ellipsoidal requires A2 and phase(A2) consistent within 3 sigma
across blocks and A2 >> A1 in each. Fail if A2 differs > 3 sigma or phase shifts > 0.05.
Mass tension: Roche-lobe minimum mass M1 >= 4 pi^2 R^3 / (0.0986 G P^2) (Paczynski); compute R needed for 0.9 Msun at R/RL=0.9.
