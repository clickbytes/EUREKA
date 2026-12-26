# R585 · Independent challenge to compact separation and gate slope control

E-542. Reviewed the local execution of [the frozen plan](PLAN.md) at 4ff445e against da20c7f using the STO reference 27f8d868ed16cc121bd908dd641cb5859611d6a4 and [R546](../R546/NOTES.md). **Conditional pass.** The argument works with free slopes under its translated positive-aperture premise. A finite design follows for each fixed nondegenerate compact prior. No universal finite precision or row count follows.

## CD1–CD2 · Point comparison

The conversion from A to the late parameter simplifies to $2A/(Wt_c)^2$. The shape in $w t$ carries its own frequency denominator, and both forms are dimensionless. For fixed unequal reference shares the derivative of the raw response has the sign of their difference. Integrating between S and $e^S-1$ gives one upper cost since the denominator is at least one. For the other, set $H(x)=F(e^x-1)$. The two running fractions are each in $[0,1]$, so $|H'|\le1$. Then $|H(S)-H(\ln(1+S))|\le S-\ln(1+S)\le S^2/2$. Either gate preserves uniform pointwise inequalities and constant addition. Strictness needs nonzero weight on the strict set and a common baseline for this comparison.

## CD3 · Compactness after freeing the line

The positive-domain response functions are real analytic. Their nonlinear parts tend to zero at infinity for every fixed positive frequency and finite strength, forcing any affine identity between them to have zero slope and intercept. Common unequal shares make the scalar map injective. Positive amplitudes then force coincident first positive nodes, followed by equal first coefficients in the squared regular envelope and the impossible positive second exponential coefficient. The argument does not use a bounded nuisance prior.

On the joint compact physical parameter space K choose the endpoints of a positive-length closed interior interval as anchors. For pair parameter $\theta$, write $D_\theta$ for the nonlinear difference after endpoint interpolation. Joint continuity on the compact product gives $|\|D_\theta\|_\infty-\|D_\eta\|_\infty|\le\|D_\theta-D_\eta\|_\infty\to0$ as $\eta\to\theta$. A zero minimum would be attained and contradict the analytic argument. Equivalently, finitely many strict witness neighborhoods suffice because the sets $\{\theta:|D_\theta(t)|>d_*/2\}$ cover K as t runs over that interval. Both endpoint residuals vanish, so the selected witnesses are interior. After merging duplicates there is a strictly positive minimum spacing. Parameters cover both models' independent strengths and frequencies, with the shares fixed and unequal. Approaching either joint dark strength or equal shares across a nonclosed family would invalidate this use of compactness.

For displacement measure $\mu$ common to every row i centered at $t_i$, the nonlinear acquisition of $b+ct+f(t)$ obeys

$$
\ln\int e^{b+c(t_i+u)+f(t_i+u)}d\mu(u)
=b+ct_i+\ln M(c)+f(t_i)+\ln\int e^{f(t_i+u)-f(t_i)}\frac{e^{cu}d\mu(u)}{M(c)}.
$$

At every finite c the tilted factor defines a probability measure. The last log has magnitude at most the oscillation of f relative to its center on that aperture, uniformly in c. Thus no bound on $|c|h$ is needed for half-width h. The arithmetic branch replaces the slope offset by $c\langle u\rangle$ with the same oscillation budget. Each fixed acquisition order across the schedule gives a common affine vector in its centers for each hypothesis. If both orders are available one can test either complete subrecord. Arbitrary mixing by row without accounting for distinct line offsets is outside this proof. Varying the relative shapes independently gives the obstruction of [R578](../R578/NOTES.md).

With each nonlinear displacement below or equal to $d_*/32$, a three-row interpolation contrast of coefficient norm two loses at most $4d_*/32$ jointly. Some contrast therefore still exceeds $3d_*/8$ in absolute difference. Its row supremum distance exceeds $3d_*/16$ for every fitted pair. For example, two equal per-side closed level radii of $3d_*/32$ remain disjoint. The bound is theoretical and d itself is prior-dependent. Compactness supplies no usable estimate of its value on a given apparatus. The two-gate obstruction also survives finite widths because the tilted derivative gap remains above the strictly positive support spacing at every slope.

## CD4–CD5 · Scope of the overlap claim

Simultaneous closed intervals intersect when each absolute gap fits the sum of its two radii. The displayed weighted point spends the two budgets in proportion to their radii, including either radius zero. This uses independent Cartesian choices of reported log levels and a shared admissible weak nonzero driver. Compact priors with a strictly positive strength floor need not admit that trial. For correlated reports, actual joint feasibility needs a separate test. An independently calibrated nonzero S resolves the point ambiguity only with a calibrated baseline and enough sensitivity to the signed finite gap. No identification follows with an unrestricted latent history or identical shares.

From the repository root, `.venv/bin/python -B experiments/R585/check.py` exited 0 and matched all five lines in [results.txt](results.txt). The checker verifies individual algebraic identities and a shifted positive gate example. The uniform tilt control, interpolation geometry and compactness argument above were independently checked analytically. The real-symbol failure remains in [the run record](RUN-001.md). No physical calibration, data or simulation entered this audit.
