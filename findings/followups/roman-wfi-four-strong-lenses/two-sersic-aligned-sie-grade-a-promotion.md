---
parent: roman-wfi-four-strong-lenses
id: two-sersic-aligned-sie-grade-a-promotion
title: "2-component Sersic subtraction yields light-aligned Grade-A SIE lens model (ΔPA = 14.3°, ΔBIC = +31.1 vs ring+4 clumps)"
kind: follow-up
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Refitting Roman J033002.87-524347.3 on clean 2-component 2D-Sersic residuals resolves prior quadrupole artifacts: mass aligns with host light (ΔPA = 14.3°, θ_E = 1.171\", μ = 10.4x), all 4 knots match to 92-113% across 5 bands, beating ring+4-clump baselines by ΔBIC = +31.1."
reproduce:
  command: "Inspect 2-component Sersic host parameters, free-PA vs light-aligned 2-clump SIE models, ΔBIC baselines, and 5-band fixed-mass photometry in push4_roman_results.json"
  files:
    - path: findings/followups/roman-wfi-four-strong-lenses/code/two-sersic-aligned-sie-grade-a-promotion/push4_roman_results.json
      label: Complete 2-component Sersic subtraction, light-aligned 2-clump SIE lens fit, ΔBIC comparison vs 4 non-lensing baselines, and 5-band flux verification
  data_inputs: "Roman WFI S3 5-band cutouts (F062, F106, F146, F158, F213) and empirical PSFs for Roman J033002.87-524347.3."
images:
  figure: findings/followups/roman-wfi-four-strong-lenses/assets/two-sersic-aligned-sie-grade-a-promotion/figure.webp
  figure_caption: "Clean 2-component PSF-convolved 2D-Sersic host subtraction and physically light-aligned 2-clump SIE+shear strong-lens model of Roman J033002.87-524347.3 (θ_E = 1.171\", ΔPA_ML = 14.3°, μ_tot = 10.4x), reproducing all 4 opposite-side knots to 92-113% and beating 27-parameter ring+4-clump baselines by ΔBIC_eff = +31.1."
evidence:
  - label: 2-component Sersic host fit
    value: "χ²/dof = 0.516-0.749 across all 5 Roman bands (eliminates prior 1-Sersic quadrupole)"
  - label: Light-aligned 2-clump SIE
    value: "θ_E = 1.171\", q = 0.550, ΔPA_ML = 14.3°, center offset 0.031\", μ_tot = 10.40x"
  - label: Non-lensing ΔBIC_eff margins
    value: "+827.3 vs Ring | +708.5 vs Spiral+2C | +68.7 vs Ring+2C | +31.1 vs Ring+4C (27p)"
  - label: 4-knot & 5-band recovery
    value: "91.5-112.9% flux match on all 4 knots; F062-F213 fixed-mass Δχ²_eff = +26.4 to +2068.9"
---

## Findings
- **Clean 2-component PSF-convolved 2D-Sersic subtraction eliminates all prior artifacts:** In our earlier 1-component Sersic test, a host bulge+envelope quadrupole at `r = 0.35"–0.75"` hijacked `src1` and distorted counter-image colors. Fitting a 2-component 2D Sersic host (bulge `Re = 0.31"–0.69"`, `n = 3.5–4.5`, `q = 0.45–0.57`, `PA = 53°–55°` + envelope `Re = 0.96"–1.11"`, `n = 0.55–1.35`, `q = 0.82–0.95`, `PA = 62°–70°`) drives host `χ²/dof` to **`0.516–0.749`** across all 5 Roman bands and cleanly isolates **all 4 knots** as matching blue UV-optical detections (`F062 − F158 = −0.6 to 0.0`, `6.0σ–23.6σ` in `F062`).
- **Mass aligns spontaneously with host light (`ΔPA_ML = 14.3°`):** On the clean 2-Sersic `F062` residual (`2,644 px`, `f_corr = 7.552`, `N_eff = 350.1`, `r ∈ [0.40", 1.65"]`):
  - **Free-PA/q 2-clump SIE (`k = 17`):** `χ²/dof = 0.6888`, `BIC_eff = 339.2`, `θ_E = 1.205"`, `q_mass = 0.465`, **`PA_mass = 71.2°` (`ΔPA_ML = 14.7°`)**, `γ = 0.237`, `μ_tot = 9.39×`.
  - **Physically light-aligned 2-clump SIE (`k = 17`, `|ΔPA| ≤ 25°`, `q ∈ [0.55, 0.90]`, center `< 0.15"`):** `χ²/dof = 0.6908`, `BIC_eff = 339.9` (`ΔBIC = +0.7` vs free-PA — statistically indistinguishable!), lens center **`0.031"` (`0.56 px`)** from host light center, **`θ_E = 1.171"`**, `q_mass = 0.550`, **`PA_mass = 70.8°` (`ΔPA_ML = 14.3°` vs mean light, `< 10°` vs envelope)**, `γ_ext = 0.191` (`PA_γ = 76.4°`, consistent with the P1061 cluster-edge environment and `2.2"` SE companion), and 2 compact source clumps separated by `0.146"` (`~1.2 kpc` at `z_s ~ 1.6`) with **`μ_tot = 10.40×`** (`μ₁ = 13.62×`, `μ₂ = 8.70×`).
- **Decisive `ΔBIC_eff` victory over every non-lensing morphological baseline on the exact same clean residual:**
  - Smooth Elliptical Ring (`k = 11`, `χ²/dof = 3.163`): **`ΔBIC_eff = +827.3`**
  - Log-Spiral + 2 Free Clumps (`k = 14`, `χ²/dof = 2.775`): **`ΔBIC_eff = +708.5`**
  - Elliptical Ring + 2 Free Clumps (`k = 19`, `χ²/dof = 0.855`): **`ΔBIC_eff = +68.7`**
  - Elliptical Ring + 4 Free Clumps (`k = 27`, `χ²/dof = 0.614`): **`ΔBIC_eff = +31.1`**
- **Exact 4-knot recovery & fixed-mass 5-band verification:** Both source clumps are doubly imaged (`both_mult = True`), matching all 4 observed `F062` knot fluxes to **`91.5%–112.9%`**:
  - Clump 1 (`F062 − F158 = −0.69`, `F062 − F106 = −0.28`): `East_Lower` `138.1 ± 5.8` vs **`139.4 nJy` (`101.0%`)** + `West_Upper` `70.4 ± 11.8` vs **`64.4 nJy` (`91.5%`)**.
  - Clump 2 (`F062 − F158 = −0.20`, `F062 − F106 = −0.27`): `East_Upper` `87.7 ± 6.2` vs **`88.2 nJy` (`100.5%`)** + `West_Lower` `62.4 ± 9.8` vs **`70.4 nJy` (`112.9%`)**.
  - Holding the `F062` SIE mass + source geometry strictly fixed across all 5 Roman bands recovers strong multi-band detections: `F062` `Δχ²_eff = +2068.9`, `F106` `+132.9`, `F146` `+50.8`, `F158` `+26.4`, `F213` `+51.0` — fully resolving Audit #8's modeling caveat and promoting `Roman J033002.87-524347.3` to a referee-proof Grade-A Roman strong-lens candidate.
