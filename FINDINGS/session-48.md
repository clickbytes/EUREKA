# Session 48 · Roadmap 2: the closure is possible, but not testable today

2026-12-24 · [Roadmap 2](../docs/roadmaps/ROADMAP-02.md) · [Paper P185](../papers/P185/paper.pdf) · [Note T02 to the author of STO](../docs/STO-T02-CLOSURE.md) · [Evidence](EVIDENCE.md) · [Session 47](session-47.md)

One form of STO says that the cosmological constant is set by the average of matter over the whole history of the universe. We asked whether any history satisfies this and looks like ours today.

**Answer: yes, such a history can be built on purpose; we know no natural one. The closure limits nothing measurable today except whether space is closed.** The last point is shown for a simplified description of matter, not for every field.

## What came out

| Result | Status | Evidence |
|---|---|---|
| Such a universe grows to at least 0.5159 Ωm/\|Ωk\| times its present size. | proof; uniform space, one expansion and one collapse, no phantom matter (negative ρ + p). The number cannot be improved if today's expansion rate is not imposed | E-294 · [R339](../experiments/R339/NOTES.md) |
| It lives at least 0.912 Ωm/\|Ωk\|^(3/2) Hubble times. For curvature 0.0031, the largest that Planck data allow with constant dark energy, that is about 22,000 billion years (matter share 0.29). For 0.001 it is about 130,000 billion (matter share 0.315). | proof under the same premises; uncut or very deep cuts | E-294 · [R339](../experiments/R339/NOTES.md) |
| The simplest dark energy, a straight-line potential, cannot satisfy the closure, whatever its slope. | proof for uniform closed space, curvature up to 0.0031, dark energy close to constant since the universe was half its size. Ferreira and Avelino reported the conclusion first | E-290 · [R335](../experiments/R335/NOTES.md) |
| One explicit history satisfies the closure and matches today. | exact construction; the potential was read off from the history | E-291 · [R336](../experiments/R336/NOTES.md) |
| Without a cut at the end of time the closure needs exact tuning. With a cut, at least one family of potentials (with a flat floor) needs none, but the future then depends on where the cut is. | conditional | E-289, E-292 · [R334](../experiments/R334/NOTES.md), [R337](../experiments/R337/NOTES.md) |
| Matter that ends in black holes makes the closure harder, if it stops counting there. | conditional: the choice is open, nothing inside a black hole is assumed to add to the average, and near the final collapse there is no proof | E-293 · [R338](../experiments/R338/NOTES.md) |

Ωm is the share of matter today. |Ωk| says how strongly space is curved. The cut is the density at which the average stops, near the beginning and the end.

## What this means for STO

- The global form is possible and has no support from data.
- We recommend the local form as the base and the global form as an optional bet. The author decides.
- The one present test is one-sided. An open universe would refute the global form. A flat measurement decides nothing.

## Corrections and failed attempts

- R326 and part of R335 repeat a conclusion of Ferreira and Avelino (2015) that we did not know. It is now credited.
- The failure conditions contained two errors, found in review and corrected in a dated note. Gate K0 was already decided when it was written.
- The first history had a potential that does not fix the future. A second version repairs this, but its check is numerical only and it was not reviewed.
- The plan expected that the closure always needs fine tuning. With a cut that is not so.
- R325's limit of 2900 billion years stays true. The new limit is much stronger, because it also uses that matter has no negative ρ + p.

## Limits

Everything assumes a uniform universe through black holes and the final collapse. Six searches found no earlier limit of this form. That does not show novelty. Reviews were done by separate workers inside this project, not by peers.

~~~sh
for n in $(seq 333 340); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** [Roadmap 3](../docs/roadmaps/ROADMAP-03.md), three clocks. [Why](../docs/roadmaps/DECISIONS.md).
