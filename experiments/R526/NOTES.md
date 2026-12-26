# R526 · Global clock–force law on flat field space

E-483 · 2026-12-26 · [plan](PLAN.md) · [checks](check.py) · [output](results.txt) · [review](review.md) · [literature comparison](../R528/NOTES.md)

**A global affine law for the squared gradient forces an isotropic quadratic on a subspace, even with multiple fields.** This implication requires all of Euclidean field space. Neither a clock trajectory nor a local force experiment supplies that premise. The geometry is related to classical distance and transnormal functions. No priority claim is made.

## Statement

Let $u:\mathbb R^n\to\mathbb R$ be twice continuously differentiable in a finite number of dimensionless canonical coordinates. Assume the exact, pointwise relation

$$|\nabla u|^2=a u+b.$$

For $a\ne0$ the complete family is

$$u(x)=\frac a4\left|P(x-p)\right|^2-\frac ba,$$

where P is any **orthogonal projection** and p any point. Rank zero is the constant branch. All nonzero eigenvalues of the Hessian equal a/2. Neither the rank nor the orientation is selected by the line slope alone. Conversely the expression solves the equation by symmetry and idempotence of P. The normalization and physical restrictions of [R525](../R525/NOTES.md) at EUREKA 7a23386 remain in force.

## X1 · A unit gradient outside a closed set

Put $w=4(au+b)/a^2$. Then $w\ge0$ and $|\nabla w|^2=4w$. If w vanishes identically the result is immediate. Otherwise set $Z=\{w=0\}$ and $r=\sqrt w$. On the open complement of Z, $|\nabla r|=1$. The continuous r is globally 1-Lipschitz. Indeed, $\sqrt{w+\delta}$ has gradient norm at most one for every positive δ. Apply the mean value bound on segments and take δ down to zero.

## X2 · Straight lines from the zero set

At a point x with r positive set $n=\nabla r(x)$. Differentiating the squared norm gives $(\nabla^2r)\nabla r=0$. Along the local flow of the continuously differentiable vector field $\nabla r$, velocity is therefore constant and the value increases at unit rate. The characteristic is $x+tn$, with value $r(x)+t$. It continues for every $t>-r(x)$ since at a finite endpoint with positive value the straight line has a limit inside the open domain and the local flow continues there. By continuity $p=x-r(x)n$ belongs to Z. This proves Z is nonempty. The global Lipschitz bound gives $r(x)\le|x-z|$ for every z in Z, with equality at p. Consequently $w$ is the squared distance to Z.

## X3 · Why Z must be convex

Along every forward ray $p+tn$ for t positive the same p realizes distance t. For each z in Z,

$$t^2\le |p+tn-z|^2=t^2+|z-p|^2-2t\,n\cdot(z-p).$$

Arbitrarily large t gives $n\cdot(z-p)\le0$. This closed half-space contains Z but excludes the original x. Intersecting these half-spaces for all exterior points yields exactly Z. Hence Z is closed and convex. This is the step lost on a bounded patch.

## X4 · Why the convex set must be affine

Let L be the affine hull of Z. A nonempty convex set in finite dimensions contains a relative open ball in L, for example within a simplex of affinely independent points spanning L. Segments from its center to any point of Z show that its relative interior is dense in Z. On that interior w is zero along every direction tangent to L, so the corresponding directional second derivatives vanish. By continuity of the Hessian the same holds everywhere on Z.

If $x\in L\setminus Z$, the normal ray constructed above has both x and p in L. Its unit direction n lies in the linear space parallel to L. Yet $w(p+tn)=t^2$ for all t positive, giving second derivative 2 along n at p. This contradicts zero tangential curvature. Thus Z = L, and w is the squared orthogonal projection onto the normal space after translating by a point of L. This proves the claimed formula, including a negative slope a.

For a = 0, negative b is impossible and zero b gives any constant. If b is positive, $r=u/\sqrt b$ has unit gradient everywhere. Its characteristics extend to all real t. From a fixed x and $n=\nabla r(x)$ the Lipschitz bound gives $r(x)+t-|x+tn-y|\le r(y)\le r(x)+t+|x+tn-y|$. Send t to positive infinity on the left and negative infinity on the right. Both limits are $r(x)+n\cdot(y-x)$, so u is affine.

## X5 · Limits of the implication

The function $w=(\max(0,x_1))^2$ solves the normalized equation globally and has a Lipschitz first derivative. Its two one-sided second derivatives at the boundary differ. Its zero set is a half-space, so dropping the second-derivative hypothesis permits a nonquadratic solution. The [annulus witness](../R525/NOTES.md) instead retains smoothness and drops the global domain.

Under the global theorem a separate determination of the field-space Laplacian would give $2\Delta u/a=\mathrm{rank}(P)$. A time derivative along a single trajectory does not supply this Laplacian. This integer condition is conditional on the global identity and Euclidean metric. No measurement of this integer is asserted.

Reproduce the algebraic examples with `python -B experiments/R526/check.py`. The global argument above is a written proof.
