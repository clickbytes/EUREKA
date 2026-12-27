# R610 review (2026-12-27)

Referee did not write R610 or R507. Own scripts were kept outside the repository (session scratchpad, `review-a/he2.py`, `review-a/c.py`).

## MUST

1. **The singlet response is missing from D/H, and this is not said.** A' and B' hold the singlet scattering length fixed (K_as = 0). R507 gives -0.32 (W) and -0.45 (KSW) per unit K_as, which adds +1.0 and +3.1 to d ln(D/H)/d ln v. So A' + B' K_D from R610 gives +4.2 (W) and +1.5 (KSW), against the network's +7.5 and +5.0 (KSW: a factor 3.4). Helium is unaffected (about 0.01 per unit). The notes list the other binding energies under "could not be mapped" but not K_as. Say that A' + B' K_D is not the D/H slope.
2. **"The sign of B' and its size of order 1.5 to 3 are the robust part" is too strong.** This lab's network has B' = -4.3 (W) and -3.9 (KSW), outside that range. R507 scales the n + p rate as B_D^2.5 |a_s|^2. The Dent-Stern-Wetterich final values (-2.8) assume no such extra dependence for the reactions in their Eq. (8), and the paper says its disagreement with some earlier work comes from the treatment of n p -> d gamma. Only the sign of B' is robust; the size runs from about 1.5 to 4.

## SHOULD

1. (b) is not independent of reaction networks. It is independent only of this lab's network (another code, other rate set). NOTES.md says this in section (c); say it in the verdict too. R507 also uses a deuteron-rate dependence that (b) does not have.
2. State that g_A is held fixed (it sets tau_n together with G_F and moves with m_q), and that (a) holds m_N fixed.
3. A' in (b) contains a nucleon-mass term (+0.17) that R507 did not vary (`bbn.py` shifts only the neutron-proton difference). Like for like, (b) is A' = -0.83 at Q_q = 2.05.
4. The band "A about +/-0.3" is driven by the bottleneck constant z (10 or 1/10 gives -1.90 and -1.46). Say that z = 0.030 is an effective parameter, not a physical bottleneck criterion.

## Holds

### Chain rule

Term by term at Q_q = 2.05, q = Q_q/Q = 1.585:

- G_F scales as v^-2; weak rates as G_F^2 = v^-4; tau_n gets +4.
- m_e scales as v; tau_n gets +1.52 (my Born phase space: 1.537), plus phase space and e+- thermodynamics.
- Q = m_n - m_p: d ln Q = q d ln v, electromagnetic part fixed; tau_n gets -6.54 q = -10.4 (my Born value: -6.537 per unit ln Q).
- Deuteron: B_D scales as v^K_D since m_q is proportional to v. It enters through the bottleneck temperature.
- tau_n in total: 4 + 1.52 - 10.37 = -4.85.

### Method (b), recomputed from the PDF of arXiv:0705.0696

Table 1 rows tau_n, m_e, Q_N, m_N, B_D (D and 4He) and the Table 4 entries 4, 1.52, -10.4, 1.59, 0.048 match what R610 uses. Eq. (8) gives -1.5 (D) and 0.66 (4He).

- A = 0.73 x 5.52 - 0.71 - q (0.73 x 6.541 - 1.55) - 0.048 x 0.07 = 3.320 - 3.225 q - 0.003
- A' = 0.41 x 5.52 - 0.16 - q (0.41 x 6.541 - 0.83) + 0.048 x 3.5 = 2.271 - 1.852 q
- At Q_q = 2.05: A = -1.80, A' = -0.66. B = 0.68, B' = -2.8.

### Method (a), independent code

My own Born-level solver (other quadrature variables, own calibration) gives z = 0.02956, T_N = 0.07476 MeV, A = -0.856, -1.240, -1.672, -2.729 for Q_q = 1.71, 1.87, 2.05, 2.49, B = 0.603, and terms G_F +2.867, m_e +0.382, Q -4.922. All agree with R610. The method uses the same structure (one linear rate equation, Saha bottleneck), so this checks the numerics, not the physics.

### The network's own A, B (from R507 `results.json`)

A = total - (per unit K_D) K_D - (per unit K_as) K_as, at input 2.05, NACRE II:

| | W | KSW |
|---|---|---|
| A (Yp) | -1.76 | -1.76 |
| B (Yp) | +0.70 | +0.70 |
| A' (D/H) | -0.91 | -1.08 |
| B' (D/H) | -4.31 | -3.91 |

The two scenarios give the same A for helium. For D/H they agree within 0.2, which is what nonlinearity over K_as from -3 to -7 may give (not tested).

| R610 / network | (a) | (b) |
|---|---|---|
| A | 0.95 | 1.02 |
| B | 0.86 | 0.97 |
| A' | none | 0.61 to 0.73 (0.77 to 0.91 without the m_N term) |
| B' | none | 0.65 to 0.72 |

All signs agree.

### Calibration, and whether the agreement is suspicious

Only z is fitted, to Y_p = 0.247 at today's constants. The other numbers (tau_n = 878.4 s, eta, B_D, Q, m_e) are measured inputs, and no varied-constant result enters. The 5 per cent agreement in A is not surprising: both solve the same n <-> p problem with the same v-dependences and the same Q_q inputs, and tau_n normalises the rates in both. Logarithmic slopes are insensitive to the Coulomb and radiative corrections that (a) leaves out. It is a check of the arithmetic of the weak sector, not of the shared assumptions. The B agreement of (b) is between two networks.

### Spread across the four neutron-proton inputs

The network shows the same spread. Its total helium slopes are -2.15, -2.54, -2.99, -4.08 (W) and -1.51, -1.91, -2.36, -3.45 (KSW) for inputs 1.71, 1.87, 2.05, 2.49. Removing the K_D and K_as parts (coefficients taken from 2.05) gives A = -0.92, -1.31, -1.76, -2.85 in both, against -0.86 to -2.73 (a) and -0.95 to -2.89 (b). This matches R507's allowed ranges: "any input" is about twice as wide as "all inputs" for helium (W, PRIMAT, LBT: -0.28 to +0.68 against -0.15 to +0.36; KSW: -0.40 to +0.97 against -0.18 to +0.43), in line with the total slopes changing by factors of 1.9 and 2.3. The spread in A alone (a factor 3) is diluted by the K_D term. D/H slopes vary much less (7.8 to 6.8 for W, NACRE II).

`check.py` reruns with PASS; its SHA-256 matches RUN-001.md.

## Fail condition

**Not met.**

- d ln Y_p/d ln v: network A = -1.76; (a) -1.67, (b) -1.80. Same sign, within 5 per cent. The totals with K_D from either scenario also agree in sign.
- K_D coefficient of Y_p: network 0.70; (a) 0.60, (b) 0.68. Same sign, within 15 per cent.
- D/H (sign and order only): A' -0.66 against -0.9 to -1.1; B' -2.8 against -3.9 to -4.3. Same signs and order, so no failure. The total A' + B' K_D is positive as in the network, but see MUST 1.

## Not checked

- Table 1 of the source as physics (its code and rates), and Table 4 beyond the entries used.
- The A' values at 0.17 for the m_N slope were only seen in the rerun, not derived separately (arithmetic: +0.12 x 3.5 = +0.42).
- R610's z and T_nu variants were not recomputed by my solver.
- R507's network was not rerun; its A and B come from stored slopes and assume additivity in K_D and K_as. The per-input decomposition also assumes the coefficients do not depend on the input.
