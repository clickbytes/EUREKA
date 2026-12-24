# R334 · The end of time

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. Homogeneous closed universe, class of [R333 F04](../R333/NOTES.md). No novelty claim. Reserved: E-289.

**Plain summary.** A collapse with moving-field energy makes the closure integral grow without limit (negative), while a dust or radiation collapse gives a finite number. A finite end needs the field's motion to die out exactly, which is one tuned condition at each end. For a potential whose bounded slope never vanishes (for example a straight line) this cannot happen at both ends, so every such history needs a cut. Whatever the cut, a universe like ours still needs a large time integral of its size a (at least 450 Hubble times at eps = 0.001). Gate K0: **within limits** (already answered before this run). Uniform space near the collapse is an unproved assumption.

Units: 8 pi G = 1, H0 = 1, a = 1 today, k = eps = -Omega_K > 0, u = phidot, U = V plus the constant Lambda. s is time counted from an end.

## F01 · Which ends converge

a^3 R = 6 [ d(a^2 a')/dt + a (k - a'^2) ]. So the integral of sqrt(-g) R over [t1,t2] is proportional to

  J = ∫ a (eps - a'^2) dt + [a^2 a'].

Also a^3 R = a^3 (rho_dust - u^2 + 4U). Radiation drops out.

| End | a near s = 0 | a^3 R | Integral | Sign of the end piece |
|---|---|---|---|---|
| dust | s^(2/3) | tends to the dust constant | converges | positive |
| radiation | s^(1/2) | leading term zero; dust or 4U a^3 remains | converges | dust: positive; else sign of U |
| kinetic field, a^3 u -> P != 0 | a^3 = 3 K s, K = abs(P)/sqrt(6) | -2K/s | **diverges as a logarithm** | negative |
| steep negative exponential, lambda^2 > 6, w = lambda^2/3 - 1 > 1 | s^(2/lambda^2) | -12 (lambda^2 - 4)/lambda^4 times a^3/s^2 | **diverges as a power**, s_cut^(6/lambda^2 - 1) | negative |

For a power law a = s^p the leading a^3 R is 6p(2p-1) s^(3p-2): it converges only if p > 1/3 (w < 1). In the kinetic end J and the end term behave differently: a^2 a' stays finite (+K at the bang, -K at the collapse) while ∫a a'^2 = K ln(a1/a_cut). So the divergent part of J is **-K ln(a1/a_cut)** per kinetic end.

Scope: the listed ends. Not a classification of all potentials. The kinetic row needs a^3 U integrable at the end.

## F02 · How large is the cut-dependent part

K is fixed by the field's kinetic energy at the collapse: K^2 = a^6 rho_kin/3. We do not know it. If the field's motion takes over at size a_t with a density near the dust density, K is about sqrt(Omega_m) a_t^(3/2); this is an order estimate, not a bound.

Cut at total density X times today's critical density: a_cut = (K^2/X)^(1/6), so the end piece is D = (K/6) ln(X a1^6/K^2), where a1 is where the kinetic regime starts. For a matched bang a1 is far below 1 and the past integral belongs to M. The table takes a1 = 1 as a bookkeeping choice, so for a bang only its last column (the change) applies. X runs from 1e60 to the Planck value, about 6e122 (from memory, standard constants; not opened).

| K | D at 1e60 | D at Planck | change |
|---|---|---|---|
| 0.01 | 0.25 | 0.49 | 0.24 |
| 1 | 23.0 | 47.1 | 24.1 |
| 100 | 2.15e3 | 4.56e3 | 2.41e3 |

The rest of the closure: J = 0 reads G = M + Sum (D + K), with G = eps ∫a dt (the gain), M = ∫a a'^2 away from kinetic ends, and M >= c. The term +K is the end term. c is the past integral ∫0^1 a a' da. Over the whole match of R333 F04 it is at least 0.45 (0.483 is only the LCDM proxy at Omega_m = 0.315; 0.475 to 0.493 for LCDM over 0.29 to 0.345; lower if the field with Lambda is negative in the past as far as note 7 allows).

So the change from the cut is 24.1 K per kinetic end. **It is small compared with the gain only if (K_bang + K_end) is much smaller than G/24.** For the least gain G = c = 0.45 this means K below about 0.019. At eps = 0.001 one unit of K moves the needed ∫a dt by 2.4e4 Hubble times, against a least value of 450. A longer universe (larger G) tolerates a larger K. **The bang end is small.** Note 7 of R333 F04 keeps the field below 1 per cent for a < 0.15, except above 1e10 times today's density (a = 3.8e-4 and below). A kinetic bang must satisfy this where the exception ends: 3 K^2/a^6 <= 0.01 x 3e10. So K_bang is below about 1e-6 (6e-7), and its D is below about 4e-5 at either cut. Premises: U is not strongly negative there and V' changes a^3 u little before a = 3.8e-4. Then only the collapse matters.

**The collapse end, order estimate (not a proof).** Take a slow stage at size a1 lasting N times a1/sqrt(eps). Then G is about N sqrt(eps) a1^2. Let u^2 = 6 f^2 eps/a1^2 there (f <= 1 if U >= 0 and a' = 0). If the slope does little afterwards, K_end = f sqrt(eps) a1^2. So K_end/G = f/N and D_end/G = (f/(6N)) ln(X/rho1), rho1 = f^2 eps/a1^2. For rho1 = 1e-4 this is about **(25 to 49) f/N** between the two cuts. So for f and N of order 1 the logarithm is tens of times the gain, and the closure needs a long stage (N of order 30 f or more) or a small f (a collapse tuned toward P = 0). The class fixes neither. This ignores the change of a^3 u by the slope during the collapse (which can raise or cancel K_end), inhomogeneity and anisotropy. Exact check (closed universe with a free field only): K = sqrt(eps) a_max^2 = eps ∫a dt over the whole history, so G = K. That a long N needs hovering near an unstable static state is a conjecture.

For one fixed history with a kinetic end, once the cuts lie in the kinetic regime, J falls steadily with ln X, so it vanishes for at most one such cut. Different cuts select different histories.

## F03 · How special a convergent end is

**Instability.** With V' bounded near the end, the field equation is (a^3 u)' = -a^3 V'(phi). So a^3 u has a limit P at each end. Any P != 0 gives kinetic energy P^2/(2 a^6), which beats radiation (a^-4) and dust (a^-3). The dust and radiation ends are therefore linearly unstable toward a collapse.

**One number.** A non-kinetic end needs exactly P = 0. Then abs(a^3 u) <= max abs(V') ∫a^3 ds, so u -> 0 and the field stops at a finite value. This is one condition per end: with dust or radiation there is one regular solution for each final value of phi (standard singular-equation result, not proved here), against two free numbers for a general collapse. Without dust or radiation a closed universe has no collapse with P = 0. Both ends non-kinetic plus J = 0 are three conditions; it is not shown that they can be met together. P has a sign, so in a family where P changes sign continuously one tuned number gives P = 0. That a given family does change sign is not proved here. The end is a measure-zero choice, not impossible.

**Frozen bang.** A bang with the field held by friction (P_bang = 0) converges. With a slope that never vanishes the collapse then has P_end = -∫a^3 V' dt != 0, so only the collapse needs the cut.

**Both ends (proved here).** Integrate the field equation over the whole history:

  **∫ a^3 V'(phi) dt = P_bang - P_end.**

Both ends are non-kinetic only if ∫a^3 V' dt = 0. If V' has one sign and is nowhere zero on the values visited, this is impossible. So **for a potential with bounded slope that never vanishes, every history has a kinetic bang or a kinetic collapse, and the closure integral needs a cut.** This includes the linear potential of R326 and of Kaloper and Padilla: there at least one end diverges logarithmically for every history. A convergent history needs two conditions (P_bang = 0 and ∫a^3 V' = 0) and a potential whose slope changes sign, or is zero.

**Negative steep potential.** It does not help. In the flat attractor system dx/dN = (1 - x^2)(sqrt(3/2) lambda - 3x), x = u/(sqrt(6) H), lambda > sqrt 6, the collapse (N -> -infinity) has two stable ends: the w > 1 one (x = lambda/sqrt 6) and the kinetic one of the other direction (x = -1). Both diverge. The bang is the time reverse, so it can be kinetic too. This agrees with STO H13 (numerical), which we did not rerun.

**A convergent part of the class exists.** V constant and the field at rest (P = 0) is a closed dust plus radiation universe; J converges. There the closure gives Lambda + V = -<rho_dust>/4 < 0 (a solution exists by continuity), while today's Friedmann equation with the matching numbers needs Lambda + V = 3(1 + eps - Omega_m - Omega_r), about +2.06 (a density parameter of 0.69). So this shows convergence, not a fit.

## F04 · What survives without the cut

Take any two cuts with the start expanding and the finish contracting. Then B = -[a^2 a'] >= 0 and J = 0 gives

  eps ∫ a dt = ∫ a a'^2 dt + B.

All cut-off end pieces add to the right side. Hence, for every such cut with density at least 1e60 (a_cut below about 1e-10, missing past part negligible):

1. ∫a(eps - a'^2) dt >= 0 over the cut history;
2. ∫a dt >= c/eps with c >= 0.45 (at least 450 at eps = 0.001, in units 1/H0). This is an integral of the size over time, not a duration, and it does not prove a slow stage: a large maximum size also gives it;
3. the R325 bound on the remaining time holds, read as time up to the cut. With c = 0.45 it is T >= about 2790 billion years at eps = 0.001 (4020 to a collapse); with c = 0.483 it was 2900 (4180). The past time tau = 0.527 is still the LCDM proxy; it enters only as eps tau;
4. eps ∫a dt >= c + abs(∫a^3 V'(phi) dt)/sqrt(6), up to terms that vanish with a_cut. Reason: B tends to K_bang + K_end, and by F03 this is at least abs(P_bang - P_end)/sqrt(6). It holds for every cut in the window and does not contain K. Premise: K is not so large that a_cut = (K^2/X)^(1/6) is no longer small. For a slope of size b of one sign and a stage at size a1 it needs roughly b a1^2 < sqrt(6) eps (order estimate).

Premises: the class, the match of R333 F04 for the past, cuts placed as stated. These are necessary, not sufficient. STO H11's upper bound on Lambda is numerical and was not re-proved.

## F05 · Gate K0

**Within limits** (as already answered in R333 F04, note 4, before this run; K0 was not a real test and this is not a test passed). Both clauses of R333 hold: (a) the conditions of F04 are free of the cut; (b) there is a stated part of the class, P_bang = P_end = 0, where the integral converges (the example found does not match today). The cut does **not** decide everything by itself. But the value of the closure, and whether a given history satisfies it, does depend on the cut whenever an end is kinetic, and for potentials with bounded slope that never vanishes that is always. In that part the global form has no cut-free meaning; only inequalities survive.

Meaning for STO: within limits does not say the cut is harmless. By the F02 estimate, with a kinetic collapse of ordinary size (f of order 1, no long slow stage) the logarithm is tens of times the gain and the closure fails for every cut in the window. It can hold only with a long slow stage or a collapse tuned toward P = 0. This is an estimate in a uniform universe.

## Weakest step

The F02 estimate of K_end is an order estimate. In F03 the reachability of P = 0 by tuning one number is argued by a sign change, not proved. Homogeneity and isotropy near the collapse are unproved assumptions, and they are not fair there: shear and clumping grow (from memory, sources not opened). Shear grows like a^-6, so a dust or radiation end is also unstable to anisotropy, and with inhomogeneity P = 0 is a condition at every point. The logarithm probably survives, since the field term has one sign (conjecture), but the bounds of F04 are not shown beyond the uniform class.

## Failed or dropped

- "A convergent end is impossible": false. P = 0 gives one.
- "A w > 1 negative potential gives a finite end": false, it diverges faster.
- A general bound on K from the class: none found.
