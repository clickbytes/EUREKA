# R230 review · FR11

2026-12-24 · [Plan](PLAN.md) · [Reviewer check](review_independent.py). The five targets were derived from the plan before the author's notes were opened (Part A of the check). Part B was written afterwards. `check.py` and `review_independent.py` pass. External sources were not reopened. `tools/check.py` was not run.

**Verdict.** The theorems in F01–F03 and the F04 reading hold. The paraphrases on the case page and in RUN-001 overstate three of them. Fix E1–E3 and G1–G2 before the case is used. Outcome CONDITIONAL is right.

## Findings

### ERROR

- **E1. "Leaves the cell" is not sufficient.** It appears in the case page answer ("the dynamics leads away from it"), in two table rows, and in the RUN-001 F05 bullet. Countermodel: cells {0,1}, {2}, {3}; φ swaps {0,1} with {2,3}; uniform start on {0,1}. All weight leaves the cell and S stays ln 2 (B1). The author's own row "coarse graining" is another: with one-state cells the dynamics leaves the cell and S is constant. The correct condition is C2 of F05.md: φ^N ρ₀ is not constant on cells. The answer should also say that this gives S(N) > S(0) only, not a monotone rise.
- **E2. "On a finite invariant measure no S of either parity escapes"** (F02.md, "What escapes"; RUN-001 "no state function of either parity is monotone and nonconstant"). Theorem B needs S measurable and concludes only S∘T = S almost everywhere.
  - A conserved energy is monotone and nonconstant on X. The claim must say "changes along histories".
  - Null sets matter. Put all mass on a fixed point of {a} ∪ ℤ and let n ↦ n+1 elsewhere. S = n rises on every other orbit (B4).
  - Measurability matters. On an irrational rotation, choose one point per orbit and set S(x₀+nα) = n. S rises everywhere on a finite measure (axiom of choice; standard, source not opened).
  - Proposed text: "Every measurable S with S∘T ≥ S a.e. satisfies S∘T = S a.e."
- **E3. "The weakest tested condition for T1 is C1 with C2"** (F05.md). C3 with a strict drop of D also gives T1, without C1. In ℤ₁₂ take masses 1/2, 1/6, 1/3 on 11, 0, 1. Then p(1) = p(0)P, the start is not cell-uniform, and S rises (B3). F03's ℤ₁₂ on [0,3] has C1 and C2 without C3. The two conditions are incomparable. Say "no single weakest one; C2 is necessary and sufficient given C1".

### GAP

- **G1. Missing premises in the table.** R0 (all states admitted) is the premise that a declared initial condition removes. It has a countermodel in F02 and no row. Theorem B needs finite measure, invariance of that measure and measurability. None has a row.
- **G2. Ensemble, not history.** T0 is a statement about the Gibbs entropy of the coarse distribution, ⟨ln|M|⟩ + H(p). One history's ln|M| can fall. So can its mean. Cells of 9 and 1 states, uniform start on the 9, one state swapped out: ⟨ln|M|⟩ = (8/9) ln 9 < ln 9 while S_cg rises (B2). The rise there is all H(p). F01's S = k ln Ω and F03's S_cg are different objects. The case page shows them side by side without saying so.
- **G3. F02 A′.** S must be measurable for μ{Δ>0}. The heading "measure-zero exceptions do not rescue monotonicity" is proved only for strict rise. The weak case is one line: if Δ ≥ 0 a.e. then {Δ<0} is null, so {Δ>0} = J{Δ<0} is null.
- **G4. F05, typicality.** "Equally many rises and falls" needs the reversal Θ and even S of A′. A 3-cycle with S = 0,1,2 has two rises and one fall (B5).
- **G5. F05, fluctuation relation.** y = Θφx needs ΘφΘ = φ⁻¹, which the section does not state. The condition q₀ > 0 on every cell excludes the single-cell low-entropy preparation used everywhere else. For that preparation ⟨e^{−σ}⟩ can be below 1 (B6). State this limit.

### WORDING

- **W1.** C3 is a recursion for one-time cell distributions with a fixed forward kernel. It is not the Markov property, which is symmetric in time. Call it "homogeneous forward kernel". The note's R calculation already places the asymmetry correctly. "NEEDED … sufficient, not necessary" reads as a contradiction. Write "needed within the list; T2 can hold without it".
- **W2.** F01's result is k ln Ω + s. The case page drops s; say "with f(1) = 0". The "drop A1" example changes the form of A3 and A4, so it is not literally a model of all other premises.
- **W3.** The cell-uniform state and the start below equilibrium are tagged "new". They are Boltzmann's assumption and the Past Hypothesis: "imported, declared".
- **W4.** In u_M = e^{S_M − S_max}, S_max is ln|X|, not the largest cell entropy. The ratio |M_now|/|M_past| is a lower bound.
- **W5.** "Both treat the two directions of time alike": a T-violating φ does not (the ℤ₆ example). What is alike is the bound S(±n) ≥ S(0).
- **W6.** The collapse paragraph shows one kick. The full equation needs the limit of many independent kicks. Say so.

## Attacks that failed

- **F02 A.** J = Θφ_t is an involution by R2 alone. The proof is complete, needs no measure and one time only. Invertibility does follow. The free particle's qp breaks R3 (it is odd). It also lives on an infinite measure, so it does not meet Theorem B's premise.
- **F02 B and fine-grained invariance.** Correct. The doubling map shows that invertibility is needed for the second.
- **F01.** Monotonicity on the integers is enough regularity. The bracketing proof is complete. The 2-adic exponent shows A4 is needed. A2 and A3 countermodels check.
- **F03.** S_cg(n) ≥ S(0) holds for any cell sizes and any bijection when ρ₀ is constant on each cell. L4 gives equality of the two sides. The ℤ₁₂ and ℤ₆ values check.
- **F04.** The pinned theory.md says what is quoted on O1, O2, P1 and the renormalization arrow. The scalar trace sign checks. The time-matters ARC-043 and P04 reports are fair.
- **Collapse heating.** Correct for the averaged state: heating is a single-time expectation of ρ, and white external noise gives the same ρ. So it does not separate the two readings.

## Verdict per premise (case page table)

| row | reviewer |
|---|---|
| count only; counts multiply; entropies add; monotone | NEEDED, agreed (W2 on the first) |
| a coarse graining | NEEDED for T1, agreed |
| measure preserved | NEEDED for T0, agreed |
| time-reversal symmetry of the law | REDUNDANT for T0 and T2, agreed |
| cell-uniform state at n=0 | NEEDED for T0; REDUNDANT for T2 given C3, agreed |
| start below equilibrium | agreed, but replace "leaving the cell" by C2 |
| dynamics leaves the cell | **rejected as worded**; NEEDED and, given C1, sufficient only as C2 (E1) |
| forward Markov condition | NEEDED within the list, agreed (W1) |
| declared state at an end | NEEDED, agreed |
| state function even | NEEDED for the reversal no-go, agreed |
| a reversal Θ with S even | NEEDED, agreed; overlaps the previous row |
| invertibility separately | REDUNDANT, agreed |
| missing: all states admitted; finite invariant measure; measurability | add (G1) |
