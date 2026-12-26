# R577 · Five measurements reduce to five three-row tests

E-534 · [Plan](PLAN.md) · [Run](RUN-001.md) · [Controls](check.py) · [Output](results.txt) · [Review](review.md)

## BV1 · Reports and reference

Take five finite calibrated readings Y with strictly increasing proper-time coordinates $t_i$, numbered 0 through 4. For arithmetic averages use true centroids. For translated positive profiles and a fixed known nonzero signed log transfer use their translation centers. The reference line has image $a+s t_i$ because the common slope-dependent constant can be absorbed into the unrestricted intercept ([R573](../R573/NOTES.md)). Use one time origin. Invert known calibration including the error set before testing. Dark sensitivity gives no such inverse.

Let K be a nonempty compact additive uncertainty set for possible rival levels $Y+z$. Put $\sigma_i=(-1)^i$ and $e_i=\max_{z\in K}(-\sigma_i z_i)$. A symmetric error box gives its usual half widths. A single line certifying every admissible report has sharp uniform margin

$$m=\max_{a,s}\min_i\{\sigma_i(Y_i-a-s t_i)-e_i\}.$$

This follows by interchanging two minima even for correlated errors. The choice of line precedes the unknown perturbation. Common unknown zero and rate can instead be absorbed by fitting the line after their choice. These quantifiers can give different answers. Timing errors which move centroids require [R578](../R578/NOTES.md) or an explicit joint optimization.

## BV2 · Remove both affine coefficients

For each triple $i<j<k$ with equal outer signs opposite the inner one let $p=(t_j-t_i)/(t_k-t_i)$. Then

$$M_{ijk}=\tfrac12\{\sigma_i[(1-p)Y_i+pY_k-Y_j]-(1-p)e_i-e_j-p e_k\}.$$

The convex weights $((1-p)/2,1/2,p/2)$ eliminate both nuisance columns. Every line's minimum is at most every such M. The time ratio p is dimensionless and each margin has the units of the reported level. A common positive change of time units has no effect.

## BV3 · Sharpness on irregular rows

In fact $m=\min(M_{012},M_{014},M_{034},M_{123},M_{234})$. The row gradients $-\sigma_i(1,t_i)$ enclose zero strictly inside the first three-row triangle by the displayed positive weights and distinct times. Thus the lower envelope tends to minus infinity along unbounded parameter sequences, uniformly by compactness of the unit circle. It attains a maximum. Zero lies in the convex hull of active gradients there, since strict separation would give an improving direction. Choose a minimal convex representation. At most three weights are needed, since four augmented vectors with a last coordinate one are dependent and a weight can be reduced to zero along that dependence. Neither one nor two gradients suffice at distinct times. Balance requires the lone opposite sign to sit between the two like signs, fixing the three weights uniquely. Their weighted active value gives exactly one of the five bounds. The two outer active levels recover the line by interpolation of $Y_i-\sigma_i(e_i+m)$ and its counterpart at k.

## BV4 · Which alternation survives?

Repeat with all signs reversed and recompute the supports. Strict positivity in either direction suffices under the ordered gate and slow-mode conditions of [R569](../R569/NOTES.md), EUREKA 6000246, with STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 as in [R546](../R546/NOTES.md). At equality a closed error set can erase strictness for each candidate reference. Failure supplies no positive model identification.

For $x/d=(-2,-\sqrt2,0,\sqrt2,2)$ the ideal quartic $x^4-4d^2x^2+2d^4$ in [R570](../R570/NOTES.md) gives $2d^4\sigma_i$. Every triple ties. Its contribution to the reported square is $ACd^4$ in margin units after multiplication by AC/2. Uniform errors e lower it by e. Actual apertures, denominators and remainders require the measured rows or BO3's conservative bound. Adding a line leaves every triple invariant. A global negative calibration interchanges orientations after rescaling. An independent sign per row invalidates this interpretation.

## BV5 · Boundary checks

Restricting the line can reduce the optimum. For unit alternating levels plus $10t_i$ at times 0 through 4 the free optimum is one, while a horizontal reference fails already at the first two levels. With a fixed zero and a row at time zero with negative value the positive-first pattern fails even with free slope. A restricted rival baseline alone leaves the free auxiliary shape test valid. Coincident times can require a two-row certificate. Overlapping supports can preserve the algebraic margin but destroy the inference of five ordered point signs. This diagnostic needs an ordered acquisition and a known affine image. Its reported value alone contains no mass fit or likelihood.

[Evaluate five calibrated rows from exact text](LEVELS.md) · [Independent arithmetic control](levels-review.md)
