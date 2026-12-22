# R168 · A measured spatial envelope restores a critical gap

## 1. Quantitative confinement

Use R167 at b+D=1 with Y normalized to A, D=cT/(2R) and y=X/R along the measured axis. For every candidate split require an independent bound on its **static total** energy in the spatial end layers,

    ∫_{|y|>1−δ} w dV ≤ C exp(−λ/δ),      0<δ<δ₀,

where C is in J and λ>0,δ₀>0 are dimensionless. This does not shrink the support by assumption. A normalized density proportional to exp[−λ/(1−|x|²/R²)] inside the ball and zero outside supplies the example with exponent λ/2, by the volume bound and 1−|x|²/R²≤2δ on those layers. An upper envelope on the total profile suffices. The two parts may vary freely subject to joint dominance.

For order k sufficiently large choose δ=k^(−2/3)/4 and a=1−δ. In R167 replace the spatial polynomial by

    P(y)=a^k [C_k(y/a)−C_k(0)].

Its leading coefficient is unchanged, so the candidate functional at the outer tilt b is still (−D)^k d_k. The measured weights use the same h_k and H_{kj}. From the exact field expression,

    |L_k| ≤ 2 ∫ w [ |P| + D |P'|/(4k) ] dV.

Indeed ||h_k||₁≤2 and ||H_{k1}||₁≤2D/k. In the core |y|≤a use |P|≤2a^k and |P'|≤k² a^(k−1). In the end layers the same estimates hold with an extra factor exp(2k√δ) since arcosh(1/a)≤2√δ for δ≤1/2. This follows from 1/a≤1+2δ≤cosh(2√δ). For the derivative use sinh(kz)/sinh z≤k exp((k−1)z). Consequently

    |L_k| ≤ (4a^k + D k a^(k−1)/2) [W+C exp(2k√δ−λ/δ)].

The exponent for this first choice of δ is (1−4λ) k^(2/3). This fails for small λ. Instead choose δ=α k^(−2/3) with α>0 fixed so 2α^(3/2)<λ. Then the bracket stays bounded and a^(k−1)≤exp[−α(k−1)k^(−2/3)]. The resulting uniform sequence bound decays faster than any power.

For the exceptional F=(J/2)√(1−β²), J≠0, such a coefficient bound would give a finite first derivative at β=1 by absolute convergence. Thus some finite k already gives strict separation. The same holds for the generic branch. Choose an interior tilt close to b by continuity and use R167's finite difference argument for this single fixed polynomial. Its coefficients can be large but remain finite. This yields a positive finite-record tolerance without assuming any exchange-rate bound. The proof uses a weighted integral over time, not an instantaneous derivative estimate.

One can weaken the exponent to exp(−λ/δ^p) for p>1/2 by taking δ=α k^(−1/(p+1/2)). Then the positive and negative exponents in the bracket have equal power of k and a sufficiently small α makes the sum negative. The core decays faster than any power since 1−1/(p+1/2)>0. At p=1/2 this argument stops giving decay. No converse is inferred.

## 2. What a profile tells us

An independently certified support |X|≤R₀<R gives the strict test of R166 with D₀=cT/(2R₀)>D. The axis alone suffices. For a profile extending to R the choice of a shorter spatial polynomial is legitimate only with the tail cost retained. Smoothness by itself does not imply the above exponential majorant. For instance exp[−(1−|x|²/R²)^(−1/4)] inside the ball extends smoothly by zero. A layer of axial thickness proportional to δ and transverse radius proportional to √δ has mass at least a constant times δ² exp(−C₁ δ^(−1/4)) near an end. This violates every proposed upper bound of that form with p>1/2. This example demonstrates a gap in the sufficient test, not a compensating construction for that fixed profile.

R167/closure.md lets the static shape vary while keeping W fixed. Its tube costs cannot simultaneously obey the above uniform exponential bound, for otherwise the two results would contradict each other. Which fixed profiles support approximation for the exceptional curve without this tail condition remains open. Static density is additional information about the entire device, not a measurement of the selected pressure.
