# R162 · One-speed edge bound

Use the matched, paired averaging conventions in R161/window.md. At each position take h=−βx/c. The window length T≥2R/c keeps the two edge blocks disjoint. At h>0 the local integrand of twice T times the residual is

    ∫_T^{T+h}(u+βf) dt + ∫_{−h}^0(u−βf) dt
      −∫_0^h(u+βf) dt − ∫_{T−h}^T(u−βf) dt.

Here f=S_n/c. For negative h exchange h,β with −h,−β. At h=0 the local residual vanishes. Joint dominance implies |f|≤min(u,w−u), hence both u±βf lie in [0,w]. The two positive terms contribute at most 2|h|w. The subtracted terms together are also between zero and that value. Thus

    |D| ≤ ∫ |h| w dV/T = |β| τ_w/T ≤ |β| RW/(cT).

The first draft added all four absolute values and obtained twice the sharp bound. That attempt discarded positivity. A flux-free selection occupying the entire dust budget outside the time interval [0,T] and none inside attains the measurable upper bound. Smooth that indicator in time with a positive unit-mass mollifier of width tending to zero. Since each integrand is bounded by w on a finite slab, dominated convergence gives sharpness for smooth histories as a supremum. Equality would require a jump at an edge whenever h is nonzero and w positive, since |β|<1. The radius-only bound can be approached by concentrating mass near |x|=R.

These are selected energy ledgers with prescribed local exchanges into a complementary part of one static dust total. No law of matter, bound on time derivatives, measured baseline value or independent source constraint was imposed. See joint.md for the common-history result and edge.py for scalar controls.
