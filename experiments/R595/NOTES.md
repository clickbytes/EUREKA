# R595 · Which range fraction reaches the force chart?

[Plan](PLAN.md) · [reproduction and held corrections](RUN-001.md) · [input acquisition](../R594/D2-05.md). Session 77, E-551. The table coordinates were already read and their gain and support were disputed in R594. A fitted ratio is conditional on the specified reader. No unconditional coupling limit is derived.

**At the same five plotted levels the allowed short contribution changes with how positions are associated.** Freeze a positive inverse-square reference plus one 1 mm exterior profile, 2 fN simultaneous vertical error, and a 50 µm design budget. Define w as the contribution to the nominal 3–5 mm drop. If each point can move independently, the sharp interval is [0, 0.929457] rounded. If the instrument instead takes the same translated positive exposure at every position, with absolute mean shift at most 50 µm, the sharp interval is [0, 0.473478]. Equality of transfer functions is a physical assumption. A small total variation loss of one percent per bin within the stated support gives an upper guarantee 0.530702, which can be conservative. Actual trace acquisition remains open.

| Target | Claim and failed substitution | Challenge |
|---|---|---|
| [D2-01](D2-01.md) | Five force levels project onto a closed range fraction by 100 inequalities. An arbitrary monotone common readout can map one kernel to the other. | [Interval and sign audit](review-interval.md) |
| [D9-01](D9-01.md) | At fixed exterior coefficient, the same integrated mass can support distinct shell moments. A density dimension alone cannot set scalar charge. | [Material](review-reader.md) |
| [D2-05](D2-05.md) | One nonuniform triple plus a five-point witness sets a sharp common-exposure ceiling. Independent or signed gates defeat the conclusion. | [Coordinator audit below](#gate-audit) |
| [D9-04](D9-04.md) | A change of harmonics 3–5 preserves low-line transfer and reproduces all five levels of a particular mixed profile. A signed line reading would add information. | [Transfer versus actual outputs](review-signed.md) |
| [P188](P188.md) | A centered clock difference and a local material slope separate two preset ranges. A free nonlinear response can erase the distinction. | [Field, drift and precision](review-reader.md) |

## Gate audit

The coordinator drafted D2-01 and D9-01 separately. To check the reader used in D2-05, take drop weights $(1,-1-U,U)$ for labels 3, 3.5 and 5, where $U=(13.5+4)/(427/18-4)=63/71$. The largest possible numerator and smallest denominator require the same middle correction. For a common radial shift Z, $K_p(t)=\int_p^\infty s e^{-st}\,ds$. For a positive two-term amplitude the measure is positive. Division of the first drop by the second forms a weighted average of $(e^{s/2}-1)/(1-e^{-3s/2})$. Its derivative is positive by representing both intervals as integrals of the same exponential. A nondegenerate shared mean-zero exposure tilts that measure by a strictly increasing moment factor. The least favorable shared law is consequently the furthest allowed deterministic point. For a positive driver the maximum of the contrast correction per bin relative to a fixed support is the total variation bound times that bin's oscillation. The challenge intervals conserve one reference mean. Ordinary gate leakage can be positive or negative. The force [spectral challenge](review-signed.md) confirms the importance of a genuinely independent gain test.

An explicit positive witness for $w=0$ and the matched witness at the upper face satisfy all five simultaneous inequalities in the [replay](check.py). Linear interpolation in the unnormalized profile coefficients with the **same shift** reaches the full positive interval by continuity of w. Do not mix drop fraction with coefficient share or carry a signed deconvolution into the common positive proof. For the latter, negative lobes invalidate the moment comparison. For a positive extension of a Newtonian source, separate composition and geometry calibrations are still necessary.

## Decision

The gain and geometry objections survive all five cases. No new historical stage, claim of a detected scalar or owner extension. Next ask what finite reader structure removes the fitted clock gain, what a signed harmonic actually discloses, and which unmeasured sensitivities restore the degeneracy. Preserve instrument supports rather than identifying a material calibration across clocks and torsion experiments.
