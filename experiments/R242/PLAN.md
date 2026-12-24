# R242 · FR19 · What forces the Carnot bound?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidate queue](../../reconstruction/CANDIDATES.md). Reserved: paper P131, evidence E-197.

**Question.** The efficiency bound η≤1−T_c/T_h is older than statistical mechanics. Which premises give it, and which are shared with FR11 and FR18?

**Forbidden inputs.** Entropy increase, the Carnot bound, thermodynamic temperature as unexamined premises.

1. F01 · **Classical route.** From the impossibility of a cycle that only moves heat from cold to hot derive a universal temperature function. List the premises, including the existence of reversible engines.
2. F02 · **Statistical route.** From measure-preserving evolution and two canonical baths derive the inequality for a cycle, for any size of the working system.
3. F03 · **Correlations.** Show exactly how initial correlations between baths and engine change the balance.
4. F04 · **Exits.** Treat squeezed or non-canonical baths, negative temperatures, and long-range forces. Say which premise fails and what the bound becomes.
5. F05 · **Matrix.** Decide which premises come from FR11 and FR18, and whether the second law here adds an independent one. Give one experiment.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R242/check.py`.
