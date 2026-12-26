# Independent review · R539

## Mandatory

1. **Correct the four-reading sequence in the `q₁=0` branch.** From `q₀=y₁−y₀`, `q₁=y₂−y₁=0`, and `q₂=y₃−y₂=−q₀`, the readings are `(a,b,b,a)`, not `(a,b,a,b)`. This is a palindrome/two-level branch, not an alternating sequence. The first recurrence leaves `c` unrestricted there, and the fifth-difference formula `c=q₃/(2q₂)` is still the correct rescue when `q₂≠0`. Correct both the notes and the checker comment; the current checker does not explicitly test the reading pattern for this branch.

## Confirmed derivations and endpoint checks

- The top-hat average retains signed `sinc(ωδ)`, and the first differences obey `q_{n+2}+q_n=2cos(2ωT)q_{n+1}`. For `q₁≠0`, the ratio `(q₀+q₂)/(2q₁)` is correct. At `c=1`, aliases are `ω=πk/T` with positive `k`; at `c=−1`, they are positive odd multiples of `π/(2T)` with duplicate ± branches removed. Neither endpoint selects a unique frequency.
- If `q₁=0`, exact consistency requires `q₂=−q₀`. If also `q₀=0`, all four readings are equal and the recurrence gives all later differences zero. If `q₀≠0`, the four readings have the corrected `(a,b,b,a)` pattern. For five readings, `q₁+q₃=2c q₂`; the `q₁=0,q₂≠0` branch determines `c`, while `q₁=q₂=0` forces `q₀=q₃=0` and leaves frequency unidentifiable. The checker verifies the recurrence equations and constant branch, but not the explicit four-reading value pattern.
- The gate zero `sinc(ωδ)=0`, the cadence zero `sin(ωT)=0`, and `U=0` are distinct constant-record obstructions. Signed transfer and unknown phase handling are correct. Nonconstant data cannot be explained by a zero-transfer candidate.
- For `N=q₀+q₂` and `D=2q₁`, each reading-error coefficient vector has ℓ¹ norm 4, so the individual `±4ε` interval radii are sharp. `C_out={c∈[-1,1]:I_N∩cI_D≠∅}` is a valid outer set; it may be conservative because shared-reading errors correlate `N` and `D`. At the exact example, `N=−1,D=−2`, yielding `c=1/2`; positive-frequency aliases remain infinite. Units and phase-independent transfer are consistent.

## Optional

- The gate-zero condition should be read with positive integer `k` because `ω,δ>0`; `k=0` is the continuous zero-width limit, not a transfer zero.
- The unrestricted-amplitude alias statement is conditional on nonzero gate transfer for nonconstant readings, as the notes later state. Keeping that qualification close to the alias formula helps.
