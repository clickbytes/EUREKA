# R506: the new lattice two-nucleon response, converted

E-461, 2026-12-25. [Plan](PLAN.md), [check](check.py) (`python3 experiments/R506/check.py`, ends `PASS R506`). Not blind. A conversion of published numbers; no new physics or novelty claim. No network was run here.

## Verdict

1. **The deuteron binds less when m_q grows**, in both power countings: K_D = -1.72 +/- 0.30 (Weinberg), -0.76 +/- 0.57 (KSW). The signs agree, so the plan's fail condition is not met. The size differs by 1.5 combined errors. KSW is only 1.3 errors from zero.
2. **The singlet scattering length also shrinks in magnitude when m_q grows**: K_as = -3.20 +/- 0.49 (Weinberg), -6.96 +/- 1.23 (KSW), for d ln |a_s| at a_s = -23.7 fm (virtual level). The sign agrees; the size differs by 2.9 combined errors.
3. **This singlet sign is opposite to what R498 used**: +2.3 (CH, the chiral effective theory value) and +6.15 (LQ, converted from the lattice fit of Meyer and Meissner). R498 runs with either do not represent this response. How those two papers define their sign was not reopened here.
4. Range covering both countings, one error each: K_D from -2.0 to -0.2; K_as from -8.2 to -2.7. The two countings are two models of the same lattice data: do not average them, and do not treat their difference as a statistical error. Run the pairs (-1.72, -3.20) and (-0.76, -6.96).
5. The deuteron value agrees in sign with chiral effective theory (-0.86 +0.45/-0.50) and potential models (-1.39, -0.84), and not with the +4.6 of Meyer and Meissner.

## Input

arXiv:2611.07864v2, table II (derivatives at the physical pion mass; the scattering length is in the convention k cot delta = -1/a + r k^2/2, kappa > 0 bound, kappa < 0 virtual).

| Isospin | Counting | d(1/a)/dMpi | d kappa/dMpi | pion mass with 1/a = 0 (MeV) |
|---|---|---|---|---|
| 0 | Weinberg | -0.35(09) | -0.56(10) | 213(13) |
| 0 | KSW | -0.16(11) | -0.24(19) | 228(13) |
| 1 | Weinberg | -0.39(06) | -0.35(05) | 108(06) |
| 1 | KSW | -0.85(15) | -0.77(14) | 127(02) |

Both derivatives are dimensionless (1/a and kappa as energies, hbar c = 197.33 MeV fm). The paper says so for kappa; for 1/a it follows from the route check below. The table header writes a^-1 / dMpi without a unit.

## Conversion

- d ln Mpi / d ln m_q = 0.494. Leading order (Gell-Mann, Oakes, Renner) gives 0.5; the next order with lbar3 = 3.4 gives 0.491; 0.494 is the value of Berengut et al. 2013. The difference is below 1 %.
- Deuteron: B = kappa^2/M_N (relativistic correction negligible), so K_D = 2 x 0.494 x (Mpi/kappa) d kappa/dMpi - K_N, with kappa = 45.70 MeV and K_N = sigma_piN/M_N = 0.048 +/- 0.01.
- Singlet: K_as = d ln|a_s|/d ln m_q = -0.494 Mpi (d(1/a)/dMpi)/(1/a), with 1/a = hbar c/(-23.7 fm). The derivative of 1/a is taken over from the isospin-symmetric fit to the neutron-proton channel. With the paper's isospin average a = -22.1 fm: -2.98 and -6.49.
- Not asked, for comparison: triplet K_at = +0.66 (Weinberg), +0.30 (KSW), for a = 5.42 fm.
- Errors are the table errors only (plus nothing for K_N, lbar3 or the input a). No correlation between isospin 0 and 1 is published.

## Route check

-kappa = -1/a - r kappa^2/2 + P0 kappa^4, differentiated, links the two columns of table II.

- Deuteron, at fixed r and P0: d kappa/dMpi = -0.59 (table -0.56), KSW -0.27 (table -0.24). The remainder is the change of the effective range: dr/dMpi = 0.0031 and 0.0032 fm/MeV, against 0.0065 from the two-point slope of table III (138 to 199 MeV, itself uncertain by more than that) and a rising curve in figure 3. The routes agree within one error.
- Singlet, at fixed r: -0.350 (table -0.35) and -0.762 (table -0.77).
- The linear singlet extrapolation reaches 1/a = 0 at 115 and 128 MeV (table: 108 and 127). The sign is confirmed by table III: 1/a = -0.045, -0.61, -1.29 per fm at 138, 199, 283 MeV.

## What m_q means here

m_q is the average light quark mass, with Lambda_QCD fixed. With fixed Yukawa couplings d ln m_q = d ln v = du, so these K are slopes per unit u = ln(v/Lambda) through m_u and m_d only. They do not depend on c; c = 0 or 2/7 enters the network (gravity term, see [R499](../R499/NOTES.md)). Not contained: the strange quark (v moves it too), the u-d mass difference, electromagnetism.

## Caveats

Stated by the authors (arXiv:2611.07864 and arXiv:2610.23332):

- one lattice spacing (0.064 fm) for the two new ensembles; discretisation is the principal outstanding systematic, and more spacings are required;
- more pion masses are needed; only about 199 and 283 MeV, plus the physical point from phenomenology, enter the fits;
- strange-quark effects are neglected; correlations of the range parameters with the nucleon mass are neglected;
- the countings differ by more than 1 sigma in places, most in isospin 1; Weinberg misses the singlet scattering length at 199 MeV, KSW misses the large effective range;
- KSW: A0/A-1 is not small for 135 to 280 MeV, only the MS scheme at 300 MeV describes the data, and table V gives chi2/dof = 24.7/15 (Weinberg, table IV: about 5/5);
- the deuteron intercept at 199 MeV is compatible with zero within 1.3 sigma;
- in the lattice analysis the errors of most scattering parameters are statistics dominated; in isospin 0 the range and shape parameters have comparable systematic errors.

Our observations:

- The derivative at 138 MeV is an effective-theory interpolation anchored on the measured scattering parameters, not a lattice measurement there.
- The two ensembles lie on different strange-mass trajectories (283 MeV: constant trace of quark masses; 199 MeV: physical strange mass).
- The response is linear only near the present values. The deuteron is strongly curved: a straight line would unbind it at 242 (Weinberg) or 366 MeV (KSW), against 213 and 228. The singlet level becomes bound at a pion mass 8 to 22 % below the physical one, so |a_s| passes through infinity for a shift of m_q of roughly -15 to -40 %. The network should use these K only for small u, or interpolate 1/a and kappa, which are smoother than a and B.

## What was opened

arXiv:2611.07864v2: whole text converted from PDF. arXiv:2610.23332: abstract, ensemble description, finite-volume caveats, discussion of systematics, conclusion, by search; not the whole paper.
