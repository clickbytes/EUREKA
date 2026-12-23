# R185 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 16cb3f9. The [R184](../R184/review.md) radial coordinate and wall work are retained. The bath is mechanically rigid. These checks do not infer thermal relaxation or shape stability.

## F01 · Entropy and radial work

Using θ dS = dU+p dV gives dS = 4αVθ² dθ + (4α/3)θ³ dV. Thus S = 4αVθ³/3 up to a constant and C = (∂U/∂θ)_V = 4αVθ³ = 4U/θ > 0. Entropy and heat capacity have units J/K. Along the common-temperature family,

    d(U+E_b+W) = θ d(S+S_b) − p dV + σ dA.

At fixed total entropy the radial derivative is A(2σ/R−p), with units of force, since A′ = 2A/R and V′ = A. The bath energy derivative cannot be dropped even though its volume is fixed.

## F02 · Response and ensemble

Since (∂S/∂R)_θ = C/R, fixed total entropy gives (C+C_b) θ′/θ = −C/R. The positive total capacity permits a local solution for θ. Write β = C_b/C. Then d ln p/d ln R = −4/(1+β). The zero-capacity limit gives θR constant and UR constant. The large-capacity limit gives vanishing local temperature slope. A fixed-temperature reservoir instead gives the potential W + U−θS = W−pV up to an R-independent term. Its derivative is the same force expression at fixed θ. Using W+U at fixed θ would incorrectly add +3pA in place of −pA. The limiting slope alone does not identify a finite bath with a prescribed-temperature ensemble.

## F03 · Stiffness and threshold

At balance 2σ = pR > 0, define ν = d ln σ/d ln R = 2A W″/σ, with W″ the area derivative of tension. Differentiate the force expression before imposing balance. The stiffness in N/m is

    K = (Ap/R)[ν−1 + 4/(1+β)] = (U/R²)[ν−1 + 4/(1+β)].

The factor 4/(1+β) is zero for the separate isothermal calculation. Capacity derivatives do not enter K. For −3 < ν < 1 the crossing is β = (3+ν)/(1−ν), positive K below and negative above. At ν = −3 only β = 0 is marginal, otherwise K < 0. At ν = 1 only fixed temperature is marginal, every finite β gives K > 0. Below −3 or above 1 the sign is unconditionally negative or positive respectively. These signs concern only the specified radial potential.

## F04 · Matched preparations

Two-sided saturation W=Aσ makes W−Aσ attain a minimum zero, hence W″ = 0 and ν = 0. The explicit law W = σ₀ A with σ₀ = p₀R₀/2 preserves the bound throughout. At the same R₀,θ₀, K in units U₀/R₀² is +3 with no bath, +1 with β = 1, −1/5 with β = 4 and −1 at fixed θ. A photon bath of volume βV₀ realizes either finite ratio.

For W proportional to A^n a balanced admissible power needs 0 < n ≤ 1 and W/U = 1/(2n). Here ν = 2(n−1), so the finite threshold is (1+2n)/(3−2n). At fixed θ the pressure is positive constant and 2σ/R scales as R^(2n−3), giving a single maximum of the radial potential. The isolated stiffness is positive for every admissible power.

## F05 · Photon bath and the fold

Take fixed bath volume 3V₀, fixed σ₀, and x = R/R₀. Choose the entropy zero so the photon total is S_tot = 4αθ³(V+3V₀)/3. Let S₀ denote its value at the matched balance and λ = (S_tot/S₀)^(4/3). The pressure ratio to the wall requirement is

    pR/(2σ₀) = λ f(x),     f(x) = x [4/(3+x³)]^(4/3).
    f′/f = 3(1−x³)/[x(3+x³)].

This ratio vanishes at both positive-domain ends. Its unique maximum is λ at x = 1. Hence λ < 1 gives no balance, λ = 1 gives one double root, and λ > 1 gives two simple roots. The smaller root has β = 3/x³ > 3 and negative K. The larger has β < 3 and positive K. Equivalently the force derivative at a root changes sign with −f′.

For a direct energy check let F denote the wall plus both photon energies. At fixed entropy,

    F/U₀ = x²/2 + 4λ [4/(3+x³)]^(1/3),
    d(F/U₀)/dx = x[1−λf(x)].

Since f″(1) = −9/4, at λ = 1 the pressure ratio is 1−9(x−1)²/8 + O((x−1)³). The energy change is +3U₀(x−1)³/8 + O(U₀(x−1)⁴). Thus the force points inward on both nearby sides. There is no local extremum. For λ just above one, x = 1 ± √[8(λ−1)/9] + O(λ−1). The fold uses variation of the entropy parameter across preparations. A zero quadratic stiffness on its own does not establish a fold.
