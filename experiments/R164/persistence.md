# R164 · A duration threshold independent of the amplitude

## Negative result

Use one fixed axis n. The selected symmetric tensor and its complement are smooth, dominant, and sum to static dust of energy W supported inside |X|≤R, X=n·x. Assume the even A(β,s) has **the same Taylor coefficients at zero tilt at every time s** of an interval of length T. It suffices to assume this for all even orders ≥2. No analyticity of the tensor is required. Write a_k for these constants.

For even k≥2 let C_k be the Chebyshev polynomial defined by C_k(cos θ)=cos(kθ). It has leading coefficient 2^(k−1), norm 1 and derivative bounded by k² on [−1,1] (differentiate and use |sin(kθ)|≤k|sin θ|). Set

    P_k(X)=C_k(X/R)−C_k(0),
    H_k(s)=∫ [P_k(X) u(s,x) − c P_k'(X) ∫₀ˢ f(t,x) dt] dV,

centering the interval at zero. The monomial X^j in P_k gives U_j−cj∫₀ˢ F_{j−1}. Its j-th derivative is j! c^j a_j by hierarchy.md. Each term is therefore a polynomial in s of degree at most j. The subtraction at X=0 removes the need to know U₀(s). The leading coefficient of H_k is 2^(k−1)(c/R)^k a_k.

Now expand H_k(T z/2) on [−1,1] in Chebyshev polynomials. Its degree-k coefficient, by cancellation of the two leading factors, is

    a_k (cT/(2R))^k = (2/π) ∫₀^π H_k((T/2)cos θ) cos(kθ) dθ.

Joint dominance bounds 0≤u≤w and |f|≤w/4. Thus

    |a_k| ≤ W [4 + cT k²/(4R)] (2R/(cT))^k.

This first estimate already excludes a common series with radius one for T>2R/c. A bound on a single moment would miss the spatial Chebyshev cancellation. The equality case requires more care.

For each integer m extend the integrand's first factor to an even smooth 2π-periodic function. Its m-th θ derivative is bounded by C_m(1+k²) uniformly, because u and f have bounded derivatives on the common compact slab and only the spatial weights depend on k. Integration by parts m times around the circle proves

    |a_k| (cT/(2R))^k ≤ C'_m (1+k²)/k^m.

At T=2R/c the coefficients must therefore decay faster than every power. The proposed curve A=M+(B−Jβ²/2)/√(1−β²) has

    a_{2l}=h_l [B−J l/(2l−1)],       h_l=binom(2l,l)/4^l,    l≥1.

Since the central binomial coefficient is the largest of the 2l+1 terms, h_l≥1/(2l+1). For B≠J/2 the bracket tends to a nonzero constant. For B=J/2 and J≠0 the bracket is −J/[2(2l−1)]. Neither can decay fast enough. Thus

    T ≥ 2R/c    implies    B=J=0.

In particular, an arbitrarily small nonzero compensated contribution cannot persist in these exact data for a light crossing of the supporting slab. For transfer differences use the same argument with the sum of the two uniform bounds. This result uses a single uninterrupted history per preparation and all even orders. A single time average, finitely many speeds, approximate equality, or data obtained by resetting the preparation do not meet that premise. No limit at a physically attained light speed is used.
