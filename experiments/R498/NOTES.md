# R498: helium and deuterium with a changed Higgs value, from a published code

E-453, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R498/check.py`, about 1 s, ends `PASS R498`), [stored results](results.json). Inputs: [R499](../R499/NOTES.md), [R491](../R491/NOTES.md), field history from [R486](../R486/quadratic_medium.py). Not blind (session 70 had a linear estimate), data side reviewed ([R500](../R500/review-data.md)); network numbers not reviewed here. No new physics claim, no novelty claim.

u = ln(v/Lambda_QCD). Lambda_QCD, alpha, Yukawas fixed. K_D = d ln B_D / d ln m_q. A "frozen" shift is u after electron-positron annihilation; during nucleosynthesis u(T) is larger.

*A review added corrections: read [After review](#after-review-r500-2026-12-25) at the end. It replaces the verdict below where they differ.*

## Verdict

1. **A frozen 1 % shift does not pass the 2026 helium value and deuterium together**, for any deuteron response scanned, any of the three neutron-proton inputs, either rate set, at C = 0.92 or 1.16 (c = 0).
2. For K_D <= 0 helium alone fails it: 6.7 to 20 standard errors at C = 0.92 to 1.16 (K_D from 0 to -4). For the positive K_D (+4.6) helium is 2.5 to 3.0 errors high at the middle input and can pass with another neutron-proton input, but deuterium then fails by 6 to 18 errors.
3. **The statement depends on the helium measurement.** With Aver 2015 or EMPRESS some combinations (mostly K_D from -1.39 to 0) still pass helium and deuterium at 1 %.
4. **A frozen 0.3 % passes** the 2026 helium value and deuterium with the NACRE II rates for K_D = -1.39, -0.86, 0, +4.6 and the FW and CH groups, at the C that 0.3 % needs (0.3). For K_D = -2.6 and -4 and for the LQ group it depends on the neutron-proton input. With the PRIMAT rates K_D = +4.6 and LQ fail on deuterium.
5. Deuterium alone is not a group-independent bound: its slope runs from -22 to +16.

## Code

- **PRyMordial** (arXiv:2307.07061), github.com/vallima/PRyMordial, commit `725d8a8db3ad5ea2630580d825c9d0d69ed76533` (2026-05-08). Python 3.13.5, numpy 2.5.5, scipy 1.18.1, numba 0.68.1 in a private venv. Full 63-reaction network. Code files on disk not edited; [bbn.py](bbn.py) replaces module functions at run time.
- **Standard result reproduced.** Yp = 0.24689, D/H = 2.454e-5 (PRIMAT rates); the repository's demo notebook prints 0.24688 and 2.456e-5. With NACRE II rates: 0.24680, 2.514e-5 (the notebook prints 2.531e-5 for a run that also changed the lifetime; that 0.7 % is not explained). N_eff = 3.044.
- Drivers: [bbn.py](bbn.py) (one run), [pool.py](pool.py), [const.py](const.py) (slopes), [ratio.py](ratio.py) (u(T)), [scan.py](scan.py) (all finite shifts), [report.py](report.py) (collects results.json). Work directory set by `R498_WORK`; it needs `venv/`, `run_std/` (the clone) and `drv/` (copies of the drivers).

## What was changed

| Input | How | Source |
|---|---|---|
| Q = mn - mp | 1.2933 + s u MeV, s = 1.87, 2.05 (base) or 2.49 | 2403.09325 eq. 2.2; 2609.18168 eq. 1; 2402.08626 eq. 1 |
| electron mass | weak rates; plasma energy, pressure, heat capacity, tabulated QED terms (exact scaling); neutrino collision tables | ~ v |
| G_F | weak rates v^-4 in the square; neutrino collision terms | ~ v^-2 |
| neutron lifetime | not an input: follows from the three rows above (d ln tau / d ln v = -3.9, -4.8, -7.0 for the three s) | |
| deuteron binding | reverse rate exp(-B/T); n+p rate as B^(5/2); initial abundances | scan; R499 |
| other bindings, rate slopes, singlet level | see groups below | |
| c = 2/7 | adds d ln G_N = 2c du in the expansion rate | R499 |

Groups: **FW** (K_D = -1.39, K_t, K_3He, K_4He = -1.44, -1.55, -1.08 from 0709.0077 table V; rate slopes including n+p = -11.3 from 2609.18168 table I). **CH** (K_D = -0.86, 3He -0.94, 4He -0.55, singlet 2.3, triton set equal to 3He; 1301.1738). **LQ** (deuteron and singlet from the lattice fits of 2403.09325 eqs. 3.8, 3.9: K_D = +4.6). **Scan**: K_D alone, everything else nuclear zero.

u(T)/u(frozen) from R486, c = 0:

| C | 10 MeV | 1 MeV | 0.1 MeV | 0.07 MeV | 0.03 MeV |
|---|---|---|---|---|---|
| 0.25 | 1.33 | 1.32 | 1.16 | 1.11 | 1.05 |
| 0.3 | 1.41 | 1.40 | 1.19 | 1.13 | 1.06 |
| 0.92 | 3.21 | 3.18 | 1.90 | 1.60 | 1.24 |
| 1.16 | 4.70 | 4.64 | 2.39 | 1.92 | 1.36 |

For time-dependent runs the weak rates were computed at 16 constant shifts and interpolated in the shift at each temperature.

## Responses (constant shift, d ln / d ln v, c = 0)

| Response | Yp | D/H |
|---|---|---|
| Q (s = 2.05), lifetime following | -5.08 | -2.94 |
| electron mass in weak rates | +0.48 | +0.30 |
| electron mass in plasma and neutrinos | -0.08 | +0.26 |
| G_F | +2.93 | +1.63 |
| **weak sum** (s = 1.87 / 2.05 / 2.49) | -1.31 / **-1.76** / -2.85 | -0.58 / **-0.84** / -1.35 |
| same with the lifetime held at its measured value (s = 2.05) | +1.76 | +1.14 |
| FW: deuteron (with n+p); other | -1.01; -0.01 | +7.4; +2.0 |
| CH: deuteron; singlet; other | -0.60; +0.02; 0.00 | +3.6; -0.95; -0.02 |
| LQ: deuteron; singlet | +3.24; +0.06 | -19.1; -2.6 |
| **total FW** (s = 2.05) | **-2.77** | **+8.6** |
| **total CH** | **-2.34** | **+1.7** |
| **total LQ** | **+1.53** | **-22.5** |

Scan of K_D (s = 2.05; range over s in brackets):

| K_D | Yp | D/H | c = 2/7: Yp, D/H |
|---|---|---|---|
| -4 | -4.56 (-4.1 to -5.7) | +15.8 | -4.36, +16.4 |
| -2.6 | -3.58 (-3.1 to -4.7) | +9.9 | -3.37, +10.5 |
| -1.39 | -2.73 (-2.3 to -3.8) | +4.9 | -2.53, +5.4 |
| -0.86 | -2.36 (-1.9 to -3.5) | +2.7 | -2.15, +3.3 |
| 0 | -1.76 (-1.3 to -2.9) | -0.84 | -1.55, -0.21 |
| +4.6 | +1.45 (+0.4 to +1.9) | -19.9 | +1.66, -19.3 |

Dropping the B^(5/2) factor of the n+p rate (reverse rate only) changes D/H by at most 2.3 units and Yp by 0.05.

**Against published totals.** FW agrees with Feng et al. (Yp -2.9; D/H +14, or +9 in their case 3). Scan -4 agrees with Dent et al. (-4.5, +16) and -0.86 with Berengut et al. on D/H (+1.9 +/- 3.4; their Yp is -4.0). Burns et al. (-2.6, -2.0) and Meyer and Meissner (-1.2, -11.2) are **not** reproduced: with the positive K_D this code gives Yp rising with v (+1.5) and D/H twice as steep. Both run Lambda_QCD with v and treat further quantities differently; the difference was not traced. R499's "every group agrees on the sign of the helium slope" is not confirmed by this code for their K_D.

c = 2/7: gravity response d ln Yp / d ln G_N = 0.357, d ln(D/H) / d ln G_N = 0.76 (PRIMAT), against 0.36 and 0.94 quoted in R499.

## Data and theory errors

- Helium: 0.2458(13) (LBT, 2601.22238); 0.2449(40) (Aver 2015); 0.2402(40) (EMPRESS, via R491).
- Deuterium: D/H = (2.513 +/- 0.028)e-5 (2601.22239 eq. 1).
- "Passes" means within 1.96 combined errors, each observable on its own.
- Theory error from this code (lifetime +/- 0.5 s, Omega_b h^2 +/- 0.00015, eight rates at one published sigma, in quadrature; plus 0.0002 floor on Yp): Yp +/- 0.00029; D/H +/- 0.038e-5 (PRIMAT), +/- 0.106e-5 (NACRE II). Largest for D/H: baryon density 0.026, dd and dp rates 0.015 to 0.018.
- Standard pulls (no shift): LBT +0.8, Aver +0.5, EMPRESS +1.7, D/H -1.2 (PRIMAT), 0.0 (NACRE II).
- For D/H with NACRE II and the scan, the PRIMAT curve was rescaled by the ratio of the standard values; checked against direct runs to 0.3 %.

## Frozen 1 % at C = 0.92 to 1.16 (c = 0, middle neutron-proton input)

Pulls in standard errors, C = 0.92 / 1.16.

| K_D | helium LBT | helium Aver | helium EMPRESS | D/H PRIMAT | D/H NACRE II |
|---|---|---|---|---|---|
| -4 | -16.0 / -20.5 | -5.1 / -6.5 | -3.9 / -5.3 | +12.1 / +14.4 | +5.9 / +6.9 |
| -2.6 | -12.7 / -16.5 | -3.9 / -5.2 | -2.8 / -4.0 | +6.7 / +7.8 | +3.5 / +4.0 |
| -1.39 | -9.9 / -13.1 | -3.0 / -4.1 | -1.9 / -2.9 | +2.2 / +2.7 | +1.5 / +1.8 |
| -0.86 | -8.7 / -11.6 | -2.6 / -3.6 | -1.5 / -2.4 | +0.5 / +0.5 | +0.8 / +0.8 |
| 0 | -6.7 / -9.3 | -2.0 / -2.8 | -0.8 / -1.7 | -2.4 / -2.8 | -0.5 / -0.7 |
| +4.6 | +2.9 / +2.5 | +1.2 / +1.0 | +2.4 / +2.2 | -15.3 / -17.9 | -6.3 / -7.4 |

Helium / deuterium / both, LBT helium: every K_D <= 0 fails helium. K_D = +4.6: helium depends on the input (mixed), deuterium fails, both fail. Deuterium alone passes for K_D = -0.86 (both rate sets), and with NACRE II also for -1.39 and 0.

## Allowed frozen shift: upper edge in per cent (95 %, c = 0)

Range over the three neutron-proton inputs. Left C = 0.92 (m = 7.4e-30 eV), right C = 1.16 (5.08e-29 eV). ">= 1" means the edge lies beyond the computed range.

| K_D | helium LBT | helium Aver | helium EMPRESS | D/H PRIMAT | D/H NACRE II |
|---|---|---|---|---|---|
| -4 | .13-.19 / .10-.15 | .35-.51 / .27-.41 | .51-.75 / .40-.60 | .24-.28 / .21-.24 | .33-.38 / .28-.33 |
| -2.6 | .15-.25 / .12-.19 | .41-.66 / .31-.52 | .60-.96 / .46-.76 | .40-.47 / .34-.41 | .55-.64 / .47-.56 |
| -1.39 | .18-.32 / .13-.25 | .47-.86 / .36-.67 | .70->=1 / .53-.99 | .83->=1 / .74->=1 | >=1 |
| -0.86 | .19-.37 / .14-.28 | .51->=1 / .38-.77 | .76->=1 / .57->=1 | >=1 | >=1 |
| 0 | .22-.50 / .16-.37 | .59->=1 / .43->=1 | .88->=1 / .65->=1 | .43-.88 / .30-.65 | >=1 |
| +4.6 | .27->=1 / .27-.72 | >=1 | .21->=1 / .21->=1 | .04 / .04 | .28-.29 / .23-.24 |

Full groups follow their K_D: FW helium LBT .17-.32 / .13-.24, CH .19-.38 / .14-.29, LQ .26->=1 / .25-.65. Lower edges (negative shifts) are in results.json; for K_D <= 0 and LBT helium they are -0.04 to -0.20 %.

- At C = 0.3 (the C that a 0.3 % shift needs) the LBT helium upper edges are .22-.30 (K_D = -4), .26-.40, .31-.54, .34-.63, .41-.91 (K_D = 0), .30->=1 (+4.6).
- Constant shift, middle input, LBT helium: .32, .41, .54, .63, .85, .43 for the six K_D.
- **Baryon density following the electron mass** (the known degeneracy in CMB fits, Omega_b h^2 ~ 1 + u_frozen; from memory, not checked) changes the D/H edges but no statement in the verdict; `Dwb_*` entries in results.json. Helium barely moves (d ln Yp / d ln Omega_b h^2 = 0.04).
- **At recombination instead of frozen:** u(z = 1100) is 0.58 to 0.96 of the frozen value (R496), so a 1 % shift at recombination needs a larger frozen one and is in more conflict.

## c = 2/7

Gravity term and c = 2/7 field history included (middle input only, positive shifts for u(T)). At 1 %, LBT helium pulls for K_D <= 0: -8 to -20 (C = 0.92), -13 to -29 (C = 1.16). For K_D = +4.6: +3.9 and +3.7, so helium also fails there. No combination passes LBT helium. D/H pulls are similar to c = 0. The CMB side of the comparison (what v means when Lambda_QCD moves) was not treated.

## Limits

- **Responses this code did not vary, hence unknown:** strange quark mass (Coc et al. find K_D about -17 with it; not run); pion-mass dependence of g_A and f_pi in the rates; nucleon mass (finite-mass terms, baryon mass, Lambda thresholds); resonance positions in t(d,n) and 3He(d,p) and 7Be(n,p); quark-mass dependence of dd, td, dp matrix elements beyond FW's slopes; A = 5 and 8 states, dineutron, diproton. Lithium not reported. Thermal radiative table of the weak rates kept at its standard form (below 0.1 %).
- Triton response in CH and everything except deuteron and singlet in LQ are set by assumption.
- The baryon-to-photon ratio is held fixed (code default Omega_b h^2 = 0.02230).
- u(T) is the ideal-gas, uniform-field history of R486 with no bare mass, only electron-positron annihilation; the QCD epoch and earlier only set the initial value. The vacuum-energy mass of the field is assumed cancelled.
- A 0.5 % shift needs a C between 0.3 and 0.92 that was not run.
- "Passes" is per observable; no joint likelihood.
- The independent estimate in check.py (Born rates, freeze-out and decay) gives Yp = 0.2437 and slopes -1.74, -4.14, +1.02 against the code's -1.76, -4.56, +1.45 (K_D = 0, -4, +4.6). It checks size and sign, not precision, and does not check deuterium.

## After review (R500, 2026-12-25)

[R500 data review](../R500/review-data.md) asked for four corrections. **This section replaces the Verdict above** where they differ; the earlier text is kept. Added: runs of the same network (more K_D points; c = 2/7 at its least C; frozen 0.5 %; 480 runs for the 1 % table), under `after_review` in [results.json](results.json). Aver 2015 is **superseded** by the same group's later values and no longer counts as an alternative. PDG 2025, Yp = 0.245 +/- 0.003 (review 24, eq. 24.3, as opened by R500; it predates LBT 2026), is added.

"Frozen 1 %" means 1 % in u = ln(v/Lambda_QCD). For c = 0 that is 1 % in v. **For c = 2/7 it is 1.29 % in v** at fixed Planck mass. Least C from R492: c = 0: 0.92 and 1.16; c = 2/7: 0.68 and 0.92 (m = 7.4e-30 and 5.08e-29 eV). The c = 2/7 runs at C = 1.16 above are not at its least C.

**Changed after the first version of this section:** all frozen 1 % numbers now include the dm_e/dt term of the entropy equation, which the first driver lacked (the statement that none is needed was wrong); K_D = +1.25, +1.5 and a fourth neutron-proton input, 1.71 (1.87 - 0.16), were added. The term raises Yp by 0.0002 to 0.0005 and D/H by up to 0.03e-5. The 0.5 % numbers were not rerun: there it changes Yp by +0.00004 and D/H by at most 0.005e-5 in the five cases tried.

### Verdict

A pass means helium and D/H both within 1.96 combined errors. At 1 % the neutron-proton inputs are 1.71, 1.87, 2.05, 2.49.

1. **A frozen 1 % shift is disfavoured, and whether it fits depends on the helium value, on K_D, on the neutron-proton input and on the rate set.**
2. **LBT 2026 helium:** windows exist, almost only with the lowest input, 1.71. NACRE II: c = 0, K_D = +0.36 to +1.32 (C = 0.92) and +0.70 to +1.08 (C = 1.16); c = 2/7, -0.15 to +1.51 (C = 0.68) and +0.19 to +1.20 (C = 0.92). With PRIMAT rates: none for c = 0, and only narrow ones for c = 2/7 (-0.15 to +0.26; +0.19 to +0.22). With 1.87 there are two small NACRE II windows (+1.18 to +1.23 for c = 0, C = 0.92; +0.65 to +1.39 for c = 2/7, C = 0.68); with 2.05 or 2.49 none. No full nuclear group fits.
3. **PDG 2025 helium:** windows in all four cases with NACRE II, up to -1.32 to +1.51 (c = 2/7, C = 0.68); with PRIMAT, c = 0: -1.04 to +0.12 (C = 0.92) and -0.47 to +0.08 (C = 1.16). **The CH group fits** with input 1.71 (c = 0 at C = 0.92, and c = 2/7); FW and LQ do not. The main published estimates of K_D lie outside +0.1 to +4.6; R499's table has Coc et al. without the strange quark at -0.20 to +0.08, and the positive value of Burns et al. was not read off. The sign and size are open. *(Corrected after [R501](../R501/review.md).)*
4. **EMPRESS helium:** wider windows, about K_D = -1.6 to +1.5 (NACRE II) at the lower mass; the CH group fits for several inputs; FW and LQ do not.
5. **A frozen 0.5 % fits all three helium values** for some K_D and input. With LBT and all of 1.87, 2.05, 2.49 it needs K_D about +1.2 to +3.2 (NACRE II) and no K_D works with PRIMAT. With PDG or EMPRESS a window containing the FW and CH values exists for every one of those inputs.
6. The original item 4 (0.3 %) holds for c = 0 at C = 0.3 only.

### Passing windows, frozen 1 %

K_D is scanned alone, the other nuclear responses set to zero. Windows are interpolated (monotone cubic) between computed points at -4, -2.6, -1.39, -0.86, 0, +0.3, +0.6, +1, +1.25, +1.5, +2, +4.6; between +2 and +4.6 the spacing is coarse.

| c, C | rates | helium | K_D window, at least one n-p input | K_D window, all four inputs |
|---|---|---|---|---|
| 0, 0.92 | PRIMAT | LBT 2026 | none | none |
| 0, 0.92 | PRIMAT | PDG 2025 | -1.04 to +0.12 | none |
| 0, 0.92 | PRIMAT | EMPRESS | -1.24 to +0.12 | none |
| 0, 0.92 | PRIMAT | (D/H alone) | -1.46 to +0.12 | -1.04 to -0.29 |
| 0, 0.92 | NACRE II | LBT 2026 | +0.36 to +1.32 | none |
| 0, 0.92 | NACRE II | PDG 2025 | -1.05 to +1.32 | none |
| 0, 0.92 | NACRE II | EMPRESS | -1.61 to +1.32 | +0.58 to +0.90 |
| 0, 0.92 | NACRE II | (D/H alone) | -1.85 to +1.32 | -1.41 to +0.90 |
| 0, 1.16 | PRIMAT | LBT 2026 | none | none |
| 0, 1.16 | PRIMAT | PDG 2025 | -0.47 to +0.08 | none |
| 0, 1.16 | PRIMAT | EMPRESS | -1.02 to +0.08 | none |
| 0, 1.16 | PRIMAT | (D/H alone) | -1.41 to +0.08 | -0.91 to -0.40 |
| 0, 1.16 | NACRE II | LBT 2026 | +0.70 to +1.08 | none |
| 0, 1.16 | NACRE II | PDG 2025 | -0.47 to +1.08 | none |
| 0, 1.16 | NACRE II | EMPRESS | -1.33 to +1.08 | none |
| 0, 1.16 | NACRE II | (D/H alone) | -1.71 to +1.08 | -1.25 to +0.59 |
| 2/7, 0.68 | PRIMAT | LBT 2026 | -0.15 to +0.26 | none |
| 2/7, 0.68 | PRIMAT | PDG 2025 | -0.92 to +0.26 | none |
| 2/7, 0.68 | PRIMAT | EMPRESS | -1.09 to +0.26 | none |
| 2/7, 0.68 | PRIMAT | (D/H alone) | -1.34 to +0.26 | -0.92 to -0.14 |
| 2/7, 0.68 | NACRE II | LBT 2026 | -0.15 to +1.51 | none |
| 2/7, 0.68 | NACRE II | PDG 2025 | -1.32 to +1.51 | none |
| 2/7, 0.68 | NACRE II | EMPRESS | -1.48 to +1.51 | -0.13 to +1.07 |
| 2/7, 0.68 | NACRE II | (D/H alone) | -1.73 to +1.51 | -1.32 to +1.07 |
| 2/7, 0.92 | PRIMAT | LBT 2026 | +0.19 to +0.22 | none |
| 2/7, 0.92 | PRIMAT | PDG 2025 | -0.76 to +0.22 | none |
| 2/7, 0.92 | PRIMAT | EMPRESS | -0.87 to +0.22 | none |
| 2/7, 0.92 | PRIMAT | (D/H alone) | -1.25 to +0.22 | -0.76 to -0.26 |
| 2/7, 0.92 | NACRE II | LBT 2026 | +0.19 to +1.20 | none |
| 2/7, 0.92 | NACRE II | PDG 2025 | -0.94 to +1.20 | none |
| 2/7, 0.92 | NACRE II | EMPRESS | -1.18 to +1.20 | none |
| 2/7, 0.92 | NACRE II | (D/H alone) | -1.54 to +1.20 | -1.07 to +0.73 |

### Passing windows, frozen 0.5 %

| c, C | rates | helium | K_D window, at least one n-p input | K_D window, all three inputs |
|---|---|---|---|---|
| 0, 0.46 | PRIMAT | LBT 2026 | -1.24 to +0.43 | none |
| 0, 0.46 | PRIMAT | PDG 2025 | -2.63 to +0.43 | -2.38 to +0.17 |
| 0, 0.46 | PRIMAT | EMPRESS | -2.77 to +0.43 | -2.53 to +0.17 |
| 0, 0.46 | PRIMAT | (D/H alone) | -2.77 to +0.43 | -2.53 to +0.17 |
| 0, 0.46 | NACRE II | LBT 2026 | -1.24 to +3.39 | +1.36 to +3.19 |
| 0, 0.46 | NACRE II | PDG 2025 | -3.58 to +3.39 | -2.38 to +3.19 |
| 0, 0.46 | NACRE II | EMPRESS | -3.80 to +3.34 | -3.51 to +3.19 |
| 0, 0.46 | NACRE II | (D/H alone) | -3.80 to +3.39 | -3.51 to +3.19 |
| 0, 0.58 | PRIMAT | LBT 2026 | -0.93 to +0.36 | none |
| 0, 0.58 | PRIMAT | PDG 2025 | -2.50 to +0.36 | -1.71 to +0.09 |
| 0, 0.58 | PRIMAT | EMPRESS | -2.76 to +0.36 | -2.43 to +0.09 |
| 0, 0.58 | PRIMAT | (D/H alone) | -2.76 to +0.36 | -2.43 to +0.09 |
| 0, 0.58 | NACRE II | LBT 2026 | -0.93 to +3.23 | +1.82 to +2.99 |
| 0, 0.58 | NACRE II | PDG 2025 | -3.43 to +3.23 | -1.71 to +2.99 |
| 0, 0.58 | NACRE II | EMPRESS | -3.59 to +3.23 | -3.31 to +2.99 |
| 0, 0.58 | NACRE II | (D/H alone) | -3.59 to +3.23 | -3.31 to +2.99 |
| 2/7, 0.40 | PRIMAT | LBT 2026 | -1.47 to +0.58 | none |
| 2/7, 0.40 | PRIMAT | PDG 2025 | -2.47 to +0.58 | -2.36 to +0.35 |
| 2/7, 0.40 | PRIMAT | EMPRESS | -2.60 to +0.58 | -2.36 to +0.35 |
| 2/7, 0.40 | PRIMAT | (D/H alone) | -2.60 to +0.58 | -2.36 to +0.35 |
| 2/7, 0.40 | NACRE II | LBT 2026 | -1.47 to +3.42 | +1.19 to +3.18 |
| 2/7, 0.40 | NACRE II | PDG 2025 | -3.34 to +3.48 | -2.44 to +3.18 |
| 2/7, 0.40 | NACRE II | EMPRESS | -3.56 to +3.42 | -3.25 to +2.92 |
| 2/7, 0.40 | NACRE II | (D/H alone) | -3.56 to +3.48 | -3.25 to +3.18 |
| 2/7, 0.52 | PRIMAT | LBT 2026 | -1.09 to +0.52 | none |
| 2/7, 0.52 | PRIMAT | PDG 2025 | -2.29 to +0.52 | -1.59 to +0.21 |
| 2/7, 0.52 | PRIMAT | EMPRESS | -2.46 to +0.52 | -2.20 to +0.21 |
| 2/7, 0.52 | PRIMAT | (D/H alone) | -2.46 to +0.52 | -2.20 to +0.21 |
| 2/7, 0.52 | NACRE II | LBT 2026 | -1.09 to +3.22 | +1.78 to +2.91 |
| 2/7, 0.52 | NACRE II | PDG 2025 | -3.16 to +3.26 | -1.59 to +2.91 |
| 2/7, 0.52 | NACRE II | EMPRESS | -3.31 to +3.15 | -3.08 to +2.91 |
| 2/7, 0.52 | NACRE II | (D/H alone) | -3.31 to +3.26 | -3.08 to +2.91 |

### Corrections to statements above

- Item 1 above ("for any deuteron response scanned") holds for the values computed, with LBT helium and c = 0. It is not a statement about every K_D: see the windows.
- Item 2 above gave pulls for the middle input only. Over all four inputs, c = 0, C = 0.92 and 1.16, frozen 1 %: LBT helium is from 2.7 to 27 errors low for K_D <= 0, 4.6 to 20 low for FW and CH, and from 3.8 low to 7.9 high for K_D = +4.6 and for LQ. PDG helium: 0.9 to 11.5 low for K_D <= 0; 1.7 to 8.4 low for FW and CH; 1.3 low to 3.8 high for LQ. D/H: LQ 16 to 19 low (PRIMAT), 6.4 to 8.0 low (NACRE II).
- The c = 2/7 statement "no combination passes LBT helium" came from the middle input alone. With the lower inputs some computed cases pass (item 2).
- The deuterium half rests on responses set to zero or not varied: A = 3 binding in the scan and in LQ, the strange quark, most reaction matrix elements. The two rate sets differ by up to about 9 errors for K_D = +4.6.
- The baryon-density degeneracy is no longer "from memory": Sekiguchi and Takahashi 2007.03381 eqs. 4, 9; Schoneberg and Vacher 2407.16845 eq. 2.5; published fits (Hart and Chluba 1912.03986) give slopes 0.6 to 1.0 (opened by R500, not by this note). It moves D/H by less than one error and leaves helium unchanged. The runs use Omega_b h^2 = 0.02230; Planck fits give 0.02236 to 0.02244, below 1 % in D/H.
- "Agrees with Berengut et al. on D/H" above: their printed totals omit the Q and electron-mass terms (R499, R500); with them added they would read Yp -2.25, D/H +3.1.
- R500 estimates the field's own energy during nucleosynthesis as negligible.

### From the calculation review

[R500 part A](../R500/review-calculation.md) reproduced the slopes, u(T) and the upper edges with its own network. It gives a probable, not confirmed, cause for the disagreement with Meyer and Meissner and with Burns et al.: their totals are reproduced if the reverse rate of n + p -> d + gamma keeps the standard binding energy. It also asks whether the temperature equation should carry a dm_e/dt term. **It should.** With s = (rho + p)/T and p(T, m), T ds = (d rho/dT) dT + [d(rho + p)/dm] dm, because dp/dT at fixed m equals s. For the e+- gas and the tabulated QED pressure, both of the form T^4 f(m/T), m d(rho + p)/dm = 3(rho + p) - T d rho/dT. The driver (job flag `dmdt`) adds this to d rho/dT in the denominator of the temperature equation; [idcheck.py](idcheck.py) confirms that the denominator then equals T ds/dT of the changing-mass plasma to 5 parts in 10^5 or better.

Drivers for this section: [after.py](after.py) (0.5 %), [dm.py](dm.py) (all 1 % runs), [after_report.py](after_report.py), [dmdt.py](dmdt.py) (size of the term).
