# Session 06 · Which calibrations can we eliminate?

21 December 2026 · A01–A12 and one joint derivation. Each row answers one bounded question. These working papers have analytical controls. None has an empirical or priority verdict.

## A03 meets A05

A03 found that a detector loss ratio removes a stable affine calibration while an unknown momentum scale can imitate a shape change. A05 used ratios of momentum settings. In [P092](../papers/P092/paper.pdf) we change the record. Measure kinetic energy above rest independently at each reading. Even momentum ratios can now be dropped.

Assume one state, a root kinetic law, and a detector with stable offset and positive gain that responds to the inverse root factor. Write $M=m_i c^2$ in joules. Then

$$
K=\sqrt{M^2+(pc)^2}-M,\qquad Y(K)=A+S\frac{M}{M+K}.
$$

With a common rest reading define $L_K=Y(0)-Y(K)$. Two positive gaps $a<b$ and strictly decreasing readings give

$$
I=\frac{L_a}{L_b},\qquad \frac ab<I<1,\qquad M=\frac{ab(1-I)}{bI-a}.
$$

Every ratio in this interval works. A single positive gap permits any positive M by adjusting S and A. For additional gaps use

$$
\frac{K}{L_K}=\frac MS+\frac K S .
$$

Fit the first two points. Every further point must lie on that same line. For example, readings 13, 9 and 29/5 at 0, 2 and 6 J give M = 4 J and predict 4 at 12 J. A reading of 3 there would reject the joint assumptions. A common unknown energy scale carries through to M. Computing K from the target M would be circular.

An affine share $b_0+(1-b_0)D$ in the response merely changes the effective offset and gain for $0\le b_0<1$. Even infinitely many exact points cannot separate the share from that calibration. This comparison assumes a coupling. It establishes neither an absolute energy zero nor a physical clock law.

## Strong counterexample outside kinematics

[P088](../papers/P088/paper.pdf) compares two convex extensive energies. With conserved quantities $X=N_1+N_2$, $Y=N_3$, $n=X+Y$, their difference is $-\kappa XY/n$. Every pure reference agrees. All temperatures, pressures and derivatives along the reaction exchanging species 1 and 2 agree. At $X=Y$ the difference is $-\kappa n/4$. The missing information is how the energy varies between conserved compositions. A measurement changing the charge ratio probes that direction.

## Research ledger

| Study | Working paper | Protocol and run | Bounded conclusion |
|---|---|---|---|
| A01 · E-063 | [P080](../papers/P080/paper.pdf) | [plan](../experiments/R127/PLAN.md) · [R127](../experiments/R127/RUN-001.md) | Two count-changing balances can leave a free offset proportional to (1,1,1,2). Rank counts the remaining anchors. |
| A02 · E-064 | [P081](../papers/P081/paper.pdf) | [plan](../experiments/R128/PLAN.md) · [R128](../experiments/R128/RUN-001.md) | The speed comparison cancels a shared scale. Separate calibration gains can still imitate disagreement. |
| A03 · E-065 | [P082](../papers/P082/paper.pdf) | [plan](../experiments/R129/PLAN.md) · [R129](../experiments/R129/RUN-001.md) | Three distinct momentum magnitudes identify a root shape with calibrated momentum. An unknown horizontal scale aliases the shape. |
| A04 · E-066 | [P083](../papers/P083/paper.pdf) | [plan](../experiments/R130/PLAN.md) · [R130](../experiments/R130/RUN-001.md) | Clock differences must lie on a common nonnegative ray. In the generic case two independent anchors fix absolute shares. |
| A05 · E-067 | [P084](../papers/P084/paper.pdf) | [plan](../experiments/R131/PLAN.md) · [R131](../experiments/R131/RUN-001.md) | Matched gaps admit transfer coefficients 1 and 7/13 for the same record. An additional setting with known ratio resolves the ambiguity under shared gain. |
| A06 · E-068 | [P085](../papers/P085/paper.pdf) | [plan](../experiments/R132/PLAN.md) · [R132](../experiments/R132/RUN-001.md) | A pressure shell fixes a difference of squared masses. One density anchor at a nonflat gradient fixes the core under the stated shell equations. |
| A07 · E-069 | [P086](../papers/P086/paper.pdf) | [plan](../experiments/R133/PLAN.md) · [R133](../experiments/R133/RUN-001.md) | For known rest energy and calibrated nonzero boosts, six longitudinal momenta with independent direction dyads or full momentum vectors in three independent directions determine symmetric integrated stress. [Why six coplanar directions fail](../experiments/R201/F02.md). |
| A08 · E-070 | [P087](../papers/P087/paper.pdf) | [plan](../experiments/R134/PLAN.md) · [R134](../experiments/R134/RUN-001.md) | One line ratio mixes population and process response. A second tracer needs distinct endpoint ratios and shared weights. |
| A09 · E-071 | [P088](../papers/P088/paper.pdf) | [plan](../experiments/R135/PLAN.md) · [R135](../experiments/R135/RUN-001.md) | Extensivity allows a nonlinear homogeneous residual in conserved amounts even after fixing every pure reference. |
| A10 · E-072 | [P089](../papers/P089/paper.pdf) | [plan](../experiments/R136/PLAN.md) · [R136](../experiments/R136/RUN-001.md) | Minimizing over a hidden field leaves two free functions in the quartic lift. The negative portal is an assumption. |
| A11 · E-073 | [P090](../papers/P090/paper.pdf) | [plan](../experiments/R137/PLAN.md) · [R137](../experiments/R137/RUN-001.md) | Two ordered lines absorb affine calibration. A third gives a shape test while common evolution remains confounded with propagation. |
| A12 · E-074 | [P091](../papers/P091/paper.pdf) | [plan](../experiments/R138/PLAN.md) · [R138](../experiments/R138/RUN-001.md) | Across 1,024 subsets of ten leaves the local proof graph has three minimal supports and twenty minimal cuts. These depend on the graph. |
| A03 × A05 · E-075 | [P092](../papers/P092/paper.pdf) | [plan](../experiments/R139/PLAN.md) · [R139](../experiments/R139/RUN-001.md) | Two kinetic gaps and a rest reference remove momentum and detector gains under the stipulated response. A third gap tests the line. |

## Five starting points for the next round

~~~mermaid
flowchart TD
  A["P092 · Shared rest error"] --> U["Find sharp uncertainty intervals"]
  B["P084 · Two independent gains"] --> T["Recover a transfer coefficient across states"]
  C["P082 · Drifting detector"] --> D["Choose repeated references"]
  D --> U
  U --> T
  E["P088 · Composition curvature"] --> F["Bound hidden mixture energy"]
  G["P091 · Alternative calibration route"] --> H["Recompute minimal premise cuts"]
  T --> H
  F --> H
~~~

[Next five](../docs/NEXT-FIVE.md) gives proposed controls. No follow-up is frozen. The [local graph](../integrations/feedback/a01.seed-g.json) passed [schema and structural checks](../experiments/B06/RUN-001.md). No upstream semantic validation was run. See the [baseline](../experiments/B06/baseline.txt), [integrated replay](../experiments/B06/analytical.txt) and [atlas](../atlas/README.md). These are exact checks of selected identities. There was no simulation, empirical fit or systematic novelty review.
