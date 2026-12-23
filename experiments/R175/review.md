# R175 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) c1b566f. [STO S2–S3](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py) at 27f8d868ed16cc121bd908dd641cb5859611d6a4 assumes proportional rates and a static mass in S3. Time dependence and independent gap laws are separate extensions. All paths and derivatives below use the same local laboratory.

## F01–F02 · Sign and energy

For either partial derivative ∂, dividing ∂[L(aᵢ+bᵢx)] by mᵢc² gives ∂mᵢ/mᵢ = ∂L/L + fᵢ ∂ ln x, where fᵢ = bᵢx/(aᵢ+bᵢx). Thus μ = f_A−f_B multiplies ∂ ln x in the mass ratio. Proportional coefficient pairs give μ = 0. Multiplying L and v by the same positive field leaves both ratios x and m_A/m_B unchanged but can change each individual acceleration.

Write w = ż. Differentiating momentum gives mẇ + w m_t + w² m_z. Subtracting the spatial derivative of the prescribed Lagrangian leaves

    mẇ + w m_t + (c²+w²/2)m_z = 0.

Each term is a force. At release w = 0 the acceleration points toward decreasing mass. Constant mass gives no acceleration. Spatially uniform time dependence conserves mw, not generally w. Direct substitution into the derivative of E = m(c²+w²/2) gives dE/dt = (c²−w²/2)m_t in J/s. Static fields conserve E. This checks only the assumed low-speed action.

## F03 · The null relation can lose information

Let G = ∂_z ln x, A = ẇ_A−ẇ_B at rest and P = ∂_z ln S for positive clock ratio S(x). Write κ = xS′/S. Then (A,P) = (−c²μ,κ)G, so κA + c²μP = 0 in acceleration units. If κ ≠ 0, recovering A from P requires the local ratio μ/κ, including its sign. Proportional rates give A = −c²P even where both sensitivities vanish. With μ = 0, A is zero regardless of κ. With κ = 0 and μ ≠ 0, P must vanish and leaves A free. With both zero the null equation alone accepts every pair, while the model permits only (0,0). A zero field gradient also produces (0,0).

For positive mass factors (x,1) and gap factors (1,x), μ = 1 and κ = −1, reversing the proportional-rate inference at any G ≠ 0. Replacing the gaps by (1,1) hides the same force difference altogether. If the gaps depend separately on another varying field, the single-input null relation needs a new premise.

## F04 · A whole path can miss the gradient

Use constant L, v = Lx, mass factors (x,1) and S = x. For a known differentiable path Z(t), compare x₁ = exp(ωt) with x₂ = exp(ωt + λ[z−Z(t)]), where ω is in s⁻¹ and λ in m⁻¹. Both log drifts along the path equal ω exactly. Their co-located rest-release differences are 0 and −c²λ. Setting ω = 0 and Z constant produces two stationary fields. For a known stationary field, a moving sample instead yields P from drift divided by nonzero speed. A stationary sample cannot do that.

## F05 · Sharp rectangular error image

At one event put T = ∂_t ln S and dᵢ = T + UᵢP. With D = U₁−U₂ ≠ 0, subtraction gives P = (d₁−d₂)/D and T = (U₁d₂−U₂d₁)/D. Under independent admissible additive slope errors |eᵢ| ≤ εᵢ, the projected absolute error radii are

    P   (ε₁+ε₂)/|D|
    T   (|U₂|ε₁+|U₁|ε₂)/|D|
    A   c²|μ/κ| (ε₁+ε₂)/|D|   for calibrated κ ≠ 0.

Opposite endpoint errors attain the P bound. Signs matching the coefficients −U₂,U₁ attain the T bound. These projections need not be jointly attained. For signed speeds +U,−U with U > 0, T is the average, P the difference divided by 2U. Equal common additive errors cancel from P. When κ ≠ 0 the two derivatives can vary freely at a fixed state by choosing local exponential profiles for x. Thus the radii are sharp for the stated unrestricted slopes, without extra field constraints. When κ = 0 both true slopes vanish, requiring each observed slope to contain zero in its error interval. No slope error radius then bounds A for μ ≠ 0. For μ = 0 the model fixes A = 0.

For κ ≠ 0 at equal speeds, consistency requires overlapping measured slope intervals. A common true drift leaves P arbitrary by adjusting T, absent another constraint. Distinct speeds with both exact drifts zero force T = P = 0. This inversion cannot combine different events without an additional transport law.
