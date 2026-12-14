---
parent: roman-j100117p022656-double-transient
id: jwst-cosmosweb-rubin-audit
title: "Archival JWST COSMOS-Web, live Dec 14 Rubin second-moment, and Type Ia redshift audit: double transient confirmed, strong lensing disfavored"
kind: audit
author: Joshua Wolk (@WoshuaJolk)
date: "2026-12-14"
summary: >-
  Rubin/LSST second moments and a live Dec 14 alert confirm the 0.82" double transient, but JWST COSMOS-Web
  (F115W–F444W) shows zero lens galaxy between A and B (>27.9 AB) and Type Ia SED fits reject z>=1.2,
  favoring sibling SNe at z=0.771.

reproduce:
  command: "uv run --with astropy --with fsspec --with aiohttp --with numpy --with scipy --with requests --with sncosmo --with matplotlib --with pillow python3 findings/followups/roman-j100117p022656-double-transient/code/jwst-cosmosweb-rubin-audit/audit_cosmosweb_rubin.py"
  files:
    - path: findings/followups/roman-j100117p022656-double-transient/code/jwst-cosmosweb-rubin-audit/audit_cosmosweb_rubin.py
      label: Reproducible MAST JWST COSMOS-Web + HLA HST + live ANTARES Rubin + sncosmo redshift audit script
    - path: findings/followups/roman-j100117p022656-double-transient/code/jwst-cosmosweb-rubin-audit/audit_results.json
      label: Machine-readable JWST deflector limits, Rubin shape/centroid diagnostics, and sncosmo redshift grid
  data_inputs: >-
    Public MAST JWST COSMOS-Web NIRCam mosaics (jw01727-o025_t097: F115W, F150W, F277W, F444W),
    HST ACS COSMOS tile 076 (F814W via HLA), and live NOIRLab ANTARES Rubin/LSST alerts
    for ANT2026wgixv2wxsofz through 2026-12-14 07:48 UTC.

images:
  figure: findings/followups/roman-j100117p022656-double-transient/assets/jwst-cosmosweb-rubin-audit/fig_jwst_rubin_audit.webp
  figure_caption: >-
    (A) Pre-event 4.5" JWST COSMOS-Web RGB (F444W/F277W/F115W) showing Image A (0.57" SW) and Image B (1.24" SW)
    on the disk of the single z_spec = 0.771 spiral COSMOS2020 1090831 with no deflector between them (F444W sky
    3σ > 28.7 AB; Rot180 local 3σ > 27.9 AB). (B) Wider 30" JWST F277W environment (isolated spiral, no cluster)
    with 180°-rotated F277W disk-residual inset. (C) Rubin/LSST i- and r-band second-moment variance (ixx) matching
    the exact +(0.41")² = +0.168 arcsec² boost of an 0.82" double source, plus the live Dec 14 alert. (D) sncosmo
    Type Ia (hsiao) χ² vs redshift showing a sharp UV-drop wall above z >= 1.2 (χ² = 140–335 vs 17.9 at z = 0.771).

evidence:
  - label: Rubin 0.82" confirmation
    value: "i-band (n=71): ap/psf=1.261, ext=0.89, ixx=0.352 vs ixxPSF=0.208 (+0.144); r-band (n=26): ixx=0.390 vs 0.220 (+0.170), matching +(0.82\"/2)²=+0.168 arcsec²"
  - label: Live Dec 14 Rubin alert
    value: "2026-12-14 07:48 UTC (MJD 61388.3256, alert #99): r = 23.45 ± 0.16; r-band centroid dDec from A shifted -0.184±0.044\" (Dec 6) -> -0.283±0.040\" (Dec 8) -> -0.434\" (Dec 14)"
  - label: JWST deflector check
    value: "Zero foreground red galaxy between A & B in JWST COSMOS-Web F115W–F444W: sky 3σ > 28.7 AB (F444W/F277W); Rot180 local compact 3σ > 27.9 AB (F444W) & > 27.4 AB (F277W)"
  - label: Lens geometry & cluster
    value: "30\" JWST F277W shows isolated tilted spiral COSMOS2020 1090831 (z=0.771, log M*=10.30); A (0.568\" PA 242°) & B (1.243\" PA 210°) lie nearly radially on the same side of bulge"
  - label: Type Ia SED vs redshift
    value: "sncosmo hsiao 4-band (r/F062, i, z, F158): χ²=17.9 at z=0.771 (each dot M_B ≈ -19.1 to -19.3, unlensed SN Ia) vs χ²=32.5 (z=1.0), 140.2 (z=1.2), 253.2 (z=1.4), 334.8 (z=1.6)"
  - label: Causality & interpretation
    value: "0.818\" = 6.24 kpc (20,347 ly) at z=0.771 rules out a light echo/jet across 26 d; favors rare simultaneous sibling supernovae in the radio-bright (32.8 µJy) starburst spiral"
---

## Findings

Independent audit directly testing the parent finding's open questions using archival **0.03″/px JWST COSMOS-Web NIRCam imaging** (`jw01727-o025_t097`: `F115W`, `F150W`, `F277W`, `F444W`), **HST ACS `F814W`**, **live NOIRLab ANTARES / Rubin alerts** through `2026-12-14 07:48 UTC`, and multi-redshift `sncosmo` SED modeling.

- **1. The `0.820″` double-imaged transient is independently confirmed as real sky photons by Rubin/LSST — and is still bright on Dec 14:**
  - Across all `71` Rubin `i`-band alerts (`2026-12-06` to `12-09`), the unresolved difference-image detection is flagged as extended (`lsst_diaSource_extendedness = 0.89`), carries `+26%` excess aperture flux (`apFlux / psfFlux = 1.261`, `2850` vs. `2231 nJy`), and exhibits a median second-moment variance of `ixx = 0.352 arcsec²` vs. `ixxPSF = 0.208 arcsec²` (`Δ = +0.144 arcsec²`, ratio `1.79×`). In `r`-band (`n = 26`), `ixx = 0.390` vs. `ixxPSF = 0.220` (`Δ = +0.170 arcsec²`). Two equal point sources separated by `s = 0.820″` add an exact theoretical variance boost of `(s/2)² = +0.168 arcsec²`, quantitatively confirming both Roman components from the ground.
  - Rubin detected the transient again on **`2026-12-14 07:48:49 UTC`** (`MJD 61388.3256`, `r = 23.45 ± 0.16`, alert #99). Within `r`-band, the blended centroid offset South of Image A shifted monotonically from `−0.184 ± 0.044″` (`2026-12-06`, `n = 11`) to `−0.283 ± 0.040″` (`2026-12-08`, `n = 12`) to `−0.434″` (`2026-12-14`, `n = 1`), consistent with Image B remaining relatively brighter (or rising/peaking later) than Image A.

- **2. Archival JWST COSMOS-Web (`F115W–F444W`) rules out a foreground red lensing galaxy between A and B and rules out a nearby cluster:**
  - Pre-event `0.031″–0.063″/px` JWST COSMOS-Web imaging resolves a single, uniform-color tilted spiral galaxy (`COSMOS2020 1090831`, `z_spec = 0.771`, `log M* = 10.30`). Aperture fluxes (`r = 0.15″`) decline smoothly outward along its SW disk from `Gal → A → Midpoint → B` across every band (`F115W: 2794 → 233 → 160 → 57 nJy`; `F150W: 3836 → 318 → 188 → 99 nJy`; `F277W: 7851 → 408 → 213 → 117 nJy`; `F444W: 7227 → 245 → 131 → 80 nJy`), with zero compact red deflector and zero lensed arc between A and B.
  - Empty-sky `r = 0.15″` `3σ` limits reach **`28.74 AB` (`F277W`)** and **`28.69 AB` (`F444W`)**. After subtracting a `180°`-rotated model of the spiral disk centered on `Gal`, the residual at the A–B midpoint is negative (`−238 nJy` in `F277W`, `−142 nJy` in `F444W` because the opposite NE arm is slightly brighter), placing local `3σ` compact-excess limits of **`> 27.36 AB` (`F277W`)** and **`> 27.86 AB` (`F444W`)** — ~5–8 magnitudes fainter than any massive `z ≲ 1.5` elliptical lens capable of an `0.82″` Einstein splitting.
  - A wider `30″ × 30″` `F277W` field confirms `COSMOS2020 1090831` is an isolated spiral with no foreground galaxy cluster nearby.

- **3. Lensing geometry and Type Ia SED redshift constraints strongly disfavor galaxy-scale strong lensing:**
  - Image A (`0.568″`, `PA = 241.6°`) and Image B (`1.243″`, `PA = 209.7°`) lie on the **same side** of the `z = 0.771` spiral bulge along a nearly radial axis (`PA(A→B) = 188.1°`), neither straddling opposite sides of the lens nor forming an equal-radius tangential fold pair, and a `log M* = 10.30` disk galaxy (`θ_E ≈ 0.25–0.40″`) cannot naturally place a bright counterimage at `1.24″`.
  - Fitting `sncosmo` Type Ia (`hsiao`) templates to the Dec 8 4-band combined fluxes (`r/F062 = 1220 ± 120`, `i = 2183 ± 120`, `z = 2810 ± 342`, `F158 = 716 ± 82 nJy`) yields `χ² = 17.9` at `z = 0.771` (where **each** individual dot has `M_B ≈ −19.07` to `−19.34`, matching an unlensed normal Type Ia at `z = 0.771`), `χ² = 32.5` at `z = 1.0`, and blows up to **`χ² = 140.2` (`z = 1.2`)**, **`253.2` (`z = 1.4`)**, and **`334.8` (`z = 1.6`)** as `F062` shifts into the UV-blanketed rest frame (`< 2900 Å`). Core-collapse templates (`nugent-sn2p`, `nugent-sn1bc`) remain worse at `z ≥ 0.77` (`χ² = 43–82`).

- **4. Physical conclusion:** At `z = 0.771`, the `0.818″` separation corresponds to **`6.24 kpc` (`20,347` light-years)**, ruling out any causally connected light echo or jet across 26 days. Together, the JWST null on any deflector, the radial same-side geometry, the `z ≈ 0.77` Type Ia SED/luminosity, and the host's radio-bright star-forming nature (`VLA 3 GHz = 32.8 µJy`) strongly favor a **rare pair of simultaneous "sibling supernovae"** in `COSMOS2020 1090831` over standard galaxy-scale strong lensing. A follow-up Roman visit (measuring independent fading rates for A and B) or ground spectroscopy will settle the classification conclusively.
