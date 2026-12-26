# Independent review · R535

## Mandatory

No equation or minimax-factor correction found. For `y=y₀+x²` and `ẍ+3Hẋ+Qx=0`, direct differentiation yields `z'''+9Hz''+(3H'+18H²+4Q)z'+(12HQ+2Q')z=0` for `z=x²`; the signs of `Q'` and `HQ` are positive in the displayed operator. Its formal adjoint is `−ψ'''+(Aψ)''−(Bψ)'+Cψ`. With `ψ,ψ',ψ''=0` at both endpoints, the boundary expression vanishes. All terms in `w` have units time⁻³, and `c=∫w` and `I=∫wy` have units time⁻².

The unknown offset relation `I_j=y₀c_j` is correct. If some `c_1≠0`, the determinants `c_1I_j−c_jI_1=0` are exactly the compatibility conditions for one offset across the finite tests; when all `c_j=0`, each `I_j` must itself vanish. For pointwise error `|e(t)|≤ε`, the exact worst residual perturbation is `ε∫|c_1w_j−c_jw_1|dt`, attained by `e=ε sign(c_1w_j−c_jw_1)` a.e. Separate budgets give the stated triangle bound, not a joint-error characterization.

The polynomial control checks out: on `[1,2]`, `H=1/(Tt)` and `Q=1/(T²t²)` give, in dimensionless `t`, `L=t⁻³(t∂_t+2)³`; `x=√3/t` solves the field equation and `z=3/t²`. For the two chosen test functions, `c=(2/35,3/35)`, the stated residuals are `3/9800` and `8/3675`, and the hidden perturbation is `t²−64t/9`. It annihilates this gate-pair determinant but has nonconstant `L(hidden)/C`, so the finite pair is not sufficient. In restored units the weight scales as `T⁻³`, moments as `T⁻²`, and determinants/residual combinations as `T⁻⁴`; the note's “dimensionless derivatives in this example” convention is consistent.

## Optional

- The completeness claim applies to all smooth compactly supported test functions: if one common offset passes all, then `Ly−Cy₀=0` distributionally. Two gates test only two linear functionals; even exact zero residuals do not establish completeness.
- The sign witness is valid for a shared pointwise error function. If each `I_j` is instead recorded in a separate experiment with separately bounded errors, the outer sum bound is appropriate but does not restore shared-sample correlations.
- `c_1` near zero makes offset recovery ill-conditioned; this branch is correctly noted. Frequency zero and degenerate gate cancellation are also not silently inverted.
