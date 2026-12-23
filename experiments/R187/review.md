# R187 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) cefbfc9. [R186](../R186/review.md) supplies the invariant at fixed laboratory energy. Write j = P·a, B = P−ja, b = |B|, p = |P|, h = √(1−μ²) and D = Q(2U+Q). All momentum variables include c and have units J.

## F01 · Finite means

A mean m has axial component t ≥ μ and transverse magnitude r ≤ √(1−t²) = l. For l > 0 split W in fractions (1±r/l)/2 between directions ta ± l e with e along the transverse mean or any transverse unit vector if r = 0. For l = 0 the axial ray suffices. Thus the closed truncated ball is exact.

    D = 2W(E−P·m)+W²(1−|m|²)
      = (E+W)²−U²−W² |m+P/W|².

The farthest feasible mean minimizes D and the nearest maximizes it. The segment between them yields every intermediate value by continuity with at most two rays per mean.

## F02 · Ray extrema

For p > 0 the maximum and minimum ray dot products are

    L = p if j ≥ μp, otherwise μj+hb,
    l_min = −p if −j ≥ μp, otherwise μj−hb.

Indeed at fixed axial component t the endpoints are jt ± b√(1−t²), with unconstrained extrema at ±j/p and the rim selected when excluded. If b = 0 all azimuths tie at the same t. If p = 0 both products vanish for every ray. The packet minimum is 2W(E−L) since the norm term is nonnegative and vanishes only for one direction. Exactly the interval [2W(E−L),2W(E−l_min)] is possible for single rays, by connectedness of the cap. A forward ray for p > 0 requires j ≥ μp and a head-on ray requires −j ≥ μp. Fixed momentum requires μ ≤ 0. Matched velocity requires j/E ≥ μ, since m = P/E.

## F03 · Nearest point

First project −P/W onto the full ball. If p ≤ W and −j ≥ μW, the point itself is feasible and stops the receiver. If 0 < W ≤ p and −j ≥ μp, the feasible ball projection is the single ray −P/p. Otherwise the plane must be active. A minimizer with a strict axial inequality could move a small distance toward the excluded full-ball minimizer and improve. On the plane the remaining problem projects −B/W onto a disk of radius h. For b ≤ hW use m = μa−B/W. For b > hW use m = μa−hB/b.

The minimum squared residual momentum is respectively 0, (p−W)², (j+μW)² or (j+μW)²+(b−hW)². At b = hW the plane and rim agree. At b = 0 the disk projection never requires a transverse unit vector. A single ray achieves the packet maximum exactly when this unique projection has unit norm, including stop at W = p, the spherical face and the rim or its tie. The plane interior requires a genuine mixture.

## F04 · Inverse test

For Q > 0 set D = Q(2U+Q). The largest admissible W is D/[2(E−L)]. For the least W test these candidates against the same projection branches above, keeping only positive values.

| Branch | Candidate W |
|---|---|
| Stop | U+Q−E |
| Spherical | D/[2(E+p)] |
| Plane | (D−b²)/[E−μj+√((E−μj)²+h²(D−b²))], only for D > b² |
| Rim | D/[2(E−μj+hb)] |

The plane equation is D = b²+2(E−μj)W+h²W². Its intercept matters even when the transverse input is hidden by the projection. Rationalization also works when h = 0. Negative or zero candidates cannot be rescued by squaring. Branch boundaries may duplicate a valid root but cannot produce distinct valid roots. For fixed m the derivative of D is at least 2(E−p) > 0. Both envelopes inherit this lower slope bound and are continuous by compactness, start at zero and grow unboundedly. Consequently the inverse interval has no gaps. A desired Q = 0 needs W = 0, outside the stated domain.

At μ = 1 the only mean is a, so both costs equal D/[2(E−j)]. At μ = −1 the full ball gives back the spherical branch up to W = p and stop thereafter. At p = 0 the minimum D is 2EW, and the maximum is 2EW+W²[1−max(μ,0)²]. At j = p ≥ 0 the minimal residual magnitude reduces to max(p+μW,0), agreeing with R186.

## F05 · Oblique controls

Set (j,b,p,U,E) = (3,4,5,12,13) in joules. At μ = 0 the forward ray is admitted but the backward ray is excluded. For W = 3 J the rim gives m = −B/b, residual square 10 J² and D = 102 J². At W = 4 J both rim and plane give D = 136 J². At W = 5 J, m = −4B/(5b) is realized by fractions 9/10 against B and 1/10 along it. The residual square is 9 J² and D = 171 J², versus a single-ray maximum of 170 J². Inverting gives W_low = √(169+171−16)−13 = 5 J. The formal rim inverse 171/34 J exceeds the rim switch and fails the branch test.

At μ = 4/5 the forward ray is excluded and L = 24/5 J, strictly less than 5 J. At μ = −1/2 and W = 6 J the plane touches stop, giving Q = 7 J and D = 217 J². At μ = −3/5 and W = 5 J the backward rim ray stops the receiver exactly. These are geometric comparisons under the stated absorption boundary.
