# R189 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 13b9ba4. Use [R184](../R184/review.md) for the radial work convention, [R185](../R185/review.md) for the thermal boundary and [R188](../R188/review.md) for the two-body invariant. Below E is receiver rest energy, U radiation energy, and V_c cavity volume. The donor rest energy is V.

## F01 · Balanced endpoints

The tension σ = αW/A obeys W/A ≥ |σ|, with equality at α = 1. Pressure balance p = 2σ/R and 3V_c = AR give

    U = 2αW,     E = (1+2α)W,     θ⁴ = 2αW/(κV_c).

Here W and U are in J, σ in J/m², κ in J/(m³ K⁴), and S = 4U/(3θ) in J/K. Thus E scales as R^(2α), θ as R^[(2α−3)/4] and S as R^[3(2α+1)/4]. For a fixed radiation entropy perturbation, U varies as 1/R instead. The second radial derivative of U+W at balance on that perturbation is (1+2α)U/R² > 0. This test neither constrains the entropy of an absorption event nor supplies a relaxation mechanism.

## F02 · Inverse endpoint map

With y = 1+Q/E₀ > 1, the unique positive balanced ratios for the same wall parameters are

    R₁/R₀ = y^[1/(2α)],
    θ₁/θ₀ = y^[(2α−3)/(8α)],
    S₁/S₀ = y^[3(2α+1)/(8α)].

Their signs are expansion, cooling and increasing entropy. Direct substitution yields ΔU = 2αQ/(1+2α) and ΔW = Q/(1+2α). A rigidly constrained radiation volume with unchanged wall energy and no constraint work gives θ₁/θ₀ = (1+Q/U₀)^(1/4) > 1. The constraint supplies a reaction absent from the free sphere.

## F03 · Heat capacities and stability

At balance dW = σ dA = p dV_c, so dE = dU+p dV_c = θ dS. Independently, θS/E = 8α/[3(1+2α)] and the logarithmic entropy exponent in F02 gives the same derivative. The family derivative and the fixed-volume radiation capacity are

    C_eq = 8αE/[(2α−3)θ] < 0,       C_rad = 4U/θ > 0,
    |C_eq|/C_rad = (1+2α)/(3−2α).

For a rigid bath with β = C_b/C_rad the R185 radial stiffness in units U/R² is 2α−3 + 4/(1+β). Hence C_b < |C_eq| gives positive stiffness, larger capacity gives negative stiffness and fixed temperature gives a negative sign. Equality only cancels the quadratic term. With α = 1 the rigid photon bath of volume 3V_c at the comparison event gives the R185 cubic fold. That outcome cannot be inferred for an arbitrary bath from its capacity value alone. No bath is required for the two absorption endpoints.

## F04 · Recoil and reachability

For donor loss D, define A_D = D(2V−D), packet mean magnitude r and energy J_p. Conservation gives

    J_p = A_D/[V+√(V²−(1−r²)A_D)],
    Q = √[E₀²+2(E₀+V)J_p−A_D]−E₀.

For 0 < D < V this is on the future timelike donor branch. The allowed cap interval max(0,μ) ≤ r ≤ 1 maps continuously to decreasing Q. Temperature decreases with Q, so the single ray gives the warmest final endpoint, still cooler than initially. A zero mean permits the coldest endpoint Q = D only when μ ≤ 0.

For α = 1, V = 5, E₀ = 4 and D = 1 in joules, U₀ = 8/3 and W₀ at the initial area is 4/3. A balanced packet carries 1 J, leaving rest energies 4 and 5 J. The receiver has y = 5/4 and ratios √(5/4), (5/4)^(−1/8), (5/4)^(9/8) for radius, temperature and entropy. One ray carries 9/10 J. The lab energies become 41/10 and 49/10 J with opposite scaled momenta of magnitude 9/10 J. Their rest energies are 4 and √(116/5) J, giving y = √(29/20) and θ₁/θ₀ = (29/20)^(−1/16). Both preparations conserve 9 J for the entire boundary.

These shell and angular tests give kinematic possibilities only. Reaching the assumed final sphere also needs absorption, redistribution and equilibration with no other retained modes. For example, incident entropy is unspecified, so the positive receiver entropy change alone does not check the entropy budget of the whole process. Counting donor and receiver inside one isolated boundary yields no total invariant gain. Putting a battery inside the cavity changes the assumed two-term rest-energy model.

## F05 · Challenges to universality

At α = 1 the bound is saturated throughout and the temperature exponent is −1/8. At fixed y > 1 the formal limit α → 0⁺ sends R₁/R₀ to infinity and θ₁/θ₀ to zero. At α = 0 tension vanishes, so no positive balanced radiation state survives. Fixing y does not hold all initial dimensional data fixed.

As a distinct wall control, take x = A/A_ref and W = J₀(2+x²), J₀ > 0 an energy. For 1 ≤ x < √2 the bound holds strictly, since Aσ = 2J₀x² < W. Equilibrium gives U = 4J₀x² and E = J₀(2+5x²). As V_c scales as x^(3/2), θ scales as x^(1/8) and now rises with E. This local law differs from the stipulated power family. It exhibits the dependence on constitutive assumptions while retaining pressure balance.

A boost of unchanged matter cannot change its invariant endpoint energy or its inferred rest temperature. Neither endpoint thermodynamics nor recoil supplies an actual clock transition law. A constant proper gap and a positive gap proportional to θ predict different rate changes with the very same endpoint data.
