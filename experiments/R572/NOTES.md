# R572 · Finite gates and affine nuisance parameters

E-529 · [Protocol](PLAN.md) · [Run record](RUN-001.md) · [First challenge](review.md) · [Post-review replay](review-2.md) · [Gate comparator](../R573/NOTES.md)

## Five frozen targets

**T1 (gate divided differences).** Let the four supports be compact, positive-measure, pairwise disjoint and strictly ordered, with every point of support $I_i$ preceding every point of $I_{i+1}$. Let $G_i[h]=\int h(t)\,d\mu_i(t)$ for normalized nonnegative measures. For $k=2,3$, use the first $k+1$ gates and define
\[
D_k(h)=\frac{\det[G_i(1),G_i(t),\ldots,G_i(t^{k-1}),G_i(h)]_{i=1}^{k+1}}{\det[G_i(1),G_i(t),\ldots,G_i(t^k)]_{i=1}^{k+1}}.
\]
Expanding each row integral and applying determinant multilinearity expresses numerator and denominator as integrals over independent representative times $u_i\in I_i$. The denominator integrand is the positive Vandermonde $V(u)=\prod_{i<j}(u_j-u_i)$. The numerator integrand is $V(u)[u_1,\ldots,u_{k+1}]h$, by the Newton interpolation determinant identity. Thus $D_k$ is the expectation of the point divided difference under the probability measure proportional to $V(u)\prod_i d\mu_i(u_i)$. For $h\in C^k$, the generalized mean-value theorem gives $k![u_1,\ldots,u_{k+1}]h=h^{(k)}(\xi)$ for some intermediate $\xi$. Consequently
\[
\min h^{(k)}\le k!D_k(h)\le\max h^{(k)}.
\]
No inverse-matrix or small-gap estimate is involved. Supports must be ordered and disjoint for strict positivity; touching or overlapping supports do not meet this premise. Equality at an extremum is allowed.

**T2 (affine elimination and rank).** For readings $y_i=b+c\,G_i[t]+A G_i[f_\omega]$, both $D_2$ and $D_3$ annihilate the affine terms exactly: constants have zero divided differences for $k\ge1$, and the $k$th divided difference of $t$ is zero for $k\ge2$. The remaining contrast is $A D_k(f_\omega)$. This is independent of the actual gate centroids; no equal-width or point-sampling approximation is used. The four-row affine design has rank two because distinct ordered gate means give distinct first-column coordinates. Its quotient has dimension two. Four readings therefore give two contrasts, while three give one; affine nuisance fitting itself is identifiable with at least two distinct centroids. A record with zero contrast vector is dark for this test and cannot identify positive amplitude or frequency.

## BQ3 · Apply the same two functionals to each trial

Use the full proper-time support hull $|t-t_*|\le L<t_*$, four ordered known normalized nonnegative gates, arithmetic exposures of the log quadratic, a free linear calibration trend and one regular mode with $A\ge0$. Fix this **same** map for all trials,

$$\mathcal D(y)=\bigl(2D_2(y),\ 6D_3(y)/(2\omega_+)\bigr).$$

Here $D_2$ uses the first three rows and $D_3$ uses all four. Their units are reading per time squared and reading per time cubed. Both components of $\mathcal D$ are in reading per time squared. The kernel consists of the exposure means of affine functions because the two determinant rows annihilate 1 and t, the first row is nonzero and the second one alone has a nonzero fourth entry. Indeed that entry is a ratio of two strictly positive integrated Vandermondes. The first two affine columns are independent as their time centroids differ.

Assume $u_-=\omega_-t_*\ge3000$, $u_+-u_-\ge2\pi$, $2\omega_+ L\le 1/100$ and a continuous allowed frequency interval. These are sufficient common assumptions. Put $f_\omega=(t_*/t)^2\sin^2(\omega t)/(2\omega^2)$ and $u=\omega t$ with $R=t_*/t$. From [R571](../R571/NOTES.md) at 24a7705,

$$
f_\omega''(t)=R^2[\cos2u-2\sin2u/u+3\sin^2u/u^2],
$$
$$
f_\omega'''(t)/(2\omega_+)=R^2\frac{\omega}{\omega_+}
[-\sin2u-3\cos2u/u+9\sin2u/(2u^2)-6\sin^2 u/u^3].
$$

The first draft at 0bf0967 described an input as both endpoints of the prior and the chosen subinterval, and lacked a full proof of direction coverage. The reference clock normalization is held fixed across the candidate band here. See [the first audit](review.md).

## BQ4 · Exact uniform estimate and positive reconstruction

Restrict the trial interval to the upper $2\pi/t_*$ of the admitted band. Across the hull, $\omega t\ge 2999$, $|2\omega t-2\omega t_*|\le1/100$ and $L/t_*\le1/600000$. Define $\alpha=1/600000$. Then $R^2\le(1-\alpha)^{-2}$, $|R^2-1|\le(1-\alpha)^{-2}-1=:D$, and $|1-\omega/\omega_+|\le 2\pi/3000$. The deviations of the two derivative coordinates from the **same fixed-epoch** pair $(\cos(2\omega t_*),-\sin(2\omega t_*))$ are bounded by

$$
E_2=D+1/100+(1-\alpha)^{-2}(2/2999+3/2999^2),
$$
$$
E_3=D+1/100+2\pi/3000+
 (1-\alpha)^{-2}(3/2999+9/(2\cdot2999^2)+6/2999^3).
$$

Each is below $1/50$. These coordinatewise uniform bounds hold regardless of separation between the ordered intervals, or how the weight is distributed over each. The two determinant averages in T1 can select different proper times, and both coordinates still satisfy these bounds. Consequently the vector $v=\mathcal D(G[f_\omega])$ lies at distance at most $E_2+E_3<1/25$ from the rotating unit vector. The notation $G[f_\omega]$ means the four ideal exposure means. Equivalently write $D_k(f_\omega)$ for the ratio with the means of that function.

The exact regular response v depends continuously on trial frequency by bounded integration on a compact support in positive time. Its dot product with the comparator is positive. Lift the argument continuously by the principal relative angle in $(-\pi/2,\pi/2)$ from the rotating unit direction, exactly as in [R571](../R571/NOTES.md). The reference makes two full turns over this selected subinterval. The magnitude of the net change in argument of v is greater than $4\pi-\pi=3\pi$. Thus **every direction in the contrast plane occurs**. Response vectors stay in an annulus bounded away from zero. The radial freedom comes from the gain multiplying the regular square.

For arbitrary finite $Y\in\mathbb R^4$ let $w=\mathcal D(Y)$. If w is zero, fit an affine record with zero signal. Otherwise choose a response v pointing along w. Set $A=\|w\|/\|v\|>0$. Then $\mathcal D(Y-A G[f_\omega])=0$, so the remaining two constants are found by fitting the first two centroid equations. All four ideal readings match. The lift is bounded by $A\le25\|w\|/24$. A hard cap may exclude this competitor. When all readings come from the positive mixture with total budget N in the same band, the same coordinate ceiling argument for the whole band **with the factor $\omega/\omega_+$ retained in its reference vector** gives $\|w\|\le(1+1/25)N$. Thus $A\le (26/24)N$ suffices for this second compatibility statement. For near-colliding ordered gates the proof remains exact, but perturbations of the data can yield very large estimated curvatures.

## BQ5 · A sample-count boundary

Taking subsets and inserting additional disjoint rows in the same window proves the same statement for fewer levels whenever a four-row ordered extension exists. Alternatively with three ordered means the second contrast spans one quotient coordinate and takes both signs by the first coordinate in BQ4. Two or one means can be fitted by an affine line alone. Under positive Q with $\omega_-t\ge4$ over the whole hull and $\omega_+(t_b-t_a)+\ln(t_b/t_a)\le\pi/2$, [R569](../R569/NOTES.md) gives impossible five-row patterns. These premises hold on the late narrow geometry used here. In particular at the late illustrative parameters of [R570](../R570/NOTES.md) the two hypotheses supply a nonempty conditional comparison when the allowed comparison band covers the two generating frequencies and meets the stated prior. For an explicit five-vector impossible in the one-mode family, use $(1,0,1,0,1)$ against the constant level one half. Four rows alone cannot reject an unconstrained regular-mode amplitude with the stated freedom and exposure order. This establishes exact minimality in **this particular comparison**. It leaves the shortest duration under specified precision unresolved.

Overlapping or signed gates can invalidate the denominator and the positive range proof. An affine trend fitted to centroid values presupposes a known physical transfer. The nonlinear log-of-average readout of [R573](../R573/NOTES.md) generally violates superposition. An externally calibrated slope, bounded energy-response weights, a known mass or a sufficiently narrow prior change the competing set. A discrete prior of two distinct frequencies supplies at most two rays of the two-dimensional quotient, irrespective of total strength. With a fixed sign or zero of the reading sensitivity use the calibrated branch or the dark model explicitly. Every proper epoch, normalized finite measure and gain here is part of an ideal protocol. A record matched by the comparison class alone does not identify a physical mass or oscillator amplitude.

[Check](check.py) · [Revised output](results.txt) · STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 with EUREKA through 6507683. The homogeneous response uses regular scaling from R554. No source lab changes.

For use on a supplied record the sufficient input-specific strength in physical units is $25\sqrt{(2D_2(Y))^2+(3D_3(Y)/\omega_+)^2}/24$. Any affine subtraction leaves this expression invariant. The global 26/24 factor is a sufficient allowance for synthesized mixtures under the specified prior. Neither estimate establishes minimality.
