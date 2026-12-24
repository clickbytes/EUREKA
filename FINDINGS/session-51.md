# Session 51 · Roadmap 5: STO fixes no number of its own, as far as we found

2026-12-24 · [Roadmap 5](../docs/roadmaps/ROADMAP-05.md) · [Note T04 to the author of STO](../docs/STO-T04-NUMBERS.md) · [Evidence](EVIDENCE.md) · [Session 50](session-50.md)

Do the postulates of STO, taken together, give a relation that none of its sources gives alone?

**Answer: none found in four pairs of postulates, for either form of the closure.** This was the expected answer. It is not a proof that no relation exists.

## What came out

| Result | Status | Evidence |
|---|---|---|
| Four pairs of postulates give no relation of STO's own. | argument with exact checks; no general proof | E-300 · [R345](../experiments/R345/NOTES.md) |
| The Higgs postulate, taken exactly at the Planck mass, does not fit the measured strong coupling for any top mass from 150 to 180 GeV. Weaker readings are off by about 2 standard deviations. | numerical control of published formulas, done twice; no new particles assumed | E-300 · [R345](../experiments/R345/NOTES.md) |
| Four extra premises that would make STO testable, each with a price. We recommend none as a postulate. | menu | E-300 · [T04](../docs/STO-T04-NUMBERS.md) |

## What failed or was corrected

- The first draft of the protocol was rejected. Its counting rule was not well defined, and STO's own text nearly answered its gate.
- The first version of the menu said that the Higgs postulate simply fails. A reviewer showed that this holds only for the exact reading.
- It also gave Shaposhnikov and Wetterich credit for a condition that they did not impose.

## Limits

Reviews were done by separate workers inside this project, not by peers. The running of the couplings uses two loops and no gravity. Triples of postulates got only a short attempt.

~~~sh
.venv/bin/python -B experiments/R345/check.py
.venv/bin/python -B experiments/R345/control_rg.py
.venv/bin/python tools/check.py --analytical --pins
~~~

## Roadmap 6: the disputed clock bound is settled inside this project

STO prints that the ratio of the Higgs value to the strong scale drifts by less than 8.4 × 10⁻¹⁷ per year. **Under STO's own premises the number is 1.04 × 10⁻¹⁶ per year**, a limit about 1.23 times weaker (E-301, [R346](../experiments/R346/NOTES.md)).

- STO's arithmetic is right. Its input is not suited to its premises: the published paper had already taken out two effects, one of alpha and one of the quark masses in the caesium nucleus, using separate measurements. STO holds alpha fixed and ties the quark masses to the same drift.
- Correction: earlier texts here said that a quark part was removed twice. That was wrong. These are two different quark effects.
- Two reviewers agree. A short search found no stronger published limit from a single pair of clocks. One paper of 2025 could not be opened.
- Other numbers in STO that use this bound (N6, N7, N12) change as well.

~~~sh
.venv/bin/python -B experiments/R346/check.py
~~~

**Next.** The [decisions](../experiments/R344/decisions.md) of the author of STO, and a reader from outside.
