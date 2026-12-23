# R199 · Source audit and F05 alternatives

[Plan](PLAN.md) ac57612dca9c144007e4d5378950c43b8f7a6c5b. EUREKA inputs be477865686939707310e9ca69471e6feab33436, execution baseline 64332c6897b6a259f5c44f9e35a42936bd876edd. [STO S1–S4](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py#L3-L23) motivates the linear response. The specific three transition laws and calibrations below are assumptions.

## F01 · What the factors mean

Use [R197/F03–04](../R197/RUN-001.md). Each column samples common events in local proper time. Integrate the positive energies Λ and v over window j to obtain Lⱼ and Vⱼ in J s. Here v denotes energy. With stable positive effective factors ρ in Hz/J and a shared dimensionless gain gⱼ, true unwrapped counts in cycles satisfy

$$
A_j=\rho_A g_j L_j,\quad B_j=\rho_B g_j V_j,\quad
C_j=\rho_C g_j(L_j+V_j)=\alpha A_j+\beta B_j,
\qquad (\alpha,\beta)=(\rho_C/\rho_A,\rho_C/\rho_B).
$$

The dimensionless coefficients must be positive and common to all columns. Conversely choose any ρ_C > 0, recover ρ_A and ρ_B by division, then recover Lⱼ,Vⱼ from the pure counts at any positive gⱼ. Constant energies realize these actions over any positive independent durations. Absolute calibration and exposure remain free. One column permits every split of C into two positive contributions. If B = kA for k > 0, then C/A must be constant across windows and fixes only α + kβ.

Follow [R198/F02](../R198/RUN-001.md) for natural logs of counts divided by one cycle and a Cartesian product of closed error intervals. Its rectangle threshold tests fixed relative rates. The present law instead permits varying Vⱼ/Lⱼ. Counts alone do not choose a kinematic theory.

## F05 · Which exclusions survive?

**Known relative calibration.** For nominal counts A,B,C in one window define S = αA + βB. A common log half-width ε permits the true sum to fill [S exp(−ε), S exp(ε)] by jointly rescaling both pure counts. Intersect with the mixed interval to obtain |ln(C/S)| ≤ 2ε. The largest required half-width across windows suffices, including equality. With α = β = 1, rows (1,1), (1,2), (2,5) require ε = ln(5/3)/2. In column two multiply both pure counts by √(5/3) and divide the mixed count by the same factor. The first column needs no correction. Replacing the mixed row by (2,3) gives an exact fit at zero.

**Free mixed gain in every window.** Keep α,β fixed and allow an extra unrestricted positive multiplier dⱼ on C alone. Taking dⱼ = Cⱼ/(αAⱼ + βBⱼ) fits every positive table exactly for independent windows. In the previous example d = (1,5/3) suffices. A common gain shared by all three channels cannot do this. The additional freedom is outside the error box model.

**Overlapping windows.** Suppose windows 1 and 2 partition window 3 along one history. Then V₃/L₃ is a positive weighted mean of V₁/L₁ and V₂/L₂, with weights proportional to L₁ and L₂. The observable B/A has the same constraint because its row factor is fixed and window gains cancel. Rows (1,1,1), (1,2,3), (2,3,4) satisfy C = A + B exactly, yet the union ratio 3 lies outside [1,2]. Even a free mixed gain cannot repair the pure rows. Joint exposure constraints require a separate test.
