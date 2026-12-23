# R88/T02–T05 · Deterministic range intervals and sampling design

## Measurement reductions

The frozen model is $y(r)=[Ae^{-\mu r}+B]/r+b$, with $r>a$, $\mu\ge0$, real signed $A,B$, and constant $b$. Radii are known exactly here. Let $L_j=r_j(y_j-b)$ when $b$ is known. Then
\[
d_j=L_{j+1}-L_j=Ae^{-\mu r_j}(q-1),\quad q=e^{-\mu h},\quad r_{j+1}-r_j=h.
\]
The offset $B$ cancels. With unknown $b$, use $L_j=r_jy_j$ and second differences
\[
c_j=L_{j+2}-2L_{j+1}+L_j=Ae^{-\mu r_j}(q-1)^2.
\]
The unknown $B$ and $b r$ terms both cancel. In either case adjacent exact differences have common sign when $A\ne0,\mu>0$, and their ratio is $q\in(0,1)$. Known offset therefore needs three equally spaced readings; unknown offset needs four. $A=0$ or $\mu=0$ makes these differences zero and leaves the range unidentifiable. A common nonzero multiplicative gain can be absorbed into the coefficients if the offset is handled in observed units. Unknown per-reading drift can invalidate these minimal counts.

## Bounded errors and interval inversion

Suppose independently $|\delta y_j|\le\epsilon$. Then the error radii for first differences are
\[
e_j=\epsilon(r_j+r_{j+1}),
\]
and for second differences they are
\[
f_j=\epsilon(r_j+2r_{j+1}+r_{j+2}).
\]
These are exact worst-case bounds under independent interval errors. From observed difference $\hat d_j$ or $\hat c_j$, construct $I_j=[\hat d_j-e_j,\hat d_j+e_j]$ or $[\hat c_j-f_j,\hat c_j+f_j]$. If the denominator interval contains zero this division procedure is inconclusive. For interval endpoints $I_1=[l_1,u_1]$, $I_2=[l_2,u_2]$, form the four endpoint quotients; their min and max enclose all ratios provided $I_1$ excludes zero. Intersect the resulting interval with $(0,1)$ for nonzero amplitude and positive inverse range. Empty intersection rejects this branch. If the intersection is $[q_-,q_+]$ with $q_->0$, then
\[
\mu\in[-\ln(q_+)/h,-\ln(q_-)/h].
\]
Use limiting endpoints for open intervals. An infimum of zero gives no finite upper bound on inverse range. A supremum of one yields zero as a lower limit only. This construction handles signed $A$ and intervals that cross zero in the numerator. A single difference interval excluding zero fixes the sign of $A$ on the compatible positive inverse-range branch.

When errors are small relative to nonzero differences, first-order ratio amplification is
\[
|\delta\mu|\lesssim\frac1h\left(\frac{e_2}{|d_2|}+\frac{e_1}{|d_1|}\right)
\quad\text{or}\quad
\frac1h\left(\frac{f_2}{|c_2|}+\frac{f_1}{|c_1|}\right).
\]
The exact interval method above is used near sign loss. Adjacent first differences share one reading and adjacent second differences share two. Opposite extrema are jointly attainable for either pair by alternating the signs of the independent reading errors. [R208/F01](../R208/F01.md) gives the sharpness argument for one minimal record. Additional constraints can narrow the enclosure. As $\mu\to0$, $|d_j|\sim |A|\mu h$ and $|c_j|\sim |A|\mu^2h^2$. For the R87 pressure modulation, $A\propto\Delta p C_\mu=O(\Delta p\mu^2)$ at small inverse range. Thus first-difference signal is $O(\Delta p\mu^3)$ with known offset and second-difference signal is $O(\Delta p\mu^4)$ with unknown offset. Both become unresolvable at fixed nonzero error floor; unknown offset loses one further power of $\mu$.

## Finite-grid comparison

For a concrete design comparison, set $a=1$, allowed detector interval $[2,6]$, $\epsilon=10^{-8}$, and evaluate the deterministic interval enclosures at nominal $\mu=1/2$, signed $A=1$, arbitrary $B$ (which cancels), and $b=0$ known versus unknown. A complete grid scan used starts and steps in increments of $1/6$, constrained to $[2,6]$. The minimizers are the full-span grids: known $b$ uses three radii $(2,4,6)$; unknown $b$ uses four $(2,10/3,14/3,6)$. Their enclosure widths are $1.42694697555\times10^{-6}$ and $8.55756361913\times10^{-6}$ respectively. These conservative bounds come from interval quotient calculations, not a linearized error formula. The known-offset setup is better conditioned; four sensors do not compensate for the extra unknown offset in this budget.

Pressure amplitude scaling remains a design constraint: at fixed $a,E_i,E_s$, the charge contrast is proportional to $\Delta p$. Shrinking the reversible pressure excursion scales $A$ linearly and expands the range interval; at $\Delta p=0$ there is no range information. At $\mu=0.01$, $A=\mu^2$ and the same $10^{-8}$ noise, the historical known-offset enclosure reaches zero inverse range as a lower limit with finite upper bound, while the unknown-offset denominator interval crosses zero and interval division gives no finite upper bound. At $\mu=0.001$, both denominator intervals cross zero and both division checks are inconclusive. Larger detector radii improve exponential lever arm but attenuate the absolute signal. The grid optimum applies only to the stated nominal model and radius interval.

## Verification

`uncertainty_check.py` checks exact difference identities, error radii, interval sign/domain logic, 50-digit interval widths for both designs, and near-zero pressure/range scaling. It reports exact and normalized residuals. Command: `python experiments/R88/uncertainty_check.py`.

Correction record: the first script draft used a coarse first-order ratio approximation as the design comparison. That was withdrawn; the grid scan now uses conservative quotient-interval enclosures. The first small-range claim overstated failure at $\mu=0.01$: only the unknown-offset interval procedure is inconclusive there. The revised $\mu=0.001$ control leaves both inconclusive. Scope is deterministic bounded errors and calibrated radii under the frozen measurement model. Unknown radius calibration, correlated errors, pressure-path hysteresis and gain drift require additional nuisance parameters.
