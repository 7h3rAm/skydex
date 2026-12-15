---
parent: lofar-dr3-j0902-4534-orc
id: live-lotss-flux-morphology-audit
title: "Live LoTSS audit downgrades ORC claim: 1.9x uncleaned 6\" flux inflates α, DR2=DR3 noise (r=0.985), bipolar double-arc on BCG"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-15"
summary: "Source is real (4 LOFAR nights) and novel, but uncleaned 6\" residuals inflate S_144 1.9x (true 20\"=10.0 mJy → ordinary α<-0.63), DR2/DR3 sky noise is r=0.985 correlated, bipolar double-arc beats ring (ΔBIC=+56–71, SE gap +1.8σ), and the z=0.3952 BCG touches the SE arc."
reproduce:
  command: "Inspect live LoTSS DR3/DR2 6\" & 20\" Jorsater-van Moorsel flux audit, DR2-DR3 noise correlation, 16-phase subsampled 2D model selection, 6\" gap covariance SNR, and Legacy/SDSS host checks in audit_results.json"
  files:
    - path: findings/followups/lofar-dr3-j0902-4534-orc/code/live-lotss-flux-morphology-audit/audit_results.json
      label: Live LoTSS DR3/DR2 flux, noise-correlation, 2D ring-vs-double/bipolar BIC, optical host, and null-control audit metrics
  data_inputs: "Live LOFAR LoTSS DR3 & DR2 6\" and 20\" cutouts plus 4 single-night pointings (P134+44, P138+45, P137+47, P133+47); Legacy Surveys DR9 North Tractor catalogs (tractor-1353p455, 1357p455) & DR10 imaging; SDSS DR18; VLASS 3 GHz, FIRST, NVSS; De Gasperin et al. (2026, arXiv:2602.18294) & SIMBAD."
images:
  figure: findings/followups/lofar-dr3-j0902-4534-orc/assets/live-lotss-flux-morphology-audit/figure.webp
  figure_caption: "Independent live audit of J0902+4534: (Left) Legacy DR10 + live LoTSS DR3 6\" contours showing the massive z_spec=0.3952 WH24 BCG (red circle) sitting directly on the SE arc tip, with 5/15 >=5σ knots near galaxies; (Center) live CLEANed DR3 20\" map (true S_144 = 10.0 ± 0.5 mJy, peak 13.5σ) showing two opposing curved arcs rather than a closed ring; (Right) azimuthal SNR profiles at 6\" and 20\" showing strong bipolar m=2 modulation (m2=0.56) and an undetected SE gap at 6\" (+1.83σ)."
evidence:
  - label: Source real & novel
    value: "Byte-exact live LoTSS match; 4 genuinely independent nights (sky noise r=0.09-0.32, ring r=0.60-0.92); hollow interior (+0.49σ); 0 hits in De Gasperin+26, Mostert+24, SIMBAD"
  - label: 1.9x uncleaned flux bug
    value: "Convolving uncleaned 6\"->20\" gives 20.87 mJy vs true CLEANed DR3 20\" S_144 = 10.00 ± 0.46 mJy (DR2 20\" = 10.09; pixel ratio 0.548); collapses α < -0.99 to ordinary α < -0.63 (or -0.73)"
  - label: Bipolar double-arc
    value: "DR2 vs DR3 6\" sky noise r=0.9847 (not independent); uniform ring loses to 12p FR-II in χ² (-17.7) & AIC (-7.7); bipolar quad/2-arc beats uniform ring by ΔBIC=+56-71; 6\" SE gap=+1.83σ"
  - label: BCG & strawman nulls
    value: "Center galaxy (4.7\") is tiny r=22.68 smudge (~30% chance); massive z=0.3952 BCG (r=18.51, log M*=11.62) sits 27.7\" SE on arc tip at +3.48σ (+4.25σ <3\"); null doubles 4-45x higher SNR"
---

## Verdict: Partially Supported / Downgraded — Real, Novel Diffuse Hollow Double-Arc (Group Shocks or Revived Fossil Bubble), NOT a Confirmed Canonical ORC

Independent verification against live `lofar-surveys.org` LoTSS DR3/DR2 cutouts, Legacy Surveys DR9 North Tractor catalogs, SDSS DR18, VLASS/FIRST/NVSS, and `arXiv:2602.18294` confirms that **`J0902+4534` is 100% real, authentic, and genuinely novel** (byte-for-byte match to live LOFAR FITS; confirmed across 4 genuinely independent single-night pointings with sky-noise `r = 0.09–0.32` and ring `r = 0.60–0.92`; hollow interior `+0.49σ`; optically empty SW diffuse component; 0 hits in De Gasperin+2026, Mostert+2024, or SIMBAD). However, **five major quantitative and physical claims fail hostile scrutiny**:

## 1. Five Critical Failures Caught on Live Data

1. **Textbook `1.9×` Jorsater–van Moorsel (1995) uncleaned-residual flux error destroys the "ultra-steep `α < −0.99`" claim:**
   - Bright CLEANed field sources in the same `12′` LoTSS DR3 tile show consistent `6″` vs. `20″` fluxes (`S_20 / S_6 = 0.915` and `0.896`).
   - By contrast, J0902+4534 (`peak = 0.49 mJy/b` at `6″`, largely below the `6″` CLEAN mask threshold) yields `20.87 mJy` (`peak = 2.59 mJy/b`) when the uncleaned `6″` map is convolved to `20″`, whereas the actual **CLEANed `DR3 20″` map (`13.5σ` peak)** gives **`S_144 = 10.00 ± 0.46 mJy` (`peak = 1.54 mJy/b`)**, confirmed by `DR2 20″ = 10.09 ± 0.50 mJy` and single-night `20″` maps (`P134+44 = 10.47`, `P138+45 = 9.96`, `P137+47 = 9.02 mJy`; median pixel ratio `actual_20″ / conv_6→20″ = 0.548`).
   - Combining true `S_144 ≈ 10.4 mJy` (`P_144 ≈ 5.7 × 10^24 W/Hz`, half the claimed value) with the live NVSS `3σ` upper limit (`2.48 mJy` over `3.5` beams within `r <= 50″`; or the parent's `1.98 mJy`) lowers the spectral-index bound to **`α(144→1400 MHz) < −0.63` (or `< −0.73`)** — completely indistinguishable from an ordinary synchrotron radio galaxy (`α ≈ −0.7` to `−0.8`).

2. **"Independent LoTSS DR2" is `98.5%` correlated in pure background sky noise:**
   - Reprojecting live `DR2 6″` onto `DR3 6″` gives **`Pearson r = 0.9847` in pure blank sky (`55″–110″`)** and `r = 0.9942` on the ring. Both mosaics reprocess the same 2018–2019 visibilities (`ddf-pipeline v3.1` vs. `v2.2`), so DR2 `ΔBIC` is not an independent confirmation.

3. **Morphology is a strongly bipolar double-arc with an undetected `6″` SE gap, not a closed uniform ring:**
   - Even dividing RSS by `ppb = 18.13` as in the author's code, the uniform thin ring (`7p`) has **worse raw `χ²` and `AIC`** than the 12p straight two-lobe model `FR2_ELL_FREE`: on clean background RMS (`57.9 μJy/b`), `χ²_ring = 545.6` vs. `χ²_fr2 = 527.9` (`Δχ² = −17.7`, **`ΔAIC = −7.7` favoring FR-II**; `ΔBIC = +11.3` comes purely from the `+28.9` BIC penalty). Across 16-phase `6″`-subsampled near-independent pixel grids, median `Δχ² = −25.5`, `ΔAIC = −15.5`, and `ΔBIC(Ring vs FR2)` drops to **`+4.0`** (IQR `+1.7` to `+10.0`).
   - Meanwhile, bipolar modulated-ring (`QUAD_RING`, `m2 = 0.56`) and `TWO_CURVED_ARCS` (`FWHM = 110°` per arc) models crush the uniform ring by **`Δχ² = 68–88`, `ΔBIC = +56 to +71`** (`+81.8` subsampled).
   - On the fitted ellipse in `DR3 6″`, exact covariance-weighted integrated SNRs give NE arc `+12.91σ` (`4.22 mJy`) and SW arc `+16.72σ` (`6.21 mJy`), while the **SE gap (`PA 105°–145°`) is statistically undetected at `+1.83σ` (`+1.52σ` over `115°–145°`)** and the NW gap (`295°–330°`) is marginal `+3.00σ`. Zeroing out both gaps in `DR3 6″` and convolving to `20″` still injects **`+1.45σ` to `+1.48σ`** of pure beam spillover — roughly half the claimed `20″` gap signal.

4. **No massive central host galaxy, and the off-center `z_spec = 0.3952` BCG is NOT radio-quiet:**
   - The `4.7″` central object (`SDSS J090205.91+453410.2`) is a tiny `r = 22.68, g − r = +0.82, W1 = 21.71` dwarf/background galaxy (~48× fainter in `r` and ~75× fainter in `W1` than the BCG, no `z_spec`, ~30% chance alignment).
   - The **only** massive elliptical (`r = 18.51, W1 = 17.02, log M_* = 11.62`) and only `z_spec = 0.3952` galaxy (`WH24 BCG`) sits **`27.7″` SE (`PA = 141°`) directly on the tip of the southern arc** with **`LOFAR 6″ = +3.48σ` (`+4.25σ` within `3″`)**, refuting the `"radio-quiet BCG"` claim. Additionally, `5/15` `>=5σ` `6″` knots sit within `3″` of Legacy/WISE galaxies (including the `#2` `8.46σ` and `#3` `7.81σ` NE/NNW knots).
   - **Physical implication:** Two opposing `~110°–140°` diffuse arcs (`368 × 277 kpc`, `S_144 ≈ 10.4 mJy`, `α < −0.63`) with an active massive `z = 0.3952` BCG touching the SE arc tip strongly favor **group-merger double curved shocks / mini-relics** or a **detached/buoyant remnant AGN bubble / revived fossil plasma**, rather than a canonical single-host central-outburst ORC.

5. **Mismatched strawman null controls:** The 15 "real extended diffuse doubles" in `null_controls_catalog.json` have median `S = 50 mJy` and **median peak SNR `28.8σ` (`13.7σ–347.2σ`)** vs. J0902+4534's `7.6–8.5σ` peak (`ΔBIC ∝ SNR²`), leaving false positives among low-SNR (`5–10σ`) diffuse bent-tail, remnant, or double-relic sources uncalibrated.

## 2. Decisive Next Tests
Deep 400–1400 MHz continuum + polarization (uGMRT Band 3/4, VLA L-band, or LOFAR LBA 54 MHz) is required to measure the *actual* spectral index (`α` ultra-steep vs. ordinary `-0.7`) and magnetic-field orientation (tangential B-field around merger shocks/ORC shell vs. radial/helical B-field linked to the SE BCG), alongside optical spectroscopy of the `r = 22.68` central galaxy and group members.
