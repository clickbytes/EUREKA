# Exact interval projection

For all pins see PLAN. SEED's positive root gives inverse gamma = U/(U+K). Extending that factor to the shifted shell of P070 replaces U by the inertia energy M while retaining K=H(p)-H(0). This is a new postulate for the response. In D1-068 the normalized rate is b₀+(1−b₀)D. Identifying D with M/(M+K) and observing the rate through a stable positive affine instrument absorbs b₀<1 into offset and gain. Neither lab supplies this identification for an arbitrary detector. All readings here are from one state in the same inertial lab. The energy origin cancels.

## Reading projection

For exact readings u,v,w in order of increasing gap, require u>v>w. Then
$$r=(u-v)/(u-w)=a(M+b)/[b(M+a)],\quad M=ab(1-r)/(br-a).$$
For 0<a<b the range is a/b<r<1. Set S=(u-v)(M+a)/a and A=u-S. This reproduces all three readings. Equal readings are impossible for distinct settings, even if a zero-gain extension could produce all equal readings for every M.

Intersect the closed reading box with u≥v≥w. At each vertex with u>w take the ratio above. If there are none return empty. Let l,h be the minimum and maximum. The exact reading image is [l,h] intersected with (0,1). Indeed every convex combination has ratio equal to the vertex ratios averaged with weights proportional to its coefficients times u-w. Diagonal vertices carry zero weight. Conversely the segment between extremizers reaches all intermediate ratios. Strict order follows from an interior ratio. This also handles a singleton. Reject an empty image.

## Energy projection at a common trial M

Use finite closed positive gap boxes [a₋,a₊], [b₋,b₊]. Reject a₋≥b₊. Write r(M,a,b) for the rational function above. At fixed M it increases with a and decreases with b. Its image on the connected ordered rectangle runs from r(M,a₋,b₊) inclusive to r(M,a₊,b₋) inclusive if a₊<b₋, otherwise to 1 exclusively by approach to equality. The images must intersect at the SAME M. Thus start with M>0 and impose just

* $M(h b_+-a_-)\ge a_- b_+(1-h)$.
* Only for separated boxes, $M(l b_--a_+)\le a_+ b_-(1-l)$.

A nonpositive first coefficient makes the set empty. Otherwise divide to get the lower endpoint. A nonpositive second coefficient or absent second inequality leaves infinity open. A positive second coefficient gives an attained upper endpoint unless below the lower one, which means empty. Equal positive endpoints are allowed. Zero is always excluded. Thus all positive finite endpoints are attained. No independent bound on S is assumed. The construction uses rectangular uncertainty only. Correlated calibration errors require their own joint region.

## Challenge and second route

At a=1,b=3 J, u in [9,11], v=7,w=5, r in [1/2,2/3] gives [1,3] J. Splitting u admits 2/6 and falsely permits arbitrarily large M. Setting u=9 gives M=3 exactly. With u=8 only, r=1/3 is infeasible. With u in [8,9] the range is [3,infinity). Independently, at fixed M and rest u, each positive gap box [d,e] with reading [j,k] requires
$$ (u-k)(M+e)/e\le S\le(u-j)(M+d)/d $$
by monotonicity in gap. Intersect with S>0 and reuse u everywhere. This is exact for separated ordered boxes, including a fourth one. For overlapping boxes retain the order constraint on reconstructed gaps. For the example the first two exact losses give S=(u−7)(M+1)=(u−5)(M+3)/3, so M=3/(u−8). At u=9 the fourth gap 9 J gives 3, excluding a reading of 4 for that fixed rest reading.
