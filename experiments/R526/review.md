# R526 independent review

Reviewed the global classification, all zero-slope branches, the convex-set argument, and the smooth/domain and regularity counterexamples. No files outside this review were changed.

## Verdict

**No mandatory correction found.** The written proof establishes the claimed classification for u∈C²(Rⁿ) and the exact pointwise identity on all finite Euclidean canonical field space. The global-domain and regularity qualifications are essential and are stated.

## Geometric proof audit

For a≠0, w=4(au+b)/a²≥0 and the premise gives ‖∇w‖²=4w. On w>0, r=√w is C² and ‖∇r‖=1. The regularizations √(w+δ) have gradient norm at most one, so their pointwise limit r is globally 1-Lipschitz, including across Z={w=0}.

Differentiating ‖∇r‖²=1 gives Hess(r)∇r=0. The C¹ gradient flow therefore has constant velocity and follows a straight line. It extends forward for all finite times; running it back to t=−r(x) reaches a point p∈Z. The Lipschitz inequality and this footpoint show r(x)=dist(x,Z). For any exterior point's ray p+tn, the footpoint and Lipschitz bounds give r(p+tn)=t for all t>0: for t below r(x), use r(p+tn)≤t from p∈Z and r(p+tn)≥r(x)−|x−(p+tn)|=t. Comparing with every z∈Z, squaring and sending t→∞ gives n·(z−p)≤0. Each such support halfspace contains Z and excludes its associated exterior point; their intersection is exactly Z, hence Z is convex.

For the affine-hull step, a nonempty finite-dimensional convex set has relative interior in its affine hull L, and the relative interior is dense in the set. Since w=0 on a relative open set, its Hessian has zero quadratic form in every direction parallel to L there; continuity extends this to all of Z. If x∈L\Z, its foot p∈Z⊂L, so the ray direction lies parallel to L. Along the normal ray w(p+tn)=t², forcing second directional derivative 2 at p, contradicting that Hessian condition. Thus Z=L, and w is squared distance to an affine subspace. This yields the orthogonal-projection formula, including rank zero and either sign of a.

For a=0, b<0 is impossible; b=0 forces a constant. For b>0, r=u/√b has global unit gradient. Its complete straight characteristics and the two Lipschitz limits as t→±∞ imply r(y)=r(x)+n·(y−x) everywhere, so u is affine. No division by a vanishing gradient is used.

The nonsmooth half-space example is C¹ with Lipschitz first derivative and satisfies the normalized equation, but is not C². The annular radial construction in R525 is smooth but leaves all of Euclidean space. Both correctly delimit the theorem rather than refute it.

`.venv/bin/python -B experiments/R526/check.py` passed all controls. The proof's global flow and convexity steps are written arguments beyond the symbolic checker.
