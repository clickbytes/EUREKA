# R414 · A polynomial pressure law and its singular edges

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-369 · conditional E1. Pinned dependencies in the plan. [Constrained stream](../R411/NOTES.md) · [weighted stress](../R412/NOTES.md) · [energy test](../R413/NOTES.md) · [density channel](../R410/NOTES.md). This is an analytical comparison **inside a trial constitutive family**. The structure restriction and objectivity definition supply no measured material pressure function.

2026-12-25 UTC, 03:02. Started with a positive quadratic pressure correction and kept the full current instead of updating only the Euler force. The shortcut identifying the fixed-H pressure slope with the relative characteristic fails once both subsystems respond.

## F01 · Specify the law and the measured channel

In the [R411](../R411/NOTES.md) flat representative, signature −+++, x⁰=t in metres, take a conserved smooth isentropic flow of rest number density ρ in m⁻³ and future unit velocity u. The dimensionless scalar has H=√(−g⁻¹(dφ,dφ))>0 in m⁻¹, n=−grad_g φ/H future, and z=ρ/H³>0. Use the specified dimensionless action density in units of ℏ,

    L=H⁴[C−F(z)],       F=fz+λz²,        C>0,  f>0,  λ≥0.

Here C,f,λ are dimensionless model coefficients. In ordinary laboratory units a density in m⁻⁴ gains a factor ℏc for J/m³. The rest chemical scale μ=H F′ is in m⁻¹. There is no velocity entrainment term, gravitational response, entropy production or injected flux. Use smooth periodic spatial data or compact interior tests with no boundary flux through the integration surface. Background φ=At, A>0 in m⁻¹, ρ=ρ₀>0 constant and u=n at rest solves both current equations. Coefficients below use z=ρ₀/A³. A change of basis or common positive Weyl representative transports ρ,H with weights −3,−1 and leaves z unchanged. Altering ρ₀ at fixed A changes the preparation. Changing λ changes the trial law.

At fixed H the matter energy density in units ℏcH⁴ is F and pressure is zF′−F=λz². The derivative ratio of these is b=2λz/(f+2λz) in [0,1). The total rest energy and pressure in these units are 3K and K by [R412](../R412/NOTES.md). At co-motion

    F′=f+2λz,   K=C+λz²,   h=z(f+2λz),
    G=4K−h=4C−fz+2λz²,    D=G−zG′=4C−2λz².

Thus the pressure contribution changes both the scalar source and the particle force. At λ=0 the derivative b vanishes while F′=f remains positive. Applied to the geometric density readout of [R410](../R410/NOTES.md), R below is the first variation of ln z. Actual composition, chemical clock rates and spatial resolution need their own calibrations.

## F02 · Propagating and positive domains

Write φ=A(t+εψ), q=∇ψ, p=ψ_t, r=δρ/ρ₀, v the spatial velocity perturbation divided by c in physical units, w=v+q, R=r−3p. All perturbation variables are dimensionless except ψ in metres. Restrict q to exact gradients with zero mean on a periodic domain. The common linear system including the scalar source is

    3p_t=div q−div w−R_t,       q_t=∇p,
    D R_t=−G div w,             w_t=−b∇R.

To check the last equation independently, δ ln μ=p+bR gives v_t=−∇(p+bR), and addition of q_t removes the common term. The first current is H³G n. Its variation in units A³ is (3Gp+zG′R,−Gq). Eliminating 3p_t by number continuity yields D R_t=−G div w without division.

On the regular branch D≠0 and K>0 put θ=G/D and d=h/(4K). Use these local dimensionless abbreviations only in this note. With P=p+dbR and J=−q+dw,

    3P_t=−div J,     J_t=−∇P,
    R_t=−θ div w,     w_t=−b∇R.

Indeed G=4K(1−d) and D=4K(1−3db). The inverse p=P−dbR, q=dw−J is bounded at fixed finite coefficients. It carries curl J=d curl w and the zero-mean condition for q. A divergence-free part of w survives as a stationary mode. No unrestricted transverse scalar gradient is added.

For later controls write the auxiliary energy and flux explicitly:

    E_lin=3P²+|J|²+b R²+θ |w|²,
    ∂ₜE_lin+2 div(PJ+bθRw)=0.

This follows by taking dot products with the matching unknowns and using the product rule. Under the periodic or vanishing-flux boundary assumption the spatial integral is constant. E_lin is dimensionless in these variables, with integral in m³. It is a comparison norm. Interpreting it as a thermodynamic energy or a second variation of the microscopic Hamiltonian would need another derivation. It is positive definite in all displayed variables for b>0 and θ>0. At an individual fixed state the norm also controls p,q,r,v by the bounded inverse. For constant coefficients spatial derivatives satisfy the same law. This eliminates the equal-order density loss of [R407](../R407/NOTES.md) on that regular branch. It does not imply a bound uniform in coefficients or over nonlinear backgrounds.

The common longitudinal squared speed in units c² is 1/3 and the relative one is y=bG/D from a second time derivative of R. Positivity of the comparison energy requires λ>0, G and D of the same nonzero sign in this family. To avoid signed kinetic coefficients choose the stricter branch G>0,D>0, in particular 0<h<4K. On that branch the requirement y≤1 is D−bG≥0, with

    (f+2λz)(D−bG)=4C f−8λ²z³.

The cancellation of the terms 8Cλz and 2λfz² is exact. At the comparison speed bound equality is allowed and the speed reaches c. Positivity of matter energy, pressure, compressibility and even the co-moving total stress do not by themselves imply this speed bound. A negative pair G,D could still yield a mathematical energy with θ>0. A separate kinetic-sign and physical admissibility analysis would then be needed. The selected positive branch is sufficient for the present question. At G=0, D=0 or b=0 inspect the original undivided system in F04–05.

## F03 · An entire regular interval and one exact state

Set C=f=1, λ=1/8. Then

    K=1+z²/8,    h=z+z²/4,    b=z/(4+z),
    G=4−z+z²/4=3+(z−2)²/4,    D=4−z²/4,
    D−bG=(16−z³/2)/(4+z).

For 0<z≤∛32 all three conditions G>0, D>0, 0<bG/D≤1 hold. The endpoint ∛32 lies below 4 and achieves y=1. In particular at z=1,

    K=9/8,       h=5/4,      F=9/8,       F′=5/4,
    G=13/4,      D=15/4,     b=1/5,       d=5/18,       θ=13/15.
    y=13/75,     1/3−y=4/25,     db=1/18.

The moving common wave and the relative wave have distinct exact speeds c/√3 and c√(13/75). The derivative b=1/5 by itself would overestimate y. The corresponding equilibrium pressure of the material component is ℏc A⁴/8 and total rest energy density is 27ℏc A⁴/8 at this state.

Take a periodic positive wavenumber k in m⁻¹, s=√(13/75) and ξ=k(x−st). The relative preparation

    R=cos ξ,        w=(b/s)R e₁,      ψ=db sin ξ/(sk),
    q=dw,           p=−dbR,            r=(1−3db)R,    v=(1−d)w

has P=J=0 identically. Its potential is single valued on each periodic wavelength. Since s²=bθ, direct differentiation verifies both first-order equations in the relative block. The ordinary density response is r=(5/6)R. The trial gradient-rate response on a common lab gate is p=−R/18 with the sensitivity hypothesis of [R410](../R410/NOTES.md). This matches one ratio in [R415](../R415/NOTES.md) without implying equality of the two inferred equations of state. [R412](../R412/NOTES.md) shows that the total linear stress variation vanishes for this preparation even while both relative variables oscillate. A total energy measurement alone cannot determine the missing amplitude. The positive comparison norm above remains nonzero.

The nonnegative quadratic law is a mathematical witness of an open subluminal region containing z=1. It imposes no measured compressibility, material binding or universal phase law. The local Weyl weight of H⁴F dV_g cancels by construction. The [STO description principle](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) does not specify C,f,λ or the detector. Fixed dimensionless parameters and matter transport must be assessed separately under its [stronger structure requirement](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule).

## F04 · Controls beyond the allowed speed and positivity window

**Real but too fast.** Retain C=f=z=1 and set λ=15/8. Then G=27/4, D=1/4, b=15/19 and y=405/19>1. Positive energy in the stated norm and a matter-only derivative below unity coexist with a spacelike characteristic of the coupled model. This control fails a requirement that every perturbation propagate within the chosen metric cone. The prescribed model gives no reason for such a branch to be allowed in STO.

**No positive propagation bound.** Take C=z=1, f=6, λ=1/4. The coefficients are G=−3/2, D=7/2, b=1/13, giving y=−3/91. For any nonzero longitudinal k take R=cos(kx)exp(γt), γ=|k|√(3/91). Then w=−(b/γ)∇R and P=J=0. Its time derivative gives −b∇R, while −θ div w=−bθk²R/γ=γR. Reconstruct p=−dbR and q=dw with ψ=−dbR/γ. The initial gradient constraint holds and q_t=∇p. Growth in the first-order coefficients is arbitrarily fast as k increases. No uniform equal-order stability estimate on this full branch is possible. At fixed k the linear approximation stops when the scaled perturbation becomes large. There is no nonlinear collapse conclusion.

**Admissible endpoints of the trial law requiring another analysis.** At C=f=z=1 and λ=2, D=0 and G=7. The undivided equation imposes div w=0. Its time derivative implies ΔR=0 since b=4/5. For periodic data a nonconstant R cannot be freely launched. The usual inverse fails. At C=z=1, f=5, λ=1/2, G=0, D=3 and b=1/6. Then R_t=0, w=−bt∇R for zero initial w, displaying a velocity derivative loss instead of a propagating relative wave. Taking p from the continuity equation is necessary. A zero P,J realization has p=−dbR time independent and q=dw. At z=0 the fractional density variable and the material channel disappear. At H=0 the velocity normalization fails. At k=0 the displayed traveling potential is not applicable.

**Equal speeds.** At C=f=z=1, λ=1/4, one gets b=1/3 and G=D=7/2. For the common variables and relative variables the two wave equations have equal squared speed 1/3. The invertible transformation in F02 still supplies two independent controlled sectors. Speeds alone cannot separate them. Taking C=z=1, f=8, λ=2 would instead make G=D=0, eliminating the scalar first-order row. An argument dividing by G or D at that coincidence would be invalid.

## F05 · How the dust limit loses uniform control

Keep fixed C=f=z=1 and send λ down to zero. Then G/D→3/4, b→0⁺, d→1/4, y→0⁺. The ratio θ/b diverges. A positive energy for each small λ does not give a lower bound independent of λ on the R coefficient. Normalize the empty-stress preparation P=J=0 and take one periodic mode with R(0)=0, w(0)=W sin(kx)e₁ where k>0 is allowed by the box and W is dimensionless. For s=√(bθ)>0 the exact solution is

    w=W cos(skt) sin(kx)e₁,
    R=−(θ W/s) sin(skt) cos(kx).

Then w_t=−b∇R and R_t=−θ div w. The reconstructed potential ψ=−d W cos(skt) cos(kx)/k gives q=dw and p=−dbR as required. For each fixed k and finite t, sin(skt)/s→kt, recovering R=−(3/4)Wkt cos(kx) in [R406](../R406/NOTES.md). For fixed λ the worst relative amplitude against the initial velocity amplitude is √(θ/b). By varying positive periodic k, a quarter oscillation can occur within any supplied positive time span. The required k may grow as λ decreases. This proves loss of a coefficient-uniform estimate for this controlled model and norm without invoking a simulation. The high-frequency challenge is a statement about the stipulated continuum, with no supplied material ultraviolet cutoff.

Another limit behaves differently. Hold z=1, C=1 and f=4 fixed, so the limiting dust has tuned total. Then G=2λ, D=4−2λ, b=2λ/(4+2λ) and θ/b→1. For small positive λ both coefficients of the relative pair tend to zero proportionally. Dividing the relative energy by b for each fixed background yields a bounded comparison with coefficients 1 and θ/b staying positive and finite. At λ=0 the limiting undivided equations give R_t=w_t=0. Missing this exception would incorrectly predict dust drift for the tuned branch. Removing λ while fz>4C gives a negative limiting θ, so sufficiently small positive λ lies in the unstable domain instead.

2026-12-25 UTC, 03:04. Rejected the proposed identification of b itself with the response speed and retained the failed compressibility-only test. The untuned and tuned limits select different continuity controls. The exact branch comparison uses hand bounds for arbitrary periodic modes.

**Disposition.** A positive quadratic pressure term can remove the dust derivative defect near an aligned state under a specified density and coupling range. The same polynomial family can instead give a superluminal, algebraically constrained or unstable branch. These are trial constitutive choices. Nothing here supplies a matter law or experimental conclusion.

**Next constraint.** Before allowing extra relative-motion interactions, identify which microscopic equation of state would justify a finite operating density interval and a measured response for both channels. Then relax co-motion while retaining the same preparation and audit the new principal terms separately.

2026-12-25 UTC, 03:04:49. The exact coefficient checks, positive wave, singular endpoints, growing solution and two dust limits passed. The uniform family estimates and the high-frequency challenge use hand inequalities. For z=1, C=f=1, λ=1/8, the matched energy coefficient of the field projection in [R412](../R412/NOTES.md) is d=h/(4K)=5/18.
