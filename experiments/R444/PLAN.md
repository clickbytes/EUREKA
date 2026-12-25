# R444 · STO's N5 and N6 against the published numbers

E-399 · 2026-12-25 · Not blind. Follows [session 59](../../FINDINGS/session-59.md). One Sonnet worker; the coordinator judges.

**Question.** Do STO's numbers and sentences on the clock bound (N5) and the thorium clock (N6), and the code that computes them, agree with the published inputs collected in R436 and with R440?

**Test.** Read STO main at 1e99ddb: docs/theory.md N5, N6, O6 table, docs/plan.md items on O6, proofs/core_numbers.py and its tests; recompute each number from the published inputs; list each disagreement with file and line.

**Fails if.** A number or sentence in STO is wrong. Then it goes to the owner's list as a correction.

**Stage.** No simulation. No novelty claim. STO is read only.
