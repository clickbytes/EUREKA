# R283 · Can heat spread with a finite speed?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR59, paper P172, evidence E-238.

**Question.** The heat law of Fourier (FR25, FR29) lets a disturbance arrive everywhere at once, which clashes with a finite invariant speed. Which premises force a relaxation term in the heat flow, a finite speed and, in clean crystals and superfluid helium, a wave of temperature?

**Forbidden inputs.** The relaxation equation, a finite front speed and second sound as unexamined premises.

1. F01 · **Relaxation law.** State the smallest premises under which the heat flow obeys $\tau\dot q+q=-\kappa\nabla T$. Find what replaces the premise that a flow answers at once (INS). Give a countermodel for each premise.
2. F02 · **Speed.** From the law and energy balance derive the equation for temperature, its front speed and the condition for a wave. State when the front is slower than the invariant speed and which premise is needed for this.
3. F03 · **Second law.** Decide whether the relaxation term is compatible with a positive local entropy production, with which entropy, and what fails with the entropy that depends on energy alone.
4. F04 · **Price.** With the ledger at commit 1394edc: can INS be weakened to a slow-variation clause in every case that uses it? Give the count. Check CAU and the finite speed for a loop.
5. F05 · **Answer.** Premise matrix, relation to FR25, FR28, FR29 and FR42, and one experiment that separates diffusion from a wave of temperature.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R283/check.py`.
