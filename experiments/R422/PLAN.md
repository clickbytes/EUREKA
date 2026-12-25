# R422 · Is everything ready to change STO?

2026-12-25. Protocol. Reserved evidence: E-377. Inputs: patches of [R347](../R347/LIST.md), [R349](../R349/NOTES.md), [R350](../R350/NOTES.md), [R352](../R352/NOTES.md). STO `27f8d868`, read only.

**Not blind.** A rehearsal had already been run when this file was written: the patches applied and the tests gave one failure before and after. Targets 3 to 5 were not complete.

1. F01 · Apply common, local, c5, choices and a26 in this order to a copy; repeat with global and with no closure choice.
2. F02 · Run every STO test file before and after, with the files that earlier runs left out.
3. F03 · Search for accepted decisions that no patch carries out, and for old numbers that remain.
4. F04 · Write one supplementary patch for the gaps, apply it last and repeat F02.
5. F05 · Check the letter and P186 against the current list and against published answers.

**Fails if** a patch does not apply, a test fails that passed before, or a decision on the list has no text. Nothing is applied to STO itself.
