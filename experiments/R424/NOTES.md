# R424 · The finite clock of R421 is linearly stable without lines; lines bring back the R407 clumping

E-379 · conditional · [plan](PLAN.md) · [check](check.py). Not blind. Reviewed once ([review](review.md)); corrected; the corrected text was not read again. Parents [R421](../R421/NOTES.md), [R417](../R417/NOTES.md), [R407](../R407/NOTES.md), [R411](../R411/NOTES.md).

## Verdict

1. Medium plus wall: **no exponentially growing mode, for any angular number** (uniform linear drifts remain). The plan's fail condition is not met. This is linear stability of an ideal model, not nonlinear stability.
2. With the oscillator lines: the lines add no growth to the wall or to the medium velocity and pressure beyond the uniform drifts of F02, but the line density can grow linearly in time, at the same rate as in R407. The wall does not remove it. It is not exponential.
3. A conformal line pressure can turn the static density defect into a wave only if 0 < α < 1. Trace stays zero; the aligned lines are then no longer stress-free. This is shown in the bulk only; the wall problem with this pressure is not solved.

## Premises

Flat space, c = 1. Medium P = C X², perfect potential flow, inside a sphere of radius R at rest. Wall: Nambu-Goto membrane, tension = surface energy = σ, nothing outside. Postulated as in R421: field and lines exist only inside, the membrane action does not contain the field. Balance P = 2σ/R, so h = e + P = 4P = 8σ/R. Perturbation φ = A(t + θ), r = R + η.

## F01 · Medium alone

Second order in θ: C A⁴ (6θ_t² − 2|∇θ|²). So

    θ_tt = ∇²θ/3,   c_s = 1/√3,   velocity v = −∇θ,   δP = h θ_t.

## F02 · Sphere with wall

At r = R: kinematics η_t = −∂_r θ, and normal force

    σ [η_tt + (l−1)(l+2) η/R²] = h θ_t.

The curvature sign follows from expanding −σ·area + P·volume to second order. For l = 0 it is −2η/R² (a sphere with fixed pressure wants to run away). With θ ∝ j_l(kr) Y_lm, ω = k/√3 and x = kR, the parameters drop out:

    [3(l−1)(l+2) − x²] j_l′(x) = 8 x j_l(x).

First nonzero roots (numeric control): x = 2.457 (l = 0), 3.972 (l = 1), 1.447 (l = 2).

**Why nothing grows.** The linear equations conserve

    H = (h/2)∫(3θ_t² + |∇θ|²) dV + (σ/2)∮[η_t² + (|∇_Ω η|² − 2η²)/R²] dS

and the charge Q = 3∫θ_t dV + ∮η dS. A solution growing like e^{λt}, Re λ > 0, must have H = 0 (as a Hermitian form) and Q = 0.
- l ≥ 1: every term of H is nonnegative, so θ_t = 0 and η_t = 0, hence λθ = 0 and λη = 0.
- l = 0: Q = 0 gives ∫θ_t = −Sη/3, with S the area. By Cauchy-Schwarz (3h/2)∫θ_t² ≥ h S² η²/(6V). The total potential is at least 3σSη²/R² > 0. So θ = η = 0.

Hence all frequencies are real. First subtract the neighbouring equilibrium (θ ∝ t, η constant) that carries Q. Then the energy norm stays bounded. It does not bound a uniform translation or boost (l = 1), which grows linearly.

**Controls.**
- l = 0, static, fixed charge: the form equals E″(R) η²/2 = 12πσ η², as in R421.
- l = 1: the wall potential vanishes. A uniform translation or boost costs no restoring force (drift η = Vt cos ϑ, a linear growth that is just motion). Momentum: fluid h𝒱V plus wall σSV/3 (𝒱 volume, V speed) equals E V. This agrees with wall inertia σ (surface energy σ, in-plane enthalpy zero, only normal motion counts).
- Other zero modes: a constant θ, and a shift of charge to a neighbouring equilibrium (θ ∝ t, η constant).
- As a formal control with h = κσ/R and c_s² = 1/3 kept, breathing is stable only for κ > 2. Here κ = 8. The check finds a growing root for κ = 1 and for a flipped sign (κ = −8).

## F03 · With the lines

Use the reduced line action −W∫H ds, with W fixed on each line and uniform line density and weight in the background. It gives the same path and field equations as R417. Up to a total derivative the second order is (WA/2)|w|², with w = v_line + ∇θ, the velocity of the line relative to the field. Lines are not ordinary dust (no stress when aligned), but this gives

    w_t = 0,
    3θ_tt = ∇²θ − α ∇·w,   α = ρW/(4CA³) = ΣW/N,
    r_t = ∇²θ − ∇·w,        r = δρ/ρ.

Lines must not cross the wall: w_r = 0 at r = R. This follows from zero normal shift current (for J ≠ 0) together with no crossing. Since w_t = 0, it is a restriction on initial data. The action gives no rule for a line that hits the wall.

Then θ = θ_s + θ′ with ∇²θ_s = α∇·w, ∂_rθ_s = 0 at the wall (solvable because ∮w_r = 0), η = 0, and θ′ obeying exactly the F02 problem. So the mode frequencies do not change, and

    r(t) = r(0) + 3[θ′_t(t) − θ′_t(0)] + (α − 1) t ∇·w.

The middle term is bounded by H. The last grows unless α = 1 or ∇·w = 0. It does not enter the stress (δP = hθ_t), so the wall does not feel it.

**Against R407.** Same formula and coefficient. w is static, so data supported well inside the ball never meet the wall. For a ripple w ≈ w₀ sin(Kz) e_z, cut off smoothly well inside the ball, the contrast reaches order one at t ≈ 1/(|α − 1| K w₀), sooner for finer ripples. So the solution map loses one derivative, as in R407. Linear theory ends there; line crossing was not studied. This is also how free pressureless particles behave (α → 0), so it is not an exponential instability. It does mean the arrangement of the oscillators is not held in place.

## F04 · Smallest repair tried

Give the lines the conformal pressure of R411, F(z) = f z + λ z^{4/3}, λ > 0, z = ρ/H³. From R411's coefficients D = 4C, G = 4C(1 − α) with α = f z/(4C), and the static defect becomes a wave with speed² = b(1 − α), b = zF″/F′ ≤ 1/3.
- 0 < α < 1: real speed, the drift in ρ is gone for longitudinal data (b(1 − α) < 1/3, so the wave cannot resonate with sound). Transverse w stays static but makes no density change.
- α > 1: imaginary speed, exponential growth. Worse.
- α = 1: R411 gives G = 0; the relative velocity then grows instead. Not repaired.

Cost: L = H⁴[C − F] is still Weyl invariant, so the interior trace stays zero. But aligned lines now carry energy and pressure, wall radius changes, and the pressure law is a new postulate. The wall problem with this pressure was **not** solved.

## Limits

Ideal thin wall; postulated boundary; flat space; no gravity, dissipation or quantum effects. Linear only. Completeness of the normal modes and well-posedness are assumed (standard for this kind of system, not proved here). No literature search on this mode problem; no novelty claimed. α > 1 needs negative field charge J. At α = 1 the smoothed charge gives no boundary condition at linear order; the pointwise condition η_t = −∂_rθ was used.

## Failed attempts

- First check of the line action used the wrong total-derivative bookkeeping and failed; corrected.
- The E″-type positivity argument alone does not cover the lines: their conserved form contains −αhw·∇θ and is not positive for α > 1. The split θ = θ_s + θ′ was used instead.
