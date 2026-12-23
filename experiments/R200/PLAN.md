# R200 · Can one calibration fit two windows and their union?

2026-12-23 · Chapter 31 · Coordinator and three workers. EUREKA base cd8639d47c7dd32b188165a24deee30ca88a8bdd. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

Can nine positive unwrapped counts with closed interval errors be produced by two disjoint proper-time windows and a third measurement covering exactly their union? Use [P101/F01–F05](../../papers/P101/README.md) and [the R199 obstruction](../R199/RUN-001.md). This is a proposed analytical extension. The ranked comparison queue is independent of this STO sequence.

All three species share the same local events within each column, with stable unknown positive response factors in Hz/J multiplying Λ, v and Λ + v in J. The two constituent windows have positive finite durations in seconds and positive finite actions in J s. Count in cycles. One arbitrary positive dimensionless readout gain per column acts identically on all three species after integration. The union can have its own gain. Treat the nine readings as separate observations with a product of closed finite error intervals on natural log counts relative to one cycle. The underlying actions must add. Do not equate reported union counts to measured sums without a gain argument.

1. F01. Identify the shared unknowns from the two subwindows and union. State which gains disappear and what still has to be reconstructed. Test units and positivity before dividing.
2. F02. At zero error, seek a necessary and sufficient decision and a constructive realization. Include proportional columns, equal pure ratios, reversed order and ties at the ends.
3. F03. Challenge the independent-window criterion under count uncertainty. Derive a joint test for a fixed positive calibration, retaining the same latent readings in the mixture and union constraints. Give a witness or an explicit obstruction.
4. F04. Allow unknown stable calibration. Attempt a finite joint certificate or identify the exact unresolved step. For common log half-width ε, examine whether equality at the least limiting width is possible. Separate zero coefficients and zero durations from admissible ties.
5. F05. Compare free common gains with equal known gains across the three columns. Exhibit an exact control that distinguishes them or prove why the proposed distinction fails. State what the test can exclude.

## Visible inputs and stopping rule

Test the R199/F05 failure A = (1,1,1), B = (1,2,3), C = (2,3,4) and the equal-gain construction A = (1,1,2), B = (1,2,3), C = (2,3,5) at zero width. Include an uncertain example and a proportional case. No time-varying species calibration, partial overlap, external measurements, extra errors on computed ratios or extrapolation to dynamics. No sampling. End after this triple with a proof or a specific obstruction and document any broadened premise before using it.

~~~mermaid
flowchart LR
 P["P101/F05"] --> A["F01 · common actions"]
 A --> B["F02 · zero error"]
 A --> C["F03 · fixed weights and intervals"]
 B --> D["F04 · unknown weights"]
 C --> D
 D --> E["F05 · gain comparison"]
~~~

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R200/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
