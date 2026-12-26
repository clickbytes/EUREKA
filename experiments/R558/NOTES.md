# R558 · Four readings and positive square modes

E-515 · [Execution](RUN-001.md) · [Output](results.txt) · [Corrected review](review-2.md)

Plan: `experiments/R558/PLAN.md`, frozen at EUREKA commit `d8c99aa411f282c1d148d13883b245bd46550c8c` (branch `research/R549-four-gates`). Source pins named by the plan: EUREKA development inputs `1993972` (R511–515, R538, R540, R543, R545–553) and read-only STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159. This is a conditional mathematical result, not a physical validation of the assumed response.

[Contrasts](../R554/NOTES.md) · [Run and withdrawn draft](RUN-001.md) · [Check](check.py) · [First review](review.md) · [Recheck](review-2.md)

**At point epochs with a free clock zero, every record produced by any finite positive mixture also has a realization with two or fewer regular modes.** A visible node at one phase coordinate suffices in the zero-variance case. An atom exactly at a sampling zero is invisible. This distinction removes one boundary of the closed moment cone.

## BC1 · What is actually weighted?

Use the dimensionless record in [R554](../R554/NOTES.md) at aee944a, $y_j=b_0+\sum_i A_i\sin^2(jp_i)/j^2$ at $t_j=jT$ in proper time. All gains are nonnegative, the offset is a single unrestricted constant, $p_i=\omega_iT>0$, and $z_i=\sin^2p_i$. This assumes the regular matter solution through a prescribed origin. The three contrasts are the first three moments $(a,b,c)$ of

$$\nu=\sum_i A_i z_i^2\,\delta_{z_i}.$$

For a finite nonnegative amplitude measure the same statement follows by integration. A mass sampled at $z=0$ gives no weighted atom there for any finite amplitude. We call $z>0$ the visible support. The physical frequency is only determined through the allowed preimage of z. All quantities here are dimensionless. A rescaling by a fixed positive clock gain rescales all three moments together.

## BC2 · Exact faces and the endpoint correction

The first draft at f15907c stated the closed-support test as a complete physical criterion before qualifying it in a later paragraph. That opening equivalence is withdrawn. The [first review](review.md) identifies the boundary problem.

For arbitrary phases and finite strengths the correct point criterion is exactly

1. $a=b=c=0$, or
2. $a>0$, $0<b\le a$, $b^2\le ac$ and **either** $c<b$ **or** $a=b=c$.

To see necessity, $z>0$ on the weighted measure, so $b>0$ for a nonzero record. Since $z^2\le z\le1$, we have $c\le b\le a$. The integral of $(z-b/a)^2$ gives $ac\ge b^2$. If $c=b$ then $z(1-z)$ integrates to zero. All visible mass is at one. Thus $(1,1/2,1/2)$ is impossible despite passing the relaxed inequalities on $[0,1]$. It would require half the weight at zero. The same issue excludes $(1,0,0)$. A zero triple recovers any constant record using the offset alone.

## BC3 · Two visible nodes suffice

For $a>0$ write $m=b/a$, $v=c/a-m^2$. If $v=0$ use just m with weight a. If $v>0$ one has $0<m<1$ and $0<v<m(1-m)$. Define

$$x=m-\frac{v}{1-m}=\frac{b-c}{a-b},\qquad
w_x=a\frac{1-m}{1-x},\quad w_1=a\frac{m-x}{1-x}.$$

Here $0<x<m<1$ and both weights are positive. Their sum is a. Their normalized mean is m and their variance $(m-x)(1-m)=v$. Each node $z>0$ supplies a frequency $p=\arcsin\sqrt z>0$ and finite $A=w_z/z^2$. Choose $b_0=y_1-\sum A_i z_i$. The three differences and the first level determine all four readings. Two visible phase values are necessary when the variance is positive. Hidden modes at a node or sharing a phase value cannot be counted.

For $(a,b,c)=(3,5/4,11/16)$ the construction gives $x=9/28$, with weights $49/19$ and $8/19$. A different realization uses nodes $(1/4,3/4)$ with weights $(2,1)$. Both give the same four readings after adjusting the offset. The initial checker confirmed only the latter representation. The revised one also verifies a reconstructed pair.

## BC4 · Fixed point band

A closed connected positive frequency band maps continuously to $[l,u]\subset[0,1]$. Include extrema attained inside the band. If $l=u=0$ only the constant record survives. If $l=u>0$ require exactly that mean and zero variance for any nonconstant compatible record. For $l<u$ require $m\in[l,u]$, $m>0$ and

$$0\le v\le(m-l)(u-m).$$

The upper bound follows by integrating $(z-l)(u-z)\ge0$. If $l=0$ and $0<m<u$, that upper endpoint is excluded. It would put positive weight at zero. At $m=u$ allow the single atom. For strict positive variance with $m<u$ choose nodes $x=m-v/(u-m)$ and u, with normalized weights $(u-m)/(u-x)$ and $(m-x)/(u-x)$. This realizes the desired pair under exactly the allowed conditions, also when $x=l>0$. At an endpoint mean use the one-atom construction. If an endpoint is omitted, equality requiring that endpoint is lost. For interior mean and strict positive slack choose slightly inward endpoints and repeat. These are point bounds for a connected range with no amplitude cap.

## BC5 · Known finite profile and signed counterexample

For a fixed common fractional width profile w, define
$$K_i(p)=\int r^{-2}\sin^{4+2i}(pr)\,dw(r),\qquad i=0,1,2.$$
Follow [R555](../R555/NOTES.md) and keep only $K_0>0$. A record with $a>0$ has a positive **finite** mixture exactly when
$$(m,c/a)\in\operatorname{conv}\{(K_1/K_0,K_2/K_0):p\text{ allowed}, K_0(p)>0\}.$$
Necessity uses weights $A_iK_0(p_i)/a$. To reverse, choose each amplitude to be a times the convex weight divided by its strictly positive $K_0$. An unbounded amplitude is excluded at a vanishing denominator. The convex hull here consists of finite combinations. Closure might add spurious cases. A single physical mode requires a point of the curve itself. On a continuous exposure positive over an interval, every p positive has strictly positive phase variance. A positive point example with $b^2=ac$ therefore cannot be reproduced by such an exposure, even allowing several positive masses. A clock law specified only to first order would need an extra systematic budget.

For an arbitrary disconnected frequency set, three visible K vectors suffice for a finite mixture. If more than three points occur in the normalized plane they are affinely dependent. Move the weights along an affine dependence until one reaches zero, then repeat. For a connected allowed frequency interval with continuous K and $K_0>0$, two points suffice. If the desired mean point is on the curve, use it. Otherwise project the curve radially onto the unit circle about that point. A connected subset of the circle with no antipodal pair lies within an open semicircle, except for a half-open semicircle which also admits a separating line strict at one end. In either event a finite positive combination of these directions cannot sum to zero. Thus some pair of rays must be opposite and their chord gives the required representation. This argument needs an actual chord and positive weights. It makes no claim that the two point-gate nodes survive smearing.

For signed coefficients take moment weights $1,-1/2$ at $1/4,3/4$. The determinant becomes $-1/8$ although each regular mode is real. The positivity exclusion depends on the response signs. With a variable offset even the three measured differences can be shifted freely. All conclusions are conditional statements about the specified positive calibrated model.
