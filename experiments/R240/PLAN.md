# R240 · FR25 · What forces the Bell bounds 2 and 2√2?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P129, evidence E-195.

**Question.** Which premises give the bound of local models, which give the quantum bound, and what else is consistent?

**Forbidden inputs.** Quantum mechanics as a premise for the bound 2. The bound 2√2 as an input anywhere.

1. F01 · **Local bound.** Derive the bound 2 for two parties with two settings and two outcomes. List every premise, including the freedom of the settings, and drop them one at a time.
2. F02 · **Quantum bound.** Derive 2√2 from operators on a Hilbert space. State whether tensor products, commutation or finite dimension are used.
3. F03 · **Beyond.** Show that no signalling alone allows the value 4, with an explicit table.
4. F04 · **Selection.** Test which additional information principles give 2√2 or only part of the quantum set. State imported theorems with exact premises.
5. F05 · **Verdict.** Relate the premises to FR05 and FR15. Decide what a measured value above 2 excludes and what it does not. Give the premise matrix and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R240/check.py`.
