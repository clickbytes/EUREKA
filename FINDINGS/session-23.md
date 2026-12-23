# Session 23 · Which observations shared the same events?

2026-12-24 · [Three-page report](sto-v0.6.0/findings.pdf) · [Reader guide](sto-v0.6.0/README.md) · [Chapter 34](../atlas/sto.html#R214-F01) · [Review index](REVIEW.md) · [Evidence ledger](EVIDENCE.md)

## E-170 · Distinguishing two gated designs

[R214](../experiments/R214/RUN-001.md) starts with three recordings and their union. Suppose each window has positive exclusive counts, with either three separate pair overlaps or one part shared by all three. Every column obeys the same positive calibration line. A free gain acts on the entire column after integration. The readings give ratios x in the three windows and u in the union.

Let Mₖ sum the k largest entries of its argument. Then **1/Mₖ(1/x) < u < Mₖ(x)**, with k=2 for pairs and k=3 for a common part, is necessary and sufficient. In the sum of local counts each shared event occurs k times. Subtracting the union leaves strictly positive excess. Apply this argument in both channel orders. The [paper](../papers/P105/paper.pdf) constructs every interior case, including ties. Thus free gains make the pair range a subset of the common range.

At x=(1,1,1), u=5/2, only the common design works. On the nominal calibration line, the pair design first becomes possible strictly above log count half-width log(5/4)/4. See the [witness](../experiments/R214/witness.md), [uncertainty calculation](../experiments/R214/tolerance.md) and [independent audit](../experiments/R214/box-audit.txt). All 4,400 rational systems matched the reduced test. This finite check complements the proof. Neither design is possible with three uninterrupted intervals. The [schedules](../experiments/R214/geometry.md) need only one interruption.

## E-171 · What STO S4 can say about accumulated counts

[R215](../experiments/R215/RUN-001.md) reviews the five steps of [E-154](../experiments/R197/RUN-001.md). Its scoped review now reads CONDITIONAL. With fixed linear responses, common sampling, separable positive gains and two nonproportional response rows, a unit cross ratio implies equal weighted means of v/Λ. Hold Λ constant. A window with unit ratio and a window split equally between 1/2 and 3/2 have the same integrated ratio. Equality does not fix the instantaneous history. An unmatched sample or a single cell-specific gain can also produce a false signal.

The [proposed note](../docs/STO-S4-TRANSFER.md) and [standalone control](../experiments/R215/s4_windows.py) are available for the STO author. The comparison uses STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Upstream files and scientific claims are unchanged. Neither study includes new measurements.

## Corrections and reproduction

- [Incidence](../experiments/R214/incidence.md) distinguishes incomparable calibrated share domains from nested free-gain ratio domains. The [construction review](../experiments/R214/construction-review.md) records the withdrawn draft. Adjacent active slots must be merged when counting connected components. The zero-threshold example u=2 alone did not answer the planned u=5/2 test.
- The [initial symbolic check](../experiments/R215/structural-comparison.txt) compared syntax. Cancelling denominators on the positive branch resolved it. The identity was unchanged.

Run from the root with the pinned inputs. The optional independent audit uses Z3. [Full analytical output](../experiments/R214/verification.txt) · [Browser checks](sto-v0.6.0/atlas-checks.txt) · [Next protocol](../experiments/R216/PLAN.md).

~~~sh
.venv/bin/python experiments/R214/check.py
.venv/bin/python experiments/R214/box-audit.py
.venv/bin/python experiments/R197/check.py
.venv/bin/python experiments/R215/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
