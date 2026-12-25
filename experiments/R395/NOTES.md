# R395 · From straight tracks to a symmetry test of complete laws

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-350 · conditional E1. Pinned dependencies in the plan. [Operational slopes](../R370/NOTES.md) · [global straight-track premise](../R378/NOTES.md) · [solution-set theorem](../R384/NOTES.md). This branch treats 1+1 flat event geometry and a sharply specified class of collision histories. It adds several independent calibration premises to null incidence.

2026-12-25 UTC, 02:53. First tried to transport the free trajectories and conclude equivalence of all prepared histories. That proof skipped the interaction vertex. A pair of independently marked, equal-mass probes will expose the missing assumption even with conserved four-momentum.

## F01 · Which geometry do the calibrated charts supply?

Take the global plane with future orientation, one named spatial direction and the same two marked null signal families throughout. Use t in seconds and x in metres. In each symmetric signal chart choose a positive conversion s in m/s, y=x/s and null labels u=t−y, v=t+y in seconds. Place an origin at a selected event or retain translations explicitly. Assume maps between charts are bijections preserving the two oriented line families and event incidence. Then u′=f(u), v′=h(v) for increasing bijections. The state of an actual free probe is an additional physical preparation. Require each designated complete track to have an affine graph in both charts, with no supplied uniform parameter along the track.

A short sufficient design is the three tracks v=u, v=2u, v=2u+T for T>0 seconds prepared as in [R378 F04](../R378/NOTES.md). These are separate free-test records. Body interactions where such ideal tracks cross must be absent in that calibration sector. The first graph gives h(w)=a f(w)+b with a>0. The next two make h conjugate the maps w↦2w and w↦2w+T to increasing affine maps. The quotient of the second dilation-with-shift by the first dilation yields translation by T. Its conjugate has no fixed point, hence must be a nontrivial translation. Conjugating back by the dilation repeatedly yields constant h increments at T/2ⁿ. Integer multiples and continuity force h affine on the whole line. Then f is affine too. We import a set of actual complete inertial tracks and a chosen signal cone. We do not infer them from an unstructured list of event names.

For increments put u′=A u and v′=B v suppressing offsets, A,B>0. Let η=ln(A/B)/2 and d=√(AB)>0. Then

    (Δt′, Δy′)ᵀ=d [[cosh η,−sinh η],[−sinh η,cosh η]] (Δt, Δy)ᵀ,
    Δu′Δv′=d² ΔuΔv.

To set d=1 import one calibrated positive interval for which the two product assignments agree. This may be an independent diamond measure under the shared fixed-density assumption of [R383](../R383/NOTES.md). It could also be a material standard with a separately verified symmetric response and gain. An unknown remote clock gain or a null interval fails to provide this input. [R389](../R389/NOTES.md) permits a further positive scale even with free dynamics if that extra material calibration is relaxed. Identifying s=c and using the same spatial units and conversion in both readings is an independent physical choice in the next sections.

## F02 · What action can now be defined?

Write X=(ct,x) in metres, with metric g=diag(−1,1). The calibrated **passive** change uses the matrix L_{−η} from F01, where L_η has positive off-diagonals sinh η. It preserves g and both marked future null families. Given an identification of event vectors by this geometry, define a candidate **active** boost about p by

    Φ_η(X)=p+L_η(X−p).

For a worldline X_i(τ) carry every marked point to Φ_η(X_i(τ)), and send each tangent and four-momentum to L_η times its old components in the fixed comparison tetrad. Proper duration increments dτ=√[−g(dX,dX)]/c remain the same for corresponding timelike segments. The inverse uses −η at the same p. Multiplication adds η by the hyperbolic addition identities. A forward timelike speed fraction b becomes (b+tanh η)/(1+b tanh η). The denominator is positive and the image stays timelike since

    1−b′²=(1−b²)(1−tanh²η)/(1+b tanh η)²>0.

A freely coasting affine track remains affine, and two tracks through one event still meet at the transformed event. These statements give an action on candidate trajectories. A physical preparation at a new speed may involve acceleration, heating, selection effects and different boundaries. Neither a coordinate substitution nor closure of the set of geometric lines guarantees the laboratory can perform the operation while preserving those conditions.

## F03 · The law needs more than trajectories

Fix all nonvarying inputs B. For an explicit positive class take the full marked flat plane, time orientation, labelled signal directions, constant scalar masses m_i>0 in kg, a table of species and allowed reaction tags with scalar coefficients, and no preferred vector, external source or laboratory boundary. Candidate histories consist of finite directed graphs of massive coasting segments with positions at their endpoints, initial and final momenta p_i=m_i c u_i in kg m/s, u_i²=−1 future and pressureless test clocks reading the metric intervals. Permit incoming and outgoing free half-lines. Specify the incidence graph, species and preparation labels in the history. Histories include unsuccessful candidates. A time cut or physical support restricting one experiment is additional input.

One sufficient local rule is to require, at each vertex,

    Σ_in p_i=Σ_out p_j,     p_i²=−m_i² c²,
    (reaction tag, all −p_i·p_j/(m_i m_j c²)) ∈ A_tag,

where A_tag is an arbitrary specified set of dimensionless data and the contractions refer to every tagged incident leg. Assume every further side condition is given by transported scalar data, order of vertices on the segments, and incidence. Include the same rule for detectors and material-clock counts when they are part of the mathematical histories. This is a restricted law class. It does not assert that every interaction has such a specification. It may have several outcomes or none for particular inputs.

Check the constraints one by one on a candidate before deciding membership. The conservation residual becomes L_η times the old residual by linearity. Invertibility preserves zero and nonzero. Mass shells, all tabulated contractions and proper intervals retain their values because L_ηᵀgL_η=g. Every endpoint intersection and the directed order on each transported segment survives bijective future transport. Fixed reaction tags travel with their physical species. Consequently a history accepted by the whole law maps to one accepted by the same law, and the inverse supplies the reverse inclusion. This is [R384's naturality condition](../R384/NOTES.md) verified for these specific residuals and side conditions. It would also transport the comparison between different input sets if those are carried along. The proof uses the actual functional form of the constraints. Merely declaring that they are covariant would assume the conclusion.

The resulting group acts on the set of all allowed histories in this class. It does not set the relative probabilities of multiple outgoing branches. For a stochastic theory the preparation distribution and transition kernels must transform too. A single observed collision outcome at one velocity cannot determine that larger law.

## F04 · Missing premise at one vertex

Keep all the calibrated free trajectories, null signals and metric clocks. In a separate two-body sector take distinct marked species A,B with equal positive m. Add a fixed future unit n=(1,0) in the displayed frame. At a meeting of the two incoming trajectories let the outputs retain their species. For the future center direction

    U=(p_A+p_B)/√[−(p_A+p_B)²],     X=−g(U,n),

use the following artificial rule. For X≤11/10 transmit both momenta unchanged on their own labels. For X>11/10 exchange the two outgoing momenta relative to the incoming labels. Equality belongs to the first branch. Both branches conserve four-momentum, preserve positive energies and keep each mass shell. The candidate rule is evaluated only at actual vertices in this sector. A future timelike momentum sum is guaranteed for positive masses. A null or zero total would require a different rule. The marked tags are essential since a detector recording only the unordered outgoing momenta would lose the distinction.

Choose p_A/(mc)=(5/4,3/4), p_B/(mc)=(5/4,−3/4) incident at the origin. The total in mc units is (5/2,0), U=n and X=1. The accepted history transmits each marked channel. Boost both histories' input and proposed output momenta by L_{ln 2} with entries cosh=5/4 and sinh=3/4. The boosted incident pair is (17/8,15/8) and (1,0). The center direction is (5/4,3/4) with X=5/4>11/10 at fixed n. The transported output has A continuing with (17/8,15/8), while the rule requires A to leave with (1,0). This transformed history fails despite the same conserved total and the same transformed straight legs. If the incoming legs coincide in velocity, exchanging their momenta would have no effect. If n were transported as well, X would stay equal to 1. This latter operation changes the fixed input when n is prescribed universally.

This toy background is expressly excluded by the stronger [STO structure rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule). It tests the implication from straight tracks and calibrated geometry alone. The fixed n is additional structure beyond the causal class. An imposed timelike direction disguised as a variable with only locally equivalent solutions would still need the audit in [R373](../R373/NOTES.md). If instead n is supplied by a medium or a dynamical scalar gradient with genuinely inequivalent states, the collision rule with the **entire state transformed** respects that joint boost, provided the medium equation and all boundary data transform too. A detector moving through the same prepared medium is testing a different relative speed. Such a result alone provides no evidence of a universal frame in the law.

## F05 · How far can one take the conclusion?

The straight-track condition in F01 holds for complete differently placed preparations. Even in that ideal setting, chart freedom and law symmetry answer different questions. [R378](../R378/NOTES.md) supplies failed controls for parallel commensurate tracks and complete concurrent tracks. A bounded window with suitable overlap can also constrain the charts under extra supplied inputs, as [R387](../R387/NOTES.md) shows. These facts address coordinate reconstruction. The following implications have their own premises.

1. Matched null incidence and the stated straight-track family give affine null labels. Independent calibration fixes AB=1. Future order excludes time reversal. Exchanging the named signal families would require dropping the orientation restriction.
2. On the full flat calibrated plane one can act on possible geometric tracks by translations and proper orthochronous boosts. If only a bounded domain is available, a boost can send a track outside it. One must transport the domain or restrict the candidate group to its stabilizer. The determinant-one law is imposed here by an independent calibration. The [R389 control](../R389/NOTES.md) explains why composing boosts or requiring positive energy need not enforce it.
3. For the collision class of F03 the full law commutes with transport by the shown algebra. For a more general family of complete histories one must justify naturality of the **admissibility predicate including excluded candidates**, with all fixed structures carried, or supply another demonstrated symmetry of complete histories. Eliminating a named background in one formula leaves room for a hidden preparation restriction. A global screen selecting only histories whose vertex lies at x=0 relative to a prescribed laboratory would break translations even when local collisions have the F03 form.
4. STO's [opening definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) concerns surviving description changes. Its structure rule restricts fixed inputs. With only oriented cone data and naturality of the full history predicate, compatible conformal automorphisms preserving the domain act on solution sets as in R384. The independently calibrated common metric used here is an extra premise. Treating its dimensional scale as an absolute structure would need justification within STO. The structural restriction alone does not provide our calibrated rods, the interactions, a detector technology, or a controllable preparation space.
5. The [accessible-report theorem](../R393/NOTES.md) needs separate coverage and separation for empirical inversion. With the toy background held fixed, the labelled outgoing A momentum is a distinguishing channel. An unsigned sum of both outgoing momenta merely reproduces the same conserved input combination under transport. A universal physical equivalence demands control of apparatus, initial and boundary conditions, detector response and, if relevant, probabilities as well.

2026-12-25 UTC, 02:53. The failed inference from free-segment covariance is retained at the collision. The two branches share incident geometry and differ only through the extra vertex input. An inaccessible or unmarked output could hide that rejection even in a deterministic law.

**Open branch.** Can a dynamical bath satisfying its own conformal evolution supply the local direction and a calibration without importing a fixed external interval? At two controlled background states, compare labelled outgoing records to distinguish a material interaction from a pure description change. Then impose a finite laboratory aperture and identify the subgroup that preserves accessibility.

2026-12-25 UTC, 02:54. The first exact run failed to simplify the null eigenvector residual using a whole-matrix hyperbolic rewrite. Replaced that equality by entrywise expansion of the same expression into exponentials. The unchanged target, boost group and two marked collision preparations passed the next execution at 02:54:19 UTC.
