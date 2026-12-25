# R350 · Ready text for every choice, and a proposal for C5

2026-12-24. Status: protocol, frozen before execution. Roadmap 9 in the [decision log](../../docs/roadmaps/DECISIONS.md). Reserved evidence: E-305.

**Why.** The errors and the closure have tested patches in [R347](../R347/LIST.md). The choices C1 to C11 have only recommendations. If the author accepts them, the text does not exist yet. C5 is offered as a question of memory, but the files and their history may show the answer.

1. F01 · **C5 from the record.** Read N4, N10, `docs/bridges.md`, the scripts that print these numbers and their Git history at the pinned commit. Which unit (the Planck mass or the reduced one, and which normalisation of the coupling) do the scripts use? Is the slip in the words or in the numbers? Say if the record does not settle it.
2. F02 · **Text.** For each of C1 to C4 and C6 to C11 write exact old and new sentences for the recommended answer, in the style of STO. For C6, C7, C8 and C10 the full list gives no recommendation; use the text of [LIST-PL.md](../R347/LIST-PL.md) and mark it so.
3. F03 · **Patch.** `choices.patch`, which applies after `common.patch` and `local.patch` on a reduced copy of the pinned commit, with each choice in its own hunk or listed when two share a line. `c5.patch` separately.
4. F04 · **Check.** Run the tests of STO that run on the reduced copy, before and after. Search for other places that contradict each new sentence.
5. F05 · **Honesty.** For each choice, the strongest reason against the recommendation in one sentence.

**Fails if** a new sentence contradicts a sentence of STO that stays, or a number is not traceable to an evidence ID. Nothing is applied to STO.


## Rules

The claim and hoped-for outcomes are known in advance, so this is a test and not a blind derivation. STO is read at its pinned commit and not edited. Exact or symbolic work only, no simulation. Numbers only from opened sources. No statement is called new without a described search. A target ends when it is proved, refuted by an explicit model, or blocked by a named missing premise. Failed attempts stay in the record. A separate worker reviews; a conclusion about STO needs two reviews.
