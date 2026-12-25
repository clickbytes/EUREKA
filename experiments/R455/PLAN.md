# R455 · Methanol and Oklo rows in STO's proofs

E-410 · 2026-12-25 · Not blind. Follows [session 61](../../FINDINGS/session-61.md). One Sonnet worker; the coordinator judges.

**Question.** Can the two rows named in STO pull request 122 be computed and tested in STO's own style?

**Test.** Add the two conversions to the proposed branch with tests; run STO's suite and document build in the local CI. Nothing is merged.

**Fails if.** The conversion needs an input that STO's proofs do not hold and cannot cite.

**Stage.** No new physics claim. No novelty claim. STO is read only.
