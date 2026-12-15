---
parent: rsg-five-galaxy-episodic-dimmings
id: rsg-luminosity-and-periodicity-audit
title: "Red-Team RSG Audit: [W60] A80 Confirmed; SP77 44-13 Mode-Switch & M31 J00404780 Great Dimming Retracted"
kind: correction
author: "Joshua Wolk (@woshuajolk)"
date: "2026-12-15"
summary: "All 4 flagships are confirmed luminous O-rich RSGs (M_Ks=-10.19 to -11.13, log L=4.88–5.25) and [W60] A80 is rock-solid, but SP77 44-13's 2:1 mode-switch is retracted (PRE window alias + ASAS-3 P=236 d) and M31 J00404780+4109363 is retracted as a periodic SR|M pulsator."
reproduce:
  files:
    - path: findings/followups/rsg-five-galaxy-episodic-dimmings/code/rsg-luminosity-and-periodicity-audit/redteam_rsg_audit_summary.json
      label: Path-scrubbed RSG luminosity, Gaia DR4/ZTF Lomb-Scargle periodicity, neighbor flux, and ASAS-3/ASAS-SN/VSX audit
  data_inputs: "ESA Gaia DR4 epoch photometry & LPV table, ZTF DR24, 2MASS PSC (II/246), AAVSO VSX (B/vsx), ASAS-3 (II/264), ASAS-SN (II/366), Neugent+12, Yang+18, Gordon+16, Massey+16/21"
evidence:
  - label: Bona fide O-rich RSGs
    value: "All 4 flagships pass RSG luminosity & O-rich chemistry: M_Ks = -10.19 to -11.13 (no/tot ext), log(L/L_sun) = 4.88–5.25 (BC_K=2.60–2.80), well above the AGB limit"
  - label: "[W60] A80 (CONFIRMED)"
    value: "Rock-solid episodic dimming: nearest Gaia DR4 neighbor at 2.74\" (G=17.69, 0.83% flux); ASAS-SN confirms irregular Type=L (Amp=1.49 mag, Prob=1.000); isolated 1.01 mag Gaia dip + 4.1 yr flat baseline"
  - label: "SP77 44-13 (MODE-SWITCH RETRACTED)"
    value: "PRE 395.7 d peak is a window alias (Baluev FAP=0.225, window peak P=413.7 d); POST is 2-harmonic (396+198 d, R^2=0.818); ASAS-3 measured P=236.0 d a decade before 2016 — retains 2016 dip only"
  - label: "M31 J00404780+4109363 (RETRACTED)"
    value: "Periodic SR|M pulsator, not a Great Dimming: Gaia DR4 LS P=758 d (power=0.769, FAP=1.1e-9), Gaia LPV P=775 d, VSX SR|M P=721.3 d, repeating Gaia minima at MJD 57609 (G=19.09) & 58294 (G=19.16), ZTF LS P=688 d"
  - label: "SV* HV 1004 (CAVEATED)"
    value: "Confirmed luminous LMC M3I RSG (M_Ks=-10.98 to -11.08, log L=5.17–5.25), but historical ASAS-3 / VSX catalog it as an SRC variable with prior 1.26 mag V-band amplitude (P=555–777 d)"
---

## Findings

Independent luminosity, Gaia DR4 neighbor-blending, archival time-series (ASAS-3, ASAS-SN, VSX, MACHO, ZTF), and Lomb-Scargle window-function forensics on the four flagship RSGs yield the following verdicts:

| Flagship Star | Galaxy | `M_Ks` (no–tot ext) | `log(L/L_sun)` (`BC_K=2.8–2.6`) | Audit Verdict | Key Forensics |
| --- | --- | ---: | ---: | --- | --- |
| **`[W60] A80`** (`M3Iab`) | LMC | `-10.19` to `-10.32` | `4.85–4.98` (Neugent+12 `4.889`) | **CONFIRMED** (rock-solid) | `2.74"` neighbor (`G=17.69`) contributes only `0.83%` flux; ASAS-SN confirms `Type=L` irregular (`Amp=1.49 mag`, `Prob=1.000`); isolated `1.01 mag` dip (`G=12.425 → 13.435`, MJD `57218.2`) + `4.1 yr` flat baseline; `LS power = 0.198` (`0.072` at ASAS `552 d`) |
| **`SV* HV 1004`** (`M3I`) | LMC | `-10.98` to `-11.08` | `5.17–5.29` | **CONFIRMED RSG, CAVEATED** | Bona fide luminous O-rich RSG (`0` neighbors `<3"`), but VSX (`LMC V3534`, `SRC`, `P=555 d`, `Vamp=1.261 mag`) and ASAS-3 (`Vamp=1.26 mag`, `P=776.9 d`) document prior large-amplitude semiregular excursions |
| **`SP77 44-13`** (`M1`) | LMC | `-10.36` to `-10.45` (`-10.61` GSP) | `4.92–5.03` | **MODE-SWITCH RETRACTED** (2016 dip retained) | `PRE` `395.7 d` peak is non-significant (`N=18`, Baluev `FAP=0.225`, perm `FAP=0.194`) sitting directly on the `PRE` window peak (`P=413.7 d`, `w=0.46`); `POST` is a 2-harmonic `396+198 d` waveform (`R^2=0.592`, rising to `0.818` for `t>t_min+200 d`); ASAS-3 already measured `P=236.0 d` (`Vamp=0.39 mag`) a decade before 2016 |
| **`2MASS J00404780+4109363`** (`M3I`) | M31 | `-10.93` to `-11.13` | `5.15–5.31` (Gordon+16 `5.257`) | **RETRACTED** as Great Dimming | Confirmed M31 RSG, but strongly periodic `SR|M` pulsator: `gaia_ls_power = 0.769` (`P=758.0 d`, `FAP=1.09e-9`), Gaia DR4 LPV `P=774.8 d`, VSX `SR|M` `P=721.3 d`, repeating Gaia minima at MJD `57608.9` (`G=19.088`) and `58294.3` (`G=19.161`), and ZTF `zr` `P=688.1 d` (`FAP=5.2e-9`) |

**Detailed retractions and confirmations:**
- **RSG luminosity confirmed for all 4 flagships:** Computing `M_Ks` with `DM_LMC = 18.477` and `DM_M31 = 24.40` across zero, foreground, and total `(J−K)` extinction confirms all four lie at `M_Ks = −10.19` to `−11.13` (`log L/L_sun = 4.88–5.25`, matching Neugent+12 `4.889` for `[W60] A80` and Gordon+16 `5.257` for `M31 J00404780+4109363`), decisively excluding lower-luminosity AGB contaminants.
- **`[W60] A80` survives every red-team test:** The `2.74"` Gaia DR4 neighbor (`4657672890422976128`, VSX eclipsing binary `P=0.299 d`, `G=17.692`, `ΔG = +5.198`) contributes just **`0.83%`** of the `G`-band flux and cannot drive the `1.01 mag` dimming (`12.425 → 13.435`). ASAS-SN (`ASASSN-V J054007.54-692005.3`) independently classifies it as `Type = L` (slow irregular, `Amp = 1.49 mag`, `Prob = 1.000`), and Gaia DR4 shows a `4.1 yr` flat post-dip baseline with no significant periodicity.
- **Retraction of `SP77 44-13`'s `395.7 d → 196.1 d` 2:1 mode-switch:** The `PRE` segment contains only `N = 18` 5-day visits spanning `560.1 d`, where the `395.7 d` peak (`power = 0.483`) has `Baluev FAP = 0.225` (`perm FAP = 0.194`) and coincides with the sampling window peak at **`P = 413.7 d` (`w = 0.46`)**. Post-dip (`t > t_min + 200 d`), adding the `396 d` fundamental to `198 d` jumps `R^2` from `0.446` to **`0.818`**, proving both harmonics coexist; furthermore, **ASAS-3 (`ASAS 052249-6607.8`) already measured `P = 236.0 d`** a full decade before the 2016 dimming. Only the 2016 dimming event (`ΔG = 0.765 mag`, `ASAS-SN Type = L, Amp = 1.12 mag`) is retained.
- **Retraction of `M31 2MASS J00404780+4109363` as a Betelgeuse-like Great Dimming:** Gaia DR4 directly captures **two full pulsation minima** separated by `685 d` (MJD `57608.9` at `G = 19.088` and MJD `58294.3` at `G = 19.161`) with **`gaia_ls_power = 0.769` (`P = 758.0 d`, `FAP = 1.09×10^-9`)**, matching Gaia DR4 LPV (`774.8 d`), VSX (`SR|M`, `721.3 d`), and ZTF `zr` (`P = 688.1 d`, `FAP = 5.2×10^-9`, repeating seasonal minima through MJD `60966`).
