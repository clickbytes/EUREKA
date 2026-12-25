# R500: review of observations, inputs and claims (R498, R499)

E-455, 2026-12-25. Reviewer wrote none of the work. Numbers from the network are not recomputed here (other reviewer). Pulls below are read from `R498/results.json` with a throw-away script (not kept), PCHIP interpolation, "pass" = within 1.96 combined errors in each observable.

## Observations at source

| Value | Source (opened) | Status |
|---|---|---|
| Yp = 0.2458 +- 0.0013 | LBT IV, 2601.22238, abstract; repeated in LBT V, 2601.22239 | newest, most precise; weighted mean of 15 objects |
| Yp = 0.2449 +- 0.0040 | Aver et al. 2015, 1503.08146, abstract | **superseded** by the same group (0.2448 +- 0.0033 in 2021, then LBT IV; stated in LBT V sec. 1) |
| Yp = 0.2402 +- 0.0040 | EMPRESS XV, 2506.24050 v3 (abstract page) | independent of LBT, 1.3 errors lower; replaces EMPRESS VIII (0.2370, used by Feng) |
| Yp = 0.245 +- 0.003 | PDG review 24, revision of August 2025, eq. 24.3 | **the consensus value**; systematics (about 0.002) dominate; predates LBT IV |
| D/H = (2.513 +- 0.028)e-5 | 2601.22239 eq. 1 | current |
| D/H = (2.508 +- 0.029)e-5 | PDG eq. 24.2 (scale factor 1.08) | consensus; agrees |

## MUST

**M1. The consensus value is missing, and a superseded one is used as an alternative.** Judging by LBT IV alone is not enough: its error is 2.3 times smaller than PDG's and it has no independent confirmation. Add a PDG column; mark Aver 2015 as superseded. At a frozen 1 %, c = 0, C = 0.92 and 1.16, PDG helium and D/H:

| set | helium pull (3 neutron-proton inputs) | D/H pull, NACRE II |
|---|---|---|
| FW | -3.2 to -8.5 | +2.8 to +3.7 |
| CH | -2.6 to -7.7 | -0.0 to +0.6 |
| LQ | -1.5 to +2.6 | -6.5 to -8.1 |
| scan K_D = 0 | -1.8 to -6.7 | -0.3 to -1.1 |

Of 108 c = 0 runs, 2 pass both (K_D = 0, s = 1.87, C = 0.92). With LBT: none. Upper edge of the jointly allowed shift (middle input, C = 0.92 to 1.16): LBT 0.03 to 0.36 %, PDG 0.03 to 0.77 %.

**M2. "For any deuteron response scanned" hides a gap.** No point between K_D = 0 and +4.6 was run. Interpolating the six scan points at 1 % (not a network run): with PDG values both observables pass for K_D from about -0.16 up to 1.2, depending on s, C and rate set. With LBT none pass, but the best case is 2.0 errors (K_D = 1.2, s = 1.87, C = 0.92, NACRE II), at the threshold. No group reports K_D in the gap, but the sign and size are open (R499). Say "for the values computed", not "any".

**M3. c = 2/7 was run with the middle neutron-proton input only.** "No combination passes LBT helium" and "helium also fails there" (K_D = +4.6, pulls +3.7 to +3.9) are not supported over the input range: at c = 0 the same K_D has helium -1.9 at s = 2.49, C = 0.92 (passes). Corrected: "With the middle neutron-proton input, no combination passes LBT or PDG helium together with deuterium." With EMPRESS one of 36 passes (K_D = 0). Also say that "1 %" for c = 2/7 is 1 % in u, i.e. 1.29 % in v.

**M4. Title-level wording.** "A frozen 1 % shift does not pass" is true of the computed runs with LBT helium. It is not "1 % is excluded": it depends on the helium value (M1), on K_D (M2), and the deuterium half depends on responses set to zero or not varied (A = 3 binding in the scan and in LQ, strange quark, reaction matrix elements, rate set: PRIMAT and NACRE II differ by up to 9 errors for K_D = +4.6).

## Baryon density (not the largest omission)

A shifted m_e at recombination moves the CMB baryon density: d ln omega_b = d ln m_e along the degeneracy (Sekiguchi and Takahashi 2007.03381, eqs. 4 and 9; Schoneberg and Vacher 2407.16845, eq. 2.5). Published fits (Hart and Chluba 1912.03986, tables 1 and 3): Planck alone, m_e 0.888, omega_b 0.0199 against 0.02237 (slope 1.0); Planck+BAO, m_e 1.0078, 0.02255 against 0.02244 (0.6); with the local H0 value, 1.0190, 0.02277 against 0.02244 (0.8).

So +1 % in m_e gives +0.6 to +1.0 % in omega_b. With R498 slopes (d ln Yp / d ln omega_b = +0.040; D/H: -1.57 PRIMAT, -1.63 NACRE II), for +1 %:

| | shift | in combined errors |
|---|---|---|
| Yp | +0.04 % (+0.0001) | 0.08 (LBT) |
| D/H, PRIMAT | -1.6 % (-0.039e-5) | 0.8 |
| D/H, NACRE II | -1.6 % (-0.041e-5) | 0.4 |

It does not change the verdict: helium is untouched. Deuterium pulls move by less than one error, down: this helps the sets with D/H too high (FW, negative K_D) and hurts those too low (K_D >= 0, LQ). Passing counts at 1 % (c = 0, of 108): LBT 0 to 0, PDG 2 to 1, EMPRESS 18 to 20; at 0.3 % with LBT 41 to 40 of 54. The R498 note can replace "from memory, not checked" with the references above. The shift at recombination is 0.58 to 0.96 of the frozen one, so these are upper values.

## Radiation and field energy during nucleosynthesis: negligible

Estimate from the R498 u(T) table with phi/M = sqrt(2u/C): per frozen 1 %, d phi/d ln a is below about 0.08 M between 1 and 0.03 MeV, so rho_phi/rho = (d phi/d ln a)^2 / 6 M^2 is below 0.1 %, Delta N_eff below 0.02, Delta Yp below 0.0002 (below 0.2 LBT errors, typically much less), D/H below 0.2 %. Mass-term energy is irrelevant. Not covered: earlier epochs, large oscillating cases (C of order 2 and more with small frozen values).

## R499 spot checks

Holds:
- Meyer and Meissner eq. 3.8: linear coefficient 0.149 MeV per MeV, so K_D = 0.149 x 138 / 2.2245 / 2 = +4.6. The sign is that of the slope of a cubic fit, forced through the physical point, to lattice points at pion mass about 300 to 800 MeV (refs. 33 to 35, incl. NPLQCD bound states). The paper itself calls binding disputed.
- Berengut et al. 2013 eq. 7.7: yes, terms are left out. Table VII has rows for scattering length, bindings and lifetime only; no Q, no m_e. Rebuilding gives -4.0 and about 2.0; adding Dent's Q and m_e entries gives -2.25 and +3.1, as R499 says. R498's "agrees with Berengut on D/H" and its quote of their Yp = -4.0 should carry this.
- Dent et al.: tables 1 and 4 entries (G_N 0.94 / 0.36, Q 1.59, lifetime -4.88, K_D -4) and totals -4.5, +16 reproduce.
- Weights: c = 2/7 from v^(2/9); electrons 1 + c, baryons c + f in `R486/quadratic_medium.py`. Gravity term 2c d ln Y / d ln G_N = +0.21, +0.54; sign right. Delta N_eff = 3.5 per unit u is right.

**SHOULD**
1. R499 conversion of Meyer and Meissner goes the wrong way for the deuteron part. They scale m_pi as v^0.625 (eq. 3.2) and take B_d in MeV from it, without rescaling by Lambda. At fixed Lambda the pion-mass part is 0.5/0.625 = 0.8 times raw, while P = A(1-a) + ... inflates it by 1.33. Mark -1.8 and -15 as unreliable; "raw" is closer.
2. R498 pull ranges are for the middle input only. Over all three: helium for K_D <= 0 is 4.7 to 27 errors (LBT), not "6.7 to 20".
3. R498 verdict 4 (0.3 % passes): add "at C = 0.3, c = 0". With PDG helium 48 of 54 runs pass, so 0.3 % is allowed; it is not allowed for every set (K_D = +4.6 and LQ with PRIMAT rates fail on D/H).
4. R498 uses omega_b = 0.02230; Planck fits give 0.02236 to 0.02244. D/H effect below 1 %, not verdict-relevant; state it.

## Corrected verdict (proposed)

> In a published network code, with the QCD scale fixed, a frozen 1 % shift is disfavoured by helium and deuterium, but it is not excluded independently of the inputs. With the newest helium value (0.2458 +- 0.0013) none of the computed cases fits both; with the Particle Data Group average (0.245 +- 0.003, issued before it) helium is still 2.6 to 8.5 errors off for the effective-theory and potential-model sets, while the lattice-based set can fit helium and misses deuterium by more than 6 errors. A deuteron response between about zero and +1, which no group reports and which was not run, could reconcile the average values. A frozen 0.3 % is compatible with both for most computed cases. For the Higgs-portal case (c = 2/7) only one neutron-proton input was run, and the CMB side was not treated.

**What would settle it:** a determination, sign and error included, of how the deuteron, triton and helium-3 bindings depend on the quark masses near the physical point, together with an independent helium measurement about as precise as 0.0013.

## Limits of this review

Sources converted to text and searched; passages listed above read, not whole papers. Aver 2015 and LBT IV: abstract and searched lines; systematic budget of LBT not audited. EMPRESS: abstract page only. Coc, Flambaum-Wiringa, Feng, Burns not re-opened. No network run.
