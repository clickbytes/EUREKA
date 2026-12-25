# R405 · Independent variational and boundary audit

2026-12-25 UTC, 02:59. Reviewed [plan](PLAN.md), [derivation](NOTES.md), [bare geometry](../R401/NOTES.md) and [mass compensation](../R392/NOTES.md). Positive H, positive smooth f, fixed metric representative and fixed paths in the field variation are essential. A fixed endpoint position does not itself impose a zero scalar variation at that position.

Take a compactly supported scalar test ψ. The matter response for one curve is

    δI_line=−∫ [f n·dψ+f′Hψ] ds
           =−∫ n·d(fψ) ds
           =⟨div_g(ρn), fψ⟩.

The second equality uses n·dφ=H. It is also possible to differentiate the derivative term first and get div_g(ρf n)−ρf′H. The product derivative cancels exactly the explicit f′H. The bulk derivative is −4C X grad_gφ·dψ, giving +4C div_g(X grad_gφ) after integration. The line density has units m⁻³ since it integrates against a four-volume to give length. Thus both contributions have units m⁻⁴ and the sign of the [R401](../R401/review.md) sourced expansion is positive with this convention.

A second way to see the endpoint condition is to decompose n−u along and transverse to the path. Since ∫u·d(fψ)ds is a boundary difference, alignment n=u eliminates all interior scalar variations. For a single smooth isolated off-axis segment with w≠0, choose a local path tube and a smooth test vanishing on the central path with derivative in the w direction there. With positive bump weight on the segment the transverse integral has one sign. Such a line contribution cannot disappear by the endpoint term. Several overlapping species or a smooth density can cancel differently, so this challenge applies to an isolated branch. A product of a singular distribution with a singular backreacting self-field would require a new solution concept.

With φ=At, n=(1,0,0,0), constant f and a translating smooth profile ρ=ρ₀[1+ε sin(k(x−βt))], the material current Γρ(1,β,0,0) has zero divergence because ∂ₜρ+β∂ₓρ=0. The proposed scalar source is f∂ₜρ, which equals −fβkρ₀ε at the origin. It cannot coexist with exactly D=0 at that event. Making ρ small yields a small weak residual but does not establish a uniform nearby solution. With f_B/f_A=exp(αφ), release at u=n eliminates the transverse projection even while the phase ratio changes. A tilted common u samples a nonzero projected logarithmic force with the stated minus sign. These checks use ideal material readouts. They give no independent experimental claim.

02:59 UTC. R401 provides a candidate h and a vacuum current identity. The combined scalar and matter functional here is an extra trial hypothesis. Its variation constrains the expansion in h, leaving the normalized-gradient geodesic identity intact. There is no conflict between the two conditional statements.
