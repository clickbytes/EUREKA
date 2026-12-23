# R194 · Can finite windows recover time order?

2026-12-23 · Chapter 25 · Coordinator and three workers. EUREKA base 7dff74b18c8817a887e89880aa6c6c80f2716f52. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

When do time-resolved counts recover ordering? Compare R190–R193 local responses on one proper-time interval [0,T] in seconds, s = τ/T. Continuous positive dimensionless x = θ/θ₀. Calibrated rates ν₀ f(x) in Hz, known elapsed proper time and no lag, drift or wrapping. Distinguish an unrestricted continuous law from an added Lipschitz bound in proper time. Only finite counts or the specified exact dense data are inputs.

1. F01. Exhibit smooth histories differing in frequency with identical integrated counts for every continuous local response, even on a specified equal grid.
2. F02. Decide whether an arbitrary finite list of windows can remove this ambiguity. Preserve endpoints and positivity. Compare a reversal with extra cycles.
3. F03. Derive and test a sharp worst-case error for using a bin mean with known proper-time slope cap. Check boundary and zero branches.
4. F04. Derive an exact recovery rule from cumulative A and B counts on a dense set with responses 1 and x. Distinguish unknown sampling labels and unknown scale.
5. F05. Replace B by a noninjective response and test the same recovery claim. Separate proper-time recovery from dependence on an external time coordinate.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R194/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
