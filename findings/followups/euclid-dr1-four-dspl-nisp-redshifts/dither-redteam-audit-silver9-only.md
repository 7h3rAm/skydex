---
parent: euclid-dr1-four-dspl-nisp-redshifts
id: dither-redteam-audit-silver9-only
title: "Red-Team Dither Audit: Silver #9 Confirmed at z_s2=1.2677; Silver #44 & Gold #10 Retracted; Silver #40 Downgraded"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Individual-dither MASK audit confirms Silver #9 (z_s2=1.26766) across all 4 dithers (56–67σ Hα, 8.5–10.9σ [S II]), retracts Silver #44 and Gold #10 as MASK=3 single-dither artifacts, and downgrades Silver #40 to a Grade-C single-line unlensed field galaxy."
reproduce:
  files:
    - path: findings/followups/euclid-dr1-four-dspl-nisp-redshifts/code/dither-redteam-audit-silver9-only/redteam_dspl_dither_audit.json
      label: Path-scrubbed per-dither MASK/SNR audit, two-Gaussian line-ID test, 25" neighbor census, and Silver #9 cosmology
  data_inputs: "ESA Euclid DR1 SIR combined & individual-dither 1D spectra (EUC_SIR_W-COMBSPEC), dr1.mer_catalogue_wide_survey, dr1.phz_photo_z_wide_survey"
evidence:
  - label: Silver #9 (CONFIRMED)
    value: "J020712.749-314638.30 (z_s2=1.26766 ± 0.00015): Hα 56.2–67.3σ & [S II] 8.5–10.9σ in all 4 dithers (±1.7% flux), Δλ=63.1 ± 2.4 Å + 17.7σ [S II] rule out [O III] z=1.978 at >30σ, 0 interlopers <22\", Euclid PHZ z_L=0.22"
  - label: Silver #44 (RETRACTED)
    value: "J050312.533-301125.81: 14,392 Å spike occurs only in MASK=3 dithers (15612: 260σ, 15613: 22σ); clean MASK=0 dithers 15611 & 15614 are null (0.85σ, 1.44σ); non-overlapping [N II] 0.66σ & [S II] 0.36σ"
  - label: Gold #10 (RETRACTED)
    value: "J181422.716+670816.26: 15,572 Å / 15,545 Å features driven by MASK=3 Deep-field dithers (14626: 14.4σ, 22005: 4.5σ, 22004: 7.1σ); clean MASK=0 dithers null; competing 14,178 Å spike stronger in RGS000 (7.1σ)"
  - label: Silver #40 (DOWNGRADED)
    value: "J043302.910-495131.42: 16,603 Å line real across 4 dithers (5.0–9.5σ) but secondary lines null ([O III] 4960 1.84σ, Hβ -0.10σ, [O II] 2.01σ) and source is a 4\"-offset unlensed field galaxy (Grade-C)"
  - label: Pipeline bug fixed
    value: "Parent overlapping extraction windows double-counted Hα wings into [N II] and inflated [S II]; non-overlapping windows with empirical continuum RMS drop Silver #44 & Gold #10 secondary lines to noise"
---

## Findings

An individual-dither (`MASK=0` vs. `MASK=3`), non-overlapping line-window, empirical-RMS, and 25″ MER neighbor audit of all four Euclid DR1 NISP DSPL candidates leaves **only `Silver #9` confirmed** as a spectroscopic DSPL source-plane redshift:

| Target | Coordinates (J2000) | Parent Claim | Audit Verdict | Per-Dither & Secondary-Line Evidence |
| --- | --- | --- | --- | --- |
| **`Silver #9`** (`J020712.749-314638.30`) | `31.8031, -31.7773` | `z = 1.2677` | **CONFIRMED** (`z_s2 = 1.26766 ± 0.00015`) | All 4 dithers (`24915–24918`, `2× RGS000 + 2× RGS180`): Hα `56.2–67.3σ` (`F = 98.4–101.7`, `±1.7%`), `[S II]` `8.5–10.9σ` (`17.7σ` combined emp); `[O III]` `z=1.978` ruled out at `>30σ` |
| **`Silver #44`** (`J050312.533-301125.81`) | `75.8022, -30.1905` | `z = 1.1923` | **RETRACTED** (`MASK=3` artifact) | Clean `MASK=0` dithers `15611` (`0.85σ`) & `15614` (`1.44σ`) show zero line; spike exists only in `MASK=3` dithers `15612` (`260σ`) & `15613` (`22σ`); non-overlapping `[N II]` `0.66σ`, `[S II]` `0.36σ` |
| **`Gold #10`** (`J181422.716+670816.26`) | `273.5947, +67.1379` | `z = 1.3720` | **RETRACTED** (`MASK=3` artifact) | Across 30 Deep dithers, `15,572 Å` / `15,545 Å` peaks come solely from `MASK=3` dithers (`14626`: `14.4σ`, `22005`: `4.5σ`, `22004`: `7.1σ`); `14` clean `MASK=0` dithers are null; RGS000 has a stronger unrelated `14,178 Å` spike (`7.1σ`) |
| **`Silver #40`** (`J043302.910-495131.42`) | `68.2621, -49.8587` | `z = 2.3183` | **DOWNGRADED** (Grade-C unlensed single-line) | Real line at `16,603 Å` in all 4 dithers (`4.95–9.45σ` emp), but `[O III] 4960` (`1.84σ`), Hβ (`-0.10σ`), and `[O II] 3727` (`2.01σ`) are unconfirmed; MER position belongs to an external `4.0"` field galaxy (`VIS = 22.87`) |

**Detailed verification of surviving discovery `Silver #9` (`Euclid DR1 J020712.749-314638.30`):**
- **All-4-dither repeatability (`EUC_SIR_W-COMBSPEC_102039142`):** Every individual exposure (`24915` RGS000, `24916` RGS180, `24917` RGS000, `24918` RGS180) independently detects Hα (`14,886 Å`) at **`67.33σ`, `56.22σ`, `59.04σ`, and `59.54σ`** (empirical RMS) with integrated fluxes `101.75, 98.89, 100.97, 98.36` (**`±1.7%` peak-to-peak consistency**), and `[S II] 6718+6732` (`15,251 Å`) at **`10.90σ`, `8.75σ`, `9.87σ`, and `8.52σ`** (`17.69σ` combined empirical; `23.0σ` variance). `He I 5877` is also detected at `3.95σ` emp (`5.18σ` var).
- **Alternate `[O III]` (`z = 1.978`) hypothesis ruled out at `>30σ`:** A two-Gaussian fit to the combined `14,800–14,960 Å` complex yields `μ_1 = 14838.3 ± 1.2 Å` and `μ_2 = 14901.4 ± 2.1 Å`, giving **`Δλ = 63.1 ± 2.4 Å`** (inconsistent with `[O III] 4960/5008` separation `143 Å` at `>30σ`), alongside the `17.7σ` `[S II]` detection and null Hβ (`−0.15σ` at `14,459 Å`).
- **Zero bright interlopers and Euclid PHZ cosmology:** No bright (`H < 20` or `VIS < 22`) neighbor exists within `22"` (nearest bright galaxy is at `22.35"`, `VIS = 19.24`; faint `H = 20.79` sources sit at `16.07"` and `16.70"`). Euclid DR1 PHZ places the lens at **`z_L = 0.22`**; with `z_s2 = 1.26766`, any Einstein-radius ratio `η = 1.25–1.50` requires `z_s1 = 0.485–0.642` (whereas assigning `1.268` to `z_s1` caps `η_max = 1.168`, confirming `1.26766` is the outer source plane `z_s2`).

**Methodological correction (overlapping line windows):**
- The parent script evaluated `[N II]` and `[S II]` inside wide overlapping wavelength windows using pipeline variance arrays (which underestimate empirical continuum RMS by `1.3–2.4×`), double-counting Hα flux wings and artificially inflating `[N II]`/`[S II]` SNR in `Silver #44` and `Gold #10`. Re-measuring with non-overlapping windows and empirical continuum RMS eliminates all claimed secondary lines in `Silver #44` (`[N II] 0.66σ`, `[S II] 0.36σ`) and `Silver #40` (`[O III] 4960 1.84σ`, `[O II] 2.01σ`).
