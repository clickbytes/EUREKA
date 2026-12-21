# R81 T01/T04 — Four-volume average and vacuum shifts

## Scope and pinned inputs

This note executes only R81 T01 and T04. It uses the frozen R81 plan and reads, without editing, the pinned STO `proofs/closure.py` C6 claim and Objectivity `proofs/trace.py` T4 trace convention. The plan specifies signature `(-,+,+,+)`, positive four-volume measure, `κ=8πG/c⁴`, stress trace in Pa and `Λ` in m⁻². These results are conditional on the trace-subtracted closure equation; they do not establish its global constraint dynamically.

## T01: partition independent history average

For a finite regulated spacetime region `Ω`, let its disjoint cells be `C_i`, with exact positive four-volumes `V_i=∫_{C_i}√(-g)d⁴x` and cell trace means `t_i=V_i⁻¹∫_{C_i}T dV₄`. The whole-region mean is

`⟨T⟩_Ω = (∫_Ω T dV₄)/(∫_Ω dV₄) = (Σ_i V_i t_i)/(Σ_i V_i)`.

If cell `j` is refined into subcells `C_{jk}` then `V_j t_j=Σ_k V_{jk}t_{jk}` and `V_j=Σ_k V_{jk}` by additivity of the integrals. Substitution leaves the whole-region average unchanged. This establishes refinement consistency for any exact partition; the limiting average, when a regulated limit exists, inherits that consistency.

Equal weighting of cells is not partition invariant. For two equal-volume cells with means 1 and 3, the mean is 2. Split the first cell into two equal-volume cells, each with mean 1. The unweighted mean becomes `5/3`, while the volume-weighted mean remains 2. More generally, an additive extensive trace integral `A(C)=∫_C T dV₄` and additive measure `V(C)` determine the unique ratio `A(Ω)/V(Ω)`; a cell-count weighting cannot satisfy arbitrary refinement invariance. Consequently the closure value `Λ=κ⟨T⟩/4` is unchanged by a mere repartition. An inhomogeneous history may change `⟨T⟩` through its physical fields or geometry, but that is a change of history, not an averaging convention.

## T04: constant and varying vacuum-like shifts

The pinned trace-subtracted source is `S_{μν}=T_{μν}−g_{μν}⟨T⟩/4`, as obtained conditionally from the Einstein equation and the global condition `⟨R⟩=0`. With signature `(-,+,+,+)`, a positive vacuum energy density `ρ_v` has `T^{vac}_{μν}=−ρ_v g_{μν}` and trace `−4ρ_v`. A constant shift gives

`T'_{μν}=T_{μν}−ρ_v g_{μν}`, `⟨T'⟩=⟨T⟩−4ρ_v`,

so `S'_{μν}=T_{μν}−ρ_v g_{μν}−g_{μν}(⟨T⟩−4ρ_v)/4=S_{μν}` exactly. The shift cancels because the trace average uses the same full four-volume measure as the source equation.

For a position-dependent vacuum-like term `ρ(x)`, the residual instead is

`δS_{μν}=−g_{μν}[ρ(x)−⟨ρ⟩]`.

It vanishes only when the shift is constant almost everywhere (or in the degenerate case where its deviation is zero on the domain). Since `∇^μg_{μν}=0`, its divergence is `−∂_νρ`; the subtracted average is a spacetime constant. A varying shift therefore also requires compensating dynamics or violates separate stress conservation. This is not a cancellation theorem for arbitrary fields.

Taking the trace of `G_{μν}+Λg_{μν}=κT_{μν}` gives `−R+4Λ=κT`. Under `⟨R⟩=0`, `Λ=κ⟨T⟩/4`. In SI, `[κ]=m/J`, `[T]=Pa=J/m³`, hence `[κ⟨T⟩]=m⁻²`, matching `[Λ]`. The signature gives perfect-fluid `T=−ε+3P`; vacuum stress has `T=−4ρ_v`. These signs agree with the pinned trace proof. No claim is made that the global condition follows from local Einstein dynamics alone.

## Controls

`average_rules_check.py` independently checks symbolic refinement invariance, the equal-cell counterexample, constant-shift cancellation and the nonconstant residual, plus the SI dimension product and a concrete two-cell residual. It does not import or execute the pinned upstream proof.
