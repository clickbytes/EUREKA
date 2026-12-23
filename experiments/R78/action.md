# R78 · Covariant variable-mass action and species contrast (T01–T02)

Frozen plan `experiments/R78/PLAN.md` at `2234a5b`; execution checkout is `0ec9e307e226e2f54cd824794a5f9b1b0cd048ad`. Pinned objectivity input `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d`, `proofs/scale.py` S2/S3; pinned STO input `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `proofs/correspondence.py` E2. Only `experiments/R78/action.md` and `action_check.py` changed; no commits.

## T01 · Covariant worldline force and E2 conformal equivalence

Use signature `(-,+,+,+)`, `x⁰=ct`, and four-velocity `U^μ=dx^μ/dτ` normalized by `g_μνU^μU^ν=−c²`. For a prescribed smooth positive scalar mass `m(x)`, the action is
`S=−c²∫m(x)dτ`.
Varying the path and projecting orthogonal to the four-velocity gives

`A^μ := U^ν∇_νU^μ = −c² (g^{μν}+U^μU^ν/c²) ∇_ν ln m`.

The operator `Π^{μν}=g^{μν}+U^μU^ν/c²` is the spatial projector in the instantaneous rest frame. It obeys `Π^{μν}U_ν=0`, so `U_μA^μ=0` as required by the fixed normalization. The acceleration depends only on the gradient component perpendicular to U. A gradient parallel to the worldline can change the mass and hence the four-momentum without instantaneously accelerating the trajectory. [R206/F01](../R206/F01.md) distinguishes the two derivatives. Units: `∇ln m` has m⁻¹, and `c²∇lnm` has m/s²; `Π` is dimensionless.

This directly reproduces STO E2. If the mass field is a universal factor `m(x)=m₀Ω(x)`, then the conformal metric `g̃_μν=Ω²g_μν` has `dτ̃=Ωdτ`, and
`−m₀c²∫dτ̃=−m₀c²∫Ωdτ=−c²∫m(x)dτ`.
Thus the variable-mass action in `g` and constant-mass action in `g̃` are exactly the same functional on each path, so their extremals coincide. This is a shared-scale equivalence: if different species carry nonproportional mass factors, no single `Ω` makes every mass constant in the same conformal metric.

In flat 1D with static `m(x)`, `U^μ=γ(c,v)`. Directly evaluating the projector yields `A^x=−c²γ² ∂_x ln m`; because `A^x=γ⁴ a` for coordinate acceleration `a=dv/dt`,
`a=−c²γ^−2 ∂_x ln m`.
At rest this reduces to S3's `a=−c²∂_x lnm`; at finite speed it matches R75's Euler–Lagrange result. This finite-speed formula is for the prescribed scalar field and no additional force.

## T02 · Same-event, same-velocity composition contrast

In the pinned S2/S3 two-origin model, `m_i=a_iΛ+b_iH`, with `Λ,H>0` and nonnegative constant dimensionless coefficients. Define `δ=ln(H/Λ)` and `f_i=b_iH/m_i`. Direct differentiation gives
`∇lnm_i=∇lnΛ+f_i∇δ`.
For two bodies at the **same event and same four-velocity**, the projector is common. Subtract their covariant equations:

`A_A^μ−A_B^μ=−c²(f_A−f_B)Π^{μν}∇_νδ`.

The common `∇lnΛ` cancels. In the shared instantaneous rest frame this is the spatial acceleration difference. At rest in a 1D static field it becomes objectivity S3's
`a_A−a_B=−c²(f_A−f_B)δ'`.
For bodies at the same finite velocity in a 1D static field, the coordinate acceleration difference is the value for release at rest in that same static lab multiplied by `γ^−2`, matching the R75 control. If the four-velocities differ, their projectors differ; the common-scale term need not cancel in the simple way above. The condition `f_A=f_B` (proportional coefficient ratios) or a zero projected `∇δ` removes the differential acceleration. A spatially varying universal scale `H/Λ` does not give a differential signal if all compositions match.

The coefficient is the same one as the local differential scale response in S2:
`d ln(m_A/m_B)=(f_A−f_B)dδ`.
Consequently, a gradient of the relative mass-proportional frequency ratio is tied to differential free fall in this model. This statement requires the source's Compton-frequency proportionality premise; ordinary transition frequencies can have different sensitivities and are not automatically `m_i`.

## Source status and evidence limits

Objectivity `scale.py` calls S1–S3 proved symbolically in the two-origin mass model, with the two-origin linear mass law as assumption A-S1. STO E2 states the universal mass/conformal-metric identity and attributes the scalar-tensor frame interpretation to known work. Neither source establishes a new empirical species-dependent force. This branch is a direct covariant reformulation and a consistency check, not a new physical theory or measurement.

## Exact and SI controls

`action_check.py` uses exact SymPy algebra for Minkowski projector orthogonality, the covariant 1D acceleration components, conformal action identity, and cancellation of the common scale gradient in the two-origin species difference. Its finite-speed SI control reuses R75's exact composition example with `c=299792458 m/s`, `Λ=4×10²⁶ kg`, `H=1.6×10²⁶ kg`, `δ'=2×10⁻²⁰ m⁻¹`, and `v=.6c`.

Command: `.venv/bin/python experiments/R78/action_check.py`

```text
PASS covariant projected force, orthogonality and conformal action
PASS S2/S3 same-event species-difference transformation
PASS R75 SI rest and finite-velocity match
fractions A,B = 0.102564102564102564 0.400000000000000000
a_diff_rest, a_diff_beta_.6 [m/s^2] = 0.000534644106325491519 0.000342172228048314572
```

The SI finite-velocity result is exactly the rest differential acceleration times `1−β²=0.64`. All symbolic residuals simplify to zero. No empirical bound is inferred.
