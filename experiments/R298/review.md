# R298 review

2026-12-24. Independent reviewer. Before opening the notes I had read the brief and PLAN.md and derived: d ln Lambda_3 = (2/9) d ln v; a = 2/9 + (7/9) f; gamma - 1 = -2 alpha_Sun alpha_P/(1 + alpha_Sun alpha_P); eta_AB ~ alpha_E (alpha_A - alpha_B); (1-gamma)/|eta| = 2 alpha_Sun alpha_P/(alpha_E |alpha_A - alpha_B|). All agree with the notes. The plan already shows the expected direction, so this was not blind.

Checks done: check.py passes. DD eqs. 5-8, 77, 105-107 and the strange appendix, and Cline eq. 15 with f_N = 0.30 +- 0.03, were read in the extracted texts. STO N1, N2, N4, E8b and bridges.md rows were opened. The MICROSCOPE abstract and Cassini paper were not reopened.

## Findings

1. **OK.** Thresholds, exponent 2/27, sum 2/9. Fixing alpha_s at mu_h (in Planck units) equals fixing Lambda_6 at one loop, given no other v-dependent coloured state.
2. **OK.** Normalisation: DD phi = chi/(sqrt2 M_Pl reduced), alpha = d ln m/d phi, force 1 + alpha alpha. d_h = sqrt2 d ln v/(d chi/M_Pl). No missing factor of 2.
3. **OK.** 273, 7.0e-15, 1.9e-12, 2.5e-5, 1.3e7, f < 1e-12, N2 unchanged, 9/7 and 2/7, ratio about 70 without thresholds, d_m^2 ratio about 40.
4. **ERROR (F01, F05, sources.md).** The portal model, DD eqs. 105-107, is in DD sec. 7.5 "Specific models", not sec. 9 (sec. 9 is Conclusions). Fix: replace "sec. 9" by "sec. 7.5" in all places.
5. **ERROR (F03 step 3, notation).** a_A, a_B mean d ln m/d ln v in F02 and F04, but in "eta_AB = 2 (a_A - a_B)/(a_A + a_B)" they are accelerations. Read with F02's a_A the equation is false. Fix: "eta_AB = 2 (g_A - g_B)/(g_A + g_B), g the acceleration toward S, = ...". In step 7 add "the source of the free-fall test is the Earth E: eta = alpha_E (alpha_A - alpha_B); a_P = a_E cancels".
6. **GAP (F04, check.py).** a_Earth ~ 0.32 has no derivation or source. With it x >= 1.15e4, which rounds to 1.2e4, not 1.1e4. Fix: use a_Earth = a_Sun = 0.30 (state the approximation). Then |d_h| <= 3.3e-6, x >= 1.1e4, "1.2e8 in eta" (not 1.3e8). In check.py set aEarth = 30/100 (asserts still pass). In F05 write "1.1e-11" for "1.0e-11".
7. **GAP (F02, F05).** The strange-quark argument is half quoted. DD's appendix also gives a crude estimate that strange exchange in nuclear binding could raise the A^(-1/3) coefficient by 20-30% (near eq. 113). That is composition dependent. Fix in F02, after "nearly drops out": "The same appendix estimates that strange exchange in nuclear binding could raise the surface (A^-1/3) coefficient by 20 to 30%." Add to F05 Uncertainty: "Strange-quark binding, not included, could move the Ti-Pt difference at a similar level."
8. **WORDING (F03 premise v).** A phi F^2 coupling does not bend rays in geometric optics, so fixed alpha is not what keeps light uncoupled. Fix: "(v) Low-energy alpha fixed: no electromagnetic charges. Null rays do not feel the conformal factor."
9. **GAP (F04 Ways out, F05 first line).** Fixed G/M_Pl in the Einstein frame is a premise too. Add to Ways out: "A coupling of the field to curvature, or a second light field." In F05 write "If, in the Einstein frame, the only thing a massless, unscreened, linearly coupled scalar moves is the Higgs value (one loop):".
10. **WORDING (F05 Not new).** Add: "The link between gamma and free fall is the standard scalar-tensor one (DD eqs. 8, 77)."
11. **WORDING (F03 last paragraph).** "The brief's" is internal. Fix: "The first guess ..."
12. **GAP (F04, observation for the coordinator, not an edit of STO).** bridges.md N4 says the field moved by 1 "reduced Planck units" and proofs/core_numbers.py uses d_q = delta/delta_phi in DD's normalisation. DD's phi = 1 is chi = sqrt2 M_Pl reduced. If chi = M_Pl is meant, d_q = sqrt2 x 0.02, the bound on d_g* is about 8.5e-11 and the cancellation about 3.5e-8. F04 converts correctly. Fix: add one sentence to F04 recording this as an open point for the author. The conclusion does not change.

## Verdict

| Target | Verdict |
|---|---|
| F01 | accept after fix 4 |
| F02 | accept after fix 7 |
| F03 | accept after fixes 5, 8, 11 |
| F04 | accept after fixes 6, 9, 12 |
| F05 | accept after fixes 4, 6, 7, 9, 10 |

No novelty claim found; prior art is stated honestly. The weakest step is the composition difference: a semi-empirical charge without strange quarks.
