# R609 · The lattice two-nucleon response, derived again without the first answer

E-565 · 2026-12-27 · Roadmap 24, [decision 30](../../docs/roadmaps/DECISIONS.md). **Not blind for the coordinator**, who knows the values of [R506](../R506/NOTES.md). The worker is told not to open R506 to R510 or the session reports that quote them. That is blindness by instruction only.

**Question.** From table II of arXiv:2611.07864v2 alone, what are K_D = d ln B_D / d ln m_q and K_as = d ln |a_s| / d ln m_q at the physical point, in each of the paper's two power countings, with errors?

**Test.** The worker opens the paper, states the conventions it uses (sign of the scattering length, bound and virtual levels, m_q ∝ M_π² at leading order), converts the printed derivatives, propagates the printed errors, and writes the arithmetic as a check script. The coordinator then compares with R506.

**Fails if.** A sign differs from R506, or any of the four numbers differs from R506 by more than one of R506's quoted errors. Then the ceiling of R507 is marked "not confirmed" until the difference is traced.

**Limits known in advance.** One lattice analysis. The conversion needs the nucleon-mass dependence on M_π, which the worker must take from a stated source. A second reading of a table is not a second calculation of the physics.
