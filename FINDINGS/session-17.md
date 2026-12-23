# Session 17 · Did the temperature change and return?

2026-12-23 · [E-147](EVIDENCE.md) · [Atlas 21](../atlas/sto.html#R190-F01) · [Paper P099](../papers/P099/paper.pdf) · [Equation sheet](../papers/P099/final-equations.png)

Two readings of a thermometer agree. Three ideal clocks traveled with it. Could their accumulated phase show that the temperature changed between readings?

## Start with the graph

[Download the offline atlas](https://raw.githubusercontent.com/clickbytes/EUREKA/main/atlas/sto.html), open it locally and search for **R190/F05**. Keep the two endpoint temperatures equal. Set the excursion to 0.5 and switch the response of clock C.

| Normalized rates of A, B and C | Calibrated A/B | Calibrated C/B | What the exact ratios establish |
|---|---:|---:|---|
| 1, x, x² | 1 | 9/8 | The temperature varied. |
| 1, x, (1+x)/2 | 1 | 1 | A constant and the displayed varying history give the same three counts. |

Here x = θ/θ₀ is the dimensionless ratio of two temperatures measured in kelvin. The displayed profile is x = 1 + d sin(2πs), where s runs from 0 to 1 in proper time. Changing d from 0.5 to −0.5 reverses the order of heating and cooling. Neither reading changes. The curve is a chosen input to the example.

For the quadratic law the two normalized count ratios X,Y satisfy

$$
XY-1=\frac{\operatorname{Var}_{\tau}(x)}{\langle x\rangle_{\tau}^2}.
$$

That identity uses uniform proper-time moments and makes no sine-wave assumption. The affine law instead gives Y = (1+X)/2, leaving no independent second comparison.

## Follow the five derivations

| Step | What to check |
|---|---|
| [F01 · Endpoint rates](../atlas/sto.html#R190-F01) | Equal exponents and coupling to a single receiver energy can both leave the frequency ratio fixed. R189 supplied equilibrium endpoints only. |
| [F02 · Cycles](../atlas/sto.html#R190-F02) | The instantaneous ratio must be weighted by cycles of the reference. Whole revolutions, phase crossings and unwrapped phase increments can disagree. |
| [F03 · Histories](../experiments/R190/smooth.md) | Moving a quarter of the duration from the upper to the lower temperature changes each count with a nonzero power. Both endpoints and all ramps stay fixed. |
| [F04 · Sharp range](../atlas/sto.html#R190-F04) | Every interior ratio can be realized without a heating rate limit. For a nonzero exponent difference, reaching a band edge requires a matching constant profile. |
| [F05 · Third transition](../atlas/sto.html#R190-F05) | For distinct calibrated power exponents, the tangent inequality is strict on varying histories. A symmetric expression gives the same verdict after every reference change. |

All claims assume co-located reversible responses, a continuous profile on a finite positive band, the same proper-time window and ideal unwrapped phase increments. No actual transition sensitivities, measurement errors or thermalization dynamics were supplied. A wrong-sign gap contradicts those assumptions. Passing the sign test alone cannot validate a measurement or reconstruct the path.

## Record and replay

[Plan](../experiments/R190/PLAN.md) · [Source pins](../experiments/R190/sources.md) · [Proof and counterexamples](../experiments/R190/RUN-001.md) · [Review and corrections](../experiments/R190/review.md) · [Full verification](../experiments/R190/verification.txt)

~~~sh
.venv/bin/python experiments/R190/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

[R191](../experiments/R191/PLAN.md) asks how small a temperature span can reproduce a given variation under the quadratic law. The plan is ready for a separate session.
