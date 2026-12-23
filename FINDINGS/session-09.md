# Session 09 · Calibration, closed systems and physical observables

[Paired event paper P094](../papers/P094/paper.pdf) · [Closed balances P095](../papers/P095/paper.pdf) · [Literature](session-09-sources.md) · [Local graph](../integrations/feedback/session-09.seed-g.json)

The starting branch was research/session-08 at 0fcf5b3, containing R145 under plan d4bed60. [Full baseline](../experiments/R146/audit/baseline.txt) and [independent algebra](../experiments/R146/audit/R145.md) close the historical checkout gap. The prior findings remain preliminary inputs. All cases here are analytical development controls.

## The shortest decisive comparison

Take one rest reference and two moving events in a state. At each event measure a raw momentum dial x, an independent work display X and a stable affine reading of the inverse root factor. R145 gives the line X/loss = A(1+dX). Use a common raw momentum gain, a positive root shell and a zero-preserving fractional-linear work map with positive inverse denominator through L. Then for 0<a<b≤L,

$$
\frac{x_b^2}{x_a^2}=\frac ba\frac{2+(d-t)b}{2+(d-t)a}\left(\frac{1-ta}{1-tb}\right)^2.
$$

This ratio is strictly increasing on −d<t<1/L even for an admissible nonpositive d. If consistent it fixes t and then the product of gains. One moving row in the other state fixes the second scaled inertia. A second datum in that state is needed to recover its detector constants.

Without rest, the following ordered pairs of triples (X in J, x², Y) allow exactly two fits through 4 J.

| State | Near | Far |
|---|---|---|
| 1 | (1,5,1) | (4,32,0) |
| 2 | (1,8,1) | (2,18,0) |

Both dials and both detectors agree in the recorded events. Yet t=0 and t=1/16 per J give transfer slopes 3/2 and 30/7 for a displayed retained gap of 1 J. State 1 predicts rest readings 2 and 535/372. A reading of 3 rejects both. An independently true Q without a display calibration leaves a scale ambiguity. The full image includes singular designs and is specified in R146.

## Five results and independent challenges

| Evidence | Decision | Scope |
|---|---|---|
| E-086 [R146](../experiments/R146/proof.md) | Common row consistency recovers distortion without two preliminary shape fits. | One continuous energy scale remains. Reversal and repetition cannot replace a distinct setting. |
| E-087 [R147](../experiments/R147/proof.md) | Two-frame closure on ordinary complementary endpoints requires every tested offset increment to vanish. | A→B and A+B→C still allow s(1,1,2). An absolute anchor is separate information. |
| E-088 [R148](../experiments/R148/proof.md) | A conservative bias hides an open-path energy difference of −nκ/16 despite zero loop work. | Constant bias cancels in a midpoint second difference. General gradients need independent references. |
| E-089 [R149](../experiments/R149/proof.md) | Rotating the initial field axis from $e_x$ to $e_z$ preserves mean scalar pressure and zero wall traction before arrival. The initial integrated $zz$ momentum flux rises by the field energy [$U=\epsilon_0 A$ in J](../experiments/R202/F02.md). | Spatial means only, short times before arrival at the wall, initial orientation unknown. R145's own tensor fails the electromagnetic trace test. |
| E-090 [R150](../experiments/R150/proof.md) | At fixed momentum the finite root beat decreases strictly. A shared tangent gives a plateau once both levels have crossed. | Requires coherent overlap, common contact, nonzero positive coupling, controlled lab reference and unwrapped phase. No finite data exclude a later departure. |

## Next graph

~~~mermaid
flowchart TD
 A["P094/F02 · reference errors"] --> B["P094/F05 · state-dependent contact"]
 C["P095/F01 · swap reservoirs"] --> E["P095/F05 · bound boost defects"]
 D["P095/F04 · pointwise pressure"] --> E
 B -->|audit shell premise| E
~~~

[Next five](../docs/NEXT-FIVE.md) · [Incoming queue](../docs/session-08-priorities.json) · [Evidence and plan links](EVIDENCE.md). Exact checks cover selected expressions. Independent AI cross-review is documented in each run, with no external peer review or experimental confirmation.
