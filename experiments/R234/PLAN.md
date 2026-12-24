# R234 · FR14 · What forces the Schrödinger equation?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P123, evidence E-189.

**Question.** Do linearity, conservation of probability and symmetry force iħ∂ψ/∂t=Hψ, and which H?

**Forbidden inputs.** The Schrödinger equation, [x,p]=iħ, a Hamiltonian taken from quantum mechanics.

1. F01 · **Time evolution.** From a continuous one-parameter family of norm-preserving linear maps obtain i∂ψ/∂t=Gψ. State the exact theorem and what each premise does.
2. F02 · **Free particle.** With translations, rotations and the K=0 boosts acting up to a phase, find G. Show where one mass parameter enters and why ψ must be complex.
3. F03 · **K>0.** Repeat for K>0 with positive frequency. State what is lost: locality of G, a positive density.
4. F04 · **Interactions.** Decide which potentials local gauge covariance and boosts allow. Show what remains free.
5. F05 · **Linearity.** Treat linearity as a premise. Give a nonlinear norm-preserving alternative with the same symmetries, state its cost and an experiment, and give the premise matrix.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R234/check.py`.
