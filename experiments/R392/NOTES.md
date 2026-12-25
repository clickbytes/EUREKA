# R392 · What can massive free motion measure when masses also vary?

E-347 · Conditional E1. [Plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). EUREKA cfd3ac4 with source inputs cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1.

**Source scope.** In [the pinned STO table](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#what-is-proved-in-this-repository), E2 labels universal mass variation as a known equivalence of matter actions, E3 labels the Compton conversion an identity, and S1–S4 are symbolic results for the specified mass model. O6 is qualified by that model in [the postulates](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-postulates). Here a composition-dependent ratio survives a common choice of conformal representative. No general claim about arbitrary rates, binding energies or the full gravitational action follows.

**Progress, 2026-12-25 UTC.** 02:51:00 read the [R385 clock construction](../R385/NOTES.md), [R391 plan](../R391/PLAN.md) and [R331 gravity counterexample](../R331/NOTES.md). 02:51:23 checked the labels of E2, S2 and S3. A proposed shortcut using two free velocities to fix the metric fails once both particles' actions contain a compensating variable mass. 02:52:19 finished the action and vacuum comparison. 02:52:39 `.venv/bin/python -B experiments/R392/check.py` passed. The endpoint variation and common-representative claim are hand arguments.

## F01 · One family of trajectories

Use a smooth time-oriented Lorentzian patch, signature (−+++), coordinates x⁰=ct in metres, ds=√(−g_ab dxᵃdxᵇ)=c dτ in metres. A pointlike test body of species i has a specified smooth mass mᵢ(x)>0 in kg. Ignore self-gravity, spin, finite size, radiative losses and nongravitational interactions other than the prescribed scalar mass dependence. Compare the same endpoints and all trial timelike paths in the two descriptions. The imported action and a possible phase readout are

    Sᵢ = −c ∫ mᵢ ds,           Nᵢ = −Sᵢ/h.

S has units J s, h is Planck's constant, and N is a number of cycles. Treating an actual clock as reading this phase is a separate hypothesis. For any positive constant reference mᵢ₀ the action is −mᵢ₀c times the length in gᵢ=(mᵢ/mᵢ₀)²g. This identity already indicates which combination of mass and metric a trajectory can test.

## F02 · Force including the longitudinal term

Let uᵃ=dxᵃ/ds with u²=−1, and aᵃ=uᵇ∇ᵦuᵃ. Vary an arbitrary increasing parameter λ before setting it to s. The momentum covector is mc uₐ and the position derivative of the Lagrangian is c(ds/dλ)[−∂ₐm+(m/2)∂ₐg_bc uᵇuᶜ]. The metric derivative cancels the connection term when differentiating uₐ, leaving

    uᵇ∇ᵦ(m uₐ) = −∂ₐm,
    aᵃ = −Pᵃᵇ ∂ᵦ ln m,          Pᵃᵇ = gᵃᵇ + uᵃuᵇ.

Here ∂ ln m denotes ∂m/m, independent of the kilogram reference. Dropping the derivative of m in the first equation would violate u·a=0 for a time-dependent mass. In local inertial axes instantaneously at rest the spatial acceleration in m/s² is c²aⁱ=−c²∂ᵢ ln m. Spatially uniform m(t) produces no rest acceleration. A moving test body can still accelerate in that chart because its spatial momentum, proportional to mγv, is conserved.

## F03 · The compensation survives every timelike path

Take ĝ=Ω²g and m̂ᵢ=mᵢ/Ω for every species, with Ω smooth, dimensionless, finite and strictly positive on the patch. Then dŝ=Ω ds and m̂ᵢdŝ=mᵢds. The functional on every candidate path is identical, so the extremals and the assumed phase records agree. Also û=Ω⁻¹u, P̂=Ω⁻²P. Inserting the conformal connection difference in [R373](../R373/NOTES.md) yields

    âᵃ = Ω⁻²(aᵃ + Pᵃᵇ∂ᵦ ln Ω),
    âᵃ + P̂ᵃᵇ∂ᵦ ln m̂ᵢ = Ω⁻²(aᵃ + Pᵃᵇ∂ᵦ ln mᵢ).

Thus the same geometric tracks solve the rescaled equation, even for an unlimited set of velocities. The extra term can change the acceleration defined with respect to the new metric. Labelled paths and dimensionless counts are the common records.

**Explicit pair.** In flat coordinates choose original masses constant and Ω=exp(kx) with k≠0 in m⁻¹ on a bounded patch. The straight rest track at x=0 has metric acceleration zero in the original description. At this event ĝ gives âˣ=k while m̂=m exp(−kx) supplies exactly +k in its force law. The track is unchanged. With the new metric and **uncompensated** constant mass the right side instead vanishes, and the same curve fails. Time-like metric geodesics in both metrics impose P∂ ln Ω=0. Two nonparallel velocities at the same event then force ∂ ln Ω=0 since their one-dimensional spans intersect only at zero. This last result requires constant test masses or an independent premise that removes their force in both descriptions. With Ω constant the connection is unchanged. At Ω=0, m=0 or on null paths this massive derivation is undefined.

## F04 · What a differential measurement can retain

Release two bodies side by side with matched initial u, and compare their initial acceleration in one calibrated freely falling tetrad, extrapolating separation to zero to suppress tides. All ordinary forces must be controlled independently. At release

    a_A−a_B = −P d ln(m_A/m_B).

The left side uses contravariant components per metre. Under the common compensation it scales by Ω⁻² as a vector in the same coordinates. In normalized axes its components scale by Ω⁻¹. A dimensionless readout, for example multiplying the projected acceleration component by the local Compton length h/(m_ref c) of a compensated reference, is invariant. A zero difference at one u only constrains the projection. Taking m_A/m_B=exp(k x⁰) gives zero at rest but a nonzero projection for a moving detector. Two nonparallel zero differences at each event force a constant mass ratio on a connected patch. Conversely, if all ratios are constant, choosing Ω=m_ref/m_ref,0 makes all masses constant. This is the exact condition for a common constant-mass representative in the positive-mass class.

In the two-origin ansatz mᵢ=AᵢΛ+Bᵢv_H with both scales positive in mass units, put fᵢ=Bᵢv_H/mᵢ. Differentiating gives d ln(m_A/m_B)=(f_A−f_B)d ln(v_H/Λ). A proportional coefficient pair hides all such variations. With (A_A,B_A)=(1,1), (A_B,B_B)=(1,2), Λ constant and v_H=Λ exp(kx), the fractions at x=0 are 1/2 and 2/3. The relative acceleration at rest is +c²k/6 in the x direction. Reversing the gradient reverses this sign. A transition energy can depend on additional couplings. A comparison of real spectroscopic lines would require their measured sensitivities.

## F05 · A fixed scale or a separate law changes the inference

One independently fixed nonzero mass at every event that must keep its numerical value in both descriptions forces Ω=1 pointwise by m̂=m/Ω. A reference fixed only up to a single unknown constant factor restricts Ω to a constant. Calibration at one event alone allows exp(kx) above. This is extra information, and a prescribed absolute mass must be checked against STO's own structural rule.

A distinct obstruction is a field equation held fixed. In a vacuum patch with Λ_cos=0 and negligible test masses, g=η solves Einstein's equations. The representative ĝ=exp(2k x⁰)η has nonzero Einstein tensor. Inserting ∂₀lnΩ=k in the conformal connection gives Γ⁰₀₀=k, Γ⁰ᵢⱼ=kδᵢⱼ and Γⁱ₀ⱼ=Γⁱⱼ₀=kδⁱⱼ. Then R₀₀=0, Rᵢⱼ=2k²δᵢⱼ and G₀₀=3k². The same source-free equation rejects it for k≠0. The matter action identity cannot establish equivalence of coupled gravitational solutions. [R331](../R331/NOTES.md) gives a separate radiation example. A transformation of the full gravitational action with a compensator would require checking that larger theory.

**Outgoing test.** Specify the reference body, its independently known coupling and a second velocity. Determine whether phase gradients and differential free-fall data together select a gravitational model after the shared scalar equation and its boundary data are fixed.

**Disposition.** In this test-body class, a common local conformal change with inverse mass rescaling preserves the trajectory functionals. Nonconstant mass ratios prevent a single constant-mass representative. Selection of g itself requires information outside those compensated probes.
