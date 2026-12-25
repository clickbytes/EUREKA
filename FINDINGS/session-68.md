# Session 68 · The exclusion written into a proposal for STO

2026-12-25 · [Evidence](EVIDENCE.md) · [Session 67](session-67.md) · STO `main` 2fd8b9ec75b564a3c081f1747592bdf3994fca7c (pull request 122 merged with the owner's approval); proposed STO branch afe2c769dcda9e49a99046c3cad1c5e8c7ab669f, pull request 123, not merged

Four workers, one independent reviewer, one coordinator.

| Question | Answer | Evidence |
|---|---|---|
| Can STO compute the exclusion of N4 and N10 itself? | Yes. The limits are exceeded by 9 × 10⁴ to 1.4 × 10⁵; tests tie the notes to the code. | E-435 · [R480](../experiments/R480/NOTES.md) |
| Does it survive published compositions? | Yes, by more than 10⁴ if all binding terms scale together. Moving volume and surface terms apart weakens it, at worst tried to 2.5 × 10³ for Be–Ti. | E-436 · [R481](../experiments/R481/NOTES.md) |
| What follows from each choice of c? | A table for the owner. No measurement fixes c today. | E-437 · [R482](../experiments/R482/NOTES.md) · [in Polish](../experiments/R482/WARIANTY-PL.md) |
| Is the STO branch right? | Numbers yes. Six corrections were required and made. | E-438 · [R483](../experiments/R483/review.md) |
| What to ask a physicist one day? | Five questions, none sent. | E-439 · [list](../correspondence/QUESTIONS-FOR-LATER.md) |

**Correction found by the review.** The coordinator's sentence "a surface term about twice as large would cancel the Sun–Earth difference" was false as written; the volume term must be halved as well. Fixed before the pull request was opened.

**Limits.** No physicist has read any of this. GitHub Actions did not run on the branch (billing lock); the local CI did. The N12 numbers are not computed in STO. Merging pull request 123 is the owner's decision.
