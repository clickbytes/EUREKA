# R285 · What forces the relations between work and free energy?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR61, paper P174, evidence E-240.

**Question.** For a system that starts in a thermal state the average of exp(-W/kT) over repeated processes equals exp(-ΔF/kT), however fast the process. Which premises force this, and do the thermal and mechanical premises of the list fit together?

**Forbidden inputs.** The relations of Jarzynski and Crooks and the second law as unexamined premises.

1. F01 · **Equality.** Derive the equality for a closed quantum system with an energy measurement at the start and at the end, and for a classical system. List every premise.
2. F02 · **Both directions.** Derive the ratio of the work distributions of a process and its reverse. State which form of reversal is needed.
3. F03 · **Second law.** Obtain the average statement and say what it adds to FR11 and FR49 and what it does not: one state, one temperature, average only.
4. F04 · **Failure.** Give a countermodel for each premise: a start that is not thermal, a lossy evolution that does not keep the identity state, free expansion into states of zero starting weight, coherence between energies.
5. F05 · **Answer.** Premise matrix, price with the ledger at commit 1394edc, a coherence check with FR18, FR42 and FR49, and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R285/check.py`.
