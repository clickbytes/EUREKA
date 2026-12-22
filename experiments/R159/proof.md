# R159 · Compensated inertia

## 1. Conditional model

At fixed internal state in one lab let r=√(1−v²/c²), γ=1/r, U=U₀+x=B+M and b=B' in [0,1]. All state variables U,x,B,M,J are in J. Extend R157 §6 and R158 C by the extra hypothesis L=−B−Mr+J(x)β²/2 with β=v/c. Require M>0, γ³M+J>0 and |v|<c. Legendre transformation gives

    p=L_v=v(γM+J)/c²,    H=pv−L=B+γM+Jβ²/2,    c²m_i=c²p_v(0)=M+J.

Thus c²m_i−U=J−B. Incremental equivalence along an interval iff J'=b leaves a constant J−B. Absolute equivalence further requires zero constant. For a finite retained Q=Δx>0 write m=ΔM, j=ΔJ and b̄=1−m/Q. Compensation of this gap requires j=Q−m. Smooth bumps inside the interval preserve all endpoint data, so pointwise compensation needs more observations.

## 2. Matched transfers

For identical initial and final nonzero velocity account for all support work and impulse. With independent Q and the above receiver law, define P=c²Δp/v in J and E=ΔH. Then

    P=γm+j,     E=Q+(γ−1)m+β²j/2,
    j=2[Q−E+(1−r)P]/(1−r)²,    b̄=1−r(P−j)/Q.

The determinant in (E−Q,P) ordering is (γ−1)²/(2γ)>0. Check 0≤m≤Q and admissible endpoint Hessians. For exact v the sharp independent box error radius of j before physical clipping is 2[δQ+δE+(1−r)c²δp/|v|]/(1−r)² by linearity. Energy errors grow as |β|⁻⁴ and impulse errors as |β|⁻³ near rest. At rest E=Q and Δp=0. A common positive gain on Q,E,P preserves b̄ and j/Q but scales j. Unrelated gains can fake a residual.

## 3. First moving difference

With m=Q−j the deviations from standard transfer are

    P−γQ=−(γ−1)j,     E−γQ=−(γ−1−β²/2)j.

For j≠0 the impulse discrepancy begins at −jβ³/(2c), the energy discrepancy at −3jβ⁴/8. With compensation and zero stress one speed gives j=(γQ−P)/(γ−1). Two impulses at distinct magnitudes give m=(P₂−P₁)/(γ₂−γ₁), j=P₁−γ₁m even without compensation. Their conditioning depends on the span.

## 4. Stress and two protocols

P086/F01 for an extra stationary subsystem boosted along the same axis gives additional terms γ_i s_i in P and γ_i β_i² s_i in E. Here s_i is its signed longitudinal integrated momentum flux change in J and rest energy is already accounted in Q. Require zero rest energy flow and matched cuts. This additive error model does not establish a physical realization of J.

Even if s_i varies by trial the terms cancel within each pair since vΔp=β²P. Define

    Z_i=(Q+v_i Δp_i−E_i)/(1−r_i)=m+(1+r_i)j/2.
    j=2(Z₂−Z₁)/(r₂−r₁),     m=Z₁−(1+r₁)j/2.

Only distinct nonzero speed magnitudes count. With a single pair changing j by h, m by −(1+r)h/2 and s by (1−r)h/2 preserves both observations. A second impulse alone can be absorbed in its new stress. With common s the two impulses recover intercept j and slope m+s. One E then gives m via Z and hence s. Three scalars are minimal for three unrestricted interior unknowns by rank. With γ₁=5/4, γ₂=5/3, Q=10, m=8, j=2, s=1, the observations are P₁=53/4, P₂=17, E₁=1281/100 in J.

Under compensation the stronger one-pair test is

    E−vΔp−rQ=(1−r)²j/2.

With exact speeds define d_i=1/(1−r_i). The sharp independent box radius for two-pair j is

    2[|d₂−d₁|δQ + Σ_i d_i(δE_i+|v_i|δp_i)]/|r₂−r₁|.

The same Q error enters once. Holding recorded E,Δp,Q fixed gives ∂Z/∂v=[Δp−Zv/(c²r)]/(1−r). A timing error changes both Z and r. Unpaired transfers or missing terms with E_extra−v p_extra nonzero can fake the signal. A third speed tests collinearity of (r,Z).

## 5. Physical premises and existing measurements

P086/F05 cancels total stationary stress for an isolated conserved localized complete device with vanishing boundary terms. If the modeled body itself transforms as an ordinary four-vector of rest energy U at one nonzero v, then H=γU requires J=2γB/(1+r), and p=γvU/c² requires J=γB. Both imply B=J=0 at that state. Enforcing this at every state implies b=0. Enforcing only standard increments between two states gives ΔB=ΔJ=0, leaving absolute constants.

The time-matters process rate is a separate observable. With variable J the fixed-p derivative is −L_x=b+(1−b)r−J'β²/2. Equating it to the original rate b+(1−b)r requires J'=0 at nonzero v. Together with incremental compensation this selects b=0 if both couplings refer to the same process.

Rainville et al., Nature 438 (2005), [publisher abstract](https://www.nature.com/articles/4381096a), DOI 10.1038/4381096a, consulted 2026-12-22 via abstract search for Rainville direct mass energy silicon sulphur. Atomic mass differences and gamma wavelengths for silicon and sulphur give a combined dimensionless residual 1−Δmc²/E of (−1.4±4.4)×10⁻⁷. Only if mass and binding differences map to this same inertia increment and Q with matched signs would that residual equal b̄−j/Q. Every compensated model predicts zero for this combination. The abstract supplies no matched moving P and E channels. No separate empirical estimate of j or b follows.

Source premises at 51f8a3b via R157 and R158, especially time-matters proofs/D1-068.md and SPECIAL-THEORY-OF-OBJECTIVITY docs/moving-calorimeter.md. Full pins in baseline.txt. All numerical transfer examples are constructed.

## 6. Three speeds without independent Q

Let Y_i=E_i−v_i Δp_i. For the same endpoints its entire dependence on r is

    Y(r)=Q−m−j/2 + mr + jr²/2.

Write D_ik=(Y_k−Y_i)/(r_k−r_i). Three distinct speed magnitudes give j=2(D₂₃−D₁₂)/(r₃−r₁), m=D₁₂−j(r₁+r₂)/2 and Q=Y(1). This last operation extrapolates the calibrated polynomial. With two settings a small multiple of (r−r₁)(r−r₂) preserves both observations while changing j. Free individual stresses can absorb the corresponding momentum changes. Thus three settings are minimal in the unrestricted interior with unknown Q. With the section 4 controls the polynomial is (1+8r+r²) J. At r=4/5,3/5,1/2 the readings are 201/25,154/25,21/4 J. They return m=8 J and j=2 J. At a fourth speed test the predicted Y before interpreting the coefficients.

An unknown common additive offset in E shifts only the intercept and confounds Q and hence b̄. The curvature and linear term survive. With independent Q one can test compensation m+j=Q. If compensation is imposed instead, Q=m+j follows by assumption. A common multiplicative gain on both channels scales all three coefficients. A relative gain mismatch breaks stress cancellation and arbitrary quadratic drift can mimic j. Even exact transfers identify changes, leaving the absolute J anchor open.
