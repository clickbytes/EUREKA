# Session 27 · How many premises, and what the shared ones rest on

2026-12-24 · [Synthesis](../reconstruction/SYNTHESIS.md) · [Premise matrix](../reconstruction/README.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 26](session-26.md)

**How many laws are needed?** The question has no answer without a fixed list, because statements can be joined or split at will. In our list for eleven known results, 26 entries are laws or symmetries, or 23 to 35 with other conventions. They are not shown to be independent or minimal. Some case pages use further premises that the list did not hold. We know no single model of all 26.

| Case | Short answer | Evidence |
|---|---|---|
| [Synthesis](../reconstruction/SYNTHESIS.md) | 70 premises, 52 after derivations, 26 of them laws or symmetries. | E-186 · [P120](../papers/P120/paper.pdf) |
| [FR12 · Symmetry and conservation](../reconstruction/FR12.md) | Symmetry alone does not give conserved energy and momentum. One action for the whole process does, with free bodies before and after. | E-187 · [P121](../papers/P121/paper.pdf) |
| [FR13 · When laws have an action](../reconstruction/FR13.md) | Not every law of motion has an action in its own variables. The premise says something only after the variables and the allowed multipliers are fixed. | E-188 · [P122](../papers/P122/paper.pdf) |
| [FR14 · Schrödinger equation](../reconstruction/FR14.md) | Symmetry gives the free equation. It does not give ħ, linearity or the usual coupling to fields. | E-189 · [P123](../papers/P123/paper.pdf) |

## Corrections to earlier sessions

- FR09 and P117 said that gauge invariance or an action removes the second constant of the linear equations. An action for equivalent equations does not. P117 is now revision 2.
- FR01 left open whether space translation follows from time translation and boosts. It does for K>0 and at least two space dimensions.
- The ledger listed unlimited composition and one shared constant as needed. Both follow from other entries. Premises that case pages used without an entry have been added, so the live count is higher than in the synthesis.

## Withdrawn on review

- The synthesis first gave 24 laws and symmetries, with two removals that did not hold, and then a range that started at 21.
- FR12 first listed both translations as needed and used a separation example that did not separate the cases.
- FR14 first derived the usual coupling from a relation that is the forbidden commutator in another form.

Reviews were done by separate workers inside this project, twice per case. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 231 232 233 234; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** FR15 asks where the probability rule comes from. FR16 to FR18 ask about three dimensions, one shared metric and the Boltzmann distribution. Their plans are frozen in 3e6f570 and edccd8d.
