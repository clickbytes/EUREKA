# R353 · Review 1 (proof)

2026-12-25. Reviewed: [PLAN.md](PLAN.md), [NOTES.md](NOTES.md), [check.py](check.py). F01 was derived from the plan before the notes and the check were opened (H12 itself was read in STO first). `check.py` was run: PASS, root −0.953335.

**Verdict.** F01 holds under A1 to A3. F02 has one error (singular ends with a stiff fluid). F03 holds; the number is reproduced. F04 holds with a small scope fix. F05 has one attribution error. Weakest step: the closed-space forms of the bounce equation are not taken from a source.

## F01 · OK

- Outside form: x(1−x) ≤ 1/4 gives 1/a² ≤ ρ_c/12, so a² ≥ 12/ρ_c. Real H also forces 0 < x < 1, so no density bound is needed. With Λ inside the bracket the bound is the same. With Λ/3 outside it is a⁻² ≤ ρ_c/12 + Λ/3, so the stated max(Λ,0) form is a correct weaker bound.
- Inside form: the bracket bounds y = ρ − 3/a² only. y ≥ 0 and ρ ≤ ρ_max give a² ≥ 3/ρ_max.
- 4-volume: a ≥ a_min and unbounded t in one direction give V₄ = ∞. So finite V₄ needs both a beginning and an end. One end is not enough.
- a = e^{Ht}, ρ = 3/a² + V: continuity holds, the pressure is p = −1/a² − V, and the second Friedmann equation follows since H ≠ 0. The past volume is finite, 2π²/(3H). It is a solution of the inside form. It does not refute the claim with bounded density, because ρ → ∞. The notes say this correctly.

**GAP (small, strengthens F01).** RUN-001 lists "a finite two-sided history for the inside form" as not checked. It exists. Add after the counterexample in F01:

> A two-sided one also exists: a = 1/cosh(Ht) with H² < ρ_c/12, y = (ρ_c/2)(1 − √(1 − 12(ȧ/a)²/ρ_c)) and ρ = y + 3/a². The space is closed, time is the whole line, and ∫a³dt = π/(2H) is finite. The matter law is chosen by hand (p = −ρ − ρ̇/(3H_inst), with H_inst = ȧ/a, smooth at t = 0), and ρ diverges at both ends.

In RUN-001 remove "a finite two-sided history for the inside form" from "Not checked". I checked the Friedmann identity and the integral with sympy; this is not in `check.py`.

**WORDING.** Replace the A3 line by:

> - **A3.** a ≥ a_min > 0, at least on the unbounded part of the history.

**WORDING.** In "Closedness is needed", e^{3t} has finite volume only towards the past. Replace the first sentence by:

> **Closedness is needed.** In flat space with a compact quotient, vacuum alone gives a = e^{Ht} at bounded density: cosmic time is unbounded to the past and the past 4-volume is finite (the future volume is still infinite).

Replace "(both rows for k = +1)" by "(all rows with a −1/a² term)".

## F02

**ERROR.** "Singularity at both ends: defined and derived" is not true for every matter. For a stiff fluid (w = 1, kination, the case of H12) a ∝ t^{1/3} and ρa³ ∝ 1/t, so ∫Ta³dt diverges logarithmically at each singularity. KP 2014 say this (text near eq. 33 to 35: the integral is logarithmically divergent for w_i = 1); it is also why H10 needs a cutoff. Replace the row by:

> | Singularity at both ends (bang and crunch) | defined and derived (KP) if ∫\|T\|a³dt converges (constant w < 1). For a stiff fluid it diverges logarithmically and needs a cutoff | gives up "every singularity is replaced"; for a stiff end, a cutoff |

**WORDING.** Replace "needs open density or curvature (example above) or flat space" by "needs unbounded density or curvature (example above) or flat space".

**Circle time: OK, with one GAP.** S¹ × S³ is compact with no boundary, so the variations of the two global numbers Λ and λ are well defined, and they give Λ = ⟨T⟩/4 as in KP eq. 14. This is a classical statement. Two things are not covered. Add to the row "Time is a circle", column "Added by hand":

> ; matter quantum loops on a spacetime with closed timelike curves (not examined; the sequestering argument about vacuum loops is not established there); the number n of cycles before the circle closes (Λ does not depend on n, but V₄ and so λ do)

**Sudden end: OK.** With ρ and H finite and H ≠ 0, continuity makes ∫p dt finite.

## F03 · OK

- Independent quadrature (different method: Gauss–Chebyshev in a, on the roots of the degree-6 polynomial a⁴ȧ², numpy): G(−0.5) = +0.101, G(−1) = −0.0119, root Λ = −0.953335. Same as `check.py`.
- Scan of Λ in [−20, 30] on a 1001-point grid, keeping points with two positive turning roots: one sign change. So the root looks unique there (numerical, not a proof).
- The limit is a new rule: agreed. With V₄ = ∞ the Λ equation has no solution with λ ≠ 0 and finite σ'.
- Vacuum cancellation: T = T_ex − 4V gives Λ + V = ⟨T_ex⟩/4. OK.

**WORDING.** `check.py` does not assert an O(1/T) error; it asserts one limit. Change its comment to `# F03 periodic average: the running average of one example tends to the cycle average`.

## F04 · OK with scope

**WORDING.** Item 1 rests on homogeneity and on the closed forms above. Replace its first sentence by:

> 1. If the **global** closure is core, then, for a homogeneous closed history with the bounce and bounded density (A1, A3), STO must also assume that history has a beginning and an end that the bounce does not remove, or that time is a circle.

The local-form standard is fair: ΔΛ free is stated, not hidden.

## F05

**ERROR (attribution).** "Their oscillating example" follows a sentence about KPSZ. The oscillating example is in KP 2014 (k > 0, −1 < w < −1/3); I found no oscillating example in the KPSZ text copy (word search). Also the KPSZ sentence on equal flux divergence is made for a universe that expands forever. Replace the two sentences by:

> KPSZ (arXiv:1505.01492) state that ΔΛ can stay finite in an infinite, forever expanding universe because both fluxes diverge at the same rate. The oscillating example of KP 2014 is a GR one with −1 < w < −1/3, not a bounce.

The other KP 2014 quotations ("temporally finite", "integrals over full periods", not viable since scale invariant) match the text copy.

## Not checked

A loop quantum cosmology source for k = +1; inhomogeneous or anisotropic histories; extendibility of sudden singularities; O5 and the decision list beyond the quoted rows.
