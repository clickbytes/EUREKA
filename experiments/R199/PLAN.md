# R199 · Can bounded count errors rescue one mixed clock response?

2026-12-23 · Chapter 30 · Coordinator and three workers. EUREKA base be477865686939707310e9ca69471e6feab33436. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

When do bounded count errors rescue one specified affine clock law? Use R197/F03–04 and R198/F02–04. Three species respond to the positive energy scales Λ, v and their sum. Each has a stable unknown positive effective factor in Hz/J. Independent windows with common events per window, free durations and positive shared gains. Observe only a finite table of strictly positive counts in cycles with a product of closed log intervals. No cell-specific calibration factors beyond the stated errors. The contrast is with a fixed relative response, not a theory of motion.

1. F01. Eliminate the two actions and window gains at zero error. Identify the global unknowns, their signs and the rescaling freedom. Handle one window and proportional pure rows.
2. F02. Eliminate each window's true counts with fixed global factors. Prove a necessary and sufficient interval test with explicit reconstruction. Record whether open factor boundaries matter.
3. F03. Derive a finite feasibility certificate across all windows, including how to detect a limiting fit with a vanishing coefficient. Compare with rectangle or rank tests.
4. F04. Resolve the visible R197 table (1,1), (1,2), (2,5) for a common log half-width ε. Find its threshold or an explicit obstruction. Decide attainability at equality. Compare the positive control with third row (2,3).
5. F05. Replace stable relative calibration by known calibration, then allow an independently varying mixed-channel gain. Which exclusions survive? Explain why arbitrary overlapping windows are a separate problem.

## Next graph and work split

~~~mermaid
flowchart LR
 R197["R197 · composition"] --> F01
 R198["R198 · uncertainty"] --> F01
 F01 --> F02
 F01 --> F03
 F02 --> F04
 F03 --> F04
 F04 --> F05
 F05 --> review["Independent challenge and author review"]
~~~

First operation for the coordinator is F01. Fix the two pure response rows and the mixed row before taking ratios. Workers check units and substitutions, derive the feasibility witness and challenge any boundary argument independently. This file records a proposal only. No R199 evidence or result is assigned.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R199/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
