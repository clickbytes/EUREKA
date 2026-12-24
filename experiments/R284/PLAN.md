# R284 · What forces the frequency of a junction of two superconductors?

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Candidates](../../reconstruction/CANDIDATES.md). Reserved: case FR60, paper P173, evidence E-239.

**Question.** Two superconductors at a voltage difference V exchange a current that oscillates with frequency 2eV/h. Which premises force this ratio, and does it test one constant for all systems?

**Forbidden inputs.** The Josephson relations and the value 2e as unexamined premises.

1. F01 · **Frequency.** Derive the rate of the phase difference from a complex condensate field, gauge symmetry and the energy per transferred charge. State what is meant by voltage (electrochemical potential difference).
2. F02 · **Exactness.** Decide which corrections are possible: shape of the current–phase relation, material, temperature, geometry. Prove what gauge symmetry protects and give a countermodel for each premise.
3. F03 · **Charge two.** Say what fixes the charge of the condensate field here and which premise supplies it. Compare with the flux step of FR31 and the Hall step of FR32.
4. F04 · **One constant.** The product of the Josephson constant and the Hall resistance, and the comparison with the constant of light steps (FR47): derive which premises make all of them give one h and one e. State what a disagreement would refute.
5. F05 · **Answer.** Premise matrix, price with the ledger at commit 1394edc, and one experiment with a value from an opened source.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A premise of an earlier case counts as removed only if every replacing premise is in the list, the derivation covers the case that uses it, and no loop arises. A new premise must be counted.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives the targets from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

The run closes with a case page that answers five questions: historical premises, removable premises, what STO supplies, other consistent results, and the experiment that separates them.

Replay `.venv/bin/python experiments/R284/check.py`.
