# R180 · Independent hand controls · 2026-12-23

[Plan](PLAN.md) 0b6de72. EUREKA 0ca2b05 [R69](../R69/trace.md) and [R85](../R85/boundary.md). STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 [finite window](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/moving-calorimeter.md), [E6c](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/correspondence.py) and [cavity](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/pressure-radiation-stress.md). These supply closed or fixed-volume controls. The moving cut and assigned sources below are explicit extensions.

## F01–F02 · Outward flux and origin

Write y = r−X, j = S·n−we and k = Πn−wg. A boundary sweeping outward adds the enclosed density times w. Integration of the local balances therefore gives

    Ė = ∫s − ∮j,                 Ṗ = ∫f − ∮k.
    Ġ = ∫tr Π − Ẋ·P + ∫y·f − ∮y·k.
    L = E − Ġ − Ẋ·P + ∫y·f − ∮y·k.

Here volume and surface measures are implicit. Integrating −yᵢ∂ⱼΠᵢⱼ contributes +∫tr Π because ∂ⱼyᵢ = δᵢⱼ. G has units J s and each term of L has units J. The fixed, unsourced case gives R85. Replacing X by X+h changes G by −h·P. In L the velocity terms cancel and the remaining change is h·(Ṗ−∫f+∮k) = 0, including time-dependent translations.

## F03 · Energy centroid and source control

For C = ∫r e/E and E ≠ 0, differentiating EC gives

    EĊ = c²P + ∫(r−C)s − ∮(r−C)j.

An explicit smooth check on a fixed ball of radius a centered at zero uses Π = 0, g = κt r, e = e₀ + αtz − 3c²κt²/2. Restrict time so e > 0. Directly f = κr and s = αz. At X = 0, Ġ = κ∫|r|² = 3κVa²/5, exactly the source moment. Hence L = E even though Ġ need not vanish. At t = 0 the energy flux vanishes, P = 0 and Ċ_z = αa²/(5e₀), as follows separately from ∫z² = Va²/5. Omitting either weighted source term fails this control. For E = 0 the ratio defining C cannot be used.

## F04 · Window, endpoints and mass

Integration retains −(G₂−G₁) and integrates every other term in L over lab time. For the isolated whole with vanishing ordinary and weighted boundary terms, no sources, E > 0 and X = C, the corrected integral is

    ∫L dt + G₂−G₁ = (E²−c²|P|²) Δt/E.

For timelike total momentum this is Mc² Δt/γ_C. Matching endpoint G suffices to remove the correction in this convention. Stationarity in the closed rest frame gives L = E = Mc². For null total momentum the corrected integral is zero, with no division by M and no rest frame. As a check, let e be a smooth compact packet translated at c along unit n₀, g = e n₀/c and Π = e n₀⊗n₀. Both local source terms vanish, tr Π = e and G = 0 about C. A general symmetric assigned tensor need not have causal total momentum. The algebraic window identity alone does not ensure a physical center clock.

## F05 · Moving cuts and wall stress

Take a ball centered at B(t) with radius a(t), volume V and w = Ḃ·n + ȧ. For uniform constant e > 0, g and Π, both sources vanish. Directly E = Ve, P = Vg and G = V(B−X)·g. The angular integrals ∮n = 0 and ∮nᵢnⱼ = (4πa²/3)δᵢⱼ give

    ∮j = −e V̇,  ∮k = −g V̇,
    ∮y·k = V tr Π − VḂ·g − V̇(B−X)·g.

Substitution gives L = V(e−tr Π), independent of the motion. Growing the ball at zero momentum increases E even without local production. For a fixed-radius translating ball choose g = e n₀/(2c), Π = e n₀⊗n₀/4, Ḃ = c n₀/4, X = 0. Then Ċ = Ḃ differs from c²P/E = c n₀/2. The weighted flux is Ve/8 and Ġ = Ve/8, recovering L = 3Ve/4. Dropping the moving contribution would give 5Ve/8.

For stationary radiation e = 3p, Π = p Id in a sphere, the interior cut gives ∮r·Πn = 3pV = E_rad and L_rad = 0. The external traction on the radiation is inward. For the complete static system instead include the ideal thin wall as a surface term. Hemisphere balance gives 2πaσ = πa²p. The wall contributes −2σ(4πa²) = −3pV to the integrated spatial trace. Thus L_total = E_rad + E_wall with no further interior boundary subtraction. The sheet is a separate surface idealization, and force balance fixes no wall energy law.
