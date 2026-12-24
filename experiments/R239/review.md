# R239 · Review

2026-12-24. Separate worker. The targets were derived from [PLAN](PLAN.md) before the notes were read. Replay: `.venv/bin/python experiments/R239/review_independent.py`. Internal review, not peer review.

## Result

The classification with identities (F01, F02, compactness in F03) holds. The two IDN-free models satisfy the listed premises as worded, but they are not healthy theories. The page must say so.

## Independent checks

- Three-point on-shell gauge invariance (no jet space, N=3): the visible cubic coupling is totally antisymmetric and vanishes with a repeated field. Agrees with F01.
- f = e123 + e145: the degree-three obstruction is nonzero at the stated jet point. Agrees with F02.
- Model A, B: see G1, G2 and E3.

## ERROR

- **E1. Degree.** F02.md says (2) collects "the terms of degree 2 in A", and RUN-001 says "degree-two part". Both sides of (2) are cubic in A (dA A A, and the variation of a quartic X). The jet argument is unaffected.
- **E2. Chern–Simons exit.** F04 lists only D as dropped. Chern–Simons has no F² term, so it also drops W.
- **E3. Model A and aff(1).** F03 §3 says that constraints which do not close are second class and fix phi, and applies this to aff(1). For aff(1) Jacobi holds, so the G_a close among themselves. What fails is invariance of H. Preservation gives new constraints on the data; at α0 the variation of the energy density is proportional to B1² − π1². So free data near the vacuum are not admissible. Energy stays non-negative.

## GAP

- **G1. Both models are singular at the vacuum.** F03 §1 assumes that the constraints can be solved as a series near free data, and uses this to get β=0. Models A and B violate that assumption. In Model B take a_a = ε e_a and ∇·π = ε(1,0). Then phi = 1/(κε), and the energy density κ phi M phi / 2 stays 1/(2κ) as ε goes to 0. At a=0 the constraint has no solution unless ∇·π=0. So Model B is not a small perturbation of two Maxwell fields. "Limits" mentions rank loss but not that the vacuum is such a point. A premise "the constraints are regular at the vacuum" or "the number of degrees of freedom is the same at every field, the vacuum included" excludes Model B, and Model A in the aff(1) case.
- **G2. Model B is not hyperbolic everywhere.** Put A = k chi in the principal symbol. With G_ab = (k·k)(A_a·A_b) − (k·A_a)(k·A_b), det G is proportional to k² k_perp², where k_perp is orthogonal to the plane of A_1, A_2.
  - Spacelike plane, e.g. a1 = x, a2 = y, phi=0: ω² = k² and ω² = k_z². Real, not superluminal. So "no superluminal modes" does not exclude the model here.
  - Timelike plane, A_1 = (A_0, a) = (phi,1,0,0), |phi|>1, A_2 = y: (ω ∓ phi k_x)² + (phi² − 1) k_z² = 0. Complex frequencies proportional to k. The initial-value problem is ill-posed.
  - Such states are admissible: choose π so that ∇·π = κ M phi. H ≥ 0 does not control these modes.
  So a well-posedness premise, weaker than IDN as stated, excludes Model B. Whether it also excludes Model A is not checked. The verdict "IDN NEEDED" holds only relative to the listed premises, none of which asks for a well-posed Cauchy problem. Say this in the case page, the first answer and "Open". "Positive energy without identities" in §4 needs the same caveat.
- **G3. Forbidden input.** The plan forbids gauge symmetry as a premise. IDN is gauge symmetry by Noether's second theorem. The notes say so. The case table row "forbidden input | not used" names only the group and the Lagrangian; it must also say that gauge symmetry enters in restated form. The plan's "free counting of polarizations" is replaced, not derived: that a count of 2 per field implies N identities is not proved. Mark that unresolved.
- **G4. Verdict on ACT.** The aff(1) equations do not keep BND, since BND cannot be stated. Under the program rule this is not a model keeping all other premises. Write UNRESOLVED, or "NEEDED within the premise set without BND".
- **G5. Citation in the F02 route table.** hep-th/9304057 (abstract) is about the antibracket and interactions, with Chern–Simons as the worked result. It does not state the Maxwell to Yang–Mills result. The abstract of hep-th/0002245 does not state it either. Open the text that does, or write "standard result, source not opened".

## WORDING

- **W1.** Case §4: "with any antisymmetric f" should be "with an f that is not a Lie algebra with the unit metric invariant". For the other f it is Yang–Mills and has identities.
- **W2.** "Eight gluons without self-coupling would give C_A=0". Inside these premises f=0 forces commuting matter matrices, and triplet quarks then cannot couple to eight fields. Call it the abelian comparison model of the analysis.
- **W3.** "This picks the algebra": say the data agree with SU(3) and disfavour the other groups shown. The combination (eq. 66, checked in the PDF text) also uses DELPHI fragmentation and OPAL gluon-jet multiplicity results, not only four-jet and event-shape data.
- **W4.** Yang and Mills (1954) is not in sources.md. Mark it as not opened.
- **W5.** The first sentence of the case page omits the action, scale freedom, analyticity and bounded energy among the conditions for the form.
- **W6.** F01, "without ACT": the source current is written with "+...". Write the terms out.

## Attacked and found sound

- F01: total antisymmetry for general N; the separation of the source pair (conservation) from the equation index (action, metric α). Parity-odd cubic terms.
- F02: δF with the Jacobiator; J totally antisymmetric for an invariant metric; polynomial action from SCL; uniqueness.
- F03: compactness. The witness α(v,v)<0 is exact and satisfies Gauss's law. The splitting into u(1) and compact simple parts.
- F05: the representation condition and the ratio 0 or 1; abelian charges free.
- LEP triple couplings and C_A, C_F values match the opened sources.

## Verdict per premise (case table)

| premise | verdict after review |
|---|---|
| IDN | NEEDED relative to the listed premises; both witnesses singular at the vacuum (G1, G2). Need among regular, well-posed theories: UNRESOLVED |
| bounded energy | NEEDED, agreed |
| action | UNRESOLVED as stated (G4) |
| scale freedom | NEEDED, agreed (Born–Infeld) |
| analyticity | NEEDED, agreed (ModMax) |
| nondegenerate F² | NEEDED, agreed (trivial) |
| homogeneity | NEEDED, agreed |
| only vector fields | NEEDED, agreed |
| K>0 | NEEDED, agreed |
| one cone across factors | NEEDED, agreed |
| one cone inside a factor, locality, 3+1 | UNRESOLVED, agreed |
| Jacobi, invariant metric, compactness, parity | REDUNDANT, agreed (given IDN and the action; compactness also given BND) |

## Second round

2026-12-24. Read: the revised notes, RUN-001, sources, the case page, P128 (source and all seven pages at 75 dpi), and the text of hep-th/9712226 at the cited passages. The first round above is unchanged. `check.py` passes, including the added review checks.

### Points asked

1. **Counterexamples and verdict.** Model B: the singular vacuum, the ill-posed states and the verdict "needed within the listed premises, UNRESOLVED among regular, well-posed theories" are stated correctly and consistently. Model A: see R1.
2. **Degrees, Chern–Simons, aff(1).** Correct. Degree two for the identity at cubic order and degree three at closure. The exit drops D and W. For aff(1) the Gauss functions close, H is not invariant, and |B¹|² = |π¹|², B⁰·B¹ = π⁰·π¹ follow (signs rechecked). F01's current: the x term vanishes on free solutions and the y term is identically conserved (added check).
3. **Citation.** hep-th/9712226 states that the cubic vertex with antisymmetric f is the only one that deforms the algebra (eqs. 7.4–7.5), and that without Jacobi it is obstructed at second order. The claim in F02 and P128 is supported.
4. **Action and gauge symmetry.** The action is UNRESOLVED in F05, the case page and P128. The restated gauge symmetry is in the case page, the abstract and the notes.
5. **Case page and paper.** The short answer is right in substance and can be read without the project. All pages are legible, with no overflow. Remaining points are R1–R4.

### First-round findings

| finding | state |
|---|---|
| E1 degree | resolved (the old RUN bullet is kept and superseded by the corrections section) |
| E2 Chern–Simons | resolved |
| E3 aff(1) | resolved |
| G1 singular vacuum | resolved for Model B and aff(1); see R1 for the rest of Model A |
| G2 ill-posedness | resolved |
| G3 forbidden input, count versus identities | resolved |
| G4 action | resolved |
| G5 citation | resolved |
| W1, W2, W3, W4, W6 | resolved |
| W5 conditions in the first sentence | partly resolved; see R2 |

### Remaining

No ERROR.

- **R1 (GAP).** The defect of Model A is shown only for aff(1). F03 §3 says the non-Jacobi case is not analyzed. But F05 says "Model B, Model A: both defective", the case page says "the counterexamples we found misbehave near empty space", and the P128 abstract says "Those we found are singular at the vacuum". Either narrow these to "Model B and the aff(1) case", or add the non-Jacobi case. A start for f = e123 + e145, on spatially constant states: all brackets {G_a,G_b} vanish at the vacuum, while the state π² = t e_x, a⁴ = t e_x satisfies G = 0 and has a nonzero bracket for every t>0. So the constraint rank jumps at the vacuum (added check). This covers that f only, not every non-Lie f.
- **R2 (WORDING).** The first sentence of the case page still omits "no other fields", "three space dimensions" and Lorentz invariance with one light speed. "Only in the Yang–Mills way" needs them.
- **R3 (WORDING).** P128 p. 5, homogeneity row: "+ c (x·x)²(E¹·B¹)²" does not say what it is added to. Write the base Lagrangian.
- **R4 (WORDING).** P128 reference [5] "STO 27f8d86" does not tell an outside reader what STO is. Name it once. P128 p. 7, the F04 heading says "both singular" above a box that shows only Model B; "both" means the two rows of the table below.
