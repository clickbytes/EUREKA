# R338 review 1

2026-12-24. Independent reviewer. I derived the items below before opening NOTES.md and check.py. I had seen the plan, R333 F04, parts of R324 and R336, and the formula J = b Omega_m T/2 as given in my task. So the derivation was not blind to the expected form. Avelino was not opened by me.

**Verdict.** F01 accept with wording. F02 accept after one number (E1) and a scope fix. F03 accept after G2. F04 the shear part is accepted as conditional; the stated obstruction is worded wrongly (E2). No conclusion about STO from one review.

## Derived independently

- **Integral of R.** For dust and a constant: R = 4 Lambda + kappa rho. So int R dV4 = 4 Lambda V4 + kappa sum dm tau(m), where tau is the proper lifetime of each mass element. Exact for non-crossing dust in any geometry.
- **Swiss cheese.** The outside a(t) is unchanged. Removing the swallowed source gives J = + b Omega_m T/2, with J = int a(k - a'^2) dt + [a^2 a'] and b the lifetime-weighted fraction of mass already at a singularity. **Sign and size agree with the notes.** Check: with b = 1 this is the pure dust cycloid, where J = Omega_m T/2 holds identically.
- **4-volume inside.** It matters when the total constant is not zero: the term is 4 Lambda (V4 of vacuole - V4 of removed ball). It vanishes exactly for a flat exterior. For a closed one it is suppressed by (sphere size/curvature radius)^2. When Lambda + V = 0 in the vacuum it is absent.
- **Inner flux.** Schwarzschild slices r = const inside the horizon give sqrt(h) theta = -3GM per unit solid angle and unit Killing time. The total is -12 pi GM = -(3/2) kappa M. It enters <3R> V4 as +(3/2) kappa M. **This agrees with the notes, in a second slicing.** It is twice the dust term (3/4) kappa M of the same mass.
- **Average of a.** J = b Omega_m T/2 with [a^2 a'] <= 0 gives k int a dt >= b Omega_m T/2. **Agrees.** For k <= 0 it is impossible for b > 0.
- **R336.** J(a_t) = b Omega_m T(a_t)/2. J is about Omega_m T/2 for small a_t and negative for large a_t, so a root exists for b below the value at a_t = 1.64. **Agrees.**

check.py passes. I also ran the table rows that it does not assert. All bracket within 1 per cent except one (E1).

## Findings

**E1 (ERROR, number).** b = 0.99 at k = 0.0031 is not at a_t = 2.0. beta(2.0) = 0.98842, below 0.99. beta(1.9) = 0.99061. The root is near 1.93.
Replace `| 0.99 | 2.99 | 2.0 |` with `| 0.99 | 2.99 | 1.93 |`. Add to check.py the row ("0.0031", "0.99", "1.93").

**E2 (ERROR, F04).** In Einstein-Straus the spheres are comoving. Disjoint comoving spheres stay disjoint, so they do not reach each other. A sphere boundary reaches its own horizon when a sin(chi0) = 2GM. The exact solution continues to the crunch. What fails is the model of the real universe: real holes move, merge and feed.
Replace `**Blocked for lumps.** In the collapse the spheres shrink with a, and at some size they reach the holes and each other. After that there is no outside a(t).` with `**Blocked for real lumps.** In the collapse the spheres shrink with a, and their boundaries reach their own horizons. Disjoint comoving spheres do not meet, and the exact Swiss cheese continues to the crunch. But real holes move, feed and merge, and then there is no outside a(t).`
Replace `Before merging, B3 gives` with `As long as B3 holds, it gives`.

**G1 (GAP, premise B1).** The whole effect depends on not counting the singularity as a source. If a black hole is read as a point mass for all later time, its trace term (from memory: Balasin and Nachbagauer give a delta-function trace proportional to -M, source not opened) is that of dust at rest, and the correction cancels. A spacelike singularity is not a worldline, so that reading is doubtful, but it is a choice.
Replace `- B1. Dust has conserved rest mass and ends at the singularity. No delta-function source of R sits there afterwards.` with `- B1. Dust has conserved rest mass and ends at the singularity. The closure integral is taken over the regular space-time only. No delta-function source of R sits at the singularity. This is a choice: counting each hole as a point mass for all later time would give the dust term back and remove the effect. Neither general relativity with a cut nor the STO text fixes it.`

**G2 (GAP, F03).** The inner boundary flux is that of theta n - a, with a the acceleration of the slicing (the lapse term). "theta <= 0" is enough only when a gives no flux. Also, in a flat exterior that expands, the matching slices run out of a white hole, not into a black hole. The product theta times n^r is the same, so the value is the same. But no single slicing through expansion, turn and collapse is given. And a flat vacuole has <3R> = 0, so it cannot itself meet the closure with the end condition; it only shows the sign of the flux.
Replace `So the singularity stands in the identity where the dust source stood, although no matter is left in the average.` with `So the singularity gives a term in the identity although no matter is left there in the average. It is twice the dust term (3/4) kappa M. The time-reversed (white hole) slices of an expanding exterior give the same value.`
Replace `So **the bound <3R> >= (3/4) kappa <rho+p> still holds there.** It holds in general if theta <= 0 for normals running into every excised singularity. That sign, and one smooth slicing through all holes, are not proved.` with `So **the flux has the helpful sign there.** The flat slices have <3R> = 0, so this model cannot meet the closure with the end condition; it tests only the flux. The bound <3R> >= (3/4) kappa <rho+p> holds in general if the total inner flux of theta n - a is >= 0 in the sense above. That sign, and one smooth slicing through all holes and through the turnaround, are not proved.`

**G3 (GAP, scope of the retuning).** It is a quadrature at Omega_m = 0.315 and two values of k.
In the summary replace `and the history of R336 survives after retuning its one number for any time-averaged swallowed fraction up to at least 0.99.` with `and, by quadrature at Omega_m = 0.315 and k = 0.001 and 0.0031, the history of R336 survives after retuning its one number for any time-averaged swallowed fraction up to 0.99.`
In the summary replace `The positivity of average spatial curvature survives in one exact black hole model, but not yet in general.` with `In one exact black hole model the extra term in the curvature identity has the helpful sign; positivity of average curvature is not proved with black holes in general.`

**W1 (WORDING).** 145 b uses Omega_m = 0.29. Replace `about 145 b at k = 0.001` with `at least 145 b at k = 0.001 for Omega_m >= 0.29`.

**W2 (WORDING, table).** Replace `The rows 0.01, 0.1 (both k), 0.99 at k = 0.0031 and 0.9 at k = 0.001 are run output` with `The rows 0.01, 0.1 (both k) and 0.9 at k = 0.001 are run output` (after E1 adds the 0.99 row to check.py).

**OK.** F01 dust statement, interior volume (32 pi/3)(GM)^3, test field formula and its sign, F02 identity, direction for R335, the Bianchi IX step as conditional on memory, "Failed or dropped".

## Premises and STO

B2 to B4 are named honestly. B4 is the weakest after B1: with a rolling field there is no exact solution, and the field inside was treated only as a test field. B1 needs G1. A further limit worth one line: the class has conserved dust, so matter turning into radiation (stars, evaporation) is outside it, and it would also remove trace.

STO (grep of docs/theory.md for black hole, singularity, horizon; not a full reading): line 32 says that at singularities values depend on a cutoff and are not objective until physics replaces it. I found no rule for what a black hole singularity adds to <T>. What may be said: "If the unadopted global closure is used, and if singularities carry no source (a premise STO does not state), matter that reaches a singularity stops counting. In the Swiss cheese model this adds a positive requirement b Omega_m T/2." It may not be said that STO predicts anything about black holes, that the closure survives black holes in the real universe, or that STO's sign of curvature is secured with black holes. A conclusion about STO needs a second review.

**Weakest step.** B1 with B2: what the singularity and the inner region carry. It can reverse the direction of the effect.
