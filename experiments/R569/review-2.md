# R569 · Independent review 2

**Scope:** E-526 and its R570 use at `60202b038af80667c6197dc0fd097489c46e8893`, with R569 inputs pinned by the request to `8b869bd`. The audit checks the conditional five-gate exclusion and its readout transfer. It is not a physical or empirical validation.

## Theorem audit

The one-field curvature argument in the existing review is consistent with the stated mode equation and branch restriction `omega*t >= 4`. The critical use of the derivative signs is stronger than merely counting inflections: on each connected strict-sign component of `f'`, zeros of `f''` have one strict crossing orientation. This supports the stated bound on solutions of `f'=constant`; Rolle’s theorem then excludes four interior residual roots. The zero-field and zero-gain branches must remain separate affine cases. The checker verifies the displayed evolution identities and rational inequalities, while the general sign and Rolle arguments remain proof text rather than machine-checked general theorems.

For exposure gates, the lifting from pointwise order to row order is valid for normalized nonnegative weights. It requires the row observation to apply the same order-preserving functional to the candidate and the comparator, and it compares with each **gate-specific image** `G_j(ell)`. A strict alternating residual against those images, beyond the rival’s closed row budgets, yields ordered witnesses and four roots. A shared margin for uniform separation must cover both generating and rival errors. A tie at the budget boundary does not exclude the rival.

## Gains, calibration, and variance

For `T_k[Y]=k log <exp(Y/k)>`, a fixed `k<0` remains order preserving, translation equivariant, and 1-Lipschitz. Thus negative gain does not by itself break the ordered-witness proof. But the variance term has sign `1/k`: positive for `k>0` and negative for `k<0`. If the gain sign is unknown, the sign of the nonlinear correction is unknown. `k=0` is undefined. These cases are algebraically distinct from a positive amplitude multiplication after readout; the latter preserves order for positive multiplier and reverses it for negative multiplier, and must be modeled at its actual position in the chain. “Coherent amplification” is not a consequence of the present operator identity and needs a defined calibration/readout map.

Unknown, nonconstant, or row-specific calibration slopes are not covered by a single common transfer theorem. With varying `k_j`, even the affine line gate images can differ in their aperture corrections. The exclusion remains usable only if the comparator is computed with each actual calibrated row map and the resulting uncertainty is included in the closed budgets, or if a common calibrated map is established. Nominal centroid matching does not supply this condition for nonlinear ratio-then-log readout.

## Time origin and signal subtraction

A free time origin per row invalidates the alternating-level inference relative to one shared affine line. Under `t -> t-delta_j`, the line value acquires row offset `-s delta_j`; unrestricted `delta_j` can fit away any finite pattern. R569 therefore needs one shared proper-time coordinate, or bounded row-origin differences included in the row-image budget. The ordered supports must refer to that same coordinate.

Subtracting the correct affine gate image does **not** generally recover an undrifted arbitrary signal under nonlinear transfer. The residual is `k log <exp(f/k)>_{j,s}`, with tilted weights proportional to `exp(st/k)dw_j`. It depends on the line slope and the signal’s within-gate profile; it includes variance and higher-cumulant terms. R573’s two-point counterexample is sufficient to refute unrestricted affine cancellation. The ordinary affine annihilator applies to the affine comparator sequence, not to these arbitrary-signal residuals.

## Verification

Command: `.venv/bin/python -B experiments/R569/check.py`
Result: exit 0; PASS BN1 square evolution and logarithmic curvature; PASS BN2 log-square evolution identity; PASS BN3 inflection signs and axis-speed budget; PASS BN4 pointwise ordered levels and transfer signs; PASS BN5 nonconstant log-average bias and zero-branch assumptions.

The R573 individual control also passed in this session; its exact command/output is recorded in [R573 review 2](../R573/review-2.md). No global controls, simulation, or network research were run. The scripts validate hand-coded identities, not arbitrary calibration, time-origin constraints, or physical truth.

## Mandatory issues

1. State the common time-coordinate condition (or finite row-origin budget) alongside every five-gate exclusion claim.
2. Require the actual row-specific gate image and calibrated response, with uncertainty charged to the closed budget. A common centroid alone is insufficient for nonlinear exposure.
3. Keep signed gain and post-readout amplification separate. Unknown gain sign leaves the variance correction sign undetermined; row-varying gain/slopes require additional calibration premises.
4. Do not claim that subtracting the correct affine image recovers an arbitrary undrifted signal; R573’s tilted-kernel counterexample disproves that extension.

No changes were made to source notes, controls, or run logs. Existing failed attempts remain intact.
