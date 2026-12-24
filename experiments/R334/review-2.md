# R334 · Review 2

2026-12-24. Reviewer 2. review.md was not opened. The notes were read before any derivation, so this is not a blind review. No paper was opened. All results below are in the homogeneous class unless said.

**Verdicts.** F01 OK. F02 GAP (size of K can be said more; one end is nearly fixed). F03 OK with two GAPs. F04 OK, can be made stronger. F05: "within limits" stands, but its meaning for STO must be stated. Plain summary: one ERROR.

## R1 · ERROR (plain summary)

F04 bounds the integral of a dt. It does not prove a slow stage. A large maximum size also gives a large integral.

Replace "Whatever the cut, a universe like ours still needs a very long slow stage." with:

> Whatever the cut, a universe like ours still needs a large time integral of the size a (at least 483 Hubble times at eps = 0.001).

## R2 · GAP (F02): the matching rule almost removes the bang term

R333 F04, note 7: the field is below 1 per cent for a < 0.15 unless the density is above 10^10 times today's. Density 10^10 is reached at a = 3.1e-4 (radiation). A free kinetic bang must satisfy 3 K^2/a^6 <= 0.03 x 10^10 there. So **K_bang <= about 3e-7**, and its D is below 2e-5 at either cut. (Order estimate: it assumes the field is free between a = 3.1e-4 and the bang.) The table rows K = 1 and 100 can apply only to the collapse.

Add at the end of F02:

> For histories that match today (R333 F04, note 7), K_bang is below about 3e-7 if the field moves freely near the bang. The bang piece is then negligible. Only K_end matters.

## R3 · GAP (F02): the size of K_end against the gain

Take a turnaround or slow stage at size a1 that lasts N times a1/sqrt(eps). Then G is about N sqrt(eps) a1^2. Let the field have u^2 = 6 f^2 eps/a1^2 there (f <= 1 if U >= 0 and a' = 0). If the slope does little afterwards, K_end = f sqrt(eps) a1^2. So

  K_end/G = f/N,   D_end/G = (f/(6N)) ln(X/rho1),   rho1 = f^2 eps/a1^2.

For rho1 = 1e-4, ln(X/rho1)/6 is about 25 at X = 1e60 and 49 at the Planck value.

Exact example (closed universe with a free field only): K = sqrt(eps) a_max^2 and eps times the integral of a dt over the whole history equals K. So G = K, against 25 to 49 K in each logarithm.

So the logarithm is **not** a small correction for an untuned end (f and N of order 1). It beats the gain by a factor of tens. The closure then needs N of at least about f (26 to 50), or a small f (a collapse tuned close to P = 0). The class fixes neither f nor N. That a long N needs hovering near an unstable static state is my conjecture, not proved. The cut itself changes the needed N by at most about a factor 2 across the window. K matters much more than the cut.

Add after the R2 text:

> Estimate for the collapse: with a slow stage at size a1 lasting N times a1/sqrt(eps), G is about N sqrt(eps) a1^2 and K_end = f sqrt(eps) a1^2, where f^2 is set by the field's kinetic share there. Then D_end/G is about (25 to 49) f/N. For f and N of order 1 the logarithm dominates the gain. The closure needs a long stage (N of order 30 f or more) or a small f. The class fixes neither.

Also in "For one fixed history with a kinetic end, J falls steadily with ln X", add "once the cut lies in the kinetic regime".

## R4 · A stronger cut-free condition (F04), proved here

At the cut, a^2 |a'| tends to K at a kinetic end and to 0 otherwise. So B tends to K_bang + K_end. By F03, K_bang + K_end >= |integral of a^3 V' dt|/sqrt(6). With J = 0 and M >= c:

  **eps ∫a dt >= c + |∫a^3 V'(phi) dt| / sqrt(6)**

up to terms that vanish with a_cut. It holds for every cut in the window. It links the slope to the gain and does not contain K. For a slope of size b and a stage at size a1, it needs roughly b a1^2 < sqrt(6) eps. Keeping the logarithms makes this about 25 times stronger, but then the cut appears.

Add as item 4 of F04:

> 4. eps ∫a dt >= c + |∫a^3 V'(phi) dt|/sqrt(6) (from B -> K_bang + K_end and the identity of F03).

Premise to add to F04: "K not so large that a_cut = (K^2/X)^(1/6) is no longer small."

## R5 · F03, "exactly one condition"

The count is right for bounded V' with dust or radiation present. Generic collapses have two free numbers (phi and P, up to a time shift). Regular ones have one (the final phi), because for a ∝ s^(1/2) or s^(2/3) there is one regular solution for each final phi. Two gaps.

- Uniqueness of that regular solution is a standard singular-ODE result (from memory). It is not written in F03.
- With no dust and no radiation, bounded U and P = 0 give a'^2 -> -eps. So no such collapse exists.

Replace "This is one condition per end." with:

> This is one condition per end: with dust or radiation there is one regular solution for each final value of phi (standard singular-equation result, not proved here), against two free numbers for a general collapse. Without dust or radiation a closed universe has no collapse with P = 0.

Both ends non-kinetic plus J = 0 are three conditions. It is not shown that they can be met together.

## R6 · F03, field at rest: the conflict is real (OK, sharpen)

Today's Friedmann equation gives U = 1 + eps - Omega_m - Omega_r, about 0.69 > 0, with the matching numbers. The closure with constant U gives U = -<rho_dust>/4 < 0 for every cut, since J converges. The signs disagree. This rests on the fitted Omega_m and Omega_K, inside general relativity and this class.

Existence of a solution was not shown in F03. It follows by continuity: at U = 0 the expression U + <rho_dust>/4 is positive. For large negative U it is negative (<rho_dust> is about 2|U| without radiation, and grows only like |U|^(3/4) with it).

Replace "There the closure gives Lambda + V = -<rho_dust>/4 < 0, so it does not match today." with:

> There the closure gives Lambda + V = -<rho_dust>/4 < 0 (a solution exists by continuity), while today's Friedmann equation with the matching numbers needs Lambda + V near +0.69. So this shows convergence, not a fit.

## R7 · GAP: uniform space near the collapse

All from memory, sources not opened.

- A moving scalar field stops the chaotic (mixmaster) approach (Belinski and Khalatnikov; Andersson and Rendall). The collapse is then local and monotone, but not isotropic or uniform.
- Shear grows like a^-6. It beats dust and radiation. So the "convergent" dust or radiation end is unstable to anisotropy too, not only to the field. With inhomogeneity, P = 0 is a condition at every point, not one number.
- Shear does not enter R through the trace equation. The field term -u^2 has one sign. So the logarithm should survive, point by point, with no cancellation between regions. This is a conjecture here.
- F04 (B >= 0, M >= c, the integral of a dt) uses one scale factor. It is not shown for a lumpy collapse or for black hole interiors.

Replace in "Weakest step" the last two sentences with:

> Homogeneity and isotropy near the collapse are premises, and they are not fair there: shear and clumping grow. The logarithm probably survives (the field term has one sign), but the bounds of F04 are not shown beyond the uniform class.

## R8 · F05 and the meaning for STO

"Within limits" is correct by the words of R333. But R333 note 4 had already answered K0 before this run. So F05 confirms it and is not a test passed. "For monotonic potentials that is always" needs "with bounded slope".

Replace the F05 paragraph's first words "**Within limits.**" with:

> **Within limits** (as already answered in R333, F04 note 4; this is not a test passed).

Replace "for monotonic potentials that is always" with "for monotonic potentials with bounded slope that is always".

Add to F05:

> Meaning for STO: "within limits" does not say the cut is harmless. With a kinetic collapse of ordinary size (field share of order one at the turnaround, no long slow stage) the cut-dependent logarithm is tens of times larger than the gain, and the closure fails for every cut in the window. It can hold only with a long slow stage or a collapse tuned toward P = 0. All of this assumes a uniform universe.

## Weakest step of this review

R3 is an order estimate. It ignores the change of a^3 u by the slope during the collapse, which can raise or cancel K_end.
