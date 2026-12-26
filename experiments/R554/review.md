# Independent mathematical review · R554

**Scope and replay.** Fresh review of R554's four-reading moment map, branch conditions, signed-gain caveat, origin counterexample, and exact controls. Replayed `.venv/bin/python -B experiments/R554/check.py` with Python 3.12.16 / SymPy 1.14.0: exit 0, all five controls passed. The script checks selected identities and witnesses; the sufficiency and exhaustiveness statements below were also checked directly from the equations.

## Findings

1. **Origin and regular branch.** Under the explicitly imposed `t>0` matter-era equation and boundedness as `t→0+`, `sin(omega*t)/(omega*t)` is the regular mode and `cos(omega*t)/t` diverges. This is a boundary premise, not a conclusion for a finite matter-era onset. The free additive reading zero cancels from the three contrasts; a shifted temporal origin changes both phase and envelope, and the supplied shifted-epoch example correctly reverses the apparent sign of `d0`.
2. **Raw contrasts and signed gain.** Direct angle identities give `d_k=Σ A_i z_i^(k+2)` for `z_i=sin²(p_i)`. These are raw, dimensionless contrasts; no division is used at the zero branch. For `A_i>=0`, `d0>=0`, and the Hankel determinant is the nonnegative pair sum shown. The sign test depends on a known positive calibrated response. A negative/unknown gain requires sign correction or invalidates this cone test; R554 says so.
3. **Single-mode branches and ambiguity.** At `d0=0`, nonnegative weights force all contrasts to zero. At `d0>0`, the proposed `z=d1/d0` and rank-one condition are necessary; `0<z<=1` plus an allowed phase with `sin²p=z` are sufficient, with `A=d0/z²` and the offset recovered from one level. The `z=1` endpoint is included. `z=0` cannot carry positive finite coefficient. Phase aliases, including `p` versus `pi-p` at these point epochs, are genuine non-identifiability, not unique frequency recovery.
4. **Two-mode witness and scale.** At `(p1,p2)=(pi/6,pi/3)`, coefficients `(A,A/9)` give the stated levels, moments, determinant `A²/1024`, and positive variance. `p=omega*T` is dimensionless and the cited `A_i=C_i phi_ini,i²/(2M² p_i²)` is dimensionless for dimensionless clock log response and the stated fixed reference. Equal mass does not make two fields observable separately; same-phase terms combine into one amplitude.
5. **Widths and domain.** The exact R554 criterion is for point epochs. Finite exposures generally destroy the point-moment rank-one criterion even for a single frequency; that limitation is recognized and passed to R555. R554 does not itself establish a finite-width ceiling or exposure model, and none should be inferred from its point-gate controls.

## Mandatory fixes

None found for the point-epoch conditional theorem. Keep the point-gate scope attached to any summary of the one-mode rejection rule, and retain the positive-gain, common-origin and regularity premises. The fixed scale and common calibrated response remain physical assumptions, not results of this algebra.

**Disposition:** mathematically consistent conditional point-epoch result; no empirical identification, unique frequency, or physical acceptance established.
