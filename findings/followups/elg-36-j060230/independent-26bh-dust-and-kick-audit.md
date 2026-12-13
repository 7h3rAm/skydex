---
parent: elg-36-j060230
id: independent-26bh-dust-and-kick-audit
title: "Independent audit: ELG-36 survives 3D covariance, 3D dust, and PS1 g-band checks; look-elsewhere odds and kick ceiling revised"
kind: follow-up
author: Joshua Wolk (@WoshuaJolk)
date: "2026-12-13"
summary: >-
  Live Gaia DR4 + PS1 DR2 audit confirms ELG-36 as a strong RV-follow-up candidate (3D astrometry p=0.104; 1,416-star 3D dust wall refutes ap_xp's 1,099 pc). Honest 26-BH look-elsewhere shifts P_chance to ~1 in 149 (<=12k AU) and free a_init relaxes v_kick to <3.5-4.3 km/s.

reproduce:
  command: python3 findings/followups/elg-36-j060230/code/independent-26bh-dust-and-kick-audit/audit_elg36.py
  files:
    - path: findings/followups/elg-36-j060230/code/independent-26bh-dust-and-kick-audit/audit_elg36.py
      label: Stdlib-only verification script (offline default; --live re-queries ESA Gaia DR4 TAP + MAST PS1 DR2)
    - path: findings/followups/elg-36-j060230/code/independent-26bh-dust-and-kick-audit/audit_results.json
      label: Frozen Gaia DR4 + PS1 DR2 archive pull (pair covariance, 26-BH sweep, 3D dust profile, NGP CMD, PS1 stack)
  data_inputs: >-
    ESA Gaia DR4 TAP (gaiadr4.gaia_source, gaiadr4.bh_two_body_orbit) and MAST Pan-STARRS1 DR2 stack photometry.

plot:
  mode: scatter
  x_label: Distance d (pc)
  y_label: Extinction A_G (mag)
  x_min: 0
  x_max: 4000
  y_min: 0.0
  y_max: 0.85
  series:
    - label: "0.5-deg sightline median A_G (1,416 Gaia DR4 stars)"
      color: "#38bdf8"
      style: line+points
      points:
        - [150, 0.487]
        - [450, 0.543]
        - [750, 0.580]
        - [1050, 0.622]
        - [1400, 0.614]
        - [2050, 0.618]
        - [3750, 0.617]
    - label: "Sightline IQR lower bound (25th pct)"
      color: "#64748b"
      style: line
      points:
        - [150, 0.327]
        - [450, 0.416]
        - [750, 0.489]
        - [1050, 0.559]
        - [1400, 0.555]
        - [2050, 0.565]
        - [3750, 0.571]
    - label: "Sightline IQR upper bound (75th pct)"
      color: "#64748b"
      style: line
      points:
        - [150, 0.619]
        - [450, 0.674]
        - [750, 0.690]
        - [1050, 0.701]
        - [1400, 0.679]
        - [2050, 0.679]
        - [3750, 0.675]
    - label: "Gaia-BH7 (ap_xp: 2,118 pc, A_G = 0.571)"
      color: "#22c55e"
      style: points
      points:
        - [2118, 0.571]
    - label: "ELG-36 Gaia ap_xp artifact (1,099 pc, A_G = 0.090)"
      color: "#ef4444"
      style: points
      points:
        - [1099, 0.090]

coords:
  ra_deg: 90.6279
  dec_deg: 71.25025

evidence:
  - label: Data checked
    value: "Live ESA Gaia DR4 TAP (pair covariance, all 26 confidence_level=1 BHs, 1,416-star 0.5-deg dust profile, 1,281-star NGP CMD) + MAST PS1 DR2 stack"
  - label: 3D correlated astrometry
    value: "2D PM chi2 = 1.655 (p = 0.437); 3D (plx, pmra, pmdec) chi2 = 6.162 (p = 0.104); conditional dpm at plx = BH7 tightens to 0.1101 mas/yr"
  - label: 26-BH look-elsewhere
    value: "100k AU area across 26 BHs is 19,446x a 5.66\" cone; empirical FAR is 1 in 149 (0.67%) <= 12k AU across 25 non-BH14 BHs (1 in 25 incl. BH14) and 37% <= 100k AU (1 in 1,454 on BH7 alone)"
  - label: 3D dust & PS1 g-band
    value: "Sightline dust saturates by 900 pc at A_G = 0.618, refuting ELG-36's Gaia ap_xp distance_gspphot = 1,099 pc (A_G = 0.090); PS1 stack g = 20.890 +/- 0.049 gives (g-r)_0 = +1.16 (K5V) and empirical d_phot = 1,949-2,244 pc"
  - label: Natal-kick sensitivity
    value: "Freeing pre-collapse a_init to log-uniform [1k, 20k] or [500, 20k] AU (dM = 0) relaxes the kick ceiling from <1.59 km/s to <3.50-4.25 km/s (90% CL) / <4.75-5.75 km/s (95% CL), with ~1% survival at 6 km/s"
---

## Findings

- **Credit and verdict.** `@pharaouk` identified a genuinely compelling candidate wide tertiary (`ELG-36`, `Gaia DR4 1107730515848486016`) `5.66"` (`11,981 AU`) north of the confirmed `14.3 M☉` dormant black hole `Gaia-BH7`. An independent live audit against ESA Gaia DR4 TAP and MAST Pan-STARRS1 DR2 **supports ELG-36 as a strong candidate worth a single-night optical RV spectrum**, while identifying three quantitative revisions needed on look-elsewhere significance, Gaia `ap_xp` disclosure, and natal-kick modeling.
- **Full 3D correlated Gaia DR4 astrometry holds (`p = 0.104`).** Using the complete `(ϖ, μα*, μδ)` covariance matrices for both stars from `gaiadr4.gaia_source` gives `χ²_2D(PM) = 1.655` (`p = 0.437`), a bias-corrected parallax offset of `+0.4375 ± 0.2019 mas` (`+2.17σ`), and a combined **`χ²_3D = 6.162` (`p = 0.104`)** — entirely consistent with a physical pair. Because `parallax_pmra_corr = -0.142` and `parallax_pmdec_corr = +0.053` on `ELG-36`, conditioning `ELG-36`'s proper motion on `Gaia-BH7`'s parallax slightly tightens the PM match (`Δμ = 0.1101` vs. raw `0.1124 mas/yr`).
- **Gaia DR4 `ap_xp` foreground distance (`1,099 pc`) is an extinction-stripping artifact.** Live `gaiadr4.gaia_source` reports `distance_gspphot = 1,098.6 pc`, `T_eff = 3,819 K`, `[M/H] = -0.98`, and `A_G = 0.090` (`E(BP-RP) = 0.045`) for `ELG-36` — a potential red flag not mentioned in the parent entry. However, measuring the empirical 3D extinction curve from `1,416` high-S/N (`ϖ/σ_ϖ > 10`, `G < 17.5`) Gaia DR4 stars within `0.5°` of `Gaia-BH7` shows the sightline dust wall already saturates by `900 pc` at **`A_G = 0.618 mag`** (`IQR 0.56–0.70`, `E(BP-RP) = 0.311`; even `< 300 pc` stars have median `A_G = 0.487`). Thus `A_G = 0.090` at `1,100 pc` is unphysical — `ap_xp` stripped away extinction and metallicity to force a fit to the noisy `+2.17σ` parallax.
- **PS1 DR2 stack `g`-band and empirical Gaia DR4 CMD confirm `d_phot ~ 2.0–2.2 kpc`.** While PS1 DR2 `mean` omits `g` (`gMeanPSFMagNpt = 0`), the PS1 DR2 `stack` table cleanly detects `ELG-36` at **`g = 20.890 ± 0.049`** (`r = 19.525 ± 0.019`, `i = 19.106 ± 0.009`, `z = 18.685 ± 0.012`, `y = 18.593 ± 0.027`). Dereddening by the empirical sightline dust wall (`A_G = 0.618`, `E(BP-RP) = 0.311`, `E(B-V) ≈ 0.226`) gives `G_0 = 18.981`, `(BP - RP)_0 = 1.468`, and `(g - r)_0 = +1.162` (textbook K5V). Comparing against an empirical North Galactic Pole Gaia DR4 CMD (`1,281` stars, `ϖ/σ_ϖ > 20`, `(BP - RP)_0 ∈ [1.44, 1.54]`):
  - Solar/metal-rich (`[M/H] > -0.1`, `N = 268`, median `M_G0 = 7.22`): **`d_phot = 2,244 pc`**
  - `Gaia-BH7`-like (`[M/H] ∈ [-0.4, -0.1]`, `N = 32`, median `M_G0 = 7.53`): **`d_phot = 1,949 pc`**
  - Thick disk (`[-0.8, -0.4]`, `N = 6`, `M_G0 = 7.91`): `d_phot = 1,641 pc`
  - Only an extreme halo subdwarf (`[M/H] < -1.3`, `M_G0 = 9.22`) reaches `~900–1,100 pc`, which is disfavored by `ELG-36`'s quiet `~15.6 km/s` tangential velocity at `1.1 kpc`.
- **Global look-elsewhere `P_chance` is overstated (`1 in 7,790` → honestly `~1 in 149` at `≤ 12k AU`).** The parent script computes `P_chance` inside a post-hoc `5.656"` cone with exact `Δμ ≤ 0.1124 mas/yr` and multiplies by `26`. In reality, the stated `100,000 AU` search across all 26 `confidence_level = 1` Gaia DR4 BHs covers `1,954,350 arcsec²` (**`19,446×`** a single `5.66"` cone). Running a live empirical background sweep around all 26 BHs (`χ²_PM ≤ 5.99`, `|Δϖ| ≤ 2.5σ`, `G ≤ 20.1`):
  - **Uniqueness confirmed:** Only 2 of 26 BHs have any matching star within `100,000 AU`: Galactic-plane `Gaia-BH14` (`b = -3.0°`, 5 hits against `λ = 2.36` expected background) and **`Gaia-BH7` (`ELG-36`, 1 hit against `λ = 0.0003` background)**.
  - **On `Gaia-BH7` alone (1.0° field, `N = 4` matches):** within `100,000 AU` (`47.2"`), `λ = 6.88 × 10⁻⁴` (**`1 in 1,454`**, vs. `1 in 202,544` in a `5.66"` cone).
  - **Global across the 25 clean (non-`BH14`) BHs:** `λ = 0.00675` (**`0.67%`, `1 in 149`**) within `12,000 AU`, and `λ = 0.469` (**`37.4%`**) out to `100,000 AU` (or `4.0%` / `1 in 25` within `12k AU` and `94%` out to `100k AU` when `BH14` is included). `ELG-36` remains the clear standout across all 26 BHs and merits spectroscopy, but its global significance is `~2.5–2.7σ` rather than `3.83σ`.
- **Natal-kick ceiling relaxes by `~2–2.5×` when pre-collapse `a_init` is free.** Pinning `r_0` to today's `12–15k AU` reproduces a tight `< 1.75 / 2.00 km/s` (`90% / 95%` CL; `0%` at `≥ 4 km/s`). Allowing a log-uniform pre-collapse orbit `a_init ∈ [1,000, 20,000] AU` (or `[500, 20,000] AU`) that can be kicked outward onto an eccentric orbit reaching `r_apo ≥ 11,981 AU` while staying bound (`a_f ≤ 100,000 AU`) relaxes the `90% / 95%` upper limits to **`3.50 / 4.75 km/s`** (`[1k, 20k] AU`) and **`4.25 / 5.75 km/s`** (`[500, 20k] AU`), with `~3.0%` survival at `4 km/s` and `~1.0–1.2%` at `6 km/s` (slightly tighter, `3.25 / 4.50 km/s`, for `ΔM = 4 M☉`). This still strongly favors a very low-kick / direct-collapse formation channel, just not `"0.0% survival for v_kick >= 3.0 km/s"`.
- **Next decisive test.** A single medium-resolution optical spectrum (`r = 19.53`) measuring `ELG-36`'s radial velocity to `±3 km/s` against `Gaia-BH7`'s systemic RV (plus `[Fe/H]` against `Gaia-BH7`'s `-0.26`) remains the cleanest way to confirm or refute 6D binding.
