# R524 · A clock direction must be probed on both sides of a free-fall comparison

E-481 · 2026-12-26 · [plan](PLAN.md) · [check](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**For a complete grid of bounded test and source contrasts the observable clock direction must lie in both spans.** This is a necessary and sufficient condition for a finite algebraic upper bound in the response model below. Many test materials on Earth cannot by themselves replace a second independent source contrast. The statement concerns a two-driver extension and does not assume the actual materials provide the required grid.

## V1 · Composition on both sides

Use the reduced Planck normalization of [R448](../R448/NOTES.md), [R454](../R454/NOTES.md) and [R492](../R492/joint.py) at EUREKA 1e060948b66f07f6e305c41966ecb193a7a7cb31. Extend the single-driver subtraction of [R517](../R517/NOTES.md) at 0dba8a5. This extension adds hypotheses. Use two dimensionless log drivers $u=(u_1,u_2)$, for example scale ratio and alpha, with independently known material response vectors. Let G have columns equal to their gradients in canonical dimensionless fields $\varphi=\phi/M$. All species charges have the form $h+Gf$ for a common vector h and known two-component f. All fields are long range and unscreened with common transfer, weak perturbations, coincident sampling and the same background. The ordered test pair has composition difference $t_i$. For a source with composition f, the leading signed Eötvös parameter is

$$\eta_i(f)/2=(G t_i)^T(h+G f).$$

Use a reference source with composition $f_0$ and write $s_j=f_j-f_0$. Signed subtraction cancels h under these assumptions. Reversing the test pair or source difference reverses the sign.

## V2 · Gram matrix and clock

$$B_{ij}=\frac{\eta_i(f_j)-\eta_i(f_0)}{2}=t_i^T H s_j,\qquad H=G^T G\succeq 0.$$

H describes the lengths and relative directions of the two gradients. The measured matrix B need not be symmetric or positive. Write $T=[t_1,\ldots]$, $S=[s_1,\ldots]$. With common local and cosmological velocities and a positive canonical kinetic budget $\|\dot\varphi\|\le V$, the log clock rate along independently calibrated q satisfies

$$|q^T\dot u|=|(Gq)^T\dot\varphi|\le V\sqrt{q^T H q}.$$

Only V and the rate have units of inverse proper time. A zero V gives zero rate regardless of the following criterion. Free fall constrains a gradient, not a velocity.

## V3 · Exact boundedness criterion

Use only the complete grid of constraints $|B_{ij}|\le E_{ij}$ with finite nonnegative bounds. Absolute source information has been discarded. No prior upper bound on G is used. Then

$$\sup q^T H q < \infty \quad\Longleftrightarrow\quad q\in\mathrm{span}(T)\cap\mathrm{span}(S).$$

If $q=T\lambda=S\mu$, the exact identity $q^T H q=\lambda^T B\mu$ proves sufficiency. Conversely, if q is outside the test span, choose v equal to its nonzero projection onto the orthogonal complement. One field with $G=L v^T$ gives zero B and $q^T H q=L^2(v^Tq)^2$. The same construction applies to the source span. It works even when all upper bounds vanish. The free scaling is an algebraic absence of a ceiling from the grid alone. Arbitrarily large charges would eventually violate the assumed weak-field approximation. The witness already gives distinct indistinguishable responses for arbitrarily small nonzero L. This argument concerns zero-centered bounds, not arbitrary inconsistent data.

## V4 · Incomplete grids

Take both material bases equal to the coordinate vectors, but observe only the two off-diagonal entries. Both spans are full. The rank-one matrix $L^2 e_1 e_1^T$ still has zero observed entries and is unconstrained in the first direction. Missing measurements cannot be filled with zeros. Some sparse sets suffice, for example two diagonal bounds in the same basis give a bound on the off-diagonal via positivity.

## V5 · Error propagation and saturation

For any two representations above,

$$|q^T\dot u|\le V\sqrt{\sum_{ij}|\lambda_i\mu_j| E_{ij}}.$$

Taking the smallest available right side is valid. Optimality for general nonuniform bounds is open here. A shared reference source induces dependence among the errors. This deterministic inequality does not combine confidence levels. For the identity grid with every bound one, $q=(1,1)$ gives $2V$, attained by $G=(1,1)$ and a one-field velocity V. Changing G to $(1,-1)$ keeps every absolute entry unchanged and kills this clock response. Zero q is always silent.

For two sources such as Earth and Sun there is just one source contrast. Even many test pairs cannot generically bound an arbitrary clock direction if two independent drivers are allowed and only the differenced grid is used. A prescribed single-driver law removes that obstruction by restricting the response space. No claim is made that available measurements supply a complete grid.

Reproduce with `python -B experiments/R524/check.py`.
