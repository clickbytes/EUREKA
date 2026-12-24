# R260 · FR39 · What forces waves that cost no energy at long wavelength?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P149, evidence E-215.

**Question.** Sound in crystals, spin waves and pions are linked to a broken symmetry. Which premises force such modes, and how many are there?

**Forbidden inputs.** Goldstone’s theorem, a count of modes.

1. F01 · **Classical core.** For a potential with a continuous symmetry derive the flat directions. State what turns a flat direction into a wave whose frequency goes to zero.
2. F02 · **Quantum statement.** State exact premises for the theorem without relativity and with it, and prove a finite-range lattice case or cite the opened source.
3. F03 · **Count.** Decide when the number of modes equals the number of broken generators. Use the ferromagnet and the antiferromagnet as models.
4. F04 · **Exits.** Long-range forces, a gauge field, few dimensions and an explicitly broken symmetry. Name the premise each one drops.
5. F05 · **Matrix.** Relate the premises to FR12, FR24 and FR36. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R260/check.py`.
