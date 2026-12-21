# R72 · TOV scale family and pressure-weighted trace range (T04–T05)

Frozen plan `experiments/R72/PLAN.md` at `1ecf525014e8f3f6404d1223fcb2b900b7c845d9`. Execution checkout matches. Pinned inputs: STO `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`proofs/correspondence.py` E1/E10 and `docs/correspondence.md`), SIRA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` (`models.py`, `research/notes/A94-readers.md`). Only `experiments/R72/scaling.md` and `scaling_check.py` changed; no commits.

## T04 · Density-scale symmetry of the TOV and SIRA equations

### Direct SI transformation

For a static, isotropic perfect fluid, with `ε,P` in Pa and enclosed mass `m` in kg, use

`dm/dr=4πr²ε/c²`,
`dP/dr=−G(ε+P)(m+4πr³P/c²)/[c²r²(1−2Gm/(rc²))]`.

At fixed physical `G,c`, for a dimensionless scale `λ>0`, define

`r̃=r/√λ`, `m̃(r̃)=m(r)/√λ`, `ε̃(r̃)=λε(r)`, `P̃(r̃)=λP(r)`.

Then `dm̃/dr̃=dm/dr` and `dP̃/dr̃=λ^(3/2)dP/dr`. The right sides transform identically: `r²ε` is invariant; in the TOV pressure equation, `(ε+P)→λ(ε+P)`, the mass-plus-pressure bracket scales `λ^(−1/2)`, and `r²→λ^(−1)`, giving `λ^(3/2)`. The relativistic denominator is invariant because
`2Gm̃/(r̃c²)=2Gm/(rc²)`. Thus this is a symmetry of the dimensionless TOV solution shape. For a linear EOS `P=wε`, `w` stays fixed. The surface radius and mass scale as `λ^(−1/2)`, central density and pressure as `λ`, while compactness and the normalized lapse profile stay fixed. To preserve the boundary matched solution, scale the entire star and retain the same dimensionless surface condition (e.g. `P(R)=0`).

The E9 lapse relation `d ln N=−dP/(ε+P)` is invariant under the same map, as is the surface matching `N(R)=sqrt(1−2GM/(Rc²))`; hence the lapse profile at corresponding scaled radii is unchanged. This establishes physical homologous TOV solutions with different dimensional densities, radii and masses when `G,c` are fixed.

### SIRA mass routes and unit distinction

SIRA's pressure-only inversion uses the Newtonian hydrostatic identity
`m²=(8π/G)∫₀ᴿr⁴(−dP)` (README/A94 reader table; `models.py` numerically encloses this expression). Under the TOV scaling, `r⁴` contributes `λ^(−2)` and `dP` contributes `λ`, so its inferred mass scales `λ^(−1/2)`. Its density route `m=(4π/c²)∫₀ᴿεr²dr` scales `λ·λ^(−1)·λ^(−1/2)=λ^(−1/2)`. The units check: `r⁴dP/G` has kg²; `εr²dr/c²` has kg. This covariance does **not** make the pressure-only Newtonian identity exact in GR; SIRA presents it as an inverse route/interval, and A94 explicitly says that pressure route alone is wide in strong gravity. TOV/E10 provide the relativistic context separately.

This `λ` family is not merely a change of units. Physical constants `G,c` are fixed and dimensionful properties of the material solution change. STO E1/E1b describes a change of units/description where constants and all relevant quantities scale together so dimensionless invariants stay fixed (E1b sends `Λ→Λ/Ω²`); that is a different operation. Here different stars can be homologous in dimensionless structure while having different physical `R,M,ε,P`.

STO E1 is explicitly a solution-space correspondence under a common scale; E1b checks constant metric rescaling with the corresponding cosmological-constant rescaling. The TOV scaling above is a direct dimensional symmetry of the fixed-`G,c` fluid equations. It should not be attributed to an observed material family without an EOS and boundary data. SIRA's interval algorithm is a tested reconstruction method for its declared pressure/density inputs, not a proof of an exact relativistic inverse formula.

## T05 · E10 as a pressure-weighted trace average

STO E10 gives, for a static spherical star with finite integrals and `N>0`,
`Mc²=∫(ε+3P)N dV` (Tolman mass) and
`Q_trace=∫(ε−3P)N dV=Mc²−6∫PN dV`.
Assume `ε>0`, `P≥0` in the matter and define `w=P/ε`. Since `ε+3P>0`, set normalized positive weight
`dμ=(ε+3P)N dV/(Mc²)`, with `∫dμ=1`. Then the exact transformation is

`Q_trace/(Mc²)=∫[(ε−3P)/(ε+3P)]dμ=∫[(1−3w)/(1+3w)]dμ`.

This is dimensionless; both numerator and denominator integrals have energy units. The function `h(w)=(1−3w)/(1+3w)` is strictly decreasing for `w≥0`, since `h'(w)=−6/(1+3w)²`. If `0≤w≤w_max` everywhere, the sharp algebraic enclosure is
`(1−3w_max)/(1+3w_max) ≤ Q_trace/(Mc²) ≤ 1`.
The upper equality occurs when `P=0` almost everywhere in the weight measure; the lower equality requires `w=w_max` almost everywhere. These are sharp for the weighted-average class. They need not be attained by a globally regular TOV star with a zero-pressure surface; no such realization is inferred. If `w_max≤1/3`, the trace is necessarily nonnegative. If `w_max>1/3`, the lower bound is negative and this cap alone gives no sign conclusion; the actual weighted profile may still yield a positive trace.

Comparison to R70/T03: the uniform-density Schwarzschild interior trace ratio stays positive through its DEC range `u≤3/4`, and its zero occurs outside DEC. This weighted-average bound explains a simple sufficient sign condition (`P/ε≤1/3` everywhere), not the exact compactness-dependent sign threshold for the uniform-star profile. Equalities in the algebraic interval are not automatically self-consistent material solutions.

STO's E10 `correspondence.py` derives the Tolman surface flux from the static field equation and subtracts `6∫PNdV`; the source calls the result the self-gravitating trace/clock quantity. E6's flat conservation argument is separately limited to stationary closed systems; self-gravity adds the virial correction. We carry E10 as a conditional static-GR identity and do not claim the global scalar is an individual operational clock readout. SIRA's A94 labels the trace `∫(ε−3P)N dV` and the Tolman integral `∫(ε+3P)N dV`; it separately notes radiation is traceless but still carries energy. A trace sign is not a mass or energy sign.

## Independent controls and run record

The control uses mpmath 1.3.0 at 50 decimal digits and SI values with nontrivial units. It checks the fixed-`G,c` TOV RHS scaling, invariant compactness, scaling of both SIRA integral routes, the exact weighted trace identity, a nonconstant pressure-ratio sample inside its sharp interval, constant-`w` equality, and the `w_max=1/3` sign threshold.

Command: `.venv/bin/python experiments/R72/scaling_check.py`

Complete output:

```text
PASS TOV scaling and invariant compactness
PASS SIRA pressure/density mass scaling
PASS E10 pressure-weighted trace identity and bounds
lambda,r,m,eps,P = 7.3 12000.0 2.0e+30 2.4e+34 7.2e+33
compactness = 0.24753867563728885 scaled compactness = 0.24753867563728885
trace ratio sample = 0.0539018503620273532 bound = [ -0.0909090909090909091 , 1 ]
constant w=.3 trace ratio = 0.0526315789473684211
```

All relative residuals are below `1e-45`; the plan's normalized tolerance is `1e-8`. Failed control attempts retained: an initial exact `compactness==scaled_compactness` comparison was too strict for independently rounded 50-digit arithmetic and was changed to an absolute `1e-45` check. A constant-`w=.3` expected ratio was first entered as `.1`; direct E10 gives `(1−.9)/(1+.9)=1/19`, so the fixture and log now use the correct exact value. No claim is made from the failed assertions.

### Literature screen

Screened 2026-12-21 for TOV scale/homology and Tolman pressure-trace identities. The classic uniform-density/Buchdahl context and compactness limit are summarized in [Buchdahl, *General Relativistic Fluid Spheres*](https://journals.aps.org/pr/abstract/10.1103/PhysRev.116.1027); a modern TOV review presents the standard relativistic hydrostatic system ([OSTI-hosted review](https://www.osti.gov/servlets/purl/1979369#page=7)). This turn derives an algebraic scaling of the supplied equations and a weighted-average bound from the pinned E10 identity; priority is not assessed.
