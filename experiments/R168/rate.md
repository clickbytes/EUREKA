# R168 · Arm 3: spacetime power budget controls cap variation

## Exact center-time derivative

For a fixed signed boost `β n`, write `X=n·x`, `f=S_n/c`, and

    A_β(s)=∫V [u+β f](s−βX/c,x)dV.

Let the bulk supplied-power density be `g=∂ₜu+∇·S` (W/m³), with outward normal `ν` on the selected region boundary. The chain rule and the divergence theorem give

    dA_β/ds = ∫V g(s−βX/c,x)dV
              −∮∂V S(s−βX/c,x)·ν dΣ.

Indeed, differentiating the cap integral first gives `∫(u_t+β S_{n,t}/c)`. On the tilted slice, `div_x S(s−βX/c,x)=div S−β S_{n,t}/c`; the extra term cancels, leaving the bulk source minus boundary power. The side term is required for an open selected region. It vanishes for an isolated closed wall with no flux.

## Absolute budget and total variation

Let the center interval be `I=[s₀,s₁]`, and suppose all boosts obey `|β|≤b<1`. Define the swept rest-time slab

    J_I = [s₀−bR/c, s₁+bR/c],
    P_J = ∫_(J_I) {∫V |g(t,x)|dV + ∮∂V |S(t,x)·ν|dΣ}dt.

`P_J` has energy units. For every fixed `x`, the map `t=s−βX/c` is a translation with `ds=dt`; its image for `s∈I` lies in `J_I`. Integrating the derivative bound and applying Fubini therefore gives

    TV_I(A_β) ≤ ∫I |A_β'(s)|ds ≤ P_J.

For the reversal-paired mean `A_e=(A_β+A_{−β})/2`, the same slab contains both shifted intervals and

    TV_I(A_e) ≤ [TV_I(A_β)+TV_I(A_{−β})]/2 ≤ P_J.

This estimate has no focusing factor in `β`: a cap may concentrate a large instantaneous rate, but center-time integration shears each spatial point back to its ordinary time integral. A budget measured only at one horizontal time is insufficient. A bulk-only budget is insufficient for an open region unless the side power is separately bounded or included as a boundary measure.

For a partition of `I` with mesh `h`, left- or right-endpoint quadrature obeys

    |∫I A_e(s)ds − Σ_i A_e(s_i)Δs_i| ≤ h TV_I(A_e) ≤ hP_J.

The average error is at most `hP_J/|I|`. If each instantaneous ordinate has absolute error at most `ε`, the quadrature average adds at most `ε`; its integral adds at most `ε|I|`. Thus a spacetime absolute-power budget supplies a deterministic finite-sample interpolation bound without a pointwise source-rate or source-gradient bound.

## Adversarial focusing history

The absence of a pointwise rate bound is real. Fix `β₀≠0` and take a smooth compact spatial profile `q(x)=q₁(X)q_⊥(x_⊥)`, with support away from the boundary. Let `a` be a smooth compact dimensionless function with `a'(0)≠0`. For `ε>0`, perturb the selected energy density by

    δu_ε(t,x)=a((t+β₀X/c)/ε)q(x),   δS=0.

Its source is `g_ε=ε⁻¹a'((t+β₀X/c)/ε)q(x)`. On the matching tilted cap,

    ∫V g_ε(s−β₀X/c,x)dV
      = ε⁻¹a'(s/ε)∫V q(x)dV,

which is order `1/ε` at `s=0`. Yet its full spacetime absolute bulk budget is exactly `||a'||₁||q||₁`, independent of `ε`. Its untilted instantaneous spatial absolute source is also uniformly bounded in `ε`:

    ∫V |g_ε(t,x)|dV
       ≤ (c/|β₀|)||a'||₁ ||q₁||∞ ||q_⊥||₁.

This follows by changing variable from `X` to `(t+β₀X/c)/ε`. Hence no pointwise tilted source bound follows from an untilted instantaneous spatial budget, even though the integrated cap rate and total variation remain controlled by the spacetime budget.

To embed this adversary in a dominant split, choose a static total dust profile `Wρ(x)` and a selected baseline `U₀ρ(x)`, with `0<U₀<W`, `ρ` positive on the compact support of `q`, and `|a|q` small enough that both `U₀ρ+δu_ε` and `(W−U₀)ρ−δu_ε` stay nonnegative. Both parts have zero flux and stress, satisfy DEC, and sum to the same static total. Their local energy sources are opposite. The side term is zero. No material propagation law is inferred; the assigned exchange pattern may move faster than light.

`rate.py` checks the tilted chain rule, the exact source-ridge scaling, the shear Jacobian, and the total-variation/quadrature factor. Reproduce with `.venv/bin/python experiments/R168/rate.py`.
