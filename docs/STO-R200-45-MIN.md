# Chapter 31 · Two windows and their union

[Completed session](../FINDINGS/session-21.md) · [Next 30 minutes](STO-R212-30-MIN.md)

[Plan 1f25e00](../experiments/R200/PLAN.md) · [Starting obstruction](../experiments/R199/RUN-001.md) · [Chapter 30](../atlas/sto.html#R199-F05) · [Previous schedule](STO-R199-45-MIN.md)

**Next 45 minutes.** Decide whether one set of latent readings can satisfy both the calibrated mixture and the union of two disjoint observation windows. This schedule adds no evidence. Retain the STO comparison at 27f8d868ed16cc121bd908dd641cb5859611d6a4.

~~~mermaid
flowchart TD
 A["00–06 · F01 · define actions, counts and gains"]
 A --> B["06–16 · F02 · construct an exact fit or reject it"]
 A --> C["06–16 · F03 · challenge a fit inside error intervals"]
 B --> D["16–20 · reconcile the zero-width case"]
 C --> D
 D --> E["20–30 · F04 · eliminate the unknown calibration or locate the obstruction"]
 E --> F["30–36 · F05 · test an equal-gain assumption"]
 F --> G["36–41 · challenge the proof"]
 G --> H["41–45 · record the decision and next action"]
~~~

| Owner | Assignment | Required check |
|---|---|---|
| Coordinator | Freeze the common notation and combine the two proofs | The same nine latent counts must be used throughout. |
| Source reviewer | Check event boundaries, calibration factors and the last comparison | Add actions before applying the union readout gain. |
| Construction reviewer | Recover a concrete exposure for each accepted exact case | Both subwindows have positive durations. |
| Independent reviewer | Seek counterexamples to the interval and endpoint rules | Test proportional columns, a limiting zero weight and zero error. |

## Starting point

Take three blank columns labelled first interval, second interval and union. In each, distinguish the two energy integrals in J s from unwrapped reported counts in cycles. Put the window gains outside the integrals. Do this before taking a ratio.

Use the positive and negative controls in the plan. Retain closed count intervals and strictly positive gains. A necessary bound alone must be labelled as such. If a joint construction fails, record the missing implication and the smallest counterexample found. Do not promote the scheduled chapter into the atlas until it has evidence and review.

[Workflow](STO-WORKFLOW.md) · [Evidence ledger](../FINDINGS/EVIDENCE.md) · [Handoff](../HANDOFF.md)
