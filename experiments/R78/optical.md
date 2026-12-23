# R78/T03–T04 · Optical split and inverse measurement rank

## Pinned source and conditional model

STO E8/E8b are read from `related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/correspondence.py` at pinned `27f8d868ed16cc121bd908dd641cb5859611d6a4`; the source is checked algebra. Its weak-field convention is `U=GM/(rc²)>0`, with `g00=−(1−2U)` and `gij=(1+2γU)δij`. A share `f` of U is assigned to a universal matter scale, so `Ω²=1−2fU`; the remaining metric potential is `(1−f)U`. This is a specified weak-field physical model, not an experimentally established additional law. A constant common change of units is distinct: scaling all masses/scales together changes no dimensionless observable or mass ratio (objectivity S1 and mass-confusion C-0001); it does not supply a spatially varying f.

## T03 · Signs, optical geometry, and the f inverse

Factor the metric into scalar and GR-form pieces. To first order in `|U|<<1`,

`g00=−(1−2fU)(1−2(1−f)U)=−(1−2U)+O(U²)`,

`gij=(1−2fU)(1+2(1−f)U)δij=[1+2(1−2f)U]δij+O(U²)`.

Thus the PPN-form coefficient is `γ=1−2f`; slow bodies still see the full Newtonian potential. Static null travel time uses optical index `n=sqrt(gij/−g00)=1+(1+γ)U=1+2(1−f)U+O(U²)`. For a point source and impact parameter `b_imp`, first-order inward-signed deflection (a magnitude for f≤1) is

`α=2(1+γ)GM/(b_imp c²)=4(1−f)GM/(b_imp c²)`.

The sign is positive for bending toward the source under positive inward-attraction U. `f=0` gives GR `γ=1`, `α=4GM/(b_imp c²)`; `f=1` gives `γ=−1`, zero first-order deflection in this model. `U`, f, γ and α are dimensionless; `GM/(b_imp c²)` is dimensionless. Newtonian acceleration magnitude is `GM/r²` in the same model and has SI units m/s².

With known `M` and `b_imp`, lensing gives `f=1−α b_imp c²/(4GM)`. For independent uncertainties, nonzero deflection and first-order propagation,

`σ_f²=[(1−f)/α]²σ_α²+[(1−f)/b_imp]²σ_b²+[(1−f)/M]²σ_M²`.

Covariances must be included if errors are correlated. Without a physical constraint f≥0, E8b's quoted Cassini result `γ−1=(2.1±2.3)×10⁻⁵` at 1σ gives a 2σ interval `f∈[−3.35×10⁻⁵,1.25×10⁻⁵]`. If the model imposes a nonnegative share, intersect to `[0,1.25×10⁻⁵]`, the source's upper bound. The Brans–Dicke reparameterization gives `ω=1/(2f)−2`, hence `ω>=39998` at the rounded f bound (source quotes `ω>=4.0×10⁴`). This is a historical source-number check, not an updated constraint.

## T04 · Two potentials, rank, and calibration degeneracies

Let `U_m(x)` be the metric potential and `U_s(x)` the conformal scalar potential, with the same known weak-field shape u(x) but independent amplitudes A_m,A_s: `U_m=A_m u`, `U_s=A_s u`. The metric factorization yields

`g00=−[1−2(U_m+U_s)]+O(U²)`,
`gij=[1+2(U_m−U_s)]δij+O(U²)`,
`h_ij=gij/(−g00)=[1+4U_m]δij+O(U²)`.

A calibrated slow-acceleration observation measures the amplitude sum `A_d=A_m+A_s`, with sign `a=+c²∇(U_m+U_s)` for the positive inward-attraction potential convention. A calibrated null-deflection observation measures `A_l=A_m` through `α=4GM_m/(b_imp c²)` for point-source normalization. The linear map

`(A_m,A_s) -> (A_d,A_l) = (A_m+A_s,A_m)`

has matrix `[[1,1],[1,0]]`, determinant −1, so both amplitudes are identified with both calibrated observables: `A_m=A_l`, `A_s=A_d−A_l`. With only dynamics the null direction is `(1,−1)`; with only lensing A_s is free. If the known profile shape or distances are unavailable, each observable carries an unknown geometric factor and these two rows no longer identify both potentials without independent distance/source calibration.

For the E8 specialization, `A_d=S` and `A_l=(1−f)S`, where S is the overall source-potential scale. With known geometric coefficients, the pair `(y_d,y_l)=(D S,L S(1−f))` has Jacobian with respect to `(S,f)` determinant `−DLS`, nonzero for positive nonzero calibrations. Inversion is `S=y_d/D`, `f=1−y_l D/(L y_d)`. Lensing alone determines only `S(1−f)`; dynamics alone determines S and leaves f undetermined. **[R206/F01 correction](../R206/F01.md).** The former statement grouping unknown S with unknown geometry was too broad. Initially unknown S is recovered from calibrated dynamics. For S,D,L>0, the share alone needs only D/L and the measured ratio. If the geometry ratio is unknown and both signals are positive, different shares are possible by varying L/D. Zero lensing then has a separate limiting case. With positive S and L, zero lensing fixes f=1 in this first-order model. A universal constant unit change multiplies mass/frequency scales together and cancels in these ratios; it is not the spatial potential split measured by the two rows.

## Verification

Run `.venv/bin/python experiments/R78/optical_check.py`. SymPy verifies the weak-field expansion, optical-index cancellation, deflection/f inverse, uncertainty derivatives and measurement-matrix rank. Rational controls check f=0/f=1 and the E8b interval. These are algebra checks of the conditional model; no empirical identification of a scalar field is claimed.
