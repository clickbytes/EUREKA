# R480 · Notes on N4, N10 and N12 in STO

E-435 · 2026-12-25 · Not blind. Follows [session 67](../../FINDINGS/session-67.md). The owner approved merging STO pull request 122 and opening a second one; merging the second is the owner's decision.

**Question.** Can the reviewed notes of R475 enter STO, with the solar-source number computed and tested in its own proofs?

**Test.** Add the notes on a branch, compute the exclusion in STO's proofs with tests, run its suite in the local CI, open a pull request. Not merged.

**Fails if.** The number cannot be computed from inputs STO can cite.

**Stage.** No new physics claim. No novelty claim.
