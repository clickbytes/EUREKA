# R215 · What does S4 permit us to infer from accumulated counts?

2026-12-24 · Separate EUREKA review protocol for E-154. Coordinator and independent reviewer. EUREKA 2aa4dcc05eb86702732e5453d5c31498927f5589, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. The [R197 derivation](../R197/RUN-001.md), check, earlier hand review and [transfer proposal](../../docs/STO-S4-TRANSFER.md) were already visible. No blind or experimental claim. Keep the upstream tree read-only.

## Scope

Reconstruct the five recorded implications under the stated common proper-time sampling, positive integrable energies in J, nonnegative nonzero linear response rows, stable positive species coefficients in Hz/J, positive dimensionless post-integration gains per window and unwrapped counts in cycles. Use independent algebra and rational counterexamples. No simulations, inferred transition laws from masses alone, or extrapolation to physical measurements.

1. F01. Check dimensions, the step from rates to accumulated counts and the effect of a variable common modulation.
2. F02. Reconstruct the factorization, rank equivalence and cancellation. Challenge with a cell-specific gain and unmatched sampling.
3. F03. Reverse the row orientation and check calibration, feasibility, positivity, dependent rows and prescribed duplicate windows.
4. F04. Reconstruct equal-mean histories and a rank-two table outside the stipulated response cone.
5. F05. Test the nonlinear alternative and identify exactly which assumption a nonzero third minor can reject.

## Adjudication

Use the current session baseline and record the frozen hash. Run `.venv/bin/python experiments/R197/check.py`, an independent `.venv/bin/python experiments/R215/check.py`, B02 and `.venv/bin/python tools/check.py --analytical --pins`. Exact equality only. Compare against pinned source lines without executing upstream code. Reserve a separate review note for reconstruction by another worker. Record failures, limitations and the largest implication that survives. Update E-154 only after review. Keep any text intended for STO explicitly proposed, with its own inputs and controls. No upstream review status or new physical claim. Timebox to the parallel review portion of the R214 session.
