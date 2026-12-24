# R318 · Second review (corrected notes)

2026-12-24. Separate worker, internal review. check.py replayed (PASS). Fixes 1-3, 5 and 6 of [review](review.md) are applied. The proof that F12(E1+E2) = F1(E1) F2(E2) gives one beta is correct, as is the equal-ladder statement.

## Still to change (NOTES)

1. F03 claim, hypotheses. Replace "in an interval I₂" by "in an interval I₂, both of positive length".
2. F03 discrete spectra, ERROR: "A probe with a continuum of energies also works." is false for an arbitrary probe. Counterexample: levels {0,1} with F1 = (1, e^(−β)), probe F2(E) = e^(−βE)(2 + sin 2πE), F12(x) = e^(−βx)(2 + sin 2πx) satisfies the equation. Replace by: "A probe whose weight is already e^(−βE) on an interval longer than the level spacings (for example one forced by the claim with a second continuous system) also works."
3. Proposal, ERROR: "with no interaction term" contradicts price items (iii) and (v); uncoupled systems may have different β. Replace the first sentence by: "Accept independence as an added premise: two systems that exchange energy through a negligibly weak coupling have a product state, their energies add, and their joint stationary state depends only on that total (no other exchanged charge)."
4. Proposal, consequence claims more than was shown. β is a result, F04 needs a gas with its phase-space measure, and no entropy result is derived in this run. Replace "Consequence, ... (the phase cell and the counting of identical particles)." by: "Consequence: the weight is exponential in the energy, with one β. With a named clock, a rest frame, the condition on β of F05 and, in addition, a free classical massive gas with the phase-space measure (Jüttner), kT/(mc²) can be read from clocks (F04). Entropy was not treated in this run."
