# R525 · What would force a quadratic coupling?

E-482 · 2026-12-26 · [plan](PLAN.md) · [check](check.py) · [output](results.txt) · [review](review.md) · [run](RUN-001.md)

**One canonical field, a continuous range of field values and an exact straight line in the clock–force plane can force a quadratic coupling on the visited interval.** Neither finitely many exact records nor two unconstrained fields give this conclusion. A positive slope is needed for the upward quadratic in the N12 example. This is a conditional inverse statement. There is no observed line in this study.

## W1 · From signed accelerations to a squared derivative

Use [R448](../R448/NOTES.md), [R454](../R454/NOTES.md) and [R492](../R492/joint.py) at EUREKA 1e060948b66f07f6e305c41966ecb193a7a7cb31, with the normalization of [R517](../R517/NOTES.md) at 0dba8a5. This time leave the coupling function unknown. In a canonical dimensionless field coordinate $x=\phi/M$ write $u(x)=\ln(v/\Lambda)$ and $g=u'(x)$. Use proper-time synchronized, instantaneous, unscreened measurements of the same background in the leading weak-field model. Hold other independent drivers fixed. Let h be an unrestricted common charge and $f_i$ the known source weights in that direction. Known signed test contrasts $d_i$ are nonzero. Assume a calibrated clock $Y=Y_0+k u$ with constant nonzero k and stable offsets.

$$F_i=\frac{\eta_i}{2 d_i}=g(h+f_i g),\qquad P=\frac{F_1-F_2}{f_1-f_2}=g^2.$$

This needs distinct source weights. P and Y are dimensionless. Reversing the body order reverses both η and d. A common shift of the source weights drops out. Constant offsets in P and Y affect the intercept. If the observed P versus Y slope is m, the underlying P versus u slope is $a=mk$. Time-varying errors, different gates, extra drivers or nonlinear calibration need separate tests. In particular a relation among a few averaged values does not imply a pointwise law.

## W2 · Inverse theorem

Assume u is twice continuously differentiable on a connected open interval of field values actually visited, and the underlying values satisfy

$$u'(x)^2=a u(x)+b$$

throughout the interval for fixed real a,b. No measurement of x is needed to deduce the functional implication. The interval assumption is essential. Continuous motion between distinct field values visits their intermediate values, but measuring only the endpoints does not establish the equation there.

Differentiation gives $u'(2u''-a)=0$. Wherever the derivative is nonzero, $u''=a/2$. Suppose a ≠ 0 and u is nonconstant. By continuity this curvature also holds on the closure of the nonzero-derivative set within the interval. Any open plateau has curvature zero. A boundary between a plateau and that closure would require both values at one point. Connectedness rules out such a plateau. Thus the nonzero-derivative set is dense and the curvature is constant throughout. Integrate and impose the original equation to obtain

$$u(x)=\frac a4(x-x_0)^2-\frac ba.$$

The vertex may lie outside the observed interval. N12's $C(x-x_0)^2/2$ plus a constant corresponds to $C=a/2$. The inference does not fix a scalar mass, motion, potential or initial conditions. A noncanonical reparameterization can alter the functional form. The canonical kinetic normalization fixes the field ruler here up to translation and reversal.

## W3 · Lost branches

- For nonzero a, the constant solution $u=-b/a$ is always possible if the clock never changes. A negative a gives a downward parabola and a maximum. An upward quadratic requires a positive a. Always require $au+b\ge0$.
- For a = 0, negative b is impossible, zero b gives any constant and positive b gives an affine u with slope $\pm\sqrt b$ of fixed sign on the interval.
- With only continuous first derivatives, join the constant $-b/a$ to the quadratic at its vertex. Both sides solve the original equation and the joined first derivative is zero there. Their second derivatives disagree. Dividing by the first derivative would miss this failure.
- Zero time drift alone is insufficient to identify a zero gradient. A turning field can give the same reading.

## W4 · A genuinely nonquadratic two-field counterexample

With two dimensionless canonical coordinates the same subtraction gives $P=\|\nabla u\|^2$. On any annulus excluding the origin put $r=\sqrt{x^2+y^2}$ and choose R > 0. Then

$$u(x,y)=\frac a4(r-R)^2-\frac ba.$$

Since $\|\nabla r\|=1$, the exact line holds everywhere in the annulus. For a ≠ 0 the tangential second derivative on the positive x-axis is $a(1-R/x)/2$. It varies with x, impossible for a quadratic polynomial in canonical Cartesian coordinates. A radial effective one-coordinate description does not establish a globally quadratic two-field coupling. Separately, adding $\lambda y^3$ to a radial quadratic leaves all values and first derivatives on y = 0 unchanged, while breaking the line elsewhere. A trajectory alone cannot identify the transverse law.

## W5 · Finite samples

Even if the distinct field positions $x_j$ at n exact samples were known, modify a quadratic by

$$\delta u(x)=\lambda\prod_{j=1}^n(x-x_j)^2.$$

The perturbation and its first derivative vanish at every sample. For n ≥ 2 and nonzero λ the function is no longer quadratic. For a single sample use exponent four instead. Higher multiplicities retain any fixed finite order of derivative data. The construction tests the coupling at fixed field values. It does not impose a separately known global dynamical history with backreaction. Any uniqueness claim from finite samples needs additional restrictions or independent information.

Reproduce with `python -B experiments/R525/check.py`. The symbolic witnesses test algebra. The density and regularity argument is a written proof. No priority claim or experimental confirmation.
