# R199/F03 · Independent review of the finite maximum

[Supplementary plan](PLAN-F03.md) cf8393f · [Original proof](RUN-001.md) · same positive effective factors, independent windows, finite nonempty count table and Cartesian product of closed log intervals. Derived from the plan and the original F02 test. This is a second analytical decision rule for the same model.

## Strip reduction

Take **reported** counts in cycles and set xᵢ = Bᵢ/Aᵢ, yᵢ = Cᵢ/Aᵢ. These positive ratios are dimensionless. Put q = exp(2ε) and K = q². For given positive coefficients the nominal weighted sum can move by factors exp(±ε), as can C. Intersecting these two ranges by F02 and dividing by the nominal Aᵢ gives

    yᵢ/q ≤ α + βxᵢ ≤ q yᵢ.

This is a closed strip Sᵢ in the entire coefficient plane. The use of F02 depends on positive coefficients, so impose the open quadrant Q separately. Outside Q the strips are only auxiliary sets. No uncertainty boxes on the two ratios have been assumed.

## All obstructions on at most three sets

Use a **single** Q in the family with all the Sᵢ. If the intersection fails, a minimal failing subfamily has size at most three. Otherwise omit each member in turn and choose a point meeting all others in that subfamily. The augmented points (α,β,1) are linearly dependent. A nonzero relation has coefficients of both signs because their sum is zero. Normalize the two sides to obtain equal convex combinations with disjoint index sets. For each member, at least one combination uses only points in that member, so their common value meets every constraint. In particular the combination omitting Q's deletion witness has both coordinates strictly positive if Q is present. The deletion witness for Q itself need not have positive coordinates. This proof needs no closure assumption.

All single sets and Q with one strip fit. Two strips at distinct x intersect in the unrestricted plane by choosing their central values and drawing a line. The remaining cases give exactly the following tests.

1. **Repeated x.** When xᵢ = xⱼ the allowed line values must overlap. This requires K ≥ max(yᵢ/yⱼ, yⱼ/yᵢ). At contact any common value h > 0 admits α = h/2, β = h/(2xᵢ). Thus adding Q makes no change. Three strips with at most two distinct x values fit in the unrestricted plane whenever the repeated groups pass these pair tests. Pairwise overlap of closed intervals gives a common height for each group, and one can join two heights by a line.
2. **Q and two strips with xᵢ < xⱼ.** The attainable ratio of positive line heights hⱼ/hᵢ from the strips fills [yⱼ/(K yᵢ), K yⱼ/yᵢ]. The line has positive slope and intercept exactly for 1 < hⱼ/hᵢ < xⱼ/xᵢ, since β = (hⱼ−hᵢ)/(xⱼ−xᵢ) and α = (xⱼ hᵢ−xᵢ hⱼ)/(xⱼ−xᵢ). Intersection therefore requires and suffices that

       K > yᵢ/yⱼ,       K > xᵢ yⱼ/(xⱼ yᵢ).

   Equality in the first forces at best β = 0, and in the second α = 0. No analogous strict condition applies to a repeated x.
3. **Three strips at xᵢ < xⱼ < xₖ without Q.** Put w = (xⱼ−xᵢ)/(xₖ−xᵢ) and m = (1−w)yᵢ + w yₖ. Interpolating the two outer intervals gives exactly [m/q, qm]. Its intersection with the middle interval requires and suffices that K ≥ max(yⱼ/m, m/yⱼ). The signs of this particular line are irrelevant to this subfamily. All signs are enforced by the subfamilies containing Q.

The strict maximum S below is denoted U in P101 revision 2. Let W be the maximum of 1 and every weak right side in cases 1 and 3. Let S be the maximum of the strict right sides in case 2, using 0 for an empty list. Then

    fit ⇔ K ≥ W and K > S,
    ε_inf = ln(max(W,S))/4,
    attainment ⇔ W > S.

Every larger budget works. When W = S the strict constraint wins. This handles a single window, exact ties and a continuum of optimal coefficient splits. For a constructive witness at any accepted budget, the original interval algorithm recovers coefficients and F02 recovers true counts. At fixed K the algebras agree because both are equivalent to the same positive-strip intersection.

## Exact challenges

- A single x shared by all windows gives W = max y/min y, S = 0. In particular x = (1,1), y = (2,2) fits at zero error. Applying the distinct-x strict tests to ties would incorrectly reject this case. If y = (2,3), contact at K = 3/2 is allowed.
- For x = (1,2), y = (2,5), W = 1 and S = 5/4, excluding equality. Swapping the pure rows, then sorting, gives x = (1/2,1), y = (5/2,2). The same obstruction now comes from zero slope. With original pure rows and y = (2,3), S = 3/4 and W = 1, so unit coefficients fit exactly.
- The shortcut of using only pairs misses x = (1,2,3), y = (2,3,7/2). Each strict bound is below 1. The middle chord height is 11/4, giving W = 12/11. At contact α = 5q/4, β = 3q/4 fit. For the other direction of interpolation take y = (2,5/2,7/2). Now W = 11/10, S < 1 and contact uses α = 5/(4q), β = 3/(4q). Omitting the reciprocal chord constraint would miss this failure at K = 1.
- With x = (1,2,3), y = (2,3,2) the chord and a strict pair both give 3/2. At contact the second height must be at least 3/q while the third is at most 2q = 3/q. A positive slope is impossible. A weak maximizer alone cannot establish attainment. A second tied example with repeated x is x = (1,1,2), y = (2,3,2). The repeated group touches at the largest available height of the last strip.

All controls use positive reported counts, realizable as table inputs with Aᵢ = 1 cycle, Bᵢ = xᵢ cycles and Cᵢ = yᵢ cycles. The argument does not assume these central readings are themselves compatible. It makes no claim for dependent measurement errors or linked exposure histories.
