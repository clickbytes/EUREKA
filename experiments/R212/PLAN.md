# R212 · Can overlapping windows share one calibration?

Chapter 32 proposed · 2026-12-23. Coordinator and three workers. EUREKA reviewed R200 execution 22f17e2; STO comparison 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. R211 remains a separate queued evidence audit. Use the analytical workflow and original response assumptions of P102.

## Question and setup

Take windows W1=E1∪I and W2=E2∪I, where E1,E2,I are pairwise disjoint nonempty proper-time sets of positive finite duration, and measure W3=E1∪E2∪I and W4=I. Three stipulated clocks respond to Λ, v and Λ+v as in P102, with stable positive species factors and separate positive common column gains applied after integration. The underlying actions satisfy L1+L2=L3+L4 and V1+V2=V3+V4, with both exclusive pieces positive. Counts are positive unwrapped cycles, observed with a product of closed finite positive interval errors. No extra response or correlation law is assumed.

1. F01. Eliminate gains and identify the signed union/intersection relation and the necessary positivity of exclusive actions. Check units, scale freedom and system boundary.
2. F02. Derive a necessary-and-sufficient zero-error test with unknown positive gains. Include equal ratios, disjoint ratio intervals and endpoint cases. Construct actions or an obstruction.
3. F03. Fix a positive calibration. Project each count box as in P102 and establish whether the same four latent points permit a positive decomposition with positive exclusive pieces. Separate necessary marginal interval tests from a constructive joint condition.
4. F04. Allow unknown calibration. Seek a finite linear or semialgebraic certificate and the limiting common log half-width, retaining excluded equality branches and the new positivity constraints. If no simpler rule is proven, record an explicit bounded obstruction.
5. F05. Compare measured versus unmeasured intersection and equal known relative gains. Exhibit exact controls distinguishing them and state what a rejection establishes.

~~~mermaid
flowchart LR
 P["P102 · disjoint partition"] --> A["F01 · signed inclusion-exclusion"]
 A --> B["F02 · exact ratios"]
 A --> C["F03 · projected intervals"]
 B --> D["F04 · joint threshold"]
 C --> D
 D --> E["F05 · intersection and gain comparison"]
~~~

Use analytical proofs, exact symbolic controls and an independent reviewer. No simulation, fit, measurement, or novelty claim. A model exclusion or explicit remaining obstruction suffices. Source labs are read-only. This is a plan only. Record the executed baseline commit and any visible development examples before conclusions.

## 2026-12-23 · Execution scope and visible controls

Frozen protocol 5a7cd98. Baseline 18bbf7c5da0abae38ad538a722e7d72a1445703e. P103, chapter 32. The owner expanded the session to one hour, with five Luna High workers in waves, including a parallel editorial repair of the existing HTML displays. Separate mathematical review from typesetting checks. No change to source pins.

Visible during planning were the normalized overlap construction with m_i=max(1,h/x_i), the open hull candidate, the example (2,3,13/4,1), and the conjecture that a nominal common line admits a closed threshold by combining the direct and reciprocal inequalities. The (2,3,9/2,1) and (2,3,5,1) examples are development controls. Preserve failures. Allow arbitrary positive clock factors, common gain per column and closed product boxes, exclude zero exclusive actions, correlated errors, wrapped counts and replacements of actions by durations. Use P102 ratio projections. Compare with disjoint windows and known gains. Give a finite general certificate even if only one subfamily has an explicit threshold. Test a nontrivial equality contact or its exclusion. For the unmeasured intersection seek the inverse set and a limit on recoverable information. Further generalizations require their own protocol.

Run python experiments/R212/check.py and python tools/check.py --analytical --pins. Exact rational or symbolic witnesses only. Stop with a conditional proof, a counterexample or an explicit obstruction. The display work should preserve searchable IDs, mathematical content and offline use. Inspect narrow and wide layouts, the TeX source view, print rendering and the final public artifact.
