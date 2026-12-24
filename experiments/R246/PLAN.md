# R246 · FR26 · What forces the entropy of a horizon?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P135, evidence E-201.

**Question.** S=A/4 in Planck units combines gravity, quantum theory and thermodynamics. Which premises give the area law, and which give the factor?

**Forbidden inputs.** The entropy formula, the temperature formula, the laws of black hole mechanics as premises.

1. F01 · **Temperature.** Derive the periodicity in imaginary time of a static horizon and the temperature that it defines. State the premises on the state of the field.
2. F02 · **Entropy from the first law.** From the temperature and the mass of the simplest black hole integrate the entropy. State what fixes the constant.
3. F03 · **Area law.** Decide whether proportionality to the area needs Einstein's equations. Give a theory with another function and its entropy.
4. F04 · **Reverse.** State the premises under which the area law for local horizons gives the field equations, and what that adds to FR09.
5. F05 · **Matrix.** Decide what counts the states, relate the result to FR11 and FR18, and give one observation with its limits.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R246/check.py`.
