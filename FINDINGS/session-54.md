# Session 54 · Roadmap 9: answers to questions we had left to the author

2026-12-25 · [Roadmap 9](../docs/roadmaps/ROADMAP-09.md) · [List for the author](../experiments/R347/LIST.md) · [Polish version](../experiments/R347/LIST-PL.md) · [Evidence](EVIDENCE.md) · [Session 53](session-53.md)

Some points on the decision list waited for the author of STO because we had not tried to answer them. Four runs tried.

## What came out

| Question | Answer | Status | Evidence |
|---|---|---|---|
| Which form of the closure is meant if the universe bounces (Q1)? | Lambda = kappa⟨T⟩/4 in the global version, if the bounce term belongs to gravity, contains neither Lambda nor the matter scale, and matter loops give a small part of the Planck mass. Zero average curvature is then a different statement. No finite history with this bounce exists yet. | derivation under an assumed premise | E-304 · [R349](../experiments/R349/NOTES.md) |
| Which unit was meant (C5)? | In N10 two formulas use different units, so its number is wrong in any case: about 2 × 10⁻⁸, not 4 × 10⁻⁸. For N4 the record leaves two readings. We propose to keep the words and change the numbers. | read from the code, checked by a second worker | E-305 · [R350](../experiments/R350/NOTES.md) |
| Is there text for every choice? | Yes, as patches on top of the common and local patches of R347. C9 needs none, and the text for Q1 is in R349 and in no patch. Nothing is applied to STO. | tested on a reduced copy | E-305 · [R350](../experiments/R350/NOTES.md) |
| Can two or more postulates together fix a number? | No joint equation or inequality was found, in one way of writing the postulates and under listed premises. | argument under stated premises, not a theorem about STO | E-306 · [R351](../experiments/R351/NOTES.md) |
| Which measurement could test the mass model first? | Not thorium alone. Its sensitivity is not known well enough, not even its sign. Two optical clocks give the simplest test: if alpha is fixed, their ratio must not drift. This was already measured with two transitions of one ytterbium ion, and no drift was seen. | reading of published work and a derivation | E-307 · [R352](../experiments/R352/NOTES.md) |

## Added the same day · Roadmap 10

Does the global closure need a real end of time? **Yes, in the uniform models we checked.** With closed space and a size that never reaches zero, a history without a beginning or without an end has infinite 4-volume, and the global rule is then not defined. The one exception found is time closed into a circle, where everything repeats exactly. That a finite history is needed was already said by Kaloper and Padilla. This run adds explicit premises, some counterexamples and the case of a circle. E-308 · [R353](../experiments/R353/NOTES.md)

For the author: "core" commits STO to a beginning and an end of the universe. "Addition" does not, but then STO does not predict the energy of empty space.

## What it means for STO

- **One new error (A26).** STO says that a thorium clock is about ten thousand times more sensitive than an atomic clock. It quoted its source correctly, but an input of that source has been revised since. The size and sign are not established.
- The two questions that only the author could answer from memory now have proposals.
- Any clock test is a test of a known model that STO uses. It is not a test of something only STO says.
- The global closure has a further cost. In a closed universe that recollapses, where every singularity becomes a bounce and each cycle has the same matter, the history repeats without end. The global rule is then not defined. STO already names the repeating case as open.

## What failed or was corrected

- R349 first said that the difference between the two forms never shrinks. This is true only for one kind of matter.
- R351 first gave a flat no from a program that could not have found a yes. The program was changed, and the claim now rests on an argument by hand.
- One step of that argument was wrong as well. A third review found it.
- R352 first searched the wrong paper for the source of STO's number.
- A test copy of STO filled the temporary disk for a few minutes. The affected checks were run again.
- Our own advice on C3 was too wide. It said that the rule is applied only to ratios of masses. It is applied only to two ratios of mass scales, v/M_Pl and Lambda_QCD/M_Pl. The Yukawa couplings are ratios of masses too, and they are held fixed.

## Limits

Reviews were done by separate workers inside this project, not by peers. The corrected texts of R349, R350, R352 and R353 were read once more, which led to three small fixes. The last corrections in R351 were not read again. The bounce of STO has no covariant action here. The search for thorium papers was short.

~~~sh
for n in 349 350 351 352 353; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The author of STO answers the [list](../experiments/R347/LIST.md).
