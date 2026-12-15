---
parent: hi-dark-apertif-fashi-wallaby-census
id: radio-agn-and-isolation-redteam-audit
title: "Red-Team Audit: J142003 Radio-Quiet (399 kpc Iso, Outside Euclid); J095256 Downgraded for PMN Radio Complex"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "Clears FASHI J142003.09+523043.2 of radio AGN (0 NVSS/FIRST/VLASS <5'), corrects its isolation to 399.1 kpc (DEEP2 12028670) and notes it lies 18.2' outside Euclid DR1, and downgrades FASHI J095256.90-044647.7 due to the 113–145 mJy PMN J0952-0451 radio complex."
reproduce:
  files:
    - path: findings/followups/hi-dark-apertif-fashi-wallaby-census/code/radio-agn-and-isolation-redteam-audit/redteam_hi_dark_audit.json
      label: Path-scrubbed multi-frequency radio continuum (NVSS/FIRST/VLASS/RACS/LoTSS/TGSS), Euclid/MAST footprint, and NED/SIMBAD isolation audit
  data_inputs: "FASHI DR1 catalog, NVSS (1.4 GHz), FIRST (1.4 GHz), VLASS Ep1 (3 GHz), CASDA RACS-mid (1.368 GHz), LOFAR LoTSS DR2 (144 MHz), TGSS ADR1 (150 MHz), ESA Euclid DR1 ObsCore & MER TAP, MAST HST/GALEX, NED TAP, SIMBAD TAP"
evidence:
  - label: "J142003 radio continuum (CLEAR)"
    value: "0 NVSS/FIRST/VLASS sources <5' (brightest >6' away); single faint LoTSS DR2 source at 1.53' (ILTJ142009.68+522933.8, 4.22 mJy at 144 MHz ~ 0.8 mJy at 1.4 GHz) — cleanly radio-quiet"
  - label: "J142003 isolation (CORRECTED)"
    value: "True spectroscopic isolation is 399.1 kpc (20.85') to DEEP2 12028670 (cz=4310.7 km/s, dv=-54.8 km/s), not 1,990 kpc as claimed in parent (CANDELS J141926.21+524545.7 also sits at 307.2 kpc, dv=+131.4 km/s)"
  - label: "J142003 Euclid footprint (CORRECTED)"
    value: "Lies outside Euclid DR1: 0 Euclid MER sources within 3'; nearest Euclid ObsCore tiles sit 17.02' (NISP) and 18.19' W (VIS); deepest confirmed optical remains Subaru HSC DR2 Wide (~29 mag/arcsec^2)"
  - label: "J095256 radio complex (DOWNGRADED)"
    value: "Extended radio-galaxy complex PMN J0952-0451 lies 2.76'–5.39' S-SW: 112.9 mJy (NVSS 1.4 GHz), 145.0 mJy (RACS-mid 1.368 GHz), 409.4 mJy (TGSS 150 MHz), matching J095256's 3x elevated FASHI rms=2.35 mJy"
---

## Findings

An exact multi-frequency radio continuum, space-imaging footprint, and spectroscopic environment audit of the parent finding's two isolated FASHI starless H I dark-halo candidates clears `FASHI J142003.09+523043.2` of radio AGN (while correcting two factual errors) and **downgrades `FASHI J095256.90-044647.7`**:

**1. `FASHI J142003.09+523043.2` (`ID_FASHI 20230063227`, `cz = 4365.5 km/s`, `rms = 0.77 mJy`, `SNR = 12.89`) — Radio-Quiet Cleared, Two Factual Errors Corrected:**
- **Radio-continuum AGN check (PASS):** Exact VizieR queries return **`0` NVSS (`1.4 GHz`), `0` FIRST (`1.4 GHz`), `0` VLASS (`3 GHz`), `0` TGSS (`150 MHz`), and `0` WENSS (`325 MHz`) sources within `5'`** (nearest NVSS source is `4.0 mJy` at `6.10'`, with `20.9–28.7 mJy` sources only at `7.25'–9.84'`, `0.0 mJy` FAST main-beam injection). The sole LoTSS DR2 (`144 MHz`) source within `3'` (`ILTJ142009.68+522933.8` at `1.53'`, `4.22 mJy`) extrapolates to only `~0.8 mJy` at `1.4 GHz` (`α = −0.75`), ruling out a radio-continuum standing-wave artifact.
- **Spectroscopic isolation corrected (`1,990 kpc → 399.1 kpc`):** The parent table's `1,990 kpc` isolation relied on incomplete SDSS DR18 coverage and missed Extended Groth Strip (EGS) redshifts in NED. NED returns `6` velocity-matched (`|Δv| < 250 km/s`) objects within `500 kpc`, anchored by the confirmed spectroscopic galaxy **`DEEP2 12028670` (`n_crosref = 12`) at `20.85'` = `399.1 kpc` (`cz = 4310.7 km/s`, `Δv = −54.8 km/s`)** (plus `CANDELS J141926.21+524545.7` at `16.05'` = `307.2 kpc`, `Δv = +131.4 km/s`). At `~399 kpc` (roughly `1.5–2×` a dwarf/field-galaxy virial radius), `J142003+523043` remains well-isolated in the field, though not `~2 Mpc` void-isolated.
- **Euclid DR1 coverage corrected (outside footprint):** Exact ESA Euclid DR1 queries return **`0` MER catalog sources within `3'`** (`dr1.mer_catalogue_wide_survey` and `wide_mode`) and show that the nearest Euclid ObsCore frames lie **`17.02'` (NISP) and `18.19'` W (VIS, `obs_id = 2186`)** of `J142003+523043` (likewise `0` HST/JWST science exposures inside the `90"` beam; nearest HST WFC3 pointing is `3.25'` away). The deepest confirmed optical non-detection is therefore **Subaru HSC DR2 Wide (`~29 mag/arcsec^2`)**, not Euclid DR1.

**2. `FASHI J095256.90-044647.7` (`ID_FASHI 20230001305`, `cz = 4857.8 km/s`, `rms = 2.35 mJy`, `SNR = 15.91`) — DOWNGRADED:**
- **Bright extended radio-galaxy complex `PMN J0952-0451` at `2.76'–5.39'` S-SW:** Multi-frequency continuum queries uncover an extended multi-component radio galaxy directly south-southwest of the FAST beam:
  - **NVSS (`1.4 GHz`):** `095253-045002` (`3.37'`, `66.9 mJy`) + `095250-045126` (`4.90'`, `22.0 mJy`) + `095255-045209` (`5.39'`, `24.0 mJy`) = **`112.9 mJy`** (plus `5.5 mJy` at `2.28'` N).
  - **CASDA RACS-mid (`1.368 GHz`):** `76.80 mJy` (`3.33'`) + `68.21 mJy` (`5.07'`) = **`145.0 mJy`** (plus `3.22 mJy` at `1.98'` and `4.43 mJy` at `2.66'`).
  - **FIRST (`1.4 GHz`) & VLASS (`3 GHz`):** Resolved lobes extending as close as **`2.76'`** (`FIRST J095254.0-044927`, `4.87 mJy`; `3.07'`, `5.91 mJy`; `3.53'`, `24.12 mJy` / `17.99 mJy` VLASS).
  - **TGSS (`150 MHz`):** `262.0 mJy` (`3.31'`) + `100.7 mJy` (`4.99'`) + `46.7 mJy` (`5.53'`) = **`409.4 mJy`**.
- **Direct match to elevated FAST baseline noise:** `J095256-044647`'s FASHI catalog `rms = 2.35 mJy` is **`3.05×` higher** than `J142003+523043` (`0.77 mJy`), consistent with continuum sidelobe/baseline-ripple degradation from `PMN J0952-0451`. Until interferometric H I synthesis (VLA/MeerKAT) verifies the `4858 km/s` line, `FASHI J095256.90-044647.7` is downgraded from a clean dark-halo candidate to a radio-continuum-contaminated candidate.
