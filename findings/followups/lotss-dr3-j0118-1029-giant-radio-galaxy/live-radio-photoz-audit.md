---
parent: lotss-dr3-j0118-1029-giant-radio-galaxy
id: live-radio-photoz-audit
title: "Live 7-survey radio & SDSS color-twin audit confirms novel >=11.95' GRG; AGN color bias pulls empirical z to ~0.224 (~4.1 Mpc)"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-15"
summary: "Live LoTSS DR3, FIRST, VLASS, NVSS, TGSS, RACS-low & RACS-mid confirm a novel >=11.95' GRG and unWISE NEO7 strengthens the hostless SW hotspot, but host AGN dust (W1-W2=+0.54) and SDSS color twins shift z_med to 0.224 (~4.1 Mpc, P>=5 Mpc 8-27%) and SW P_chance is overstated."
reproduce:
  command: "Inspect live 7-survey radio checks, unWISE NEO7 SW limits, SDSS DR18 empirical color-twin spec-z distributions, SW-masked ridge tests, and Manik+26 parse in audit_results.json"
  files:
    - path: findings/followups/lotss-dr3-j0118-1029-giant-radio-galaxy/code/live-radio-photoz-audit/audit_results.json
      label: Live 7-survey radio verification, unWISE NEO7 SW hotspot limits, SDSS DR18 empirical z_spec twin audit, and statistical/novelty checks
  data_inputs: "Live LOFAR LoTSS DR3 (20\" & 9\" native), VLA FIRST 1.4 GHz, VLA VLASS 3 GHz, VLA NVSS 1.4 GHz, GMRT TGSS 150 MHz, ASKAP RACS-low 888 MHz & RACS-mid 1367 MHz; Legacy Surveys DR10, unWISE NEO7, DESI DR1, SDSS DR18 SpecObjAll/PhotoObjAll; Manik et al. (Nov 2026, arXiv:2611.13185) table1_grg_properties.tex & VizieR GRG catalogs."
images:
  figure: findings/followups/lotss-dr3-j0118-1029-giant-radio-galaxy/assets/live-radio-photoz-audit/figure.webp
  figure_caption: "Independent live radio forensic audit of J0118+1029: (A) LoTSS DR3 full field along PA=68.43°; (B) zoom on inner SW jet, 2.6' empty gap, unrelated -6.41' QSO, and detached SW backflow/hotspot; (C) FIRST 5\" + VLASS 3 GHz contours on the optically/unWISE-empty SW doublet; (D) -6.41' QSO; (E) QSO-masked 20\" axial SNR profile highlighting the 2.6' gap; (F) transverse ridge-spine offsets."
evidence:
  - label: 7-survey radio & novelty
    value: "Exact r=1.0000 match to live LoTSS DR3, FIRST, VLASS; 7th survey RACS-mid 1367 MHz adds +23.0σ core / +70.7σ SW; 3 LOFAR nights independent (sky r=0.04-0.09); 0 hits in Manik+26 (2,333 GRGs)"
  - label: SW hotspot kill-test
    value: "Live Legacy DR10 (r>24.62) & unWISE NEO7 (W1/W2<=+1.4σ) completely blank at SW doublet; spectral curvature α=-0.80 -> -1.31 fits aging prior-cycle hotspot; PCA ΔPA=0.13°"
  - label: AGN color & z tension
    value: "Host is NOT passive (W1-W2=+0.54 Vega, dered g-r=1.32-1.36); SDSS DR18 spectroscopic DEV color twins give z_med=0.224-0.228 -> LLS=4.06-4.11 Mpc (P>=5 Mpc drops from 46% to 8-27%)"
  - label: Stats & bundle defects
    value: "0/30 nulls passes even WITHOUT SW complex (Z_rot=+8.5σ); unbiased P_LEE without hostless prior is 9-18%; hero figure still shows retracted V1 unmasked-QSO numbers (18.90', 5.04 Mpc)"
---

## Verdict: Strong Candidate — Confirmed Novel `≥11.95′` (~2.6–3.2 Mpc) GRG; Headline `~5 Mpc` Record Claim Provisional

Live multi-survey radio, optical, and mid-IR verification confirms `J0118+1029` as a genuine, previously unreported Giant Radio Galaxy in LoTSS DR3-only sky, and **strengthens** the hostless SW-hotspot case via live unWISE NEO7. However, empirical SDSS spectroscopic color-twin matching reveals significant downward redshift tension caused by warm AGN dust (`W1 − W2 = +0.54`), and the `2.6′` empty SW gap plus overstated association statistics keep the headline `18.80′ / ~5 Mpc` scale provisional pending a host spectrum and deeper low-frequency bridge imaging.

## 1. What Independently Reproduced (and Strengthened)

- **Pixel-exact live 7-survey radio verification:** Live `lofar-surveys.org` LoTSS DR3 `20″`, FIRST, and VLASS cutouts match the repo byte-for-byte (`max_abs_diff = 0`, `r = 1.00000000`; note the native LoTSS high-res beam at `Dec = +10.5°` is `9.0″ × 9.0″`, not `6″`). Live **ASKAP RACS-mid (`1367 MHz`, a 7th survey not in the repo)** independently detects the core (`+23.0σ`, `3.48 mJy/b`), SW hotspot (`+70.7σ`, `10.69 mJy/b`), and smoothed NE plume (`+3.0σ`) / SW backflow (`+2.7σ`). Off-source sky noise across the 3 LOFAR pointings (`P019+09`, `P019+11`, `P021+11`) has near-zero correlation (`r = +0.035, +0.059, +0.088`), confirming genuinely independent nights.
- **Confirmed novel:** Direct parsing of `arXiv:2611.13185` (`Manik et al. Nov 2026`, `table1_grg_properties.tex`) finds **`2,333` GRGs** (not `2,702`) with **0 matches** (nearest `69.56′` away); VizieR `30′` cones across `Oei+23/24`, `Mostert+24`, `Dabhade+20/25`, `Andernach+25`, `Gordon+23`, `Proctor+16`, and `Kuźmicz+18` return **0 hits**.
- **Uncontested connected GRG core + NE plume (`11.95′`):** Even excluding everything SW of the `-6.41′` QSO, contiguous `>=3σ` emission from the inner SW jet through the host to the NE tip (`t = [-4.10′, +7.85′]`) spans **`11.95′`** (`~2.6–3.2 Mpc`).
- **SW hotspot hostless & aging-spectrum kill-tests strengthened:** Live Legacy DR10 (`r = 1.5″` apertures: `g > 25.34`, `r > 24.62`, `i > 23.69`, `z > 23.50`, all `<= +1.6σ`) **and** deeper live **unWISE NEO7** (`W1 = +0.70σ, -1.81σ, +1.14σ`; `W2 <= +1.40σ` at `pk1`, `pk2`, midpoint, and `CatWISE 073107`) are completely empty, strongly disfavoring an unrelated `z < 2` radio galaxy. Moreover, the SW hotspot steepens from `α_144^1400 = -0.80` (`LoTSS → NVSS`) to `α_1.4^3.0 = -1.31` (`pk1`) and `-1.26` (`pk2`, `FIRST → VLASS`), physically consistent with an aging outer episodic hotspot paired with the inverted (`α = +0.64`) restarted AGN core, and PCA alignment along the SW backflow (`68.56°`) matches the Host→SW vector (`68.43°`) to `ΔPA = 0.13°`.

## 2. Critical Vulnerabilities & Hygiene Defects Caught

1. **Host is NOT photometrically passive — empirical SDSS `z_spec` twins pull `LLS` down to `~4.1 Mpc`:** Live DR10/CatWISE gives **`W1 − W2 (Vega) = +0.54`** (strong warm AGN dust excess vs. `+0.05–0.15` for passive ellipticals at `z ~ 0.28`) alongside relatively blue optical colors (`dered g − r = 1.320` DR10 / `1.358` SDSS; `u − g = 1.26 ± 0.37`), which can bias WISE-informed photo-z models (`Zhou+21`, `Duncan+22`) high. Matching real spectroscopically confirmed SDSS DR18 `DEV` galaxies (`fracDeV_r >= 0.7`) to the host's exact optical photometry gives:
   - Exact color match (`N = 30`): **`z_spec,med = 0.2242` (`68% CI [0.198, 0.309]`) → `LLS(18.80′) = 4.06 Mpc` (`[3.69, 5.12]`), `P(>=4.5 Mpc) = 36.7%`, `P(>=5.0 Mpc) = 26.7%`**.
   - Broader color match (`N = 489`): **`z_spec,med = 0.2278` (`[0.201, 0.268]`) → `LLS = 4.11 Mpc` (`[3.73, 4.64]`), `P(>=4.5 Mpc) = 22.1%`, `P(>=5.0 Mpc) = 8.4%`**.
   - Live DESI DR1 and SDSS DR18 confirm `0` archival host spectra; the claimed `P(>=4.5 Mpc) = 88%` / `P(>=5.0 Mpc) = 46%` are materially overconfident without spectroscopy.
2. **SW-association statistics (`0/30` nulls and `P_chance = 6.5e-6 / 1.1e-3`) are overstated:**
   - Masking out the **entire** SW outer complex (`-6.8′` to `-11.5′`) still passes `eval_ridge` at `f_tot = 0.6437, Z_rot = +8.5σ` (the `0/30` null suite tests only `50″–146″` DR3-NEW sources against the already-connected `11.95′` giant, not the detached SW hotspot).
   - `P_chance = 6.54e-6` (`1.11e-3` post-LEE) tunes every cut *a posteriori* right onto J0118+1029's observed values (`F >= 130 mJy` vs. `150 mJy`, `r <= 11′` vs. `10.4′`, `±3°` vs. `2.6°`) and uses post-filter `N = 169` instead of the parent catalog (`N ~ 5,000`). Realistic unbiased boxes give `P_LEE = 9.3%–18.4%` before conditioning on optical/unWISE hostlessness (which still leaves the SW association physically favored, just nowhere near `10^-6`).
3. **Stale V1 hero figure & POSIX hash mismatch:** `J0118_1029_grg_hero.webp` and `bundle_metadata.json` were not regenerated after V2 QSO-masking and still display the retracted V1 figures (`18.90′`, `5.04 ± 0.23 Mpc`, `"Continuous Collimated Jet"`, `f = 0.92`, `Z = +13.1σ`). `verify_offline.py` also fails Gate 1 on macOS/Linux (`3/55` CRLF text-file hash mismatches; no data tampering).
4. **Decisive next tests:** A 10–15 min optical spectrum of `WISEA J011838.76+102928.6` (`r = 18.73`) immediately settles `z_spec` (and `4.1` vs. `≥5.0 Mpc`), while LOFAR LBA (`54 MHz`) or `60″`-tapered uGMRT Band 3 imaging can test for an ultra-steep bridge across the `2.6′` SW gap.
