# R401 · A field-defined interval and its operational limit

E-356 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). Inherited source pins in plan. 2026-12-25 UTC, 02:57 began from [R373](../R373/NOTES.md) and [R405](../R405/NOTES.md). Rejected the identification of a normalized field with a working oscillator. This calculation uses the source-free equation.

## F01 · Remove the arbitrary conformal representative

Use a smooth oriented four-dimensional Lorentzian patch, −+++, coordinates in metres (t means ct in SI), dimensionless φ and X=−g⁻¹(dφ,dφ)>0 in m⁻². Set h=Xg. Under g→Ω²g for any smooth positive Ω, X→X/Ω² and h stays fixed. The line element dσ=√X ds, ds=√(−g(dx,dx)), is dimensionless. So is dV_h=X² dV_g. The trial action is just this volume integrated over the patch. Varying φ at fixed g varies h as well. This observation supplies no Einstein equation.

## F02 · From the field to a time function

Let U=−h⁻¹dφ point to the future, so h(U,U)=−1 and Uφ=1. For a future h-unit tangent V, decompose V=γU+W with h(U,W)=0. The norm gives γ²=1+h(W,W) and the orientation selects γ≥1. Consequently dφ/dσ=γ≥1 with equality precisely on U. Between fixed events every smooth future timelike curve satisfies ∫dσ≤Δφ. A segment of U attains equality if it connects those events. This bound gives no assertion about paths outside the patch.

## F03 · Congruence and volume

For the Levi-Civita derivative D of h, DₐU_b=D_bUₐ since U_b=−∂_bφ. The antisymmetric derivative vanishes and UᵃDₐU_b=½D_b(h(U,U))=0. Only expansion needs dynamics. Indeed

    div_h U = −(X²√|det g|)⁻¹ ∂ₐ(√|det g| X ∂ᵃ_g φ) = 0.

A plane φ=At with A>0 in m⁻¹ gives a constant h. For ρ=√(t²−x²), t>|x|, φ=(3B/2)ρ^(2/3), B>0 in m^(-2/3), use t=ρ cosh χ and x=ρ sinh χ. Then X=B²ρ^(−2/3), U^ρ=1/√X, √|det g|=ρ and √|det h| U^ρ=ρ X^(3/2)=B³. The divergence again vanishes, while h varies. Along a radial U curve dσ=Bρ^(−1/3)dρ=dφ. The boundary ρ=0 is excluded.

## F04 · Residual freedom and singular cases

For ψ=F(φ), F′>0, the current becomes F′³ times the original current. On shell its g-divergence is −3F′²F″X². Thus only affine increasing maps work on the attained interval. A slope a multiplies h by a² and dσ by a. It changes the solution normalization and generally the action, so this is not automatically a gauge identification. X=0 collapses h even for a nonzero null gradient. A constant field also fails. X<0 gives no timelike gradient for g. No smooth global time function has been derived from an arbitrary causal class.

## F05 · What is being measured?

Even within X>0 a possible instrument law counts ∫f(φ)dσ/(2π) for any positive dimensionless f. Under the same conformal change every such count is invariant. Along U from φ=0 to 1 the choices 1 and 1+φ predict counts in ratio 2:3. Both agree at the first event in instantaneous rate. This test assumes an ideal phase readout with negligible disturbance. [R405](../R405/NOTES.md) varies the proposed coupling and shows when the vacuum argument breaks down. No seconds, universal coupling, thermodynamic state or clock accuracy have been obtained.

**Precedent.** Chamseddine and Mukhanov, [Mimetic Dark Matter, eq. 1](https://arxiv.org/pdf/1308.5410#page=1), use a gradient-built conformal metric with opposite signature convention and different gravitational dynamics. No priority claim. Under our field equation the obstruction to an operational conclusion is

    div_h U=0,  dφ(U)=1,  N_f=(2π)⁻¹∫f(φ)dσ,  f undetermined.
