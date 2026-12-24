# Session 37 · The premises with the most users

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Candidates](../reconstruction/CANDIDATES.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 36](session-36.md)

The fourth wave asks whether four of the most used premises can be derived. The third synthesis asks which premises can hold together. Each can be, under conditions. The conditions always add at least as many premises as they remove.

| Case | Short answer | Evidence |
|---|---|---|
| [FR51 · Homogeneous space](../reconstruction/FR51.md) | It follows from isotropy about every point, by symmetries of a connected space. Two centres are usually enough. | E-229 · [P163](../papers/P163/paper.pdf) |
| [FR52 · Stationary action](../reconstruction/FR52.md) | Linear quantum evolution supplies it in the slow limit, with conditions. For interacting fields it is open. | E-230 · [P164](../papers/P164/paper.pdf) |
| [FR54 · Lowest energy](../reconstruction/FR54.md) | A thermal state or a work limit forces it for a quantum system, almost by definition. Relativity does not. | E-232 · [P166](../papers/P166/paper.pdf) |
| [Third synthesis](../reconstruction/SYNTHESIS-3.md) | 103 laws and symmetries for 50 cases. They cannot all hold in one world. | E-227 · [P161](../papers/P161/paper.pdf) |
| [FR53 · Momentum conservation](../reconstruction/FR53.md) | It follows from energy conservation for every moving observer only if the energy of a body is known, or its form is restricted. | E-231 · [P165](../papers/P165/paper.pdf) |

## What this changes

- No entry leaves the list. Attempts in the third and fourth waves have now traded a premise for one or more others.
- The trades show what each premise contains. "Homogeneous" in several cases also carries flatness without saying so. "Energy and momentum are conserved" also carries one formula for all observers.

## The synthesis in short

- 278 premises are used in 50 cases, and 240 remain after derivations. 103 of them are laws or symmetries. Other readings give 79 to 130.
- At least 22 laws and symmetries hold in one small quantum system (shown). At least 84 hold in a world of separate systems (argued). These are lower bounds.
- The second synthesis was one too low: its 36 cases give 183 and 82.
- None of these is the smallest number of laws of nature, which is not known here.

## Open bookkeeping

The evidence of FR24 uses the boosts, but its ledger row does not list them. [R274 F04](../experiments/R274/F04.md) gives both counts.

## Withdrawn on review

- FR51 first used a wave speed that shows a direction at each point, and undercounted the price for FR06.
- FR52 first said that drag and one coupled law have no action at all. Drag in one direction has one, and the coupled law has a second-order one.
- FR54 first used an infinite lattice as a case without a thermal weight. Counted from the filled sea, it has one.
- The synthesis first claimed 34 independent entries. After two rounds 28 are argued.
- FR53 first counted the momentum half of the conservation law as removed in two cases.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 272 274 275 276 277; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The open verdicts (R273) and the fifth wave (FR55–FR58).
