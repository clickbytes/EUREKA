# R558 second independent review · Session 75

Reviewed the rewritten reconstruction at base `4d52bad` against the stated point model and the finite-profile `K` formulation. Scope: arbitrary connected support, quadrature reduction, and the distinction between point and gated moment cones. No source dossier or Git state was changed.

## Findings

The point transform is correct: the three offset-free contrasts are the moments of the positive measure `ν=Σ A_i z_i² δ_{z_i}`, with `z_i=sin² p_i`. The corrected physical criterion properly removes the invisible zero-support faces, and the displayed two-node construction for `c<b`, positive variance, is internally consistent: its nodes and weights reproduce the first two normalized moments and hence the third. The stated zero-variance endpoint and `c=b<a` obstruction are also right.

The connected-band statement in BC4 is a point-support statement about the image `Z=sin²(B)`. It cannot be promoted to arbitrary connected *support* of a gate or frequency measure without retaining the push-forward weights. For finite gates, the mode parameter `p` and exposure coordinate `r` jointly determine `z=sin²(pr)`; connectedness of the union of possible z values does not imply that an arbitrary measure on that union is realizable by a finite positive mixture of the specified gate kernels. BC4's converse is valid for point gates with freely chosen nodes in the band, subject to the endpoint qualifications it gives.

BC5's finite-mixture convex-hull equivalence is correct when `K0(p)>0` for every selected node: normalized mixture weights are `A_i K0(p_i)/a`, and the converse rescales each finite convex weight by `a/K0`. Closure is not interchangeable with this hull when `K0` approaches zero. The claim that a connected parameter interval reduces every feasible planar point to two curve points needs care at noncompact/open ends: the standard connected-set two-point theorem applies to a connected set and its convex hull under its precise hypotheses, but the curve here is the image of the subset `K0>0`, which may be disconnected by zeros or may omit limiting endpoints. The dossier should either prove connectedness of that positive domain and give the applicable exact theorem, or state the universally safe bound of three points (Carathéodory in R²). Do not use the two-point reduction for arbitrary disconnected allowed frequency sets; three is the safe bound there.

The narrow-band counterexample is relevant: the unrestricted two-node realization does not establish a fixed-band converse. Likewise, the R559 signed-area exclusion depends on its particular `r²` gate that cancels the envelope and yields uniform phase measure on one interval. Arbitrary connected support/profile does not inherit that sign theorem. The note already marks this distinction; preserve it in any summary.

## Checker

Command: `.venv/bin/python -B experiments/R558/check.py`

Full output:

```text
PASS trig identities and d=(m0,m1,m2)
PASS exact one-atom control: (Fraction(2, 1), Fraction(2, 3), Fraction(2, 9))
PASS exact two-atom control: (Fraction(3, 1), Fraction(5, 4), Fraction(11, 16))
PASS closed-support inequalities and endpoint/failure controls
PASS visible support, missing node, two exact lifts, narrow band, signed witness
```

The symbolic controls verify selected identities and witnesses; they do not prove the general quadrature assertions or gate realizability. No additional mandatory correction to the point reconstruction was found. The connected-profile two-point reduction needs the qualification above before being relied on beyond a connected positive `K` domain.
