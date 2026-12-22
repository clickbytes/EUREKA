# R166 · Replacing an infinite derivative record with finite integrations

## 1. A measured linear functional

Let t=cs/R denote dimensionless center time, D=cT/(2R), y=X/R, and f=S_n/c. As in R165 reflect the fields to implement boost reversal, then shear to a tilt a inside the measured interval. The paired channel at a+δ is

    A(a+δ,t)=∫ [u_a(t−δy,x)+δ f_a(t−δy,x)] dV.

The reflected static total density w may differ from the original pointwise but its integral is W. At every point 0≤u_a≤w and |f_a|≤w/4. Use a normalized nonnegative time weight φ supported on [−D,D]. Write V_j=∫|φ^(j)|dt for its dimensionless derivative norms. For a fixed integer k≥1 take

    P(y)=C_k(y)−C_k(0)=Σ_{j=1}^k p_j y^j,

where C_k is Chebyshev and p_k=2^(k−1). Define the observable in J

    L=Σ_{j=1}^k p_j ∫ φ^(k−j)(t) ∂_a^j A(a,t) dt.

Moving all temporal derivatives onto the weight gives

    L=∫∫ [φ^(k) P(y) u_a + φ^(k−1) P'(y) f_a] dt dV.

Indeed each derivative in tilt acts by −y∂ₜ on the translated arguments, except for the j ways to differentiate the explicit flux multiplier once. Integration by parts cancels the signs. This yields a uniform bound

    |L| ≤ W [2V_k+(k²/4)V_{k−1}] = K_k.

For the comparison curve A(a,t)=H(t)+F(a), F=(B−Ja²/2)/√(1−a²), the same observable is exactly 2^(k−1) k! d_k, d_k=F^(k)(a)/k!. The lower orders vanish by integrating derivatives of a compact weight. An arbitrary common additive baseline H(t) disappears before time integration.

## 2. A time weight with the required exponential rate

Take n=k+1, q(x)=(1−x²)^n on [−1,1], zero elsewhere, I=∫q dx and φ(t)=q(t/D)/(DI). Its first n−1 derivatives vanish at both endpoints. In weak derivatives through n there is no point mass. Integrating by parts n times on the interval gives

    ∫(q^(n))² dx = (2n)! I,

since the leading coefficient of q is (−1)^n. Cauchy–Schwarz and I≥2/(n+1), from 1−x²≥1−|x|, give

    V_n ≤ √[(n+1)(2n)!] / D^n ≤ √(n+1) 2^n n! / D^n.

The second step uses binom(2n,n)≤4^n. For j<n, integration from the left gives V_j≤2D V_{j+1}. Only two such steps are required to bound K_k. Therefore

    limsup [K_k/(2^(k−1) k!)]^(1/k) ≤ 1/D.

Energies here are numerical values in a fixed joule unit. If b+D>1 choose an accessible a>0 with D>1−a. The Taylor radius of F at a is exactly 1−a for every nonzero (B,J), including B=J/2 with its remaining square root. Hence limsup |d_k|^(1/k)=1/(1−a)>1/D. At some finite order there is a strictly positive margin |2^(k−1) k! d_k|−K_k. The inequality is an existence proof. It need not give a practical order for a tiny signal. It makes no claim of a positive finite margin at equality.

## 3. Replace derivatives by finite records

For each nonzero p_j measure

    M_j(β) = ∫ φ^(k−j)(t) A(β,t) dt

at the j+1 settings a−lh, l=0,…,j, with h>0 small enough to stay inside the available interval. Use the backward difference ∇_h^j/h^j in place of each derivative. Call the resulting contrast L_h. A j-fold application of the fundamental theorem of calculus expresses this quotient as an average of M_j^(j) at shifts in [0,jh] with mean jh/2. Its distance from M_j^(j)(a) is at most (jh/2) sup |M_j^(j+1)|.

At every tilt in the interval the same shear and integration by parts with j+1 derivatives give

    |M_j^(j+1)| ≤ W [V_{k+1}+(j+1)V_k/4].

This uses |y|≤1 and moves derivatives onto the time weight. No bound on hidden source derivatives is required. Thus the split obeys

    |L_h| ≤ K_k + h W Σ |p_j| (j/2) [V_{k+1}+(j+1)V_k/4].

The candidate instead satisfies

    |L_h−2^(k−1)F^(k)(a)| ≤ 2^(k−1) kh sup |F^(k+1)|/2.

Only j=k survives since all lower weights integrate to zero. At fixed k both bias terms tend to zero. If each record divided by V_{k−j} has absolute error at most ε in J, a conservative measurement radius for either explanation is

    E_h = ε Σ |p_j| V_{k−j} (2/h)^j.

A shared error independent of tilt in each weighted channel cancels identically. A common error in raw E′ generally does not. Choose a sufficiently small fixed h first, then a positive ε making twice this radius smaller than the remaining margin. This proves existence of a finite, bounded-error test whenever b+D>1. Each record requires a physical time integration with its signed weight (or separate positive and negative accumulators). This is not a theorem about point samples or noisy speed labels.

## 4. Four exact settings

Take D=1, W=1 J, B=J=1/10 J, M=2/5 J, a=24/25 and h=1/1000. Hence U=1/2 J. Use k=3 and n=4. P=4y³−3y. Use the four distinct magnitudes 0.960, 0.959, 0.958, 0.957 with paired signs. The contrast is

    L_h=4∇_h³ M₃(a)/h³ − 3∇_h M₁(a)/h.

Thus one needs four integrals against φ and two against φ″, each paired. The weight is φ(t)=315(1−t²)^4/256 for |t|≤1 and zero otherwise. The bounds V₄<860, V₃<1720, V₂<3440 suffice. K₃≤11180 J and the split bias is ≤18.06 J. For F=(1−a²/2)/(10√(1−a²)) in joules, 4F'''(a)>20340 J. On the four-setting interval |F''''|<447400 J by its positive increasing formula. The finite contrast therefore exceeds 17655 J for the candidate. At ε=10⁻⁸ J per normalized record the propagated error is at most 320.2064 J for each explanation. Even subtracting it from one and adding it to the other leaves a gap above 5800 J. The large numbers are scaled differences with dimensionless gain h⁻³, not stored energies. These are designed controls. No hardware precision or empirical match is claimed. This example demonstrates the construction and need not be the easiest rejection for these parameters.
