# R347 · One set of corrections for STO, ready to apply

2026-12-24. Status: protocol, frozen before execution. Roadmap 7 in the [decision log](../../docs/roadmaps/DECISIONS.md). Reserved evidence: E-302.

**Why.** Corrections for STO are spread over T00 to T04, P186 and decisions.md. Some were corrected later. The author needs one list that can be accepted or rejected line by line.

1. F01 · **List.** Every open proposal, once, in its latest wording: file and line in STO at the pinned commit, old text, new text, reason in one plain sentence, evidence ID, and kind: error, clarification, or choice. Name every conflict between the notes and say which wording wins.
2. F02 · **Patch.** `common.patch` holds errors and clarifications that do not depend on a choice. `global.patch` and `local.patch` hold the two forms of the closure, each to be applied after `common.patch`. All are tested on a temporary copy of STO. The STO repository is not touched, and the patches are not applied to it.
3. F03 · **Effect.** Whether STO's own tests still pass on the patched copy, and which numbers N6 to N12 move after the clock bound changes, recomputed with STO's scripts on that copy.
4. F04 · **Open lead.** The paper JHEP11(2025)086 on the strong scale from clock comparisons: does it give a stronger bound than 1.04e-16 per year under STO's premises?
5. F05 · **Letter.** A letter of at most 200 words to go with P186, with one clear question. It is not sent. No personal data in it: placeholders only.

**Fails if** a patch does not apply cleanly to the pinned commit, or if a proposal in it goes beyond its evidence.

## Rules

The claim and hoped-for outcomes are known in advance, so this is a test and not a blind derivation. STO is read at its pinned commit and not edited. Exact or symbolic work only, no simulation. Numbers only from opened sources. No statement is called new without a described search. A target ends when it is proved, refuted by an explicit model, or blocked by a named missing premise. Failed attempts stay in the record. A separate worker reviews; a conclusion about STO needs two reviews.
