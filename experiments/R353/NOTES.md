# R353 · Does the global closure need a real end of time? Notes

Plan: [PLAN.md](PLAN.md). Check: [check.py](check.py). Sources: [sources.md](sources.md). Run: [RUN-001.md](RUN-001.md). Status: corrected after [review 1](review.md) and [review 2](review-2.md); the corrected text has not been reviewed again.

**Summary.** In a closed homogeneous universe whose scale factor has a positive lower bound, and whose cosmic time is a line, an infinite history has infinite 4-volume (elementary). So, as Kaloper and Padilla (2014) already require, the global form needs a history of finite proper time, with a beginning and an end. One case needs no end: time that closes into a circle, at the price of exact repetition and closed timelike curves. A limit or per-cycle average over a repeating history is a new rule in the global form; the oscillating case and its failure are already in Kaloper and Padilla (2014). The local form allows infinite volume, but there ΔΛ is a free number that the theory does not predict.

**Known and added.** Known (Kaloper and Padilla, arXiv:1309.6562 and 1406.0711): finite 4-volume, compact space, a bang and a crunch, the logarithmic stiff-fluid case, the oscillating case, no eternal inflation. Added by this run, none of it claimed new: the premises A1 to A3 written out, the two curvature placements of the H12 bracket, explicit examples that show which bound is needed, circle time as a case, and one numerical cycle.

Notation: κ = 1, T = −ρ + 3p, V₄ = 2π²∫a³dt.

## F01 · Statement

Proved here (elementary).

Premises:
- **A1.** Homogeneous and isotropic, closed spatial sections (volume 2π²a³, or a fixed quotient of it).
- **A2.** Cosmic time t is a line, not a circle, and the history is infinite in at least one direction.
- **A3.** a ≥ a_min > 0, at least on the unbounded part of the history.

Then V₄ ≥ 2π² a_min³ × (length of t) = ∞. No periodicity, no matter model and no recollapse is used. The work is in getting A3.

| Equation or bound | A3 follows? |
|---|---|
| H² + 1/a² = F, with F ≤ F_max | yes, a² ≥ 1/F_max. F may contain anything |
| H12 bracket with curvature outside: H² = (ρ/3)(1 − ρ/ρ_c) − 1/a² | yes, a² ≥ 12/ρ_c. No separate density bound is needed. With Λ/3 outside the bracket, a⁻² ≤ ρ_c/12 + max(Λ,0)/3 |
| Curvature inside: H² = (y/3)(1 − y/ρ_c), y = ρ − 3/a² | **not from this equation alone.** y is bounded, ρ is not |
| The same, plus ρ ≤ ρ_max | yes. y ≥ 0 gives a² ≥ 3/ρ_max |

**Counterexample for the inside form without a density bound.** Matter with w = −1/3 and coefficient exactly 3, plus vacuum 0 < V < ρ_c: ρ = 3/a² + V, y = V, a = e^{Ht} with H² = (V/3)(1 − V/ρ_c). Time runs over the whole line, the space is closed, and the past 4-volume is finite (∫a³dt = 1/(3H) up to t = 0). It is fine-tuned, its density and curvature diverge as t → −∞, and its past is geodesically incomplete (∫a dt is finite; standard result, source not opened). The future volume is still infinite, so it is not a finite history. It shows that the premise must be a bound on density or curvature, not only "there is a bounce factor".

**A two-sided example without the density bound.** a = 1/cosh(Ht) with H² < ρ_c/12, y = (ρ_c/2)(1 − √(1 − 12(ȧ/a)²/ρ_c)), ρ = y + 3/a². It solves the inside form, the space is closed, time is the whole line, and ∫a³dt = π/(2H) is finite. So with the inside bracket alone a finite history without end does exist. The matter law is chosen by hand (p = −ρ − ρ̇/(3ȧ/a), smooth at t = 0) and ρ diverges at both ends.

**Proper time.** "Does not end" means here that cosmic time is unbounded. It is not the same as geodesic completeness (see the example above).

**Closedness is needed.** Take a flat torus, the same a = 1/cosh(Ht) and ρ = y. It solves the flat H12 equation with bounded density, time is the whole line, and the 4-volume is finite. Again the matter law is chosen by hand. The closed forms with a −1/a² term are our extensions of H12, whose equation is flat. The loop quantum cosmology equation for k = +1 was not opened.

## F02 · Ways out

"Defined" means that the ratio ∫Ta³dt/∫a³dt exists. "Derived" means that the global variation gives Λ = ⟨T⟩/4 on that history.

| Way out | Λ = ⟨T⟩/4 | Added by hand |
|---|---|---|
| Singularity at both ends (bang and crunch) | defined and derived (KP) if ∫\|T\|a³dt converges (constant w < 1). For a stiff fluid (kination, the case of H12) it diverges logarithmically and needs a cutoff (KP say this) | singularities that are not replaced (STO does not claim they are); for a stiff end, a cutoff |
| Singularity at one end only, other end infinite | V₄ = ∞ (A3 holds there). No | |
| Sudden end: a, H, ρ finite, p diverges, at both ends | V₄ finite. Defined if ∫p a³dt converges (it does when ∫ä dt is finite) | a matter law that produces it. It is still a curvature singularity, only not a density one. Such points are often extendible (standard result, not opened), and then stopping there is a choice |
| Cut at a regular time, or a jump of the law | finite, but the action then needs a boundary and boundary conditions that the source theory does not give | the end itself |
| a → 0 slowly, ∫a³ finite | impossible under A3; needs unbounded density or curvature (examples above) or flat space | |
| **Time is a circle** (S¹ × closed space) | **defined and derived**: V₄ is n periods, no boundary, no limit rule (classical; for a bounce history only under R349's premise P1) | exact periodicity of all fields, including entropy; closed timelike curves; matter quantum loops on such a spacetime (not examined, so the vacuum-loop argument is not established there); the number n of cycles before closing (Λ does not depend on n, V₄ and so λ do) |
| Average per cycle on a time line | defined | a new rule (F03) |
| Limit of the average | defined if the limit exists | a new rule (F03) |

Eternal expansion (w ≤ −1/3 or dark energy) is not a way out: a grows, so V₄ = ∞ all the more.

So the expected answer "a real end is needed" is true only with A2. It also needs a beginning: one finite end is not enough.

## F03 · Limit average

- **Limit.** For an exactly periodic history the running average tends to the one-cycle average, with error O(1/T).
- **It is not what the variation gives.** The λ variation reads σ'/(λ⁴µ⁴) = V₄. For V₄ = ∞ there is no solution with nonzero λ (KP 2014 say this). If one regulates by a finite V₄ and lets it grow, with σ' bounded, λ ∝ V₄^(−1/4) → 0 and particle masses vanish. Taking the limit of the ratio while keeping λ fixed is a new rule.
- **Cycles that differ** (growing entropy) need not have a limit, or the limit may depend on how the window is taken.
- **Can closure per cycle be satisfied?** Yes in one example. Closed space, dust, H² = (ρ_t/3)(1 − ρ_t/ρ_c) − 1/a², ρ_t = C/a³ + Λ, C = 10, ρ_c = 1000: the equation Λ = ⟨T⟩/4 over one cycle changes sign between Λ = −1 and 0 and has a root near −0.953 (quadrature in check.py; existence by sign change, numerical, uniqueness not examined).
- **Vacuum energy** is still removed if gravity sees only the sum Λ + V (R349, F03): T → T − 4V gives Λ + V = ⟨T_ex⟩/4 on any averaging domain. So the per-cycle rule removes it too. What is lost is the derivation, not the cancellation.

## F04 · Meaning for decision 3

1. If the **global** closure is core, STO asserts what O5 now calls imported: a closed space and a history of finite 4-volume. In the homogeneous models of F01 with A3 that means a beginning and an end, or time that is a circle. STO does not claim that every singularity is replaced by a bounce (H12 is one model); if it did, only circle time would remain among the cases of F02 that need no added rule or hand-made end. A per-cycle average is an extra postulate.
2. The **local** form (KPSZ 2015) allows infinite volume with finite particle masses. There ΔΛ is a ratio of fluxes that the action leaves free, so Λ = κ⟨T⟩/4 does not follow. Setting ΔΛ = 0 is allowed, but it is a chosen value and not a prediction.
3. So "core" costs either a commitment about the whole of time and space (global form: also no eternal inflation and no acceleration that lasts for good) or one free constant (local form). Optional, O5 stays derived inside the addition, and the core no longer says where Λ comes from.

**Same standard for both.** In an infinite universe both forms handle diverging integrals by a ratio: KPSZ's flux ratio is also taken over a growing volume. In the local form this costs no prediction, because ΔΛ is free anyway. In the global form it would replace the variation. Neither form predicts Λ on an infinite history. Whether the local limit depends on how it is taken was not examined.

**Text for the decision list** (from review 2, checked against F01 to F03; two small changes: flat space added, and a collapse is only the normal kind of end).

English: "Core, in the global form that alone derives Λ = κ⟨T⟩/4, commits STO to a closed space and a history of finite 4-volume (in the simple uniform models checked in which the size cannot shrink towards zero over endless time: a beginning and an end, normally a final collapse, that a bounce does not turn into endless repetition, unless time itself is a circle), so flat or open space, or an acceleration that never ends, would refute STO itself and not just an addition. The local form asks for none of this, but it contains a free constant, so it does not predict the value of Λ."

Polish: "Jeśli ta zasada ma być rdzeniem w wersji, która naprawdę daje wartość energii pustej przestrzeni, to STO musi twierdzić, że przestrzeń jest zamknięta, a historia wszechświata ma skończony rozmiar (w prostych, jednorodnych modelach, w których rozmiar nie może bez końca maleć do zera: ma początek i koniec, zwykle zapadnięcie się, którego odbicie nie zamienia w powtarzanie bez końca, chyba że sam czas jest zamknięty w koło), więc płaska lub otwarta przestrzeń albo przyspieszanie, które nigdy się nie skończy, obaliłyby całe STO, a nie tylko dodatek. Druga, lokalna wersja tego nie wymaga, ale zawiera dowolną stałą, więc nie przewiduje tej wartości."

The statement on flat and open space rests on H1 to H6 of STO (ordinary fluids; open space numerical), not on this run.

## F05 · Prior statement

Known, not ours. KP (arXiv:1309.6562 and 1406.0711) require the universe to be finite in spacetime for nonzero matter scales, starting in a bang and ending in a crunch. KP 2014 (1406.0711, after eq. 46) treat oscillating closed cosmologies: finite spatial volume, infinite 4-volume, a finite ratio "by splitting the integration into the sum of integrals over full periods", and not viable because the matter theory is then scale invariant. Their oscillating example is a classical one with −1 < w < −1/3, not a bounce. They also say that the mechanism in its present form precludes eternal inflation. KPSZ (arXiv:1505.01492) state that in a universe which expands forever, with matter obeying the null energy condition, both fluxes diverge at the same rate and ΔΛ can stay finite. In word searches and one web search we saw no statement about circle time or about the bounce of H12. That is a short search; nothing is claimed as new.

## Weakest step

F01 is elementary. The weak points are the closed-space forms of the bounce equation (not taken from a loop quantum cosmology source) and the claim in F02 about boundaries, which is an argument and not a proof.

## Failed or corrected attempts

- The first form of the argument ("closed space and bounded density, so a cannot reach zero") fails for curvature inside the bracket if only the bracket is bounded. A density bound on ρ itself is needed there.
- The first quadrature run failed: rounding made ȧ² slightly negative at the turning points.

## Corrected after review

| What was wrong or missing | Now | From |
|---|---|---|
| Bang and crunch "defined and derived" for every matter | stiff fluid diverges logarithmically and needs a cutoff | 1 |
| No two-sided finite history for the inside form | a = 1/cosh(Ht), checked exactly | 1 |
| Closedness example was finite only towards the past | flat torus with a = 1/cosh(Ht); the reviewer's replacement had the same limit, so it was not used as written | 1, ours |
| Circle time lacked loops, the number of cycles and premise P1 | added | both |
| KP's oscillating example credited to KPSZ; KPSZ scope | fixed | both |
| "ΔΛ = 0 is the same extra rule"; "depends on how the limit is taken" | ΔΛ = 0 is a chosen value; the limit question not examined | 2 |
| STO said to replace singularities | H12 is one model. The plan's sentence is to be read that way | 2 |
| Kaloper and Padilla not credited up front | Summary and "Known and added" | 2 |

Review 1 also found, by a scan of Λ from −20 to 30, one sign change in the F03 example (numerical; not in check.py).
