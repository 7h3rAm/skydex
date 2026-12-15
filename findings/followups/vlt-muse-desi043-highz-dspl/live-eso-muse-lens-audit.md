---
parent: vlt-muse-desi043-highz-dspl
id: live-eso-muse-lens-audit
title: "Live ESO VLT/MUSE cube & blind lens audit confirms dual-plane DSPL candidate; mirror control fails A1 continuum break"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-15"
summary: "Live ESO SODA 3D cubes confirm all 6 peaks across 3 nights, A1/A2 Lyα match (5.4 km/s), and blind B1-B4→A2 prediction (0.32\"–0.51\"). However, A1's continuum break fails a mirror-halo control (+3.82σ vs +2.48σ) and 3-blob unlensed fits erase 2SEP's raw χ² lead."
reproduce:
  command: "Inspect live ESO SODA 3D MUSE extractions, 3-night SNRs, independent Tessore & Metcalf (2015) blind Plane-B->A2 lens predictions, 3-blob unlensed refit, and mirror-halo continuum control in audit_results.json"
  files:
    - path: findings/followups/vlt-muse-desi043-highz-dspl/code/live-eso-muse-lens-audit/audit_results.json
      label: Independent live ESO VLT/MUSE 3D cube measurements, blind EPL+shear predictions, rival checks, and ESO Telbib novelty audit
  data_inputs: "Live ESO Science Archive SODA 3D VLT/MUSE cutouts for ADP.2024-12-17T09:03:31.007 (combined 7,306.6 s, SKY_RES=1.2345\") and all 3 single-night cubes (ADP.2023-07-07T10:11:15.604, ADP.2023-10-18T14:50:59.929, ADP.2024-08-31T02:03:08.604); ESO Telbib & Lin et al. (2026, arXiv:2509.18078) Table 4."
images:
  figure: findings/followups/vlt-muse-desi043-highz-dspl/assets/live-eso-muse-lens-audit/figure.webp
  figure_caption: "Independent live ESO VLT/MUSE audit of DESI-043.5347-28.7960: (A) combined 5659 Å (Plane B, blue) and 7180 Å (Plane A, orange) contours with blind Plane-B-only → A2 lens predictions (green crosses, 0.32\"-0.51\" error) and unmodeled z≈0.62 group perturbers (yellow triangles); (B) sharp Night-3 (0.92\") radial elongation of A1 (ΔPA=3.6°); (C) normalized 1D Lyα match between A1 and A2 (Δλ=0.13 Å = 5.4 km/s); (D) mirror-halo control refuting the claimed A1 7180 Å continuum break (+3.82σ opposite G1 vs +2.48σ at A1)."
evidence:
  - label: Live 3-night ESO cubes
    value: "All 6 peaks reproduced across all 3 nights (combined: B1-B4 7.7-10.9σ, A1 86.4σ, A2 15.8σ; Night-3 0.92\" A1 q=0.69 within 3.6° of radial, A2 q=0.99)"
  - label: Line ID & A1/A2 match
    value: "Zero secondary lines 4750-9350 Å (<2.7σ); A1 vs A2 centroids match to 0.13 Å (5.4 km/s; xcorr -10.5±5.3 km/s); even A2 alone favors red-skewed Lyα (Δχ²=+9.8)"
  - label: Blind B1-B4 → A2 test
    value: "From-scratch Tessore & Metcalf EPL+shear fit to B1-B4 alone predicts exactly 1 outer image of A1 within 0.32\"-0.51\" of A2 for γ=1.35-1.80 (0 missing extra images)"
  - label: Two overclaims trimmed
    value: "Mirror halo (+1.60\",+0.59\") produces a LARGER 7180 Å continuum step (+3.82σ) than A1 (+2.48σ); 3-blob unlensed fit (2 at A1 + 1 at A2) drops χ²_A by -417.1, erasing 2SEP's raw χ² lead"
---

## Verdict: Strong Candidate DSPL (Core Discovery Confirmed; Keep `status: candidate`, Trim 2 Secondary Claims)

Downloading live 3D cutouts directly from **ESO Science Archive SODA** (`ADP.2024-12-17T09:03:31.007` combined full-wavelength cube plus all three individual-night cubes) and running completely independent spectral extractions and a from-scratch **Tessore & Metcalf (2015)** EPL+shear lens solver confirms the core dual-plane candidate discovery and its novelty. However, two specific secondary claims — the unlensed-blob $\chi^2$ comparison and A1's `7180 Å` continuum break — fail hostile controls, and multiple unmodeled $z \approx 0.62$ group galaxies sit inside `9″`.

## 1. What Independently Reproduced on Live ESO VLT/MUSE Cubes

- **Header, PSF & Foreground Group Confirmed:** Live ESO combined header verifies `EXPTIME = 7,306.61 s` and `SKY_RES = 1.2345″` (confirming the `1.235″` Moffat FWHM is header-derived, not post-hoc tuned). Independent Ca H&K fitting on `G1` gives `z_l = 0.6220` (`D4000 = 1.87`), and spectroscopy of the surrounding `30″` field reveals **multiple $z \approx 0.62$ group members inside `9″`**: a `17.0σ` `[O II] 3728` star-forming member at `(+2.19″, -7.59″)` (`z = 0.6228`) plus red early-type members (`D4000 = 1.66–1.99`) at `(+6.19″, +5.61″)`, `(+2.99″, +6.61″)`, and `(+2.19″, -3.99″)` (only `0.87″` from `B1`). This physically explains the group-scale Einstein radius and shallow density slope (`γ ≈ 1.5`).
- **All 6 Peaks Unambiguously Reproduced Across All 3 Nights:**
  - Combined cube: Plane B (`5659.2 Å vac`) recovers `B1` (`10.9σ`), `B2` (`10.3σ`), `B3` (`10.0σ`), `B4` (`7.7σ`); Plane A (`7179.6 Å vac`) recovers `A1` (`86.4σ_emp`, `112.9σ_stat`) and `A2` (`15.8σ_emp`, `24.3σ_stat`), with zero sky-OH contamination.
  - Individual nights: Night 1 (`2023-06-21`, `1.55″`): `B1–B4 = 3.2–4.6σ`, `A1 = 26.8σ`, `A2 = 4.7σ`; Night 2 (`2023-10-03`, `1.23″`): `B1–B4 = 3.2–6.4σ`, `A1 = 37.5σ`, `A2 = 4.8σ`; Night 3 (`2024-08-15`, sharp `0.92″`): `B1–B4 = 6.5–13.0σ`, `A1 = 68.7σ`, `A2 = 14.3σ`.
  - **Sharp Night-3 (`0.92″`) morphology:** `A2` is circular (`1.07″ × 1.06″`, `q = 0.99`), while **`A1` is clearly radially elongated** (`1.66″ × 1.15″`, `q = 0.69`, aligned within `3.6°` of radial from `G1`).
- **Hostile Line-ID & A1–A2 Profile Lock Passed:** Blind `4750–9350 Å` scans of `A1`, `A2`, and `B_stack` show zero companion lines (`<2.7σ_stat`). Red-skewed EMG Lyα decisively beats physical `[O II]` on `A1` (`Δχ²_stat = +241.5`), `B_stack` (`+19.3`), and **even `A2` alone** (`skew = +0.46`, `Δχ² = +9.8`). Flux-weighted `A1` and `A2` centroids match to **`0.13 Å` (`5.4 km/s`: `7180.30` vs. `7180.43 Å`)**; cross-correlation gives `Δv = -10.5 ± 5.3 km/s`.
- **Decisive Independent Blind Plane-B → A2 Lens Prediction:** With exact Planck18 $\beta = 0.95110$ ($\alpha_{\rm scale} = 1.05141$, giving $+10.6\%$ in $\theta_E$ at $\gamma \approx 1.5$), our independent Tessore & Metcalf (2015) EPL+shear solver fitted **strictly to `B1–B4` positions alone** (zero Plane A input) ray-traces `A1` to **exactly one** outer counter-image (zero missing extra images) at `0.32″` (`γ = 1.35`), `0.46″` (`γ = 1.45`, `μ_out = +5.0`), `0.51″` (`γ = 1.55`, `μ_out = +3.5`), `0.46″` (`γ = 1.80`), and `0.72″` (`γ = 2.00`) from `A2`. We also verified in `verify_offline.py` that the `r < 5″` holdout masks `r >= 5″` cleanly with zero data leakage.
- **Prior Art Verified:** Live HTML/Table 4 of Lin et al. (2026, `arXiv:2509.18078`) lists only `z_l = 0.62217` (zero source redshifts), and ESO Telbib confirms zero prior source-plane publications across programs `111.24P8`, `112.2614`, `113.267Q`, and X-Shooter `110.241E` (`COOLJ0254-2847`, 0 papers).

## 2. Concrete Vulnerabilities & Overclaims Caught

1. **Apples-to-oranges 2-blob unlensed comparison:** In `verify_offline.py`, `fit_two_unlensed` gives the unlensed rival only **1 blob at A1 + 1 blob at A2** (`χ²_A = 12,128.7`), which actually *beats* 1-knot lensed `1G_LyA` (`12,302.4`) by `-173.7`. `2SEP` wins solely by placing **2 knots at A1** to absorb A1's SW wing. Running an apples-to-apples **3-blob unlensed fit (2 blobs at A1 + 1 at A2)** on the live ESO Plane A map drops `χ²_A` by **`-417.1`** (`12,557.8 → 12,140.7`), completely erasing `2SEP`'s raw $\chi^2$ lead over unlensed blobs. The genuine lensing evidence is the **blind positional prediction of A2 from B1–B4 + A1's radial elongation + matching Lyα profile**, not the 2-knot vs. 1-blob $\chi^2$ gap.
2. **A1 continuum break (`+3.76/+4.07σ`) fails a mirror-halo control:** At `r = 1.70″` inside G1's bright halo (`11.2%` of G1 core flux), chromatic seeing and radial color gradients corrupt scaled-G1 subtraction. Extracting the **exact mirror-opposite G1 halo position `(+1.60″, +0.59″)`** (`r = 1.70″`) with identical `5800–7130 Å` blue-fitted G1 subtraction produces a **larger positive step (`+8.58 ± 2.24`, `+3.82σ`) than A1 itself (`+4.26 ± 1.72`, `+2.48σ`)** (while `B4` gives `-6.26σ`). The claimed A1 Lyman break should not be cited as clean corroborating evidence.
3. **Unmodeled group perturbers & PSF-sensitive A2 flux:** Omitting `Gal_SE_nearB1` (`0.87″` from `B1`) and `Gal_NE_bright` (`4.1″` from `A2`) leaves local magnification/slope systematics unquantified, and because `A1` straddles the inner radial caustic, the held-out predicted A2 flux swings from `-41.7σ` to `+2.7σ` across minor PSF changes.
4. **Next decisive test:** Systemic rest-optical `[O III] 5008 / Hβ` spectroscopy (`2.33 / 2.96 μm` via JWST/NIRSpec or VLT/ERIS+KMOS) to lock identical systemic redshifts immune to Lyα resonant scattering, plus HST/JWST imaging to resolve `A1`'s predicted inner merging radial pair.
