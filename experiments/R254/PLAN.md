# R254 · FR34 · What forces a largest mass for white dwarfs?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P143, evidence E-209.

**Question.** Cold stars held up by electrons have a largest mass near 1.4 suns. Which premises give a largest mass, and which give its value?

**Forbidden inputs.** The Chandrasekhar mass, the polytrope tables as unexamined input.

1. F01 · **Scaling.** From exclusion, Einstein relativity for the electrons and Newtonian gravity derive that a largest mass exists. State every premise.
2. F02 · **Number.** Derive the exact constant from the equation of balance. Separate the dimensionless number, the constants and the composition.
3. F03 · **Removal.** Drop one premise at a time: relativity of the electrons, exclusion, three dimensions, attraction by mass density only. State what happens to the limit.
4. F04 · **Corrections.** Decide the sign of the changes from general relativity, electric forces, electron capture, temperature and rotation. Which of them can remove the limit?
5. F05 · **Matrix.** Relate the premises to FR08, FR16, FR21 and FR22, and give one observation with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R254/check.py`.
