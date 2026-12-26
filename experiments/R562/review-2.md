# Independent review 2 · R562

Reviewed against the corrected record at EUREKA `6507683`, including the signed counterexample in `review.md`. Scope: `NOTES.md`, `check.py`, its recorded output and the proposed R566 follow-up. Commands were limited to the two requested local checkers. No simulations or external research.

## Finding

The correction repairs the specific gain-budget error identified by the signed challenge. The old `≤N` assertion is withdrawn, the exact `27/20 > 1` counterexample remains visible, and the current displayed envelope uses the conservative `2N` residual-weight bound. With `E2` denoting the displayed formula, the distance bound is `2 E2`, so two closed error budgets each at least `E2` suffice for midpoint overlap. The notes state that convention consistently.

For `D=B1 v1+B2 v2 != 0`, at least one nonzero slope has the sign of D. Choosing that index i gives `B=D/vi>0`. If the other slope has the same sign as D, then `|vj/vi|≤1` when i is chosen as the largest same-sign slope, and the residual norm `Bj(1+|vj/vi|)≤2Bj≤2N`. If the other slope has the opposite sign and larger magnitude, the sign of D forces `Bj|vj|<Bi|vi|`; since `|vj/vi|>1`, this implies `Bj(1+|vj/vi|)<2Bi≤2N`. A zero other slope gives residual `Bj`; ties satisfy the same non-strict bound. If both slopes vanish, D is zero and the constant branch applies. If D vanishes through cancellation with nonzero slopes, the constant record matches the center and the derivative; its residual coefficient norm is `N≤2N`. No division by a zero slope is required. The written selection argument therefore covers either sign, zero slopes, and cancellation.

At `N=0`, nonnegative gains force all components to vanish and the constant record matches exactly. For `N>0`, scaling all gains down scales the bound linearly to zero; hence no positive uniform separation follows without a positive lower signal-strength premise. This remains an obstruction to any claim of guaranteed distinguishability at arbitrary low gain.

## Regimes and numerical audit

The matter solution `K sin(ωt)/t` is dimensionally consistent for dimensionless field response when `[K]=time`; the normalized `q` and `U_i` are dimensionless, `B_i=2ω_i²U_i` and N have units `time⁻²`, `f_i` has units `time²`, and `E2` is dimensionless. The checked expression for `q''` has units `time⁻²`. Its absolute envelope on `[t_-,t_*+L]` uses `t_-=t_*-L>0`, `ω_i≥ω_->0`, and the triangle bound; the integral Taylor remainder contributes `L²/2`. This gives the stated `2E2` after the `2N` residual bound. The common constant offset absorbs the level at the central epoch. Normalized nonnegative exposures inherit the sup bound when both models use the same exposure kernel.

Conditional arithmetic reproduces the displayed raw caps: `1.9093855615271637e-21` for full span 10 yr (`L=5 yr`) and `3.055016907922463e-20` for full span 40 yr (`L=20 yr`). The corresponding per-side midpoint thresholds are half, rounded upward in the table: `9.55e-22` and `1.53e-20`. These endpoints are internally consistent with the stated illustrative `H_*`, `N`, lower frequency and Julian-year conversion. They remain conditional model scales, not measured age, mass, signal floor or instrument precision.

The current checker does not quantify the sign proof; its finite rational witnesses are controls, not a proof over all regimes. The algebraic argument above supplies the missing coverage. No mandatory R562 revision remains for the corrected local claim, provided the prose keeps the factor-of-two interpretation and the zero-strength limitation explicit. A future checker could encode the sign partition, but this review did not edit it.

## Exact reproduction

Command: `.venv/bin/python -B experiments/R562/check.py`
Environment: Python 3.12.16; SymPy 1.14.0, as recorded by the plan.
Exit: 0. Output: six initial PASS controls; conditional conversions `ω=1.12425791e-14, 7.71787864e-14 s⁻¹`, `p10=3.54788815e-6, 2.43557727e-5`, `p40=1.41915526e-5, 9.74230907e-5`; preserved withdrawn-bound failure witness `27/20`; both conditional endpoint caps above; final PASS. No checker source was changed.
