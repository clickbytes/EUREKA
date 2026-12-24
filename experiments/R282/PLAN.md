# R282 · Independence that a machine can check

2026-12-24. Status: protocol, frozen before execution. [Program](../../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Third synthesis](../../reconstruction/SYNTHESIS-3.md). Reserved: paper P171, evidence E-237.

**Question.** R272 found 22 laws and symmetries that hold together in one finite quantum system. Its claims of independence were arguments, and it names them as its weakest step. For this small group each claim can be a finite calculation. How many of the 22 are independent, and can the check be done exactly by a program?

**Input.** The premise list at commit 1394edc and the notes F03 and F04 of R272. No new physical law may be added.

1. F01 · **Exact statements.** Write each of the 22 entries as a precise statement about a finite system: states, evolution, operations, measurements and one bath. Say what the statement leaves out of the wording of the list. Drop or merge an entry only with a reason.
2. F02 · **One model.** Give one explicit finite model with rational or algebraic entries and check all statements in it exactly.
3. F03 · **Variants.** For as many entries as possible give an explicit variant in which this statement fails and all the others hold, checked by the program for every pair of variant and statement.
4. F04 · **Dependence.** Prove the statements that follow from others, inside the class of finite systems. Mark the rest UNRESOLVED. Give the size of the largest independent set found, as a lower bound, and the size of the smallest set found from which the group follows, as an upper bound, both for the statements of F01.
5. F05 · **Meaning.** Say what the two bounds do and do not say about the list of all cases. Compare with the claims of R272 for the same entries. Name one experiment that would break one of the statements.

## Rules

The parents and expected outcomes are visible, so this is a reconstruction and not a blind derivation. Upstream modules are read only. Tag every premise as STO, imported or new, and use the keys of `reconstruction/premises.json` where they fit. A premise is NEEDED only if a model breaks it and keeps all the other listed premises. It is REDUNDANT only with a proof. Otherwise it is UNRESOLVED. Exact derivations and symbolic checks only, no simulation. Quote measurements only from opened sources, with uncertainty.

A statement that no model could violate is not a premise and is removed from the count. A check must be able to fail: the program is run on at least one false claim of independence. Exact arithmetic only.

Stop a target when it is proved, refuted or blocked by a named missing premise. Record failed attempts. A separate worker derives F01 and F04 from this plan before reading the notes. Outcomes: PROVEN, CONDITIONAL, COUNTEREXAMPLE, UNRESOLVED.

Replay `.venv/bin/python experiments/R282/check.py`.
