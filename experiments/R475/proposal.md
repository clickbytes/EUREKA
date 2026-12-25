# R475: prepared notes for STO on N4, N10 and N12

2026-12-25. **Reviewed once ([review](review.md)): the numbers hold, the wording was not ready. Use the corrected texts in the review, not the ones below.** **A proposal only. Nothing here is applied to STO. The owner decides.** Written by the coordinator from sessions 64 to 66. No physicist has read it.

## Note 1 · N4, N10 and the table row "allowed for lifetimes 0.37 Myr to 0.8 Gyr"

Proposed dated note, to follow each of the three places:

> *Noted (date): for a coupling linear in the field this price cannot be paid. Tuning the Earth's charge α_E = d_g + Q_E (d_h − d_g) to zero leaves the Sun's charge at about −0.03 (d_h − d_g), because the Sun is hydrogen and helium and Q differs. Free fall toward the Sun (torsion balance, Wagner et al. 2012, arXiv:1207.2442; lunar laser ranging) is then exceeded by about 10⁵ in η. With α and Yukawa couplings fixed, a range of at least the Earth–Sun distance and no screening, the shift per unit field excursion is below about 6 × 10⁻⁵ per reduced Planck mass (our combination of published limits, EUREKA R468, R470, R473, R478; no printed limit for this two-parameter case was found). N4 assumed 0.02. A percent-level shift from a linear field is excluded unless a hidden sector that this text does not specify screens the field; these limits do not exclude a shift up to about 2 × 10⁻⁵. The quadratic case (N12) is not affected.*

Premises: linear coupling; α fixed and every fermion mass following v (STO's N1); field lighter than 1.3 × 10⁻¹⁸ eV (STO's own cases are lighter by many orders); no screening (STO states none). Sources: [R468](../R468/NOTES.md), [R470](../R470/review.md), [R473](../R473/NOTES.md), [R474](../R474/NOTES.md).

A hostile reader would attack: the charges of hydrogen and helium from a nuclear formula (answer: the margin is still 31 to 150 with no binding dependence at all); the assumed compositions (the result is linear in the charge difference; a factor 3 does not matter); screening from the hidden sector (not stated in STO; not decidable).

## Note 2 · N12, the free-field premise

> *Noted (date): the field is treated as free. Cosmic matter gives it a mass 3CH₀²Σ(c + f_X)Ω_X/a³, where c says how Λ_QCD moves against the Planck mass. This changes the result by 2 % or less when c = 0, dark matter does not couple and C is near 0.25; for c = 2/7 the envelope is 7 to 12 % lower at C = 0.25 and 27 to 42 % lower at C = 1 (EUREKA R463, R466).*

## Note 3 · N12, nucleosynthesis

> *Noted (date): the shift at nucleosynthesis is not the same as at recombination. The electron-positron plasma lowers the field during annihilation; for C = 0.25 and c = 0 the shift at nucleosynthesis is 1.1 to 1.3 times the later one. Read against the same window, 1.2σ becomes about 1.4 to 1.7σ. This weakens agreement and excludes nothing; a time-dependent v was not run through a nucleosynthesis code (EUREKA R469, R471).*

## Note 4 · one sentence STO lacks

> *A field that changes u = ln(v/Λ_QCD) moves Λ_QCD against the reduced Planck mass as d ln(Λ_QCD/M_Pl) = c du. This text does not fix c; rows that use gravity or the expansion state the c they use.*

Today `proofs/quadratic_field.py` implies c = 0 and N4 implies a tuned negative value ([R465](../R465/NOTES.md)).

## Not in this proposal

The vacuum-energy premise (any light field coupled to the Higgs needs its induced mass cancelled; standard tuning) and the passage on the ceiling ([R461](../R461/proposal.md), part A).

*Note (2026-12-25):* "about 6 × 10⁻⁵" is the single-test value for a long range. The joint two-parameter fit gives 3.1 × 10⁻⁵, hard limits 5.4 × 10⁻⁵ ([R473](../R473/NOTES.md), [R478](../R478/review.md)). This file is not independently reviewed.
