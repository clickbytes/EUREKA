# Session 10 · When does a measurement decide?

[Paper P096](../papers/P096/paper.pdf) · [Final equations](../papers/P096/final-equations.png) · [Inputs and literature](session-10-sources.md) · [Evidence](EVIDENCE.md) · [Next five](../docs/NEXT-FIVE.md)

## Read this record

In one lab use exact dial squares (5,32,8,18), exact moving responses (1,0,1,0) and independent work displays (1,4,1,2) J with errors at most w, clipped to 4 J. One shared rest reading has error at most ε in detector 1. For $0\le w<w_*\simeq0.00101534918$ J, solve the two-pair cubic at $D=(1+w,4-w,1-w,2+w)$, ordering its admissible roots by increasing t. Uniform separation is equivalent to

$$2\varepsilon<R_1(D,t_-)-R_1(D,t_+).$$

At w=.001 J the complete simple-branch rest intervals before adding error are approximately [1.697214,2.178146] and [1.370713,1.630462]. Test membership of the observed value in each expanded interval. Zero matches reject the model, one selects the branch, two leave ambiguity. Use exact endpoints from R151 near ties. At .033 the expanded bands are disjoint. At .034 the same record 1.66383792276 works on both branches even at the same D. Changing just the last work would suggest a much larger 0.230449 tolerance. At the fold there is one double root. Slightly beyond it different latent works can mimic even an exact reference.

Nominal net 1 J gives transfer slopes 3/2 and 30/7. A true independently supplied gap leaves the display gain r free. At w=.0001 J, native reference errors .30 each, a third state-1 event at dial square 12 displaying 2 J eliminates the upper fit by work alone. Neither rest channel guarantees that separation. This result is conditional on the specified record.

## Evidence map

| ID | Adjudication and attempted falsification |
|---|---|
| [E-091 · R151](../experiments/R151/proof.md) | The same corner realizes both worst predictions. Competing latent works cannot reduce their distance below the bound. General projection is specified, not executed for every possible box. |
| [E-092 · R152](../experiments/R152/proof.md) | For $M_2>M_1>0$, three exactly equal, unwrapped, dwell-normalized beats at distinct positive momentum magnitudes force a common contact under stable nonzero gain and fixed offset. [Repeated magnitudes can fail](../experiments/R201/F03.md). A bump between levels defeats interior inference. |
| [E-093 · R153](../experiments/R153/proof.md) | The common bias survives arbitrary swaps when the cell compensates. A true allocation anchor for this path fixes Q. |
| [E-094 · R154](../experiments/R154/proof.md) | Full pressure history and empty walls determine integrated stress. The two signs of the torus superposition still hide local stress. |
| [E-095 · R155](../experiments/R155/proof.md) | Marginal energy and momentum intervals accept a proposal rejected by a common channel. Covariant closure leaves conserved offsets. |

The last four are research notes with separate protocols and reviews. The supplied controls motivated each attempt. The additional conditional results concern worst-case box geometry, the exact horizontal-intersection count, allocation ledgers, sector propagation and a correlated defect witness. No simulations, empirical confirmation or external novelty assessment.

~~~mermaid
graph LR
 R146 --> R151 --> P096
 R151 -->|common positive gain| R152
 R150 --> R152
 R148 --> R153 -->|allocation| R155
 R149 --> R154 -->|side terms| R155
 R147 --> R155
~~~

Each experiment folder contains PLAN.md, proof.md, check.py, REVIEW.md and RUN-001.md. Review files preserve objections to earlier drafts. Run logs record adjudication. [Baseline](../experiments/R151/audit/baseline.txt) and [clean replay](../experiments/R151/audit/clean.txt) cover separate code revisions.
