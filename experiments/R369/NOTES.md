# R369 · What kind of relativity does objectivity give?

E-324 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. No new physical claim. The question concerns the opening invariance definition in isolation.

**Progress, 2026-12-25 UTC.** 02:36:21 read the frozen question and the definition. 02:36:30 checked the five admissible changes and the FR02 corrections. 02:36:35 chose two co-moving phase counters so that normalization, distant synchronization and a common Doppler factor cannot hide the distinction. 02:37:44 completed the two preparation arms and metric-only control. 02:38:07 verified the exact local algebra via `.venv/bin/python -B experiments/R369/check.py`. The transitivity argument, class restrictions and distinction between laws and states remain hand arguments.

## F01 · One apparatus described twice

[STO's opening definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) calls a statement objective when it survives all admissible description changes together. The following sentence associates Einstein's relativity with coordinate changes. [Bridges §§1–2](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/bridges.md) explains the qualification already present in STO: record relations are preserved, and physics depends on the choice of fixed and dynamical structures. Here we test whether preservation of descriptions alone forces an equivalence **between different preparations**. Other STO restrictions on matter, gravity or clock dynamics are outside this implication.

Use a flat affine spacetime with metric g of signature (−+++), time orientation and x⁰=ct in metres. Import this geometry for both arms. At one event take a future timelike tangent u to a detector and a future timelike direction n. Only their rays matter. Form

$$
X=\frac{-g(u,n)}{\sqrt{[-g(u,u)][-g(n,n)]}},\qquad
s=1-X^{-2}.
$$

In an orthonormal basis with unit representative n=(1,0,0,0), a unit u=(γ,γ **v**/c) gives X=γ≥1 and s=|**v**|²/c² in [0,1). This expression has no dimensional normalization. The passive coordinate rule at a point is u′=Ju, n′=Jn, g′=J⁻ᵀgJ⁻¹ for invertible J. Thus g′(u′,n′)=g(u,n) and similarly for the two norms. Even J that changes time and length coordinate scales unequally preserves X if the components of g are changed.

The local observation is the ratio R=dN_B/dN_A of two phase increments counted in cycles on the same infinitesimal timelike segment, with dN_A>0. The comparison is made inside the apparatus. It uses no external signal. The following controls extend the coordinate calculation to the other four changes.

- Positive changes of units cancel. A pointwise g→Ω²g multiplies numerator and denominator of X by Ω². Independent positive rescalings of the two tangent representatives cancel as well. This is a local statement. It does not assert that a vector covariantly constant in one metric remains parallel in all conformal representations.
- Any smooth increasing reference parameter with nonzero derivative multiplies both rates by the same factor. Replacing A by a third positive reference C gives (dN_B/dN_C)/(dN_A/dN_C)=R.
- Relabelling the same ordered pair of coincidences transports the counts with the events. Swapping the physical detector materials while leaving the reported channels fixed would be a different experiment.
- This classical model has no renormalization variable. Its dimensionless coefficient below denotes a physical response. The fifth change acts trivially. There is no claim about a quantum completion.

Each change leaves the same local ratio invariant, hence so does any composition. This does not require the changes to commute.

## F02 · Two different preparations

Specify an inertial interval after all acceleration transients. Hold the apparatus composition, internal preparation, external forces (zero), and all *law* structures fixed. Transport every detector state variable by a common proper orthochronous Lorentz boost L. Compare its internal ratio before and after the boost. Physical boost invariance for this detector requires R(Lu;n)=R(u;n) for every such boost in vacuum when n is fixed by the law. This test is weaker than requiring the full set of physical laws to have the symmetry. Failure of the one observable suffices to refute the stronger requirement.

If n belongs to a bath or a prepared field instead, a boost of the **whole state** gives R(Lu;Ln)=R(u;n). A moving detector in a fixed photon bath can see a changed spectrum in a Lorentz-invariant theory ([R362](../R362/NOTES.md)). That example alone fails as a counterexample about laws. A common change of components of both arguments also cannot establish the one-argument identity.

## F03 · Remove physical boost invariance

Use a constitutive model for two ideal phase counters on inertial worldlines. A universal eternal timelike ray n enters the law at every event, identical under flat parallel transport in the chosen Minkowski representative. It has no equation of motion, source or adjustable initial data. No preparation rotates its direction. A fixed ray sets a rest class without specifying a mass or length. Let ω>0 be a common local oscillator rate in cycles per proper second and 0≤a≤1 a dimensionless parameter. In each inertial run set

$$
dN_A=ω\,dτ,\quad dN_B=ω[1+a s(u,n)]\,dτ,\quad R=1+a s.
$$

Here ωdτ is the count, with reciprocal rescaling of the rate under changes of time unit. For a varying parameter use the integral of each increment. R is local. Clocks with a common multiplicative change would give R=1, which cannot reveal that change. A differential coupling is essential. This bounded law has positive rates and defines additive phase histories. It is an invented logical control, with no assertion about actual clock matter. No energy or interaction model for the clocks is inferred.

Compare model A with a=0 to model B with a=1/2. Keep the same geometry, n, detector types, passive changes, homogeneity and spatial rotation symmetry about n. In A the inert n drops out of every observation in this class and can be erased. Both models give R=1 at rest. In B boost u=n alone to u′=(5/4,3/4,0,0). Then X=5/4, s=9/25 and R=59/50. In A the boosted result remains 1. In B a segment of 50 A cycles gives 59 B cycles, compared with 50 at rest. A common rescaling of rates cannot reconcile these coincidences.

For general a a nonzero difference requires different s values. Opposite velocities of equal magnitude give a null difference, as does a=0. As |**v**| approaches c the ratio tends to 1+a. A null trajectory itself has no proper-time counter. Homogeneity, spatial inversion and isotropy in the preferred frame survive. Full law isotropy about arbitrarily boosted time axes was never assumed. For a>0 the unique ray attaining the minimum R=1 is n. Any actual symmetry of the response must preserve that ray.

## F04 · What follows in pure geometry?

Change the premise. Permit only g, a time orientation, scalar apparatus parameters and one normalized future timelike detector velocity at a point. Require a natural local scalar, meaning that its value is unchanged under a simultaneous change of basis of all arguments. No derivatives, prescribed frame components, boundaries, incoming states or other tensors are available. For any two unit future timelike velocities extend each to an oriented orthonormal tetrad. The linear map carrying the first tetrad to the second preserves g and both orientations. Applying naturality with this map leaves the metric components and scalar labels fixed and sends one velocity to the other. The reading is therefore constant on this shell. With transported internal directions the same argument applies to two arrangements related by the same isometry on every input.

The positive control depends on the **list of allowed arguments** and transitivity of metric isometries. Adding n splits the shell into orbits at fixed X. A second moving body, curvature gradients, boundary conditions or an actual thermal medium can also add invariant arguments. Extending the one-event proof to all dynamics would require natural evolution laws, compatible preparations and boundary data. A detector law in flat geometry alone proves no such theorem.

## F05 · Map to the earlier reconstruction

[FR02](../../reconstruction/FR02.md) takes equivalence of inertial frames as a premise of the group route. [R221 F04](../R221/F04.md) already examines a preferred coordinate family. Here both models admit the same Lorentz changes of components and the same metric speed c. The response in F03 distinguishes them operationally. In FR02's collinear notation x′=(x−vt)/√(1−Kv²), t′=(t−Kvx)/√(1−Kv²). The common metric already supplies K=1/c² in this construction. The general FR02 route also permits K=0 until a finite invariant speed is supplied. [R273 F03](../R273/F03.md) removes continuity in the specified one-dimensional setting. It does not remove physical frame equivalence. [R274 F02](../R274/F02.md) adds rotations about distinct observer axes under its geometric hypotheses. Applying such rotations to laws would impose an extra symmetry that model B fails.

**Next tests.** Within responses R(X) with unknown n, which finite sets of detector velocities can distinguish a constant response from a prescribed nonconstant family? If n is instead a dynamical field in a uniform state, what independent preparation can vary it with fixed detector motion? Clock readings in a single uniform background cannot decide this origin.

**Disposition.** For the five passive changes, R(Lu;Ln)=R(u;n) when L is Lorentz. With a fixed law ray, R(Ln;n)−R(n;n)=aβ² for a boost of speed βc. The opening definition permits this difference. The stronger structure rule excludes this fixed ray. With the restricted metric-only input list and naturality, transitivity forces equality for the stated local class.


**Correction after independent review, 02:38 UTC.** The first wording conflated the opening definition with [the later structural selection rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule). That rule forbids absolute structures beyond the causal class. A covariantly constant prescribed n violates it. F03 rebuts only the inference from description invariance. A dynamical field with genuinely different local solutions requires a separate analysis of law symmetry versus state symmetry.
