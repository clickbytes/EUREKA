# R83 T03–T04 — Local trace and improvement boundary term

## Conventions and pinned source

Use flat four-dimensional Minkowski space, signature `(-,+,+,+)`, `c=ℏ=1`, and a smooth real scalar obeying `□φ=V'(φ)` (in particular `□φ=0` when massless). The stress tensor has canonical part `∂μφ∂νφ−ημν[(∂φ)²/2+V]` and the plan's improvement `+ξ(ημν□−∂μ∂ν)φ²`. This convention yields the same trace formula as the pinned STO T2 proof, using the same tensor sign as the actual implementation. The introductory T2 wording reverses the tensor sign with unchanged ξ. [R207/F01](../R207/F01.md) corrects the earlier description of this as a consistent convention change. No curvature coupling is included.

## T03: a local trace is not an identity of zero

The canonical trace in four dimensions is `T_can=−(∂φ)²−4V`. The improvement contributes `3ξ□(φ²)=6ξ[(∂φ)²+φ□φ]`. On shell,

`T=(6ξ−1)(∂φ)²+6ξ φ V'(φ)−4V(φ)`.

For a free massless field `V=0`, this is `T=(6ξ−1)(∂φ)²`. Take the smooth standing wave `φ=A cos(k t) cos(k x)`, independent of y,z, with `A,k≠0`. It solves `□φ=0`. At `t=0,x=π/(4k)`, `(∂φ)²=A²k²/2`, so the canonical (`ξ=0`) trace is `−A²k²/2`, nonzero. Yet it vanishes at points where the gradient is null or zero; a zero at a point does not establish an identically zero trace. At `ξ=1/6`, the improved trace is identically zero for this massless solution. Independently, the Maxwell trace is `(1−n/4)F_{ab}F^{ab}` and vanishes identically in n=4. Thus “matter without rest mass has no trace” needs additional conformal/improved-stress assumptions; masslessness alone is insufficient.

## T04: improvement difference is a boundary flux

For two improvement coefficients, the stress-tensor difference is `ΔT_{μν}=Δξ(η_{μν}□−∂_μ∂_ν)F`, `F=φ²`. Its trace is `ΔT=3Δξ□F`. Over a finite spacetime slab Ω, the divergence theorem gives

`∫_Ω ΔT d⁴x = 3Δξ ∮_{∂Ω} ∂^μF dΣ_μ`.

The directed measure has dΣ₀=+d³x at the final face, with ∂⁰=−∂ₜ. For a periodic spatial box the spatial faces cancel. With the stated signature this reduces to `−3Δξ[∫F_t(t₂)d³x−∫F_t(t₁)d³x]`. Therefore a full period gives zero when endpoint derivatives match, while a finite subinterval generally does not. For the standing wave above in a periodic x-box of length `L=2π/k` and y,z area `A_⊥`, spatial integration gives `∫F_t d³x=−A²k/2·sin(2kt)·L A_⊥`. The slab `[0,π/(4k)]` therefore has `∫□F d⁴x=(A²k/2)L A_⊥`, nonzero; a full period has zero. The trace difference is this result times `3Δξ`. No boundary cancellation is inferred without the stated periodicity and endpoint conditions.

## Controls and scope

`trace_controls_check.py` checks the standing-wave equation, canonical and conformal traces, the Maxwell coefficient at n=4, and exact slab-flux values for a subperiod and full period. These are classical flat-space identities, not statements about quantum trace anomalies, operational clock couplings, or localized-system mass without declared boundaries.
