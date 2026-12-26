# Independent review · R531

## Mandatory

1. **State units for the alpha-curvature witness.** Since `ℓ=ln α` is dimensionless and `t` is proper time, the coefficient `q_α` in `ℓ=ℓ₀+q_αt²/2` must have units time⁻²; `A_α` is dimensionless. Then the window-slope difference `A_α q_α(c₂-c₁)` has units time⁻¹ as required. The current notes call this a curvature witness but do not assign these units.

2. **State the finite-moment condition for the AC2 remainder bound.** The inequalities using `m₁` and `m₂` are informative only when the corresponding absolute moments exist, in particular `m₂<∞`. Add this to the kernel assumptions; normalized nonnegative integrability alone does not ensure a finite second moment on an unbounded interval. For compact exposure windows the condition is automatic.

## Optional

- The derivative/curvature ellipse and all extrema are correct: `|D|≤Uω`, `|C_y|≤N`, attained at different phases. `U=0` or `ω=0` gives zero derivatives. The center-window and pair-window formulas have units time⁻¹ and their small-window limits `NωL²/12` and `NΔ` are correct.
- The exact complex transfer, symmetric-kernel cancellation of the first moment, and equal-top-hat transfer difference are correct. `1-H_w≥0` for a symmetric normalized kernel because `H_w` is a weighted cosine average. The error at `D₀=0` is undefined as a relative error; for generic complex transfer it diverges along phases approaching zero slope.
- The decade numerical inputs consistently use `N=6H₀²Ω_m x` from the R511 illustrative kinetic benchmark and the declared conversion from eV to yr⁻¹. They remain an oscillator illustration, not an exposure correction to R518 or a measured N5 limit.
- The alpha mimic is conditional on an unknown response coefficient and curvature; it correctly says the harmonic calculation cannot attribute a measured bias under that freedom. The checker verifies transfer identities and the smooth witness, not actual clock-response calibration or exposure weights.
