# Session 56 · STO corrected on a branch

2026-12-25 · [Evidence](EVIDENCE.md) · [Session 55](session-55.md) · STO branch `research/eureka-corrections-2026-12-25`, commit 0d916c3ca3f66aac8c720b1e1f987b78e4ff3c77

Five workers, five reviewers, one coordinator. The owner delegated the scientific choices and asked not to send the letter.

| Question | Answer | Evidence |
|---|---|---|
| What can the postulate on time (O2) safely say? | It holds for isolated bodies of bounded size. It says nothing about a single place with T = 0. | E-378 · [R423](../experiments/R423/NOTES.md) |
| Does the finite clock of R421 fall apart by itself? | Not exponentially, in linear theory. Its inner oscillators can still bunch up slowly. | E-379 · [R424](../experiments/R424/NOTES.md) |
| Does anything fix how fast a clock ticks for a given trace? | Nothing found in STO. Quantum theory gives an upper limit, largely known since 1998 to 2005. | E-380 · [R425](../experiments/R425/NOTES.md) |
| Does our copy being the only hot one spoil the protected drifting field? | No obstacle found. The model has two assumptions put in by hand and a free-fall margin of only 1.4 to 1.6. | E-381 · [R426](../experiments/R426/NOTES.md) |
| Is the corrected STO text consistent? | After two readings and the fixes, no known contradiction remains. | E-382 · [R427](../experiments/R427/NOTES.md) |

**Limits.** All results are conditional and were checked only inside the project. STO `main` is unchanged. GitHub did not run STO's tests, because the account is locked for billing; they passed locally on a copy.

~~~sh
for n in 423 424 425 426 427; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The owner decides whether the STO branch goes to `main`.
