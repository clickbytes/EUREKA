# R569 · A single square with any constant drift has too few local reversals

E-526 · [Plan](PLAN.md) · [Run record](RUN-001.md) · [Checker](check.py) · [Full result](results.txt) · [Review](review.md)

**Five readings whose signs relative to one affine reference alternate strictly can defeat every constant slope, gain and zero of one sufficiently slow matter mode.** The criterion covers exposures of positive width and both the log-quadratic and positive fractional-quadratic conventions, including an unrestricted amplitude inside the log. It tests a prescribed driver class and a proper-time bound. An empirical count of fields needs additional input.

## BN1 · Premises and a post-selected witness line

Let $t>0$ denote proper time in one clock frame. For every candidate frequency in a specified band assume

$$u''+(2/t)u'+\omega^2u=0,\qquad
\omega t\ge 4,\qquad
0<\omega\le\Omega,\qquad
\Omega(t_b-t_a)+\ln(t_b/t_a)\le\pi/2.$$

The last inequality uses the full observing interval, $0<t_a<t_b$. Take a dimensionless reading $y(t)=b+ct+k f(t)$ with a free constant b, unrestricted c in inverse-time units, fixed nonzero signed gain k and

$$f=u^2\qquad\text{or}\qquad f=\ln(1+u^2).$$

A positive constant response has been included in the dimensionless u. The competitor can use any regular phase or even an arbitrary mixture of the two linear basis solutions at its single mass on the positive-time interval. A nontrivial field and its derivative cannot both vanish. The pure matter dynamics, fixed positive square sign, co-located proper time and a static transfer apart from affine nuisance are explicit extra inputs. See [R564](../R564/NOTES.md) after 7f93526, [R535](../R535/NOTES.md) at EUREKA 6507683, and [the transfer premise](../R546/NOTES.md) with STO 27f8d868ed16cc121bd908dd641cb5859611d6a4.

Choose an affine reference $\ell(t)=a+s t$. The instrument reports a positive normalized gate functional $\mathcal G_j$ (BN4). The comparison of row j is **relative to $\mathcal G_j(\ell)$**. A fixed-epoch linear least-squares slope is unnecessary. One may search for a witness line after seeing the levels because the deterministic proof allows every line. A stochastic search would require its own calibration.

## BN2 · Which way can an inflection go?

For the square $z=u^2$ the [third-order equation](../R535/NOTES.md) is

$$z'''+6 z''/t+(6/t^2+4\omega^2)z'+8\omega^2z/t=0.$$

Scale-independent signs at its stationary events follow from $z''=2(u')^2$ at a node and $z''=-2\omega^2u^2$ at a turn. At an inflection with $P=z'\ne0$ this gives
$z'''=-[(6/t^2+4\omega^2)P+8\omega^2 z/t]$.
For the fractional law substitute $z=e^f-1$ and divide by $e^f$. At $f''=0$, $P=f'$,

$$f'''=-[P^3+6P^2/t+(6/t^2+4\omega^2)P+8\omega^2R/t],\qquad R=z/(1+z).$$

In the square case write $R=z$ and omit the first two powers of P from this expression. The two formulas only compare signs at an inflection. No small-field approximation has entered.

Nodes and turns have strictly positive and strictly negative curvature respectively in both responses. Thus at any inflection u and its velocity are nonzero. Put $\xi=u'/u$ there. Direct differentiation gives $P=2R\xi$ and the zero-curvature condition

$$
\zeta\,\xi^2-2\xi/t-\omega^2=0,\qquad
\zeta=1\ \text{or}\ (1-u^2)/(1+u^2).
$$

Since $\zeta\le1$, we obtain $\omega^2\le|\xi|^2+2|\xi|/t$. In particular $|\xi|\ge\sqrt{\omega^2+1/t^2}-1/t\ge3\omega/4$. The last step uses $\omega t\ge4$. For positive P all the terms in the signed bracket are positive, so $f'''<0$. For $P=-v<0$ the logarithmic expression becomes

$$f'''=v\left[(v-3/t)^2+4\omega^2-3/t^2-\frac{4\omega^2}{t|\xi|}\right]>0.$$

The strict bound follows from $4-3/16-4/3>0$. For the direct square, the corresponding positive factor is $4\omega^2+6/t^2-4\omega^2/(t|\xi|)$. Consequently f' has only strict maxima inside a positive-slope segment and only strict minima inside a negative-slope segment. This includes very large competitors near a field zero. A claim of a universal inflection *separation time* for the log response would require more care. Two curvature zeros can approach the same dark node as the amplitude grows.

## BN3 · A common-slope crossing is the needed obstruction

By [R564](../R564/NOTES.md) the two phase axes are crossed only forward. The prescribed duration admits at most one stationary point of f **in the interior**. At a stationary point the signed derivative of f crosses zero strictly. For the zero field f is constant. Otherwise the subset of the open interval where $f'>0$ is connected or empty, and likewise for $f'<0$.

For any nonzero c0 all solutions of $f'=c_0$ lie in a single sign segment. Three distinct such solutions would give two distinct zeros of $f''$ there. Every zero on that connected segment has the same strict crossing orientation by BN2. Two such zeros are impossible by continuity. For $c_0=0$ at most one interior stationary point is available. It follows that $y(t)-\ell(t)$ has at most three distinct interior zeros for a nontrivial field. Four zeros of that residual would require three zeros of its derivative, hence three intersections of $f'$ with $(s-c)/k$. A constant signal plus an affine nuisance cannot alternate around a line. If k vanishes or the whole field vanishes, handle the affine record directly. This proves both positive-negative-positive and the reversed second-derivative implications **when the alternating levels relative to one line force the crossings**.

## BN4 · From five levels to that shape

Let the five windows be strictly ordered with disjoint containing supports in $[t_a,t_b]$. Use normalized nonnegative exposure measures, known at the reference transfer. For example take $\mathcal G_j(F)=\int F\,dw_j$ or $\kappa\ln\int e^{F/\kappa}dw_j$ at either sign of nonzero fixed $\kappa$. Each map is order preserving in F, since a negative sensitivity reverses both exponential and outer scale. A gate reported within strict alternating margins of its line image is useful if the required residual signs survive the error budget:

$$\sigma(-1)^j[\widehat y_j-\mathcal G_j(\ell)]>e_j,\qquad j=0,\ldots,4,\quad \sigma\in\{-1,1\}.$$

Here $e_j\ge0$ is the rival's **closed** per-level budget, including any documented uncertainty of the gate reference. With exact equality the rival may tie a level. Any compatible candidate would give a point on the required side of the same line inside each interval by order preservation. The five ordered point signs would force four distinct intervening roots by continuity. Their first and last derivative witnesses lie strictly inside the full window. BN3 prohibits this. The ideal levels of a generating signal need margins above both budgets combined for uniform separation. A known positive common gain, or a fixed negative gain applied to all levels, preserves strictness with the corresponding direction. [R573](../R573/NOTES.md) treats the gate image of the affine calibration explicitly.

## BN5 · Boundaries and failure controls

- Two curvature sign changes alone are insufficient for the log square with no sign ordering information. At a node $u=0$ the curvature is positive while at neighboring nonzero points with sufficiently large scale the point limit is the curvature of $2\ln|u|$, which is negative near the node. The extra derivative signs in BN2 are material.
- With a nonmonotone response, a changing gain or a separate zero per exposure, a record can cross a reference repeatedly for essentially instrumental reasons. A sufficiently fast mode permits several true turns. Overlap and signed sensitivity kernels break the five-point argument by admitting disordered representatives or values out of the physical range.
- If the observation consists of a slope rather than a positive mean of a level, a new observation law is needed. A log ratio does not commute with its proper-time integration. The theorem uses the actual gate functional on the witness line and only its order property. Other driver corrections enter the calibrated error boxes.
- The [opposing regular example](../R570/NOTES.md) needs two independently responding components. The pure matter law is prescribed even on narrow local windows. The bound tightens for a smaller band of positive frequencies and can fail in an unconstrained background. This shape mechanism does not distinguish other possible sources or establish STO.

The comparison requires one common proper-time origin and a fixed known nonzero signed calibration across the rows. Independent epoch offsets can remove the obstruction. Subtracting a transferred line leaves a slope-dependent tilt for nonlinear exposure.
