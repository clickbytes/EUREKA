# R164 · Multipoles of exchange

## 1. Differentiate the observed slice

Write X=n·x in metres, f=S_n/c in J/m³, g=∂ₜu+div S in W/m³ and s for the rest time at the center. For tilt β along n the scalar channel is

    A(β,s)=∫ [u+βf](s−βX/c,x) dV = Y/r.

Let U_k(s)=∫ X^k u dV, F_k(s)=∫ X^k f dV and
G_k(s)=∫ X^k g dV − ∮ X^k S·ν dΣ. Include measured boundary flux or work with this effective moment. On a fixed domain the product rule gives G_k=U_k'−kcF_{k−1} for k≥1. For smooth fields and compact spatial support, directly differentiating at zero tilt gives

    k! a_k(s)=∂_β^k A(0,s)
             =(−1/c)^k [U_k^(k)−kc F_{k−1}^(k−1)]
             =(−1/c)^k G_k^(k−1),       k≥1.

Superscripts in parentheses denote s derivatives. The factorial is in the coefficient, not in the moment. Each a_k is in J. For k=0, A(0,s)=U₀(s) and G₀=U₀'. These results require no assumption of time analyticity. A second check differentiates ∂ₛA (R163) in tilt. Integrating back in s leaves one constant that this direct identity fixes. Recovering G_k itself from a_k leaves a polynomial of degree at most k−2 for k≥2. The paired response retains just even orders. A separately conserved part with no wall flux gives zero at every positive order.

## 2. First detectable terms

Take A_even=M+(B−Jβ²/2)/r from the two measured channels of R159. Then

    a₂=(B−J)/2,        a₄=(3B−2J)/8,
    G₂'=c²(B−J),       G₄'''=3c⁴(3B−2J),
    J=8a₄−6a₂,         B=8a₄−4a₂.

The constant term M+B can be measured independently. For a compensated curve B=J the second moment has zero derivative, while the fourth has third derivative 3c⁴J. This distinguishes a true zero of the exchange source from zero total power. For a transfer take differences, including the side terms. If measured in all directions the quadratic tensor is c²(B−J) times the identity and the rank-four tensor is c⁴(3B−2J) times the sum of the three pairwise products of Kronecker deltas. This follows by homogeneity and polarization of the symmetric tensors. Agreement of these two tensors alone cannot certify spherical symmetry of the source or the higher orders.

Independent check in R161/shell.md at its central epoch. Write A(y)=U+a₂ y²+a₄ y⁴+O(y⁶). Then d_A(y)=3a₂ y²/(1−k²)+5a₄ y⁴/(1−k⁴)+O(y⁶), with k now the shell radius ratio. In each even moment of order m=2,4, m time derivatives supply m!(c/|x|)^m. Multiplication by X^m and angular averaging supply |x|^m/(m+1). The inner shell subtracts k^m of this moment at the same clock argument, exactly removing the geometric denominator. Thus G_m^(m−1)=m!c^m a_m at s=0. This verifies the alias at one instant and leaves persistence open.
