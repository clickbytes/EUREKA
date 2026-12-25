# R389 · Free matter can keep the extra boost scale

E-344 · Conditional E1. [Plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). EUREKA 6ef3cfd, development cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. [R221 F04](../R221/F04.md) already used the anisotropic interval and a mirrored trip. The point here is to audit the extra premise that would select the metric clock.

**Progress, 2026-12-25 UTC.** 02:48:53 checked the signal and gain conventions. 02:49:25 compared the sign of the boost with [Gibbons, Gomis and Pope, equations 17–18](https://arxiv.org/pdf/0707.2174#page=3). Their four-dimensional action reduces to the expression here for longitudinal motion with the null covector normalized so that its positive contraction is c dt−dx. This is a Bogoslovsky-type norm. Their full group and singular constrained systems are outside the reduced calculation. 02:50:33 completed endpoint and calibration audit. 02:50:47 `.venv/bin/python -B experiments/R389/check.py` passed. The homogeneity argument and material clock interpretation require hand review.

## F01 · A cone with an extra scale

Use a flat affine 1+1 chart with homogeneous translations, future timelike displacements U=dt−dx/c>0, V=dt+dx/c>0, t in seconds and x in metres. A marked orientation distinguishes the null branches. Adopt the signal chart of [R378](../R378/NOTES.md) after fixing affine labels, and identify the signal speed with c for this control. A moving origin has speed c tanh χ. The coordinate transformation into that frame is

    U′=exp[(1−b)χ] U,     V′=exp[−(1+b)χ] V.

Here b is a real dimensionless deformation parameter, distinct from the velocity fraction β. The matrix is the ordinary passive Lorentz boost times exp(−bχ). Both null branches and their time direction are preserved. Composition adds rapidities, inversion sends χ to −χ. A continuous common multiplier satisfying the one-parameter group law must have this form because its logarithm is continuous and additive. Without continuity or another regularity hypothesis this step is only a family of examples. Inversion alone leaves b free.

## F02 · Invariant action

Let an inertial interval have a positive continuous clock reading homogeneous of degree one in (U,V), translation independent, with reading dt when dx=0. Require exact invariance under F01. Put η=artanh β=(1/2)ln(V/U), β=dx/(c dt). Taking χ=η carries the displacement to rest, where both null coordinates equal √(UV) exp(−bη). Hence the unique reading under these premises is

    dτ_b = U^[(1+b)/2] V^[(1−b)/2] = dt f(β),
    f(β) = √(1−β²) exp(−bη).

The powers sum to one, so dτ_b has units of seconds. The boost weights cancel. The model postulates S=−mc²∫dτ_b for a positive constant m in kg, with endpoints fixed and no interactions. Positive homogeneity makes the worldline integral invariant under increasing reparametrizations. For |b|<1 the reading tends to zero at either null endpoint and remains positive inside. A negative exponent instead causes a divergence on the corresponding boundary. The law for material clock cycles is an extra physical input in F05.

## F03 · Energy, momentum and free paths

Use laboratory t as parameter and L=−mc² f. Taking the derivative of ln f gives −(β+b)/(1−β²). With p=∂L/∂v and E=pv−L,

    p/(mc) = f(β)(β+b)/(1−β²),
    E/(mc²) = f(β)(1+bβ)/(1−β²),
    dp/dv = m f(β)(1−b²)/(1−β²)².

For |b|<1 the derivative is strictly positive, E>0 and E²−c²p²=m²c⁴(1−b²)exp(−2bη)>0. E and p are conserved by translation symmetry. Constant p forces constant v and dE/dp=v. As η tends to either infinity with sign, E diverges and cp/E tends to ±1. The energy minimum occurs at v=0 with E=mc². Separating light-cone components verifies the dispersion relation without taking a fractional power of a negative number:

    (E±cp)/(mc²) = (1±b) exp[(±1−b)η],
    [(E+cp)/((1+b)mc²)]^(1+b) [(E−cp)/((1−b)mc²)]^(1−b) = 1.

At b=0 this is the metric mass shell. The usual Minkowski quadratic itself varies along the other shells. At b=±1 the displayed reduced interval is linear in one null displacement. Its integral is a boundary term, and the velocity derivative of momentum vanishes. The divided dispersion formula is then invalid. For |b|>1 timelike positive energy for all speeds fails, since 1+bβ can be negative and the quadratic form on momentum becomes spacelike. This domain cannot serve as the desired control.

## F04 · Which extra condition fixes b?

Sending x→−x interchanges U and V, hence b→−b. Requiring reflection invariance of the **same calibrated law** on all timelike displacements forces b=0. Equivalently a moving origin and its mirror must carry the same clock reading with matched material standards. The coordinate inversion χ→−χ alone does not assert this.

A tempting alternative is p(0)=0. The canonical convention of F03 gives p(0)=mcb, so this condition enforces b=0 in that convention. However adding d(−mcb x)/dt to L shifts p by −mcb and leaves E and all free paths unchanged. It alters the representative of the action by endpoints and need not preserve exact invariance of the integrand. A dynamical argument from free trajectories alone therefore cannot use a zero canonical momentum convention as a measurement. Requiring rest to minimize E is also insufficient, since every regular member passes.

## F05 · Distinguishing a clock effect from calibration

Suppose matched clocks count cycles proportional to τ_b with the same stable gain after rest calibration. In the receding geometry of [R370](../R370/NOTES.md), d=√(X/Y) from the two pulse slopes becomes f(β)/√(1−β²)=exp(−bη). If a different unmeasured gain κ is permitted per speed, d=κ exp(−bη) can fit every b. Echo XY alone eliminates the whole factor. An identical apparatus described in new units supplies no physical change of readings.

A closed comparison avoids a distant synchronization. Launch two matched clocks on mirror trips from the same home clock at the same instant, turn at equal radar distances L₀, and reunite. The speeds are +c tanh η₁ outward and −c tanh η₂ inward on one trip, with signs reversed on the other. Here η₁,η₂>0, and a laboratory signal cone fixes the radar distances and segment durations. Assume the ideal clock hypothesis at an instantaneous turnaround, or a separately calibrated turnaround correction. Subtracting the two integrals gives

    (τ_right−τ_left)/(L₀/c)
      = 2 sinh(bη₂)/sinh η₂ − 2 sinh(bη₁)/sinh η₁.

At b=1/2, η₁=ln 4 and η₂=ln 9 the two terms are 3/5 and 4/5. The difference is −1/5. Both paths have identical endpoints, so a common boundary term cancels. Reflection of b reverses the sign. Equal speeds or b=0 give zero sensitivity. This example tests a postulated clock response. Real acceleration histories, construction of anisotropic standards and existing experimental constraints on material couplings are outside the free action.

The opening [STO definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) allows invariant counts under a declared change of description. The stronger [structural rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) requires an audit of which structures are fixed. In 1+1 a spatial orientation already labels the two null families. If the causal input leaves them interchangeable, assigning a preferred one by law adds structure. Even with marked orientation, normalizing a fixed anisotropic interval and prescribing permanent matter rates require more input than null incidence. A prescribed preferred null ray in 3+1 also goes beyond the causal class. A direction selected by an actual state is a separate possibility. The example establishes compatibility with the stated one-parameter boost group, without claiming compliance with the complete STO matter theory.

**Outgoing branch.** Can a dynamical material state supply the direction and calibration while preserving the structural rule, and which mirrored-trip effects survive a measured finite turnaround? In the present class, positivity and free inertial paths allow |b|<1. Reflection of the same clock law forces b=0.
