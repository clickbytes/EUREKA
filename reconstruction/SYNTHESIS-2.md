# Second synthesis · What do the 36 cases need together?

**Short answer.** We took 36 known laws of physics apart, one at a time, into the assumptions (**premises**) that each needs. One such study of one law is a **case**. The shared list of premises that the cases use has **219** entries. Some premises of one case follow from premises of other cases (a **derivation**). After the derivations that we accept, **182** remain. This number depends on how the premises are worded and on which 36 laws were chosen. It is **not** the number of laws of nature, and not the smallest number of assumptions that physics needs.

**What the 182 are.** We sort each premise into one of four classes. A **law** says how nature behaves (68 entries). A **symmetry** says that the laws stay the same under a change, such as a shift in time or a turn (13 entries). A **domain** clause says which system, state or approximation is meant (84 entries). A **definition** fixes words or the choice of description (17 entries). So 81 entries are ones that we class as laws or symmetries. The alternative ways of classing and accepting that we examined give **70 to 106**; we did not examine all reasonable ones, and a few others we know of would give 67 to 109 ([count](../experiments/R257/F02.md)). Many of the 81 are about particular materials or models.

**Compared with the first synthesis**, which read eleven cases and found 26 laws and symmetries, the same eleven cases now give 31, because five premises that they already used have since been written into the list.

The 81 are not shown to be independent or all needed. They are not one consistent theory: the premises behind a limit on correlations between distant measurements (the Bell bound 2) contradict the quantum premises, and one premise assumes a limiting speed while another, for slow motion, assumes none. Read as exact statements, the list therefore has no common model. We did not check that the premises are consistent within each case. Many derivations are **conditional**: they hold only if some further requirement does.

[Run](../experiments/R257/RUN-001.md) · [plan](../experiments/R257/PLAN.md) · [paper P146](../papers/P146/paper.pdf) · [first synthesis](SYNTHESIS.md) · [internal review](../experiments/R257/review.md). Result: CONDITIONAL, corrected after that review by a separate worker (not peer review). Earlier versions of this page said 172 and 75, then 180 and 80. The ingredients are known physics.

**Correction, 24 December 2026.** The counts on this page are one too low. The case on redshift (FR10) uses the premise that light is massless, and the derivation that removed it assumes that no other field is present, which does not hold there. Under the rule used by [R272](../experiments/R272/F01.md) (see the [third synthesis](SYNTHESIS-3.md)) the 36 cases give **183** premises and **82** laws and symmetries, not 182 and 81. A related clause on the momentum step is not counted in either figure; counting it would give 184 and 83. The other numbers below, the range included, have not been recomputed, and the text and paper P146 are left as written.

## The counts

The counts refer to the list at commit a83195a, kept as [ledger-snapshot.json](../experiments/R257/ledger-snapshot.json). The case labels FR01 to FR36 link from the [results page](README.md).

| class | used | after derivations |
|---|---|---|
| law | 91 | 68 |
| symmetry | 21 | 13 |
| domain | 86 | 84 |
| definition | 21 | 17 |
| all | 219 | 182 |

## What one case supplies to another

These are examples among the 37 derivations. Each holds only with the conditions of the supplying case ([details](../experiments/R257/F01.md)).

| assumed in some case | supplied by | main condition |
|---|---|---|
| conservation of energy and momentum | one mathematical rule of motion (an **action**) for the whole process (FR12) | incoming and outgoing bodies are free and all listed |
| at most two electrons in one state of motion | the link between spin and particle exchange (FR21) | free electrons |
| charges come in equal steps | consistency of the known particle types (FR23) | step of one third of the electron charge |
| pressure adds to gravity; Einstein's equation in empty space; one constant of gravity | Einstein's equation of gravity (FR09) | the premises of that equation |
| the electron's energy at high speed | the motion of a free body (FR01) and the wave rules (FR05) | the electron is described by that wave |

## What does not go through

- **Three dimensions of space** stays assumed. It would follow from stable atoms and attracting gravity (FR16), but only with a choice of how two laws look in other dimensions, which the list does not contain.
- **Preservation of the count of states** in a motion stays assumed. It follows from an action for classical systems, not for the quantum engines of two cases, unless rules stated for a free wave are carried over to them.
- **Thermal states** (the standard probabilities at a temperature) stay assumed in each case that uses them. Deriving them needs a new, larger surrounding system for every use.
- The inverse-square force of gravity, removed by the first synthesis, stays: the largest mass of a white dwarf star uses it where gravity is strong.
- The rule for quantum probabilities stays. Another case gives it only with an assumption about what counts as a measurement that the list does not contain.
- Local production of entropy (disorder) does not follow from its overall rise.

## Where the assumptions cluster

We grouped the cases into quantum, heat, gravity and spacetime, fields, and materials. By the list's own entries each of the five groups has some case that assumes three dimensions of space. After the derivations each group has some case using each of four assumptions (not every case uses them): an action, completeness of the system, the sameness of all places and times, and three dimensions. Four cases share nothing with the rest even after the derivations: which laws have an action, critical exponents at phase transitions, and the two on quantum probabilities. Two more, friction and the third law of thermodynamics, join the others only through a shared definition of entropy ([clusters](../experiments/R257/F04.md)). The premises that carry most cases are the action, the symmetries of space and time and of moving observers ([load](../experiments/R257/F03.md)). That is a property of this list, not of nature.

## Next

The leading open question is whether the vibrations of a field obey the same quantum rules as a particle. It might remove between none and four premises, and it is not clear that the premises already listed suffice ([ranking](../experiments/R257/F05.md)). A further law about a particular material or flow would mostly lengthen the list.
