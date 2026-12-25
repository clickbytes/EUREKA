# R383 · Calibrating a two-family signal grid by diamond content

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-338 · conditional E1. Pinned dependencies in the plan. [Radar scale](../R370/NOTES.md) · [incidence and straight tracks](../R378/NOTES.md). Geometry is 1+1 dimensional. No higher-dimensional volume or law of material motion is inferred.

2026-12-25 UTC, 02:45. Chose a calibrated additive area measure as a separate detector input. First tested one diamond and then the full family. The unit scale supplied by the detector must be explicit.

## F01 · What is a diamond reading?

Take t in seconds and x in metres, with chosen signal speed s>0 in m/s. Use null coordinates u=t−x/s, v=t+x/s. Two events p≺q have positive differences in both labels for strict timelike separation. The intersection of the causal future of p and causal past of q is the rectangle [u_p,u_q]×[v_p,v_q] in these coordinates. For the representative

    dτ²=dt²−(dx/s)²=du dv,

the magnitude of the determinant in (u,v) is 1/4 because each off-diagonal metric component is 1/2. Hence its positive two-volume is

    A(p,q)=∫ dt dx/s=Δu Δv/2

in s², or sA in m s in the original t,x labels. For a rest interval of T seconds the width in x/s increases from 0 to T and then falls to 0 over T seconds. The triangle area T²/2 independently checks the factor. Null-separated endpoints enclose zero area. They cannot fix a multiplier.

Assume an ideal independent detector supplies a nonnegative dimensionless content N(D) on each measured diamond, additive under partitions with zero boundary content. One possible idealization is a known continuous event density ρ>0 per s², homogeneous with respect to the candidate proper area, N=ρA. A finite integer tally cannot equal ρA exactly for arbitrary tiny diamonds. The premise concerns exact measure values or known mean counts under a named sampling law. No random counts are generated. The equality of this density in the two calibrations is a physical premise. Using the product of null-label differences as the observed N would assume the calibration at issue.

## F02 · Every positive rectangle

The complete ordered grid in [R378](../R378/NOTES.md) allows u′=f(u), v′=h(v) for strictly increasing bijections. Suppose both charts use the same constant ρ in common units. Equality of the measured content requires

    [f(b)−f(a)] [h(d)−h(c)] = (b−a)(d−c)

for every a<b and c<d. Fix one c₀<d₀. Its positive finite increment supplies α=(d₀−c₀)/[h(d₀)−h(c₀)]. Therefore f(b)−f(a)=α(b−a) for every a,b. Holding any one nonzero first interval fixed now gives h(d)−h(c)=(d−c)/α. Thus

    f(u)=αu+u₀,     h(v)=v/α+v₀,     α>0.

Every such map passes the test. Only independent interval variation, positivity and a common density entered. Neither differentiability nor straight free tracks are needed. Nondegenerate rectangles suffice. If the two assigned constants are instead ρ and ρ′, the same proof yields slopes A,B with AB=ρ/ρ′. An unknown ratio leaves one free common scale. If an unknown constant is shared in matched units, it cancels. Relative scale across the charts can then be determined even without knowing the total number of SI seconds represented by one unit.

## F03 · Time orientation, exchange and scale

Allow the family names to be interchanged globally. In a connected complete grid, all distinct lines in one family are disjoint and every line of the opposite family meets them. This incidence pattern forces a bijection mapping complete lines to complete lines either to preserve the two families throughout or to swap both. Preservation of future order forces increasing label functions for each receiving family. A swap followed by the maps in F02 gives u′=αv+u₀, v′=u/α+v₀. The swap alone is x/s→−x/s, preserving future order and reversing spatial handedness. Positive area cannot choose that handedness.

Without future orientation, reversing both labels preserves positive area and reverses time. Reversing only one label preserves unsigned rectangle area yet sends a strictly future timelike displacement to opposite-signed null increments. It fails causal comparability. Area data by themselves admit this failed candidate.

For the unswapped case put α=exp η. In (t,x/s) the linear part has diagonal cosh η and off-diagonal −sinh η. Its determinant is 1. In the notation of R370 the remaining factor is d=√(AB)=1 **because the compared densities are equal**. A common shift of the event origins survives. A known density ratio alone cannot fix rapidity. An active boost symmetry of matter requires independent premises.

## F04 · How much coverage is needed?

On a bounded product window I×J with nonempty interior, exact readings for *all* contained positive rectangles suffice on that window by the F02 proof. The result uses one fixed second interval throughout I and one fixed first interval throughout J. If every point of a connected open measured region lies inside such a local product with complete subrectangle records, the affine formulas agree along overlaps because two coinciding affine functions on an open interval have identical coefficients. This gives one pair of slopes and offsets on the connected region in a single global grid. No continuation is forced off the observed projections. For example f(u)=u for u≤T and f(u)=u+(u−T)³/T² for u>T, T>0, h(v)=v preserves every tested rectangle with u≤T while differing outside.

A finite list of rectangles is weaker. With positive widths and finitely many first-axis endpoints choose an open gap (l,r) containing none of them, in the measured window. Write z=(u−l)/(r−l) there and choose

    f(u)=u+ε(r−l) z²(1−z)²,    0<ε<1,     h(v)=v.

Elsewhere let f(u)=u. The endpoint values and first derivatives match the identity. Its slope is at least 1−ε/2 by |2z(1−z)(1−2z)|≤1/2. Thus all recorded diamond contents are preserved, while the midpoint moves by ε(r−l)/16 in seconds. In the special case where straight tracks have already forced global affinity, **one** independently calibrated positive diamond then suffices for AB. A single vanishing-width record still fails.

An alternative ideal data family uses all rectangles anchored at one interior origin. If they cover every choice of the other endpoint in one future quadrant, fixing one factor again gives linearity there. The extension to unobserved quadrants needs additional records.

## F05 · Distinguish metric area from an unmeasured density

Take a global chart change f(u)=u+u³/T², h(v)=v, T>0 in seconds. It is an increasing smooth bijection. In the first chart use density ρ per candidate s². In the second assign

    ρ′(f(u),v)=ρ/(1+3u²/T²).

Every event count agrees because ρ′ f′ h′=ρ, although the candidate product intervals differ. Across u from 0 to T and v from 0 to T, the new coordinate rectangle doubles in area and the transformed density exactly compensates. This witness survives a calibration of ρ at u=0. Taking f(u)=1.01u would instead be a common constant distortion of one label, absorbable by constant density recalibration. These examples compare different candidate uniform-area assignments or coordinate descriptions with transported detector density. They do not change a physical volume by relabelling a fixed metric.

The obstruction has a precise boundary. Under smooth positive derivative changes and continuous positive densities, equality on all rectangles implies by shrinking rectangles

    ρ′(f(u),h(v)) f′(u)h′(v)=ρ(u,v).

When the original density is constant the transformed density must factor as a function of u′ times a function of v′. For example ρ′=ρ exp(u′v′/T²) has nonzero mixed derivative of ln(ρ′/ρ) and cannot be absorbed by two separate reparametrizations. An arbitrary physical change of source density need not be a label change. Conversely, if metric area carries an unknown conformal factor Ω²(u,v) relative to du dv/2, a marked count measures the product ρ Ω². Independent pointwise knowledge of ρ would recover Ω² in that chart from shrinking diamonds. A single constant known only at one point does not supply that information elsewhere.

2026-12-25 UTC, 02:46. Retained the failed one-diamond inference in the nonlinear class. Exact controls separate signed causal order, finite sampling and count-density compensation.

**Next branch.** Can a realizable preparation give homogeneous density per proper spacetime area without borrowing the clock calibration to be measured? Compare independent matter densities to radar and distinguish mean count fluctuations from a changing area law. [R385](../R385/NOTES.md) asks which material responses keep null timing records unchanged.
