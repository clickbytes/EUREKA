# R384 · When do changes of description imply physical symmetries?

E-339 · Conditional · [plan](PLAN.md) · [checks](check.py) · [journal](../ORR/JOURNAL.md). Base 06e5d53. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. No novelty inference.

**Result.** If the *admissibility of complete candidate histories* is preserved under transport of every input, the automorphisms of the fixed inputs preserve the solution set. Taking only the causal class as fixed gives its automorphisms, subject to the domain. The premise concerns what counts as a possible history. Invariance of a list of readings on already possible histories can leave that premise undecided.

**Progress, 2026-12-25 UTC.** 02:45:07 read the frozen protocol. 02:45:50 checked the two STO premises and the earlier counterexamples. A first argument from passive invariance alone failed because it did not test a transported history for membership. The converse in F02 records precisely where the extra input would enter. 02:48:27 completed the orbit and preparation arguments. 02:48:41 `.venv/bin/python -B experiments/R384/check.py` passed on the finite controls and the boosted field. The general theorem is by hand.

## F01 · Specify the statement and its domain

[STO's opening definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) characterizes objective statements by invariance under admissible changes of description. The [structural rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) separately excludes absolute structure beyond the causal class, including a supposedly dynamical field whose solutions are all locally equivalent. [Bridges §2](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/bridges.md) explains why fixed and dynamical structures must be distinguished. The [prescribed ray](../R369/review.md) violates the stronger rule. The [variable ray](../R373/NOTES.md) can vary between locally inequivalent field configurations relative to the causal class. A direction found in one solution need not occur in the law.

Consider a bounded class of deterministic or multivalued classical laws given by relations on geometric fields. Fix a patch M. Let B list **all** fixed inputs, including any domain restrictions, structures acting on field species and fixed boundary data. Put freely varying fields, detectors and chosen initial data in the candidate history H. An externally prescribed detector instead belongs in B. Specify a group G of invertible transports of such data **before** testing the laws. A transport moves the data, with a known rule for each field. Write Φ(B,H) for the truth value of “H is allowed with B”, including all side conditions. The domain of this predicate must include rejected candidates. In particular transporting a candidate yields another candidate before any membership decision.

One sufficient premise is that the equations are made from geometric operations that commute with transport. For a residual E_B(H), suppose

    E_{gB}(gH) = D_g E_B(H),     D_g z=0 iff z=0.

The output may carry tensor indices or a nonvanishing density factor. Zero is then preserved both ways. Require each side condition to be transported too. This gives

    (N)     Φ(gB,gH) = Φ(B,H)   for every candidate and every g in G.

The residual formula is stronger than needed. For a scalar unknown y, y=0 and exp(y)y=0 have the same solution set, but under y→−y only the first residual changes by a constant sign. The relation (N) is about truth, independent of such choices of formula. For a concrete sufficient verification, tensor products and contraction commute with transport by multilinearity and cancellation of the Jacobian with its inverse. Exterior derivatives commute with pullback by the chain rule. If only a conformal class is fixed, also check independence from the chosen representative. A fixed coordinate component or a fixed coordinate boundary requires auditing its geometric data separately.

## F02 · Symmetry and its exact converse on one orbit

Let S(B)={H : Φ(B,H)} and Aut(B)={g in G : gB=B}. For H in S(B), (N) gives gH in S(gB). Applying the same argument to the inverse proves equality gS(B)=S(gB). Hence

    g in Aut(B)  implies  gS(B)=S(B).

This is a setwise symmetry. It never requires gH=H. An empty set and a singleton fixed by the group both pass this test. Require nonempty nontrivial solutions for a physical comparison. Additional accidental symmetries can occur if some input is redundant. If the transports are treated as gauge equivalences, their action can be trivial on the quotient. A laboratory protocol relating physically distinguishable preparations needs an independent account of which controls can change.

**Converse.** Prescribe a set S₀ at B₀. Try defining S(gB₀)=gS₀ on the orbit of B₀. Two descriptions gB₀=hB₀ agree exactly when h⁻¹g belongs to Aut(B₀). The prescription is single-valued precisely when every member of Aut(B₀) preserves S₀. When this holds it obeys (N) by composition. This also proves necessity. Other background orbits need separate representatives.

This equivalence prices the apparently easy proof. Assuming (N) for a whole orbit carries the stabilizer symmetry at its representative. Quoting that premise as a consequence of observed scalar readings would insert the target. An independently justified geometric construction of the equations, or an explicit axiom applying objectivity to the full truth predicate on all candidates, can supply it. Restricting “admissible” to transformations already known to preserve the allowed histories makes the implication circular. Merely specifying that no extra fixed *tensor* is written down does not check a hidden restriction on admissible initial data. If every noninvariant restriction is by definition also counted as a forbidden fixed structure, the symmetry follows in part by that stronger definition.

## F03 · Flat conformal example

Use a causally oriented flat four-dimensional patch, with coordinates (ct,x,y,z) in metres and representative η of signature (−+++). The only fixed local geometric input in the example is the oriented causal class [η]. Allow smooth invertible transports, with scalar fields carried by composition with the inverse. A diffeomorphism preserving [η] is a symmetry of the solution set whenever (N) holds and the domain is preserved. On all of Minkowski space this includes translations, spatial rotations, proper orthochronous boosts and positive uniform dilations. For example LᵀηL=η and (λL)ᵀη(λL)=λ²η for λ>0. These examples assert no classification of all conformal maps. Between smaller patches, a map onto a different patch gives a transported solution there. It may fail to act on a fixed laboratory domain.

Check (N) directly in [R373](../R373/NOTES.md). For dimensionless φ and X=−g⁻¹(dφ,dφ), use ∂ₐ(√|det g| X gᵃᵇ∂ᵦφ)=0. The current is a vector density by tensor contraction and the volume transformation. Its divergence vanishes iff its flux through every small closed boundary vanishes, a statement preserved by change of variables. Under g→Ω²g the volume, X and inverse metric supply factors Ω⁴, Ω⁻² and Ω⁻², so the current itself is unchanged. The restriction X>0 survives. The coordinates used to verify this example import the cone and a conversion c. Neither a numerical invariant speed from no data nor the boost law from bare order has been derived. The derivative detector of R373 reads a dimensionless ratio, and a material clock still needs a matter model.

For an active boost along x with speed 3c/5 the solution φ=A ct becomes φ′=A(5ct−3x)/4 with A>0 in m⁻¹. Both have X=A². With the detector transported as well, the spatial derivative in its own tetrad is still zero. With the detector held at rest, the new spatial-to-temporal squared derivative ratio is 9/25. This gives a nontrivial solution pair and a control for what is transported.

## F04 · Can invariant reports force a law?

Distinguish constancy of a report from invariance of the set on which a law accepts it. On a fixed B let the group act on candidates, and let I be any collection of reports constant under this action. If membership is specified as I(H) in a prescribed set A, closure follows immediately. Conversely, when I separates the group orbits, every closed-under-action subset is the preimage of its own image under I. Indeed an omitted history with the same report as an accepted one would belong to its orbit. With incomplete I this converse can fail, as the lost spectral channel in [R365](../R365/NOTES.md) illustrates.

Even the **complete list of invariant values occurring** need not certify closure. Take four candidates (i,±) for i=0,1. The transport flips the sign, and I=i separates its two orbits. The law accepting all four and the law accepting only (0,+),(1,−) have the identical report range {0,1}. Each invariant function takes exactly the same set of values under both laws. Only the first set is preserved. The second smuggles in a preferred representative. It is an abstract counterexample to inferring (N) from report values. It cannot serve as a model satisfying an independently enforced ban on that preference. If the statement “this complete candidate is admissible” must itself be objective on both accepted and rejected candidates under this transport, the second law fails immediately.

Even when the graph of a law is invariant, uniqueness is independent. For input d and output y write the allowed outputs as F(d). Invariance under (d,y)→(gd,gy) gives F(gd)=gF(d) by both inclusions. A single-valued equivariant prediction follows when each F(d) contains exactly one point, or a separately justified equivariant selection is given. The law y²=1 is invariant under y→−y at a fixed input. Neither single sign is an equivariant selection. A distribution on the signs requires a further statistical premise.

## F05 · Boundaries, preparation and operational content

Restrict the F03 equation to the future of a prepared spacelike plane ct=0, with φ=0 and ∂₀φ=A there in the chosen representative. The solution A ct obeys these data. Its active boost has value −3Ax/4 on that plane, violating even the zero-value condition. The plane and data have been held fixed. This example does not need a uniqueness theorem. If the plane and data move too, the new pair solves the transported problem. A restriction to this prepared experiment breaks a boost of the bulk equation. Declaring the plane eternally fixed by the law would reintroduce a forbidden structure.

A second distinction persists in a boundary-free equation. In R373 the reading s of a detector moving in a fixed uniform state changes from 0 to 9/25. The lawful comparison that transports the state as well keeps s fixed. [R379](../R379/NOTES.md) constructs a local change of the state using remote data under a particular equation. It leaves the physical preparation cost open. Existence of a transformed mathematical solution alone cannot demonstrate that the same laboratory can produce it.

**Outgoing test.** Specify the controllable preparation set P and recorded output map O. Which automorphisms of the bulk inputs also preserve P, the synchronization and calibration protocol, and the detector response? For this smaller group test whether all allowed output sets transform together, including failed preparations. A null result on a nonseparating report cannot answer this.

**Final implication.** For full geometric admissibility (N), the automorphisms of all fixed inputs act on complete solution sets. If the causal class exhausts those inputs and the patch permits the maps, its conformal automorphisms are included. The opening invariance criterion applied only to recorded values leaves (N) unresolved. Neither result equates changing a detector in one state with transporting the whole experiment.
