# R324 · The curvature sign with shear and lumps

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). O5 in global form is not adopted by the STO author; all of this is conditional on it. No novelty claim.

**Plain summary.** If the unadopted global closure holds, and the universe has a finite history that does not end with its total volume still growing or begin with it shrinking, then spatial curvature averaged over all of space and time must be positive, however lumpy or sheared the universe is. This assumes Einstein's equations, matter that never has negative ρ+p, and a smooth slicing into closed spaces, which has not been shown to exist for a universe with black holes. It is a statement about that grand average, not about the curvature we measure nearby today.

**Result.** Shear does not remove the sign. The indefinite term appears only if the Hamiltonian (constraint) equation is not used. With it, the 4-volume average of the spatial curvature is bounded below by matter, for any lumps and any shear, under the conditions below. The counterexample the plan looked for (flat, sheared, ordinary matter) does not exist under the end condition.

## Premises

- P1: Lambda = kappa<T>/4 (global closure), so <R> = 0. <Q> = int Q sqrt(-g) / int sqrt(-g) over the whole region.
- P2: finite 4-volume.
- P3': the region is sliced by smooth spacelike hypersurfaces t = const (any lapse N), compact or periodic, between an initial and a final slice. No symmetry, no geodesic or irrotational matter.
- P4': int sqrt(h) theta d3x (the rate of change of the slice volume per unit proper time, equal on every part of the slice) is >= 0 on the initial slice and <= 0 on the final one (or the limits of these). This is not the t-derivative of V unless N is constant on that slice.
- P5': the matter obeys the null energy condition (NEC). Some rho + p > 0 somewhere.

## F01 · Identity

Signature (-+++), n the unit normal, theta = trace of K, sigma^2 = sigma_ij sigma^ij / 2. Gauss-Codazzi:

  R = 3R + 2 n.grad(theta) + (4/3) theta^2 + 2 sigma^2 - (2/N) D^2 N.

With N = 1 and <R> = 0 this is the second review of R321:

  int sqrt(h) 3R dt = int sqrt(h) (2 theta^2/3 - 2 sigma^2) dt - [2 sqrt(h) theta].

Its right side has no fixed sign from geometry alone. The review's sigma^2 is sigma_ij sigma^ij; same formula.

Now use the spatial trace of Einstein's equations, h^ij R_ij = kappa (h^ij T_ij - (3/2) T) + 3 Lambda. Its left side is

  h^ij R_ij = n.grad(theta) + theta^2 + 3R - D^2 N / N.

**There is no shear term.** With rho = T(n,n), p = h^ij T_ij / 3, T = -rho + 3p, the right side is (3/2) kappa (rho - p) + 3 Lambda. Multiply by N sqrt(h): the theta terms are d(sqrt(h) theta)/dt, and sqrt(h) D^2 N integrates to zero. Insert Lambda = kappa<-rho+3p>/4 and average:

  **<3R> = (3/4) kappa <rho + p> - [int sqrt(h) theta d3x]_initial^final / int sqrt(-g) d4x.**

The NEC gives rho + p >= 0 (average the condition over the null directions n +- e_i; flux and anisotropic stress drop out). P4' makes the last term >= 0. Hence **<3R> >= (3/4) kappa <rho+p> > 0**.

Check on Kasner (rho = 0, flat): theta = 1/t, 2 sigma^2 = 2/(3 t^2), R = 0, 2 theta^2/3 - 2 sigma^2 = 0, V = t so [Vdot] = 0, <3R> = 0. Consistent. Kasner expands at its end, so it is outside P4'. Check on the closed dust root of R321 (a_max = 1, u* = 0.938004): the identity says <a>_t = 3(1+u)/8 = 0.726751; quadrature agrees.

Cross-check with N = 1: the constraint reads 3R = 2 kappa rho + 2 Lambda + 2 sigma^2 - (2/3) theta^2. Adding its average to the geometric identity above removes shear and expansion and gives the boxed line again: 2<3R> = (3/2) kappa <rho+p> - 2 [Vdot]/int V dt.

## F02 · Homogeneous anisotropic models

**Flat (Bianchi I): no solution under P4'.** V = sqrt(h). The trace equation is Vddot = V [(3/2) kappa (rho - p) + 3 Lambda], and closure gives [Vdot] = (3/4) kappa <rho+p> int V dt > 0. An expanding start and contracting end give [Vdot] <= 0. Contradiction.

Dust, solved exactly (kappa = 1, rho = M/V, sigma_ij sigma^ij = s^2/V^2, Lambda = -L):

  Vdot^2 = (3/2) s^2 + 3 M V - 3 L V^2,  V = c + A cos(n t),  c = M/(2L),  A^2 = c^2 + s^2/(2L),  n^2 = 3L.

Bang to crunch is n t in [-x0, x0], x0 = pi - alpha, cos(alpha) = c/A, alpha in [0, pi/2]. The closure L = <rho>/4 reduces to

  **2 sin(alpha) + x0 cos(alpha) = 0.**

Both terms are >= 0 and do not vanish together. No solution. (Lambda >= 0 contradicts Lambda = -<rho>/4.) Vdot at the two ends is finite and nonzero with shear, +-sqrt(3/2) s. V R is integrable. So the end terms converge and have the helpful sign: shear at the ends makes the bound stronger.

**Negative control: the end condition is needed.** The same flat sheared dust, cut while still expanding, does satisfy closure. Take alpha = pi/3, A = 1, L = 1/3, M = 1/3, s^2 = 1/2: V = cos t + 1/2 from t = -2 pi/3, cut at t_c = -1.558785. There <V> = 1/4, <rho> = 4/3 = 4L, Vdot(t_c) > 0, 3R = 0, dust only. By the intermediate value theorem such a cut exists for every alpha in [0, pi/2), since the running mean of V starts at 0 and reaches at least c before the maximum. So flat space is excluded by P4', not by the matter.

**Negative curvature.** No solving is needed: the bound covers any model with 3R <= 0 everywhere. That includes Bianchi I-VIII, whose 3R is never positive (standard result, source not opened), and the open FRW and compact hyperbolic cases. Among homogeneous models only Bianchi IX and Kantowski-Sachs remain possible. Their existence with closure is not shown here.

## F03 · Matter

No witness that also meets P4' exists with matter obeying the NEC; the energy conditions of dust, radiation, stiff fluid, scalar and electromagnetic fields all include it. A homogeneous canonical scalar has rho + p = phidot^2. What can evade: NEC violation (rho + p < 0), a failed end condition (witness above), or no global slicing. SEC is not used.

## F04 · Size today

**No amount of shear lifts the sign.** There is no shear term in the averaged trace equation. So no shear bound enters. For reference, Saadeh et al. 2016 (abstract opened) give (sigma_V/H)_0 < 4.7e-11 (95 %) for the vector Bianchi mode; it is not needed here.

What lumps can still do is separate the curvature we measure from the average the theorem speaks about. For an observed open universe with background k < 0 to satisfy closure, the rest of the 4-volume (structure, halo and black-hole regions, other places and later times) must supply curvature such that

  <3R> >= (3/4) kappa <rho+p> > 0,

that is, it must outweigh the negative background term <6k/a^2> and also supply the matter term. No estimate of this is made here. Slicing matters: 3R depends on it, and the theorem holds separately for each slicing that meets P3' and P4'.

## F05 · Verdict

- Homogeneous, any anisotropy, within P1-P5': a secure detection of 3R < 0 contradicts the closure (plus these premises). Everywhere-flat slicings are excluded under P4', but data cannot establish exact flatness.
- Lumpy: the closure still forces <3R> > 0 as a 4-volume average over the whole history. A detection of negative large-scale curvature today contradicts it only with the added premise that this value represents that average. Near-homogeneity of the observed region supports this for that region, not for the future or for what lies beyond it.
- A detection would not by itself say which premise fails: O5, finite volume, NEC, the end condition, or representativeness.
- The plan's premise "shear enters with the opposite sign, can it change the conclusion?": the sign is real in the geometric identity, the answer is no.

## Remarks

- From memory, not opened (Schoen-Yau, Gromov-Lawson): a 3-torus admits no metric with 3R > 0 everywhere, and 3R >= 0 everywhere forces flatness. A positive integral of 3R is still easy. So on T^3 slices 3R must take both signs on any admissible slicing, and the positive average is made by inhomogeneity. No size estimate.
- Possible strengthening, **unproved**: if N is constant on the end slices (or theta has one sign on them) and V -> 0 at both ends, the mean value theorem gives cuts with the right signs, so P4' would be automatic. A constant-mean-curvature slicing from theta = +infinity to -infinity would do this. Its existence for crushing singularities with R_ab u^a u^b >= 0 (Marsden-Tipler, from memory) is not checked here.

## Prior art (limited search by the reviewer, see [review.md](review.md))

- Kaloper-Padilla arXiv:1406.0711, section 4; text read at eq. 47. It gives the FRW identity, says it "would appear to have ruled out" open and flat universes, calls that hasty because of Planckian cuts, and concludes that large old FRW universes require k = 1. Direct prior art for the sign. Right after eq. 47 they add: "Small inhomogenous universes may evade this". Under P4' they cannot evade <3R> > 0, although a local background k is not fixed. R324 extends the sign to lumps and shear, conditionally on the end condition.
- Barrow-Shaw arXiv:1007.3086, 1105.3105 (search summary only): another action whose averaged constraint predicts closed curvature. Related, not the same result.
- Buchert gr-qc/9906015 (search summary only): spatial-domain averaging and backreaction, not this 4-volume statement.
- No statement of the inhomogeneous <3R> identity was found. This does not establish novelty; it is one line from a textbook equation.

## Weakest step

P3' with P4' in a real universe: one smooth slicing that runs from the first to the last singularity, including black holes and BKL-type behaviour, with end slices whose total volume grows at the start and shrinks at the end. Not proved. The normal geodesic slicing is not enough, since it forms caustics; this is why the lapse is left free. Second: the link between the 4-volume average and a local measurement of Omega_K. Also assumed: compact or periodic slices, so that no lapse flux enters from outside.
