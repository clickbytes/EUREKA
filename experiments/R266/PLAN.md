# R266 · FR45 · What forces closed orbits?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P155, evidence E-221.

**Question.** Planets on bound orbits return to the same path in the simplest theory. Which premises give closed orbits and Kepler’s three laws?

**Forbidden inputs.** Kepler’s laws, Bertrand’s theorem.

1. F01 · **Three laws.** Assign each of Kepler’s laws to the premises it needs. Decide which one holds for every central force.
2. F02 · **Closed orbits.** Prove that all bounded orbits close only for two central force laws, and state the exact class.
3. F03 · **Extra constant.** Derive the additional conserved vector for the inverse-square force. Decide whether closure needs it.
4. F04 · **Exits.** Velocity-dependent forces, curved space, other dimensions and forces outside the class. Derive the slow turning of an orbit for a small change of the law.
5. F05 · **Matrix.** Relate the premises to FR08, FR12 and FR16. List the consistent alternatives, and give one experiment with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R266/check.py`.
