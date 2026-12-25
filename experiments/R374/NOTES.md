# R374 · What do uncalibrated clocks around a loop reveal?

[Plan](PLAN.md) · [Check](check.py) · E-329 · parent [R370](../R370/NOTES.md). ORR, 2026-12-25. This is a relative calibration problem in one spatial dimension. Results use ideal slopes, positive finite clock rates stable across a whole set of measurements, stable propagation and axis labels. No simultaneous circular light path is required.

## F01 · Remove the common propagation factor

At a pair i,j take Xᵢⱼ=received interval on j divided by emitted interval on i. Form dᵢⱼ=√(Xᵢⱼ/Xⱼᵢ) and Dᵢⱼ=√(XᵢⱼXⱼᵢ). Thus dⱼᵢ=1/dᵢⱼ by definition, even when the physical channels differ. A reading hᵢ→κᵢ hᵢ sends dᵢⱼ→(κⱼ/κᵢ)dᵢⱼ, Dᵢⱼ→Dᵢⱼ. Offset errors cancel. Frequencies need the reciprocal interval convention.

A stronger restriction follows by redoing the intersection calculation in **one** chart. Let xᵢ=Lᵢ+bᵢst and hᵢ=aᵢt+cᵢ. Assume |bᵢ|<1. For a j currently to the right of i, and no crossings in either sampling window,

    Xᵢⱼ=(aⱼ/aᵢ)(1−bᵢ)/(1−bⱼ),
    Xⱼᵢ=(aᵢ/aⱼ)(1+bⱼ)/(1+bᵢ).

Set ηᵢ=atanh bᵢ and wᵢ=aᵢ/√(1−bᵢ²). Then Dᵢⱼ=exp(ηⱼ−ηᵢ), dᵢⱼ=wⱼ/wᵢ. Reversing the spatial order changes the sign in the exponent of D and leaves the quotient rule for d. The rapidities are algebraic coordinates on signed slope values in the assumed chart. No boost symmetry for matter entered the calculation.

## F02 · A loop test and its blind spot

For any directed closed walk C, H_C=∏ dᵢⱼ is invariant under every independent constant gain. Internal factors cancel. Under the straight-track single-chart model the same cancellation gives H_C=1 for **every** assignment of the physical rates aᵢ. A loop therefore filters out the very rate information that would be needed for the R370 test. A nonunit product rejects the joint assumptions, with possible explanations including unstable gain, changing trajectories, nonreciprocal propagation, or reuse of records from different states. It cannot alone identify a cause.

A numerical witness using exact rationals: take b=(0,3/5,4/5), unit physical rates and left-to-right stations. Their w=(1,5/4,5/3). Around 1→2→3→1 one obtains d=(5/4,4/3,3/5) and H=1. The metric clocks with w=(1,1,1) give exactly the same H and the same three D. Thus multiple clocks do not repair an uncalibrated rate comparison merely by closing a loop.

## F03 · Exactly which data survive independent gains?

For a finite connected graph choose one rooted spanning tree. Normalize its root weight to one. Multiply directed d values along the unique tree path to each vertex to obtain w. Every chord agrees with dᵢⱼ=wⱼ/wᵢ precisely when its fundamental loop product equals one. This proves sufficiency as well as necessity. For any two d arrays, apply the construction to their quotient. Equal loop products imply that the arrays differ only by gains. Hence D and the independent loop products separate records modulo station gains for the stipulated positive reciprocal pairs. For V vertices and E undirected edges there are E−V+1 chord tests per connected graph. For a forest the d values carry no such test. Each disconnected component leaves its own scale.

This only addresses the d sector. The D sector has an additional compatibility condition in the straight-track model. Orient edges left to right with fixed spatial ordering. The signed log D increments must integrate to η differences. This also follows by the tree proof. For a consistent ordering one can place all positions apart at a common time, then use sufficiently short sampling windows with the stated propagation order. Compatibility of actual offsets and pulse scheduling requires more data than slopes.

## F04 · When a common rapidity function is assumed

Suppose, as a separate model, dᵢⱼ after correction depends only on signed z=ηⱼ−ηᵢ through f(z)>0 with f(−z)=1/f(z). All triples at all rapidities have H=1 exactly if

    f(x) f(y) = f(x+y).

This follows by closing the third edge with −x−y. Under continuity at zero, log f is additive and continuous. Integer multiples, division, and continuity from rationals give log f(z)=kz. Therefore exp(kz) is invisible to every loop, including arbitrarily many velocities. An example f(z)=exp(λz³) gives log H=−3λxy(x+y). It is invisible when one increment is zero or the path doubles back. The cubic is an abstract pair distortion. It cannot arise from the constant single-station rates of F01 for a general triangle.

## F05 · How to recover the lost information

If all stations carry the same initially co-located standard, known gains and unaffected later response except the stated f, one calibrated comparison at a signed z≠0 fixes k=ln d_corrected/z. A comparison at z=0 cannot. Equality at a single nonzero z excludes nonzero k only after the functional form has been established. A finite set of observations cannot establish the functional equation on a continuum. For instance any odd polynomial z∏(z²−zᵢ²) is zero on the measured finite magnitudes and can be added to log f.

**Next branch.** Can the same physical pair be run twice at different speeds with unchanged gains? Divide the two d readings before estimating k. Allow one gain to drift and determine which time order cancels that drift. These questions require a new protocol about stability and motion changes.

## Record

02:39–02:41 UTC. The trial inference that a closed path should expose a per-clock speed law failed at F02. The result is a completeness statement for a finite set of measured slopes under a chosen gain action. It gives no universal physical equivalence.
