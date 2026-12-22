# R162 · Joint limit on apparent curvature

## Arm 3. Exact support of the readings

Take one selected subsystem, signed opposite boosts along n at magnitudes 0<b₁<…<bₙ<1, with b₀=0. As in window.md in R161, average each over the **same history** of center times [0,T], T≥2R/c. Let D_i be the paired average Y_i/r_i minus the mean horizontal energy. No imposed value of that mean, flux or local source is used. Put x=n·position, f=S_n/c, and

    τ_w = ∫ |x| w(x) dV / c,      P_k=Σ_{i≥k} d_i,       Q_k=Σ_{i≥k} b_i d_i.

Here w is total dust energy density (spatial argument suppressed), τ_w has units J s, d_i are real dimensionless weights. For arbitrary local exchange under joint dominance the sharp bound is

    sup |Σ d_i D_i| = (τ_w/T) Σ_k (b_k−b_{k−1}) max(|P_k|,(|P_k|+|Q_k|)/2).

If flux is known to vanish, replace the max by |P_k|. Repeated settings combine their weights. A zero-speed term contributes nothing. The zero-moment case is trivial. The formula concerns the projection on these observations alone. Additional observations can only shrink its feasible set.

### Proof

At a given point x write l=|x|/c and F=sign(x) f. At distances z∈(b_{k−1}l,b_k l) from an edge of [0,T], only shifts with i≥k contribute to the residual. In time order −z, z, T−z, T+z the local integrands of 2T times the contrast are

    P_k u+Q_k F,    −P_k u+Q_k F,    −P_k u−Q_k F,    P_k u−Q_k F,

evaluated at those respective times. This follows by shifting the two windows to [−b_i l,T−b_i l] and [b_i l,T+b_i l], with flux signs + and − in terms of F. Interior flux cancels pointwise. Subtracting w/2 from each u leaves the sum unchanged.

The projection in cone.md gives |F|≤min(u,w−u,w/4). Its centered vertices in units of w are (±1/2,0) and (±1/4,±1/4), all sign pairs. The local maximum for each of the four independent regions is w max(|P_k|/2,(|P_k|+|Q_k|)/4). Integration gives the formula. When F=0 the endpoint vertices suffice. For a single speed the result is b τ_w/T, attained by the limiting energy allocation alone.

For sharpness choose maximizing full tensors of unit total density in each region and multiply by w. The finitely many interfaces have zero spacetime measure. Smooth the normalized tensor choices with a compact nonnegative space-time mollifier before multiplying by w. Convexity preserves both dominance inequalities with total unit dust and restores smooth compact spatial support after multiplication. The exchange is simply the divergence and its opposite. Dominated convergence on the finite integration domain gives the stated supremum. The flux-free case uses only zero-flux vertices. Sign reversal follows by swapping selected and remaining tensors. This argument allows arbitrarily steep local changes and makes no assertion of attainment for smooth records. For fixed nonzero moment and one speed, equality requires a jump between filled and empty shares at the edge because b<1, so only a supremum is available for smooth tensors.

These support functions in all directions determine the closed convex set of achievable D vectors up to closure by finite-dimensional separation. Equivalently, sum scaled projected polygons for the four signs on each layer. Interior points relative to the affine span are attainable by convex combinations of smooth approximants (enclose the point by a small simplex, then approximate its vertices). Boundary feasibility for a specified smooth record requires a separate equality test.

## Arm 4. A falsifier with no rest intercept

At β=(3/5,4/5,12/13), r=(4/5,3/5,5/13). Apply R159's three-node curvature weights to averaged paired Y. The equivalent weights d on D are 2r_i divided by the product of the two differences r_i−r_j. They sum to zero. Consequently even an unknown common mean horizontal energy drops out. A constant offset in Y also drops out. The exact values are

| k | d_k | P_k | Q_k | contribution to the coefficient |
|---|---:|---:|---:|---:|
| 1 | 520/27 | 0 | −176/63 | 88/105 |
| 2 | −195/7 | −520/27 | −904/63 | 104/27 |
| 3 | 1625/189 | 1625/189 | 500/63 | 200/189 |

Therefore

    |J_apparent| ≤ (776/135) τ_w/T ≤ (776/135) WR/(cT).

If flux vanishes the coefficient is 928/189. Independent single-speed bounds would give 376/9 even using the sharp individual limits. At fixed T, spatial distribution and free local exchanges the first inequality is sharp in the supremum sense for this one scalar contrast. Enforcing the full readings or measuring horizontal energy can lower it. For transfers use the difference of histories, replacing τ_w by the sum of endpoint bounds unless joint constraints are available.

For a proposed compensated B=J signal one speed gives D_i=J(1−r_i)²/(2r_i). Thus a nonzero specified J cannot be maintained by these exchanges when T>2b_i r_i τ_w/[|J|(1−r_i)²] and T≥2R/c. For example at b=4/5 and r=3/5 the factor is 6. This test assumes the mean horizontal reference really is U. The three-speed contrast needs no such reference. For W=100 J and |J|=1 J, T=600R/c gives an upper limit 388/405 J by curvature alone. This is a designed example, not a material feasibility claim. With independent ordinate radii add the absolute curvature-weighted error sum. A known global calibration uncertainty must be propagated jointly.
