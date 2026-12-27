# R610: helium and deuterium against a constant shift of v, without running a network

E-566 · 2026-12-27 · not blind for the coordinator; worker blind by instruction (R491, R498 to R500, R506 to R510 and the other listed files were not opened; no earlier network number was seen).

## Verdict

A = d ln Y_p/d ln v at K_D = 0, B = coefficient of K_D. A', B' are the same for D/H. K_D = d ln B_D / d ln m_q.

| Q_q (MeV) | (a) A | (a) B | (b) A | (b) B | (b) A' | (b) B' |
|---|---|---|---|---|---|---|
| 1.71 | -0.86 | +0.60 | -0.95 | +0.68 | -0.18 | -2.8 |
| 1.87 | -1.24 | +0.60 | -1.35 | +0.68 | -0.41 | -2.8 |
| 2.05 | -1.67 | +0.60 | -1.80 | +0.68 | -0.66 | -2.8 |
| 2.49 | -2.73 | +0.60 | -2.89 | +0.68 | -1.29 | -2.8 |

(a) is the semi-analytic estimate, (b) the published table. (a) gives no D/H.

- For helium the two methods agree: same signs, (a)/(b) between 0.89 and 0.94.
- Error band for (a), a judgement and not a statistical error: A about ±0.3 at Q_q = 2.05 (roughly ±20% at other Q_q), B about 0.6 ± 0.15.
- For D/H only (b) is reported. The sign of B' (negative) and its size of order 1.5 to 3 are the robust part. A' is a cancellation of larger terms. It is negative and of order 1 or less in the baseline, but its sign is not secure at low Q_q.
- The PLAN's pass or fail test against the network is left to the coordinator.

## Set-up

v -> v(1+d), with Lambda_QCD, alpha, Yukawa couplings, eta and G_N fixed.

| input | dependence | enters |
|---|---|---|
| G_F | v^-2 | all n<->p rates and decay (rate ∝ G_F^2), so tau_n ∝ v^4 from this alone |
| m_e | v | rate phase space, tau_n, e+- energy density and entropy |
| Q = Q_q - 0.7567 (for Q_q = 2.05) | d ln Q/d ln v = q = Q_q/1.2933 | rate phase space, Boltzmann factor, tau_n |
| B_D | d ln B_D = K_D d ln v | deuterium bottleneck temperature |
| m_N | d ln m_N = 0.048 d ln v | used only in (b) |

In (b) the given Q_q enters as q with the present Q fixed at 1.2933 MeV.

## (a) Semi-analytic helium

Born rates with Pauli blocking, E² = p² + m_e², K ∝ G_F², and K f0 = 1/tau_n today (878.4 s), f0 = ∫ p² (Q-E)² dp from 0 to (Q² - m_e²)^{1/2}.

- n nu -> p e: K ∫ p² E_nu² f(E_nu/T_nu) [1 - f(E/T)] dp, E_nu = E - Q > 0.
- n e+ -> p nubar: K ∫ p² E_nu² f(E/T) [1 - f(E_nu/T_nu)] dp, E_nu = E + Q.
- n -> p e nubar: K ∫ p² (Q-E)² [1 - f(E/T)] [1 - f((Q-E)/T_nu)] dp.
- The three inverses have the complementary occupation factors.

The neutron fraction obeys dX/dt = lambda_pn (1-X) - lambda_np X, from equilibrium at 4 MeV down to T_N. This one linear equation (the Bernstein, Brown and Feinberg form) covers both freeze-out and later decay. It contains no nuclear reactions. T_nu/T and t(T) follow from entropy conservation of photons and e±, with H² = 8 pi rho/(3 M_Pl²).

The bottleneck opens at T_N solving the Saha condition n_D/n_n = z:

(3/4) 2^{3/2} (2 pi/(m_N T))^{3/2} eta n_gamma(T) exp(B_D/T) = z, eta = 6.1e-10.

Then Y_p = 2 X(T_N). The single constant z = 0.0296 is calibrated to Y_p = 0.247 at today's values (T_N = 0.0748 MeV) and then held fixed. No varied-constant result was used to set it. A and B are central differences with d = ±0.01.

Terms of A at Q_q = 2.05:

| term | (a) | (b) |
|---|---|---|
| G_F | +2.87 | +2.92 |
| m_e | +0.38 | +0.40 |
| Q | -4.92 | -5.11 |
| total | -1.67 | -1.80 |

A is the difference of two large terms (weaker weak rates against a larger Q), so it depends strongly on Q_q.

Variants at Q_q = 2.05:

| variant | A | B | Y_p today |
|---|---|---|---|
| baseline | -1.67 | +0.60 | 0.2470 |
| z x 10 (not recalibrated) | -1.90 | +0.70 | 0.2354 |
| z / 10 (not recalibrated) | -1.46 | +0.52 | 0.2584 |
| T_nu = T_gamma (recalibrated) | -1.68 | +0.59 | 0.2470 |

The sharp bottleneck is the main approximation that was probed. Not included: Coulomb, radiative, finite-nucleon-mass and incomplete neutrino decoupling corrections, and the dependence of the D-burning time on the expansion rate, B_D and cross-sections.

## (b) Published table

Dent, Stern and Wetterich, arXiv:0705.0696v2. Table 1 (d ln Y/d ln X for nuclear parameters, me and Q_N at fixed tau_n):

| X | D | 4He |
|---|---|---|
| tau_n | 0.41 | 0.73 |
| m_e | -0.16 | -0.71 |
| Q_N | 0.83 | 1.55 |
| m_N | 3.5 | -0.07 |
| B_D | -2.8 | 0.68 |

Table 4 and section 4.2: d ln tau_n = 4 d ln v (via G_F) + 1.52 d ln m_e + (-10.4/1.59) d ln Q; d ln m_N/d ln m_q = 0.048.

Chain rule:

- A = C_tau (4 + 1.52 - 6.54 q) + C_me + C_Q q + 0.048 C_mN
- B = C_BD

So for helium A is about 3.32 - 3.22 q, and for D/H A' is about 2.27 - 1.85 q.

Mapping choices and what could not be mapped:

- Only B_D was varied. The binding energies of T, 3He, 4He, 6Li, 7Li and 7Be also appear in Table 1 and in reality depend on m_q. They are held fixed here, as the task defines only K_D. This matters most for D/H (the Table 1 entry for 3He binding is -2.1).
- The strange quark mass also scales with v. Table 4 leaves it out, and section 4.3 quotes 0.12 ± 0.12 for d ln m_N/d ln m_s. Using 0.17 in place of 0.048 gives A' = +0.25, +0.02, -0.24, -0.87 for the four Q_q. Helium is unaffected at this precision.
- Section 3.2, eq. (8): with an extra 1/B_D dependence of the D-burning cross-sections, B' = -1.5 and B = 0.66. The paper keeps -2.8 and 0.68 as its final values.
- The paper's text writes Q_N = m_p - m_n in one place and m_n - m_p in its parameter list. The alpha and delta-q entries of Table 4 fix the sign as m_n - m_p.
- Table 4 is built at Q_q = 2.05 (entry 1.59). Here q is replaced for each Q_q, keeping d ln tau_n/d ln Q = -6.54.
- Check of the reading: the m_e combination gives 0.40 (He) and 0.46 (D), matching eq. (11).

## (c) Comparison and trust

For helium, (b) comes from a reaction code and (a) from one equation plus one calibrated constant, so the agreement is a real cross-check of the weak-rate part. The two are not independent in their physical assumptions (same Born-level v-dependences, same single-parameter treatment of the nucleus), so agreement does not test those.

For D/H an estimate without a network was not attempted. The deuterium left over is set by the competition of several D-burning reactions with expansion, and the answer here is a cancellation between terms of size up to about 3. (b) is itself a network result, taken from another code and rate set.

## Sources opened

- https://arxiv.org/abs/0705.0696 (title, authors, abstract summary).
- https://arxiv.org/pdf/0705.0696, converted to text: sections 1 to 3.2, Tables 1 to 4, sections 4 to 4.3, appendix A.3, parts of appendix B.
- https://arxiv.org/pdf/1301.1738 was downloaded but not read and is not used.

Downloads are in the session scratchpad, not in the repository. No web search was run.

## Limits and what failed

- Linear in d and in K_D. No novelty claim.
- The first run of check.py failed three checks: an extra factor of E in the free-decay phase space f0 made the calibration and the lifetime checks wrong. The factor was removed and the run in RUN-001.md is the corrected one. The check thresholds were not changed.

## After review (2026-12-27)

Added by the coordinator. [Review](review.md): two required changes, both for deuterium. This section is in force where it differs from the text above.

- **Comparison with the network ([R507](../R507/NOTES.md)), helium, input 2.05 MeV.** The network's totals (−2.99 and −2.35) minus its K_D and K_as terms give A = −1.76 in both scenarios and B = +0.70. This note has A = −1.67, B = 0.60 (estimate) and A = −1.80, B = 0.68 (published table). Same signs, within 15 %. The plan's fail condition for helium is not met. The referee reproduced the estimate with a separate solver of the same structure, which tests the arithmetic and not the physics.
- **Required change 1. A' + B'·K_D is not the deuterium slope.** It holds the singlet scattering length fixed. The network adds −0.32 (Weinberg) and −0.45 (KSW) per unit K_as, that is +1.0 and +3.1. Without that term this note would give +4.2 and +1.5 where the network has +7.5 and +5.0.
- **Required change 2. Only the sign of B' is robust.** The network has B' = −4.3 and −3.9, outside the "1.5 to 3" stated above. The published table assumes no extra dependence of the n + p rate on the deuteron binding; the network scales that rate as B_D^2.5 |a_s|^2. For deuterium the plan asked for sign and order of magnitude only; both agree, so its fail condition is not met.
- Method (b) is independent of this lab's network, not of reaction networks in general: it rests on another published network.
- The axial coupling g_A is held fixed in both methods, and the estimate holds the nucleon mass fixed. The published-table value of A' contains a nucleon-mass term (+0.17) that the network did not vary; like for like it is −0.83.
- The band of ±0.3 on A comes from the constant that stands for the deuterium bottleneck. It is an effective parameter fitted to the standard helium value, not a physical criterion.
