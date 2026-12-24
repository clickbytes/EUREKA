# Transfer note T02 to the author of STO · The global closure

2026-12-24. Read against STO commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. The STO repository was not edited. Nothing here is accepted by STO. Two reviewers inside this project checked the results behind it. That is not peer review.

## In short

We tested the global form of O5, Λ = κ⟨T⟩/4, in a uniform universe with ordinary matter and one scalar field.

- **It is not refuted.** A history that satisfies it and matches today can be written down ([R336](../experiments/R336/NOTES.md)). We built it backwards from the answer, so it supports nothing.
- **It is not supported.** It limits nothing that can be measured today, except that space as a whole must not be open ([R339](../experiments/R339/NOTES.md)).
- **It asks a lot of the future.** Assume a uniform universe that expands once and collapses once, no phantom matter, closed curvature of at most 0.0031 and a matter share of at least 0.29. Then it grows to at least 48 times its present size and lasts about 22,000 billion years or more (the time: with no cut or a very deep cut).
- **The simplest field fails.** A straight-line potential cannot satisfy it ([R335](../experiments/R335/NOTES.md)). Ferreira and Avelino reported this first.

## Decisions for the author

| Decision | Recommendation |
|---|---|
| Global or local form | Take the **local** form as the base of the theory, since no measurement of the shape of space can refute it. The price: STO then gives up explaining the value of Λ. Keep the global form as a named optional bet with one test today: the whole space is not open. Choosing the global form to give O5 its own content is legitimate, but it is a choice of principle and not a result of data. |
| Does matter that fell into a black hole keep counting in ⟨T⟩? | STO does not say. C3 counts the Compton phase of matter. Phase builds up along a particle's path, and the path ends at the singularity, so this leans to "it stops counting" (our reading) ([R338](../experiments/R338/NOTES.md)). |

This differs from the recommendation in decision-o5.md, which favours the global form and is marked there as Claude's, not the author's.

## Proposed changes of wording

| Place | Now | Proposal |
|---|---|---|
| theory.md:185 | says "every ordinary fluid" and cites H1 to H6 | The claim holds, but H5 and H6 cover only flat space (constant w) and open dust. A short proof covers any matter: in a uniform, finite history that starts expanding and ends contracting, the integral of a³R is 6∫a(k − ȧ²)dt plus end terms that are not positive. It is negative when k ≤ 0 |
| theory.md:42, 184 | the residual Λ is "negative for fluids" | add: with p ≤ ρ/3 |
| theory.md:196 | no model of today's acceleration has been found | no **natural** model; one can be built backwards |
| H12 | – | add: in the modified bounce equations, ⟨R⟩ = 0 and Λ = κ⟨T⟩/4 are different conditions, and the second is meant here. This is an observation, not tested; please confirm it |
| decision-o5.md | curvature and w(z) "are open to measurement now" | only curvature. Dark energy today does not test a change that may come later |

All reasons are in the [second review](../experiments/R340/review-sto.md). It also proposes a sharper H8. Nobody has checked that step, so it is not proposed here.

## What we did not show

The results assume a uniform universe during more than a thousand times its present age, through black holes and the final collapse. That is the first objection a cosmologist will raise.
