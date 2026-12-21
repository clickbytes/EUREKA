# Session 11 · First analytical batch

[Five derivations](../experiments/R156/proof.md) · [Frozen protocol](../experiments/R156/PLAN.md) · [Run and review](../experiments/R156/RUN-001.md)

At the P096 work tolerance of .001 J the common bound on three independent detector errors must be strictly below .01002979887568 in normalized units (rounded). The earlier rest-only margin was .03337591945. One shared additive offset cancels. Improving the near reading by the same absolute amount as the far reading buys more separation. A partially shared drift is the next question.

~~~mermaid
graph LR
 P096_F04 --> R156A[Three response errors] --> D[Correlated drift]
 P094_F05 --> R156B[Tail slope] --> T[Threshold certification]
 P095_F01 --> R156C[Cell differences] --> N[Noisy anchors]
 P095_F04 --> R156D[Weighted stress] --> W[Optimal weight]
 P095_F05 --> R156E[Complete defect projection] --> B[Two boosts]
~~~

These are conditional notes. The [paper atlas](../atlas/README.md) contains the parent formulas. The [next board](../docs/NEXT-FIVE.md) extends each arm.
