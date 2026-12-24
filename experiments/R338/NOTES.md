# R338 · The lumpy universe

Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global closure is not adopted by the STO author; everything is conditional on it. No novelty claim. Reserved: E-293.

**Open decision (for the author): does a singularity keep counting as mass?** Everything here assumes it does not (premise B1). If each black hole is instead read as a point mass for all later time, its trace term is that of dust at rest, the correction cancels and the whole effect is gone. Neither general relativity with a cut nor the STO text, as far as searched, fixes this. A spacelike singularity is not a worldline, so the point-mass reading is doubtful, but it is a choice.

**Plain summary.** Under the classical picture in which matter ends at the singularity and nothing else is stored there, matter in a black hole stops counting in the average while the expansion outside still feels its mass. This only makes the closure harder, so the negative results of R335 survive, and, by quadrature at Omega_m = 0.315 and k = 0.001 and 0.0031, the history of R336 survives after retuning its one number for any time-averaged swallowed fraction up to 0.99. In one exact black hole model the extra term in the curvature identity has the helpful sign; positivity of average curvature is not proved with black holes in general. What happens deep inside real black holes is unknown and could change the answer. Near the collapse, where holes merge, we have no proof.

Units: 8 pi G = 1 unless G is written, H0 = 1. k = -Omega_K > 0. C = 3 Omega_m.

## Premises

- B1. Dust has conserved rest mass and ends at the singularity. The closure integral is taken over the regular space-time only. No delta-function source of R sits at the singularity. This is a choice: counting each hole as a point mass for all later time would give the dust term back and remove the effect. Neither general relativity with a cut nor the STO text fixes it.
- B2. The interior adds nothing else that matters (no large positive or negative integral from fields or inflows).
- B3. Swiss cheese: the outside is the uniform history a(t), the holes sit in disjoint empty spheres.
- B4. The scalar field stays uniform through those spheres. With a constant field and no radiation B3 is an exact solution (Einstein-Straus with Lambda). With a rolling field or radiation it is an approximation.

## F01 · Bookkeeping

R = 4 Lambda - kappa T. Here Lambda + V is the total constant and T holds the matter.

- **Dust (exact).** -T = rho, and integral of rho sqrt(-g) d4x = sum over mass elements of dm times its proper lifetime. A swallowed element counts until it reaches the singularity, not until the end of the universe.
- **Time inside.** After crossing the horizon the proper time is at most pi G M (Schwarzschild; standard result, source not opened). The collapse before the horizon is ordinary dust time.
- **Empty region.** It adds only the vacuum and field terms times its 4-volume. The interior volume is (32 pi/3)(GM)^3 per unit outside time. Compared with the mass term this is of order (G M H0)^2 times V/H0^2: negligible for real masses.
- **Outside.** The mass M still curves space. Its gravity is not a source of R in the empty region.
- **Field inside (test field only).** A field drifting at rate c far away, regular at the horizon, has (grad phi)^2 r^2 = -c^2 (2GM + r)(4 G^2M^2 + r^2)/r. So its share of the integral of R diverges like ln(1/r) at r = 0, with size 32 pi (GM)^3 c^2 per unit time (times kappa), and it is negative: the same direction as swallowed dust. Relative to the mass term it is about 4 (GMc)^2 ln(GM/r_cut), tiny for c of order H0. This ignores back-reaction and the slope of V.
- **Inner end (assumed).** Avelino (arXiv:1411.0104, read) models accreting charged holes, as a stand-in for rotation. He finds that mass inflation inside can make the integral of T large: it diverges logarithmically for a massless scalar stream with w_perp = 1, and for other w_perp it can be comparable to the mass term. He concludes that it "could influence the value of the cosmological constant", depending on unknown high-energy physics. He also notes Planck-scale physics sets in well before the centre. So B1 and B2 are real assumptions, not results. His Schwarzschild estimate (volume negligible) agrees with the above.

## F02 · Effect on the closure

With B1 to B4 the outside a(t) and the field are unchanged. In a flat exterior the vacuole has the same 4-volume as the removed ball (Painleve-Gullstand volume element r^2); in a closed one the difference is of relative order (sphere size / curvature radius)^2, neglected. So only the dust term is removed:

  **integral of a(k - a'^2) dt + [a^2 a'] = b Omega_m T/2.**

T is the whole duration. b is the **time average over the whole history** of the fraction of dust that has already reached a singularity. A large fraction only near the end counts little.

**R335 F04 and the linear potential.** Both proofs show that the cost D exceeds the gain G. With holes one needs G >= D + b Omega_m T/2, which is stronger. So a1 > Omega_m/(4k) >= 23 and the no-go for the linear potential remain. So does a_max >= 6.9 (R336). Under B1 to B4 only: a positive interior term, as in Avelino, could undo this.

**New necessary condition.** With an expanding start and contracting end, k times the integral of a dt is at least b Omega_m T/2. So the time average of a is at least b Omega_m/(2k), at least 145 b at k = 0.001 for Omega_m >= 0.29. The R336 histories have a_max above this.

**R336 history, retuned (quadrature, holes present for all of T).** Define beta(a_t) = 2J/(Omega_m T), where J is the left side above. The closure is beta = b. beta is continuous, above 0.99 at a_t = 1.64 and zero at the old root. So for every b up to 0.99 there is an a_t that closes, and it still matches today (a_t >= 1.64).

| b | a_t at k = 0.001 | a_t at k = 0.0031 |
|---|---|---|
| 0 | 10.17 | 6.19 |
| 0.01 | 10.14 | 6.17 |
| 0.1 | 9.88 | 6.02 |
| 0.5 | 8.44 | 5.16 |
| 0.9 | 5.49 | 3.42 |
| 0.99 | 2.99 | 1.93 |

The rows 0.01, 0.1 (both k) and 0.9 at k = 0.001 are run output, not asserted by check.py. The rows use one fixed b; T changes with a_t and this is included.

**What b matters.** Any b that is not zero moves the required a_t, by about 0.3 per cent for b = 0.01. Without a cut the closure is an exact equality, so strictly every b matters. No b up to 0.99 destroys this history. The value of b over the next 10^4 Hubble times or more is not known to us. So a_t cannot be computed from today's data.

## F03 · The positive curvature result of R324

**Which step can fail.** P3' needs slices with no other boundary. A black hole singularity is one. Then the average of (theta' + theta^2) gives, besides the two end terms, the flux of theta out through the surface around the singularity.

**Exact example (flat vacuole).** Painleve-Gullstand slices are flat, have lapse 1 and reach r = 0. The local trace equation holds for r > 0. The flux of theta at r = 0 is not zero: it is 12 pi G M per unit time, equal to (3/2) kappa M. So the singularity gives a term in the identity although no matter is left there in the average. It is twice the dust term (3/4) kappa M. The time-reversed (white hole) slices of an expanding exterior give the same value.

**Replacement** (using the closure, with T of the remaining matter):

  <3R> = (3/4) kappa <rho + p> + Phi/V4 - [end terms]/V4,

with Phi the inner flux, counted positive when slices flow into the singularity while contracting. In the example Phi = +(3/2) kappa M per unit time. So **the flux has the helpful sign there.** The flat slices have <3R> = 0, so this model cannot meet the closure with the end condition; it tests only the flux. The bound <3R> >= (3/4) kappa <rho+p> holds in general if the total inner flux of theta n - a is >= 0 in the sense above. That sign, and one smooth slicing through all holes and through the turnaround, are not proved. The named missing premise is **the sign of the inner flux**. The closed vacuole was not computed.

## F04 · Shear and lumps near the collapse

**Blocked for real lumps.** In the collapse the spheres shrink with a, and their boundaries reach their own horizons. Disjoint comoving spheres do not meet, and the exact Swiss cheese continues to the crunch. But real holes move, feed and merge, and then there is no outside a(t). The R334 inequalities for the integral of a are not shown there. Missing: **a slicing through merging holes with end slices and inner flux of known sign.** As long as B3 holds, it gives the R334 F04 items with the extra b term on the right, which strengthens them. The uniform-case fact that collapse end pieces also add to that side is not shown for merged holes.

**Uniform shear (conditional).** The R324 trace equation has no shear term. For Bianchi IX with volume A^3, the spatial curvature at fixed volume is at most its isotropic value 6k/A^2 (from memory, not checked). Then, under the R324 end condition, k times the integral of A dt is at least (3/8) Omega_m T for the dust still counted. So the time average of A is at least 3 Omega_m/(8k), about 110 at k = 0.001 and b = 0. Here k labels the Bianchi IX curvature scale, which equals today's Omega_K only if the universe is nearly isotropic today. This is weaker than and not the same as R334's c >= 0.45.

## Weakest step

B1 and B2. The result rests on the singularity holding nothing and on a classical interior. Next: B4 (field and radiation through the vacuoles). Then the closed-space vacuole volume, argued by order only.

## Failed or dropped

- "A vacuole leaves no trace in the curvature identity": false. The flux at r = 0 carries (3/2) kappa M.
- "Black holes break R336": not so under B1 to B4; retuning works.
- Using M times a fixed short lifetime as the swallowed term for the whole history: dropped for the time average b.

## Corrections

2026-12-24, after [review 1](review.md). Each point was rechecked.

1. E1: the root for b = 0.99 at k = 0.0031 is 1.93, not 2.0 (2.0 was the end of the search interval). Now asserted in check.py.
2. E2: comoving Swiss cheese spheres do not meet. The obstruction is real holes that move, feed and merge.
3. G1: B1 is stated as a choice, and put at the top as the open decision. The point-mass trace (Balasin and Nachbagauer) is from memory, source not opened.
4. G2: the flux is that of theta n - a; the flat vacuole tests only its sign.
5. G3, W1, W2: scope of the quadrature, the Omega_m condition and the list of unasserted rows.
6. A further limit: the class has conserved dust. Matter turning into radiation (stars, evaporation) is outside it and would also remove trace.
7. One review only. No conclusion about STO is drawn. STO states no rule for what a singularity adds to the average (review's search of docs/theory.md, not a full reading).
