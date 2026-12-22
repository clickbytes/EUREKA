# R165 · Speed range and duration trade exactly

Fix R>0, 0<b<1. Use one selected part of a static total dust device supported in a ball of radius R. The two parts are smooth symmetric tensors, each obeying the dominant energy condition. Arbitrary opposite local exchanges are allowed. Use one fixed axis, the same history for every observation and center times s throughout an interval of length T>0. Write

    A_e(β,s) = paired mean of (E′−vp′)/√(1−β²).

Suppose for all β in an open interval with supremum b and for all these s,

    A_e(β,s) = H(s) + (B−Jβ²/2)/√(1−β²)

with B,J constant in J. An arbitrary common additive term H(s) is allowed in **A_e**, not in E′. Then

    b + cT/(2R) ≥ 1  ⇒  B=J=0.

Conversely, below that threshold the full energy and momentum law with H=M is possible on |β|≤b for sufficiently large budgets, or for sufficiently small |B|+|J| with fixed 0<M<W. This is a threshold for existence with adjustable amplitude. It does not assert feasibility for every prescribed apparatus and signal.

## 1. Displacing the tilt expansion

Let X be the axial coordinate. Write f=S_n/c. Average the selected fields with their spatial reflection across X=0, reversing f in the reflected copy. Changing variables shows that the resulting signed A equals the original even A for every β and s. Denote the averaged fields by u,f again. The total density w may be reflection-averaged as well, preserving W and the inequalities. A reflecting wall or any physical reflection experiment is unnecessary.

Expand at a=b, approaching from the left. Smoothness fixes all derivatives at this endpoint even if it is missing from the measured interval. Set

    u_a(s,x)=(u+a f)(s−aX/c,x),        f_a(s,x)=f(s−aX/c,x).

For δ=β−a the integrand is exactly (u_a+δ f_a)(s−δX/c,x). The bounds 0≤u_a≤w, |f_a|≤w/4 hold. This is a time shear only. The spatial variable and its support have not changed.

Let d_j be the j-th Taylor coefficient at a, j≥1. All are independent of s, including odd orders. By the R164 product rule the expression

    H_j(s)=∫ [X^j u_a(s,x) − jc X^(j−1)∫₀ˢ f_a(t,x)dt] dV

is a polynomial of degree ≤j and leading coefficient (−c)^j d_j. Here the time origin is the interval midpoint. Replacing X^j in the functional (including its spatial derivative) by C_j(X/R)−C_j(0), where C_j is Chebyshev, allows the same spatial and temporal cancellation as in R164/persistence.md. Thus with D=cT/(2R),

    |d_j| D^j ≤ W(4+j² D/2),      |d_j| D^j = O_m((1+j²)/j^m) for every m.

The first estimate for a given j needs only time constancy through order j. The second uses uniform smoothness of the fixed tensor on a compact slab to integrate the cosine coefficient by parts. Neither requires spacetime analyticity. If only even derivatives at the displaced center were known, the odd-degree argument would require a separate justification.

## 2. Equality and the missing endpoint

If D≥1−b, the Taylor series with coefficients d_j converges together with its first derivative at δ=1−b, by the second estimate. Inside that radius it equals the explicit analytic candidate up to its constant. For B≠J/2 the candidate diverges as β approaches 1. For B=J/2 it is (J/2)√(1−β²), with unbounded derivative unless J=0. Both contradict convergence for a nonzero pair. This continuation uses the candidate formula only. There is no assumption of observed luminal velocities or analytic continuation of the unknown tensor.

## 3. Sharpness

For D<1−b choose 0<d<R(1−b−D). Then T/2+bR/c < (R−d)/c. This is precisely the margin in R164/short.md. That construction realizes all directions, both signs and the two separate boosted channels. The same b is used, including the endpoint. The upper proof used only one axis and the even scalar. At b=0 a lone rest measurement carries no such implication. Equality at a single nonzero speed is also outside the theorem.
