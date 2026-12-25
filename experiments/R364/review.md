# ET · Independent challenge to R359–R364

2026-12-25. Development review after seeing the plans and notes. I produced R355–R358, so the upstream census result is shared development material. [STO](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-postulates) at 27f8d868ed16cc121bd908dd641cb5859611d6a4. Scope covers conditional algebra and counterexamples. Experimental acceptance, priority and the empirical validity of STO remain open.

## [R364](NOTES.md) · E-319

- F01. Checked O1 through O6 against the source table. With signature −+++ a point particle has integrated negative trace mc²/γ on a time slice. Integrating dt recovers mc²τ, in J s. Free radiation supplies the zero test. A localized box cannot fix O5's historic average. O6 uses fixed coefficients and a differential drift. For three species the two rows share one scalar driver, so the stated determinant vanishes even at equal fractions, where inversion fails.
- F02–03. Independent differentiation of the equilibrium expectation gives dr/dz=−Cov(1/g,g)=r⟨g⟩−1. Substitution of ⟨g⟩=r+3/z confirms both the derivative and positive temperature component of the residual gradient. A rest shell at g=2 has ε=2nmc² and P=nmc²/2. It passes D_trace with R=1/2 even if an independent bath reports a cold temperature. D_eq then tends to −1/2. This rejects the equilibrium inference while preserving the trace identity.
- F04. The [stored-ion abstract](https://arxiv.org/abs/1409.7951) gives β=0.338 and 2.3 ppb sensitivity for bulk motion. This supplies no uncertainty for a thermal gas. The [MOJAVE sample](https://arxiv.org/abs/2502.14516) concerns brightness temperatures at 15 GHz. A conversion to a kinetic clock census would need a separate model.
- F05. The first draft assigned equal laboratory populations to equal opposite number-frame velocities. In a homogeneous cell the two number currents transform to densities Γn(1±βu/c)/2. With s=u/c and g=(1−s²)^(-1/2), the lab rates are 1/[Γg(1±βs)]. Correct census weighting gives ΓR=1/g. Artificial equal lab weights instead give ΓR=1/[g(1−β²s²)]. The error disappears for a cold sample or a comoving observer. At β=1/3 and s=3/5 the two corrected fractions are 3/5 and 2/5, and the incorrect corrected-for-boost mean is 5/6 in place of 4/5. Requested preparation in the number frame and explicit lab weights. Decay is a short-gate proxy only. Boundary crossings must be measured independently of disappearances.

## [R359](../R359/NOTES.md) · E-314

Signature +−−− here reverses the sign of the trace relative to R364. Verify the stress cancellation by projecting the gas onto its bulk four-velocity. The lab combination γ(E−βcp) gives eV, while γ(cp−βE) gives βPV. The second projection vanishes only after including supports, or for βP=0. This agrees with the integrated stress proof. Fixed-volume heat increases the gas mass equivalent by δQ₀/c² only for the gas partition with fixed particle number and no additional work. A separate store defeats whole-box inference.

## [R360](../R360/NOTES.md) · E-315

At fixed lab momentum, differentiating E=√(A²+c²p²) gives dE/dA=1/γ. Integration over the rest gain independently bounds Q between H/γ and H for positive initial momentum and H. At zero speed Q=H. The engine at zero work gives Q_c=Q_h and positive entropy generation for T_h>T_c. In the transport example κ/C_v has dimensions m²/s. The relaxation time converts it to a squared front speed. Simultaneous lab triggers shift the two proper firing times by −2Lv/c² for increasing x₀. This reverses which face fires first if the boost reverses.

## [R362](../R362/NOTES.md) · E-317

At β=3/5 the forward, backward and transverse color temperatures in units of T₀ are 2, 1/2 and 4/5. Integrating the fourth power gives [(1−β)⁻³−(1+β)⁻³]/(6βΓ⁴)=17/8, also obtained by boosting isotropic stress. A longitudinally narrow beam does not have the full-sky weights. The two opposite rays recover T₀ only with a common rest spectrum. The heat identity Γ(dE−v dp)=dQ₀ follows by projecting the transfer on the body four-velocity.

**Correction confirmed.** The revised F05 uses equal number-frame populations and the transformed lab weights. It preserves the rejected equal-lab attempt and its bias. F04 now names Botermann and identifies the heavy-ion spectral slope by centrality and uncertainty.

## [R361](../R361/NOTES.md) · E-316

Using p=mc sinh t and r=sech t gives p²dp=(mc)³ sinh²t cosh t dt. Dividing by |dr/dt|=sech t tanh t gives (mc)³√(1−r²)/r⁴. The angular perturbation has no projection on the six quadratic momentum entries. The entropy loss starts at k_B α²/4 because the squared fourth harmonic averages to 1/2. For the cell example the ordered signs at fixed nonzero momentum distinguish the records. The lost bit survives permutation quotienting. The canonical bound uses mean energy and a specified counting measure. Neither follows from projecting a clock histogram.

## [R363](../R363/NOTES.md) · E-318

The spherical gradient in SI reduces to −Gm(ε/c²)/r² for weak gravity and small pressures. Independently integrating the uniform sphere gives ln[(1+3w)/(1+w)]=½ ln[(1−bx²)/(1−b)], recovering w(1)=0 and a central pole at √(1−b)=1/3. In a flat round sphere the normalized outgoing and incoming normals (1,±1)/√2 give expansions ±√2/r, hence product −2/r² as required at zero mass. A positive product alone leaves the time orientation of trapping unresolved. The rotating-star illustration cannot identify the static pressure profile or a heated box threshold.

## [ET spectral model](../ET/model.py) · analytical and SI audit

Use dimensionless momentum vector q=p/(mc), y=√(1+|q|²), and z=1/θ. The isotropic rest normalizer is ∫exp(−zy*)d³q*=4πK₂(z)/z by q*=sinh t in the radial integral. On a lab slice y*=Γ(y−βq_x). The shell measure d³q/y=d³q*/y* gives

    ∫ exp(−zy*) d³q = Γ ∫ (1+βq_x*/y*) exp(−zy*) d³q* = 4πΓK₂(z)/z.

Parity removes the odd term. This independently fixes the factor Γ in the denominator, even for negative drift. At fixed y, q²dq=yq dy. The angular average is exp(−zΓy)sinh(a)/a with a=zΓ|β|q. Rewriting the exponential with y−|β|q=(1+q²/Γ²)/(y+|β|q) gives the implemented expression and the continuous a=0 limit. Multiplying by q/y converts density per y to density per q. Both integrate to one. In the 1/y moment the shell Jacobian cancels. In the y moment the two boost factors leave Γ⟨y*+β²q_x*²/y*⟩*. Integration by parts in q_x* gives ⟨q_x*²/y*⟩*=θ. These reproduce all three targets of [the deterministic check](../ET/check.py). Its finite rapidity cutoff and quadrature tolerance apply to the selected evaluations. The full normalization proof uses infinite support.

For the command line, interpret temperature in K, mass in kg, volume in proper m³, store and energy in J, and signed impulse in kg m/s. The scale mc² and kT both give J. Dividing the pressure numerator NkT by volume gives Pa. The support remainder is an energy budget, with mechanical feasibility undetermined. Multiplying impulse by c gives J, hence both null components of the receiver transfer are in J. Their geometric mean divided by c² gives kg. The returned speed parameter is v/c. For a fixed SI spectrum, dP/dE=f_y/(mc²) and dP/d|p|=f_q/(mc). The displayed densities use scaled axes. The color temperature is in K for a separate equilibrium radiation source. A vanishing transfer returns the input invariant mass and signed β.
