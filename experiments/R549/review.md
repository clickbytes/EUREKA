# Independent review · R549

**Scope.** Reviewed the execution against the plan frozen at `fe588473b2f971c7ce58a85d24097c40fbf66efc`, including the equations, units, gate assumptions, exact controls, and claimed scope. Replayed `.venv/bin/python -B experiments/R549/check.py`; all six reported controls passed. No study files were changed.

## Findings

1. **Basis and units check out.** With `s=t/T`, `H=2/(3t)` and `Q=(λ/T)^2`, the equation is `ẍ+(2/t)ẋ+(λ/T)^2x=0`. Both `sin(λs)/(λs)` and `cos(λs)/(λs)` solve it. `s, λ, f, g`, the normalized response entries, and the log coefficients are dimensionless. The finite-gate density has units of inverse time when integrated in physical time (or is dimensionless as a density in `s`); the notes use the latter convention in the row bound. State that convention explicitly if profiles are later written in physical `t`.

2. **Reference matrix rederived.** Substitution at `(π,2π,π/2,π/4)` gives the stated signs and entries in `(y₀,X,Z,W)` columns, with `Z=uv` and response term `2fgZ`. Direct determinant is `−48/π⁶`, hence the reference matrix is nonsingular. The exact point-gate limit recovers it.

3. **Finite-gate bounds are valid under their hypotheses.** For a normalized nonnegative profile, averaging the coordinate-segment derivative bound gives `h sup|∂ₛrⱼ| + δ sup|∂λrⱼ|`; no profile shape is silently assumed. For a centered profile at fixed frequency, the first moment removes the linear spatial term and the second-derivative remainder is bounded by `h²/2 sup|∂ₛ²rⱼ|`. Adding the frequency term is valid by a separate segment from `(aᵢ,λ)` to `(aᵢ,1)`. Bounds include endpoints. The sufficient Neumann invertibility test is stated correctly.

4. **Singular and finite cases are appropriately separated.** Duplicated rows give a singular matrix, while the point limit is invertible. No finite nonzero-width threshold or uniform invertibility result is claimed. Gate-specific or shared reading errors are explicitly outside these row-only inequalities.

## Required changes

No mandatory correction to the execution’s stated claims. The executable’s AT1 “dimensionless basis expressions” assertion is tautological (it compares each substituted expression with itself), and AT3/AT4 only check derivative-vector shapes, not the inequalities. The written derivations independently establish those claims, so this is a verification-coverage limitation rather than a demonstrated mathematical error. Do not describe the script alone as verifying the finite-gate bounds or any chosen width threshold.

**Review disposition:** acceptable as a conditional analytic derivation with the scope above; scientific and physical acceptance remain open. No result here establishes that a particular apparatus meets the support/moment/error assumptions.
