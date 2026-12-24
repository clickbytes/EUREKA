# R232 · FR12 · Do symmetries alone force conservation laws?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P121, evidence E-187.

**Question.** FR01, FR04, FR07 and FR08 all assume conservation of energy or momentum. Can that premise be replaced by symmetry?

**Forbidden inputs.** Conservation of energy or momentum, Noether's theorem as an unexamined citation.

1. F01 · **Symmetry without conservation.** Give a law of motion that is invariant under time and space translations and rotations but conserves no energy or momentum. State which premise it lacks.
2. F02 · **With an action.** Prove that translation symmetry of an action gives conserved energy and momentum, with the exact assumptions: locality in time, order of derivatives, boundary terms, quasi-invariance.
3. F03 · **Without an action.** Decide whether pairwise equal and opposite forces, or conservation of the centre-of-mass motion, can be derived from Galilean or Lorentz symmetry plus locality alone.
4. F04 · **Converse.** Decide when a conserved quantity implies a symmetry. Give an example of a conserved quantity with no point symmetry and of one equation with two inequivalent actions and different energies.
5. F05 · **Effect on the ledger.** State whether CON follows from ACT and homogeneity in each case FR01, FR04, FR07 and FR08, and what changes in the joint count. Give the premise matrix and one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R232/check.py`.
