# Session 55 · Ready to change STO

2026-12-25 · [Work plan in Polish](../experiments/R422/PLAN-PL.md) · [Evidence](EVIDENCE.md) · [Session 54](session-54.md)

| Question | Answer | Status | Evidence |
|---|---|---|---|
| Can an isolated finite device keep a count although its material has zero trace? | Yes, in a model. But the device as a whole cannot have zero trace: the wall carries it, and it adds up to the rest energy. | conditional derivation; the no-go is a known type of argument | E-376 · [R421](../experiments/R421/NOTES.md) |
| Are the corrections for STO ready to apply? | They were not. Now there is one tested patch for each answer on the closure. | tested on copies, reviewed once | E-377 · [R422](../experiments/R422/NOTES.md) |

**What it means for STO.** E6 stands. The sentence of O2 about places where T = 0 needs a decision: limit it to whole isolated devices, or call it a definition. This is a new question for the author and is in no patch.

**What failed.** The older patches fitted together only for the answer "local". The correction on the thorium clock had missed a sentence and a figure. Letter 2 asked a question that has a partial answer in print; [letter 3](../experiments/R422/letter-3.md) replaces it. Our first reading of O2 was too kind and was rejected in review.

~~~sh
for n in 421 422; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The author answers the [list](../experiments/R347/LIST-PL.md).
