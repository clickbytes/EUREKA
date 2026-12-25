# R362 · What does a moving radiation thermometer read?

E-317 · Conditional · E1 for the kinetic and radiometric predictions. [Plan](PLAN.md) · [check](check.py) · [STO input](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/README.md) at 27f8d868ed16cc121bd908dd641cb5859611d6a4. EUREKA base 3350df9. Flat spacetime, signature (−+++), SI. In the detector frame the bath moves along +x at βc, 0 ≤ β < 1. Γ is the corresponding Lorentz factor. T₀ is the proper equilibrium temperature.

## F01 · Where the massive clock stops working

Take the classical gas of [R308](../R308/NOTES.md). At fixed positive T₀ let z = mc²/(kT₀) tend to zero. Since K₁(z) ∼ 1/z and K₂(z) ∼ 2/z², the mean particle clock ratio r ∼ z/2 vanishes, and the mean energy mc²r + 3kT₀ tends to 3kT₀. At fixed number density n, the gas trace magnitude nmc²r ∼ n(mc²)²/(2kT₀) also vanishes. At exactly m = 0 there is no particle rest frame. Assigning a photon thermometer from r⁻¹ fails (E0). A Planck spectrum requires Bose statistics and zero photon chemical potential, extra inputs beyond the classical limit.

## F02 · Energy survives a zero trace

For free photons each stress contribution is proportional to a null momentum dyad, so its trace vanishes even for a beam. Isotropy adds P = ε/3 with ε = aT₀⁴ for equilibrium radiation, a the radiation constant in J m⁻³ K⁻⁴. All positive T₀ give the same zero trace. Yet a boost gives ε_lab = Γ²(ε + β²P) > 0. Opposite photons with energy e each have total four-momentum (2e/c,0) and invariant mass 2e/c². Parallel photons have zero total mass. A stationary isolated cavity includes the wall energy and integrated spatial wall stress −3PV as in [R354](../R354/RUN-001.md). Its rest energy includes εV once.

## F03 · Resolve the angle

Let μ be the cosine between photon **propagation** and +x in the detector frame. A pointing vector toward the source has the opposite sign. Contract the photon momentum with the bath four-velocity to obtain hν₀ = Γhν(1−βμ). In transparent vacuum the invariant occupation fixes

$$
I_\nu (\mu )=\frac{2h\nu ^3}{c^2}\left[\exp\left(\frac{h\nu }{kT_d(\mu )}\right)-1\right]^{-1},
\qquad T_d(\mu )=\frac{T_0}{\Gamma (1-\beta \mu )}.
$$

The exponent is dimensionless. At β = 0 every direction returns T₀. For μ = ±1 write T₊ and T₋. Their product is T₀² and (T₊−T₋)/(T₊+T₋) = β. Thus two calibrated opposite pencil beams recover both parameters given a known axis and a common isotropic source. As β approaches one, T₊ diverges, T₋ vanishes and T_d(0) = T₀/Γ. A single sightline leaves a continuum of fits.

## F04 · Detector and measurement

An ideal calibrated radiometer integrates I_ν against angular acceptance and band transmission. For frequency-independent uniform full-sky weights the low-frequency brightness temperature is the mean of T_d, while the bolometric equivalent temperature is the fourth root of its fourth moment. Angular integration gives

$$
\frac{\langle T_d\rangle}{T_0}=\frac{\mathrm{artanh}\,\beta }{\Gamma \beta },\qquad
\frac{\langle T_d^4\rangle}{T_0^4}=\Gamma ^2(1+\beta ^2/3).
$$

Both have unit zero-speed limit. Strict convexity separates them for β > 0, ruling out a single Planck fit across all frequencies. The fourth moment independently reproduces F02. Band shape, foregrounds, aberration, beam mismatch and calibration belong in a real inversion. The ideal radiometer differs from the scalar two-level probe analyzed by [Landsberg and Matsas, equations 1–2](https://arxiv.org/pdf/physics/9610016), which also exhibits a non-Planckian response.

To first order the dipole is βμT₀ ∂I_ν/∂T₀. The historical [COBE FIRAS result archived by NASA](https://ntrs.nasa.gov/citations/19950040016) fitted the Planck derivative over 2–20 cm⁻¹ with amplitude 3.343 ± 0.016 mK and temperature 2.714 ± 0.022 K (both 95% confidence). Attributing the entire fitted dipole to motion gives β ≈ 0.00123. This is a scale estimate from the fit, with no independent speed constraint or joint parameter covariance used here. An intrinsic dipole can confound it. The comparison tests spectral shape at small β and leaves the extreme regime open.

## F05 · How heat bookkeeping changes a temperature

The historical labels follow [Sewell's review of the conventions](https://arxiv.org/pdf/1010.2045) and [the historical survey](https://www.nature.com/articles/s41598-017-17526-4). The following is a restricted modern realization. Use a complete body with reversible rest heating dQ₀ = T₀dS, fixed proper volume and particle numbers, no other rest work and scalar entropy. At fixed v the exchange carries dE = ΓdQ₀ and dp = ΓvdQ₀/c². Then

| Reading | Quantity divided by dS | Result |
|---|---|---|
| Einstein–Planck | dE − v dp, removing translational work | T₀/Γ |
| Ott | full energy transferred at fixed v | ΓT₀ |
| Landsberg | proper energy transfer Γ(dE − v dp) | T₀ |

The same two slopes also follow from differentiating E² = (Mc²)² + p²c² at fixed p or differentiating E = ΓMc² at fixed v, respectively, with d(Mc²) = T₀dS. The constraints select different processes. Irreversible absorption requires a separate entropy budget. A transverse color temperature coincides with the first value even though the optical protocol differs.

**Obstruction.** P2 and T1 count proper-time contributions and stress trace, while P3 leaves null rays without a clock. Every isotropic photon bath satisfies ε − 3P = 0. No function of that scalar alone recovers T₀. Identifying T₀ = √(T₊T₋) imports the spectral law and calibrated detectors. A universal scalar detector reading is excluded for the response in F04. No extra STO signal follows.
