# R507: helium and deuterium with the lattice two-nucleon response

E-462, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R507/check.py`, pure Python, ends `PASS R507`), [stored runs and analysis](results.json). Inputs: [R506](../R506/NOTES.md), [R508 sign review](../R508/review-sign.md), [R498](../R498/NOTES.md). Not blind. No new physics claim, no novelty claim. Network numbers not reviewed.

**Every number below is conditional: "if this lattice plus EFT response (arXiv:2611.07864, table II) holds".** The two power countings are two scenarios. They are not averaged, not combined into one bound, and **do not bracket the model uncertainty**: the straight secant of the lattice values from the physical point to 200 MeV is steeper than both (R508: d(1/a)/dMpi about -1.8 against -0.39 and -0.85; d kappa/dMpi about -1.1 against -0.56 and -0.24). The secant was not run.

| Scenario | K_D | K_as = d ln\|a_s\|/d ln m_q | K(t) = K(3He), K(4He) |
|---|---|---|---|
| Weinberg (W) | -1.72 +/- 0.30 | -3.20 +/- 0.49 | -2.81, -1.39 |
| KSW | -0.76 +/- 0.57 | -6.96 +/- 1.23 | -1.91, -0.82 |

## Verdict

1. **No single bound.** The plan's fail condition is met: the jointly allowed constant shift (at least one neutron-proton input, LBT helium) is 45 % wider for KSW than for Weinberg. With "all four inputs" the difference is 20 %.
2. **A frozen 1 % shift of the quadratic field does not pass at the central response** of either scenario: no input, no rate set, neither helium value, c = 0 (C = 0.92, 1.16) or c = 2/7 (0.68, 0.92), with |a_s|^2 in the n + p rate. Exceptions under softer assumptions are listed below; all are KSW with PDG helium.
3. **A frozen 0.5 % fits, depending on helium value and neutron-proton input.** With PDG 2025 it fits widely. With LBT 2026 it needs a low input (1.71, or 1.87 in KSW) and no case passes at all four inputs.

## Allowed constant shift of v, per cent (95 %, c = 0)

Each observable within 1.96 combined errors. "any" = at least one of the inputs 1.71, 1.87, 2.05, 2.49 MeV; "all" = every one. Central response, |a_s|^2, triton and He responses zero. Scan range is -1.2 to +1.2; an entry at 1.20 is the scan edge, not a limit.

| Scenario | rates | helium | helium alone, any / all | D/H alone, any / all | joint, any / all |
|---|---|---|---|---|---|
| W | PRIMAT | LBT | -.28 +.68 / -.15 +.36 | -.21 +.80 / -.18 +.71 | **-.19 +.68 / -.15 +.36** |
| W | NACRE II | LBT | -.30 +.66 / -.16 +.35 | -1.20 +1.18 / -1.16 +1.01 | **-.30 +.66 / -.16 +.35** |
| W | PRIMAT | PDG | -.77 +1.20 / -.40 +.76 | as above | **-.21 +.76 / -.18 +.71** |
| W | NACRE II | PDG | -.79 +1.20 / -.41 +.75 | as above | **-.79 +1.02 / -.41 +.75** |
| KSW | PRIMAT | LBT | -.40 +.97 / -.18 +.43 | -.35 +1.18 / -.28 +.97 | **-.29 +.97 / -.18 +.43** |
| KSW | NACRE II | LBT | -.43 +.95 / -.19 +.42 | whole scan | **-.43 +.95 / -.19 +.42** |
| KSW | PRIMAT | PDG | -1.09 +1.20 / -.47 +.91 | as PRIMAT above | **-.35 +1.01 / -.28 +.91** |
| KSW | NACRE II | PDG | -1.12 +1.20 / -.48 +.90 | whole scan | **-1.12 +1.20 / -.48 +.90** |

- **Response errors** (+/- 1 sigma grid in K_D and K_as, union): joint "any", LBT: W -.23 +.76 (PRIMAT), -.33 +.74 (NACRE II); KSW -.55 +1.20, -.58 +1.20.
- **Triton and He responses** from 1301.1738 eqs. 5.1, 5.2 for each pair (table above) instead of zero: edges move by at most 0.06, mostly by nothing.

## Frozen shifts of the quadratic field

Inputs that pass both at the central response, |a_s|^2 (PRIMAT and NACRE II agree on the list unless noted). The He-response case gives the same lists.

| c, C | shift | W, LBT | KSW, LBT | W, PDG | KSW, PDG |
|---|---|---|---|---|---|
| 0, 0.92 and 1.16 | 1 % | none | none | none | none |
| 2/7, 0.68 and 0.92 | 1 % | none | none | none | none |
| 0, 0.46 | 0.5 % | 1.71 | 1.71, 1.87 | all | all |
| 0, 0.58 | 0.5 % | none | 1.71, 1.87 | 1.71 to 2.05 | all |
| 2/7, 0.40 | 0.5 % | 1.71 | 1.71, 1.87 | all | all |
| 2/7, 0.52 | 0.5 % | 1.71 | 1.71, 1.87 | 1.71 to 2.05 | all |

At 1 % (range over inputs and C), pulls in standard errors, c = 0: W helium LBT -20.5 to -6.7, PDG -8.8 to -2.7; D/H +4.1 to +6.9 (PRIMAT), +2.3 to +3.5 (NACRE II). KSW helium LBT -18.1 to -4.7, PDG -7.7 to -1.8; D/H +2.3 to +4.8, +1.5 to +2.6. c = 2/7 is similar.

**Softer assumptions at 1 %** (all PDG helium, KSW):

- within +/- 1 sigma of the response, input 1.71 passes for c = 0 at both C, and for c = 2/7 at C = 0.68 (also 1.87) and, with NACRE II, at 0.92;
- with |a_s|^1 or |a_s|^0.5 at the central response, input 1.71 passes in some cells (c = 0 at C = 0.92; c = 2/7), and 1.87 once (c = 2/7, C = 0.68, PRIMAT, exponent 0.5). Nothing passes at c = 0, C = 1.16. Exact cells in results.json.

**Envelope** (K_D -2.0 to -0.2 and K_as -8.2 to -2.7 taken independently, which mixes the two scenarios and is a sensitivity map, not a result): at 1 % with LBT helium **no point passes**; with PDG only points with K_D >= -1.0 and inputs 1.71 or 1.87 pass.

**Old positive singlet** (K_D = -0.86, K_as = +2.3, He zero, input 2.05, NACRE II), for comparison: helium fails 1 % (-2.9 to -11.3), D/H passes (+0.5 to +0.8).

## Sensitivity, K_D and K_as separately

d ln / d ln v at constant shift, input 2.05, NACRE II:

| | Yp | D/H |
|---|---|---|
| total, W; KSW | -2.99; -2.35 | +7.5; +5.0 |
| per unit K_D | +0.70 | -4.3 (W), -3.9 (KSW) |
| per unit K_as | +0.009 | -0.32 (W), -0.45 (KSW) |

Helium is set by K_D and barely sees the singlet. D/H sees both: across the scenarios' 3.8 units in K_as it moves by about 1.5 in slope.

## Exponent of |a_s| in the n + p rate

The base takes rate ~ B_D^2.5 |a_s|^2; R508 argues the exponent is well below 2 at nucleosynthesis energies. Changing 2 to 1 and 0.5 (paired points, input 2.05, applied to other inputs additively):

- D/H at frozen 1 %: down by 0.04 to 0.06 (1e-5) for W and 0.07 to 0.13 for KSW; combined D/H error is 0.05 (PRIMAT) to 0.11 (NACRE II). Yp up by 0.0001 to 0.0003.
- Allowed range: helium-limited edges move by at most 0.02. Deuterium-limited edges widen. Joint "any", PRIMAT, LBT, exponent 2 / 1 / 0.5: W -.19 +.68 / -.20 +.69 / -.22 +.69; KSW -.29 +.97 / -.38 +1.00 / -.42 +1.01. With PDG the KSW upper edge passes +1.2 and the lower goes from -.35 to -.55.

## How it was run

- [bbn.py](bbn.py) is R498's driver plus group "G" (K_D, K_as free; He zero or from eqs. 5.1, 5.2; triton set equal to 3He). |a_s(d)| = |a_s| exp(K_as d), so the rate factor is positive for any K_as. The linear (1 + K_as d)^2 is also positive here (|K_as d| at most 0.39 centrally); it differs by at most 0.00004 in Yp and 0.021e-5 in D/H. B_D stays linear as in R498.
- All runs: dm_e/dt term on, both Q(v) and weak rates as R498, inputs from R498's weak-rate tables. [scan.py](scan.py) (624 runs, 12 processes, about 20 min on a loaded machine), [fork.py](fork.py), [analyze.py](analyze.py). With `R498_WORK` set: `python3 scan.py; python3 analyze.py`. A spot run with K_D = -0.86, K_as = 2.3 and CH He values reproduced R498's CH run digit for digit (linear form).
- The paired points are direct runs at all inputs and both rate sets. The K_D x K_as grid (3 x 3) was run at input 2.05, NACRE II, and carried to other inputs and rates by adding differences in ln. Errors of these shortcuts: interpolation 0.000007 in Yp, 0.006e-5 in D/H (24 comparisons); additivity 0.00012, 0.008e-5 (8 comparisons).
- A first pass used the CH values of the He responses (built on K_as = +2.3). R508 showed this is inconsistent; those runs were discarded from results and rerun. The first pass also used a K_as grid of 0 to 4, stopped when R506 reported negative values.

## Limits

- One lattice analysis, one lattice spacing for its new ensembles, derivative at the physical point from extrapolation shape (R508). Its errors contain no discretisation error. Chiral EFT at NLO and N2LO disagree on the singlet sign.
- Frozen shifts run for positive values only. Constant shifts for c = 0 only.
- "Passes" is per observable, not a joint likelihood. Baryon density fixed at Omega_b h^2 = 0.02230.
- The R500 network was **not** used to repeat the central cases (the plan asked for it). EMPRESS helium not evaluated.
- R498's other limits apply: strange quark, g_A, f_pi, most reaction matrix elements not varied.

## After review (R508, 2026-12-26)

This section is in force where it differs from the text above. [Review](../R508/review-network.md): a second network (R500) agrees with these ratios to 0.08 % in Yp and 0.6 % in D/H at c = 0.

- **"Frozen 1 % fails at the central response" holds at fixed baryon density (Omega_b h^2 = 0.02230)** and |a_s|^2. A shifted electron mass also moves the CMB-inferred density (slope 0.6 to 1.0, R500 data review). At slope 1.0 one case passes: KSW, c = 0, C = 0.92, input 1.71, NACRE II, PDG helium (pulls -1.78 and +1.82; at fixed density D/H is +2.22 against 1.96). LBT helium is unaffected.
- The |a_s| exponent moves helium-limited edges by up to 0.038, not 0.02.
- The c = 2/7 cross-check in the second network agrees less well (one D/H pull +3.5 against +4.2), not traced.
- The additivity shortcut was tested on 8 points and never for the exponent; softer assumptions were tried one at a time; the scan edge is also a limit at -1.20.
