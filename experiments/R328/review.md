# R328 · Review 1

2026-12-24. Reviewer of [NOTES](NOTES.md) against [PLAN](PLAN.md) and [R327 F04](../R327/NOTES.md). Order followed: I read the plan and derived the F01 argument before opening the notes. The other targets were judged with the notes open. `check.py` ends with `PASS R328`.

Sources opened for this review (pdftotext, passages only): Berti, Cardoso, Starinets (arXiv 0905.2975) gives Mω = 0.3737 - 0.0890i for l = 2. Blanchet (arXiv 1310.1528), eq. 12, gives the Peters formula as used.

## Verdict per target

| Target | Verdict |
|---|---|
| F01 | OK, proved |
| F02 | binary: OK at leading order. Ringing: GAP, no error was stated |
| F03 | OK; a stronger route exists |
| F04 | GAP, the worldline reply is answered too fast (it can be repaired) |
| F05 | D, M, U fail as frozen; "Failed" stands; one sentence needs correction |

## F01 · OK

My derivation agrees: ∇∇u is pure trace, so C_abcd ∇^d u = 0, and a type D Weyl tensor with nonzero Ψ₂ annihilates no vector. Allowing Λ̃ on the second metric is harmless. Constant u then forces Λ̃ = 0.

## F02

**GAP (ringing).** Reading M needs "a stated error". The bound arcsin ε/(2π) is correct for where zeros may lie, but no ε is given for any real window. It also does not stop a fast ρ from adding extra zeros near one crossing, so the count can be wrong. The late tail makes ρ exceed 1 eventually. So F02a shows a candidate, not a clock that meets M.

- Replace "every zero lies within arcsin ε/(2π) periods of a zero of the cosine" with "every zero lies within arcsin ε/(2π) periods of a zero of the cosine; a count of one per half period further needs a threshold rule or a bound on ρ′".
- Replace "So ringing is a clock within an error, but a poor one." with "So ringing is a candidate clock. No error bound was derived, so the verdict on M does not rest on it."
- In F05 row M, drop "F02 a (few cycles)".

**OK (binary).** Drift (192π/5)η(M/R)^(5/2) per orbit, 9.5·10⁻⁷ at R = 1000M, and R^(5/2)/(64πηM^(5/2)) orbits are correct (about 6·10⁵ orbits in the example).

**WORDING (whose time).** P and dP/dt are times of a distant observer at rest. No time on a horizon enters, and no hole supplies a worldline. "For any number of counts N" means a different solution for each R. Add: "Each R gives its own solution with a finite count; no single solution counts for ever. The period is in the proper time of the distant observer."

## F03 · OK, can be made exact

Two nearly isolated holes are not needed. In one exact Schwarzschild solution the circular light period 6√3πM, read on a static worldline, is a reference. By F01 every other duration there is a fixed multiple of it. So U fails without the post-Newtonian or two-hole approximation. Add this sentence to F03 and remove "U rests on two nearly isolated holes" from "Weakest step".

The artefact remark is fair: U as frozen asks for a reference, not a reproducible one.

## F04 · GAP

The strongest defence of M is not "a memory" or "an observer". It is R327's own definition: a clock is "a system with a worldline", and k belongs to that system. None of the three candidates obviously has its own worldline. The count is read on a distant or static curve that is not part of the wave or binary. A circling light pulse has τ = 0 (R327's own non-example is the phase along a ray). Calling the reply "the previous one again" does not answer this.

It can be answered. Take two equal, non-spinning holes on a wide circular orbit. The midpoint is a regular vacuum point, fixed by the symmetry of the system, so its worldline belongs to the system. At Newtonian order the tidal tensor there is E_ij = (8M/R³)(δ_ij - 3 n_i n_j), with n the line joining the holes. It turns with the orbit and repeats every half orbit, π√(R³/M). So the system counts its own proper time by the curvature at its own centre. M still fails. This is my derivation, leading order only; frame precession and O(M/R) terms were not computed. It should be added as F02 d, and the last row of the F04 table should read: "Has a point. Answered by the midpoint of an equal-mass binary, a worldline fixed by the system itself (leading order)."

"Every real count is read by matter" is rightly classed as C-measure. M speaks of the system that counts. "A count needs a stored record" would change the frozen definition after the fact. Both dismissals are fair.

The formation and "trace of matter" replies are also fair (Christodoulou was used from the abstract only; I did not reopen it).

## F05

**D fails:** agreed, exact, under P-met. **M fails:** agreed, resting on the leading-order binary (and the midpoint above for the strict reading), not on ringing. **U fails:** agreed.

**Failed or Narrowed.** "Failed" follows the frozen table for the three readings as worded. The notes' sentence "no such condition was found that is not a change of definition" is too strong. "The reference is fixed by law, the same in every instance" adds a condition; it does not redefine a word. Its vacuum half is proved by the scaling in F03 (classical, Λ = 0). Its matter half is not: classical matter with free masses names no unit either, so it needs quantum matter with fixed constants. With Λ ≠ 0 the vacuum itself names a length. It is therefore not an exact condition established in B1.

Replace "no such condition was found that is not a change of definition" with: "one candidate condition exists, a law-given reference (classical vacuum, Λ = 0, against quantum matter). Only its vacuum half is shown here, so it does not fill the Narrowed row. It goes to gate K1 as a candidate narrowed sentence."

A second reviewer should confirm this reading of the table.

## Smaller

- WORDING, summary: replace "A ringing hole, a light pulse on the circular orbit and a wide binary of two holes each give a count" with "A wide binary of two holes gives a count of proper time within a stated error; a ringing hole and light on the circular orbit are weaker candidates".

## Weakest step

M rests on a post-Newtonian binary, assumed to be approximated by a true vacuum solution.

**Not checked:** the commutator step by computer, the Kerr Weyl scalar, the two abstract-only sources, any error bound for the binary approximation.
