# R404 · Two fields, two admissible local intervals

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-359 · conditional E1. Pinned dependencies in the plan. [Trial scalar](../R373/NOTES.md) · [phase calibration](../R385/NOTES.md) · [metric candidate](../R401/NOTES.md) · [material source audit](../R405/NOTES.md).

2026-12-25 UTC, 02:58. A first pair of boosted affine solutions changed the rest directions but left the two positive scales proportional. Retained it as the failed rate discriminator. The second preparation uses a varying norm on the same timelike branch.

## F01 · Domain and separate equations

Take a time-oriented four-dimensional conformally flat patch. Select one representative g with signature −+++ and coordinates (t,x,y,z) in metres, t=c times its coordinate seconds. On the common wedge t>|x| use two independently prepared dimensionless scalar fields φ and ψ. In this **trial extension** the source-free action in units of ℏ is

    I=∫ [X²+Y²] dV_g,    X=−g⁻¹(dφ,dφ)>0,    Y=−g⁻¹(dψ,dψ)>0.

Each norm is in m⁻². Both gradients have signs such that −grad_g φ and −grad_g ψ are future timelike. Use compactly supported variations in the open patch, a smooth positive conformal representative and prescribed field data on a local spacelike slice. Boundary continuation, gravitational dynamics, material couplings and clock backreaction are outside this source-free test. The two independent variations of [R373](../R373/NOTES.md) give div_g(X grad_g φ)=0 and div_g(Y grad_g ψ)=0. The independent sector is an added input. It is not derived by postulating objective records or by assuming an extra scalar already belongs to STO.

For any smooth positive Ω, g→Ω²g leaving φ and ψ unchanged gives X→Ω⁻²X and Y→Ω⁻²Y. The two terms in I have conformal weight zero after including dV_g. Thus both

    h_φ=Xg,       h_ψ=Yg

are unchanged individually. On a marked timelike displacement let ds=√(−g(dx,dx)) in metres. The idealized candidate increments dσ_φ=√X ds and dσ_ψ=√Y ds are dimensionless. One possible test law for matched ideal phase counters is dN_i=dσ_i/(2π) in cycles with a common dimensionless normalization. For material phase rates the latter is an additional response law. A single prepared observer, with the same marked path and orientation for both readings, can compare

    R=dN_ψ/dN_φ=√(Y/X).

The detector compares both species on the same infinitesimal path. Comparing each on a distinct trajectory would conflate sampling, kinematics and rate response. Source-free profiles are held fixed in this inverse. An apparatus causing a nonnegligible source has to satisfy [R405](../R405/NOTES.md) as well.

## F02 · Co-aligned normalization

In the flat representative set φ=A t, ψ=B t+D with A,B>0 in m⁻¹ and D dimensionless. Both have constant current and solve the equations. The congruences −grad_g φ/√X and −grad_g ψ/√Y both equal (1,0,0,0). Their common rest direction carries no information about B/A. One ratio reading with matched gains gives B/A. A constant gain offset could duplicate this value. An initial cross-calibration fixing R=1 sets B=A for these two affine solutions alone. An additive offset of φ or ψ leaves their gradients unchanged.

A conditional restriction is stronger. Suppose on a connected open region **all** gradients are co-aligned and future with dψ=q dφ, q>0. Since the gradients are nonzero, locally one may use φ as a coordinate, whence ψ=F(φ) and q=F′. Then Y=q²X. The ψ equation becomes

    0=div_g(q³ X grad_g φ)=−3 q² F″ X².

The first term proportional to the φ equation vanishes. Positivity gives F″=0 at each point, so q is locally constant and therefore constant on the connected region. The same result follows by wedging dq with dφ and using the second equation to annihilate the remaining component. A single matched-rate event then enforces q=1 everywhere under the stated alignment, equations and calibration. This conclusion requires alignment on an open region. Alignment on one track is insufficient, as F04 demonstrates.

## F03 · Tilt the gradients and keep the norm

Set ψ=B(t cosh η−x sinh η) with finite signed η constant, keeping φ=A t. The currents are still constant. The gradient direction of ψ is (cosh η,sinh η,0,0), and Y=B². The relative invariant of the two channels is

    C=−g⁻¹(dφ,dψ)/√(XY)=cosh η≥1.

Thus the norm ratio R=B/A is independent of η even when the two rest directions differ. At η=ln 2 and B=A the two proposed intervals agree on every common timelike displacement while the rest directions have relative speed 3c/5. Moving both states and the detector together preserves C and R. Preparing a new gradient for ψ with φ held fixed changes C. A passive renaming of the two species also transports the readout tags. Selective coupling to one gradient at fixed tags changes material dynamics.

A different instrument counting changes in the bare fields, dψ/dφ, on the receiver (1,0,0,0) would return (B/A) cosh η. It agrees with the interval comparison only for η=0 in this receiver. On any given detector u the ratio of the two gradient readings is (B/A)[−g(n_ψ,u)]/[−g(n_φ,u)]. The [R401](../R401/NOTES.md) time-function bound reaches equality on each field's own congruence. Different congruences cannot both be followed by the same four-velocity at a point unless the rays coincide. The scalar field level and the material phase require a stated relation.

## F04 · Even matching both directions on a track allows scale drift

With φ=A t put ρ=√(t²−x²), choose L>0 metres and B=A L^(1/3) in m^(−2/3). Write

    ψ=(3/2)B ρ^(2/3),      Y=B²ρ^(−2/3).

In coordinates t=ρ cosh ξ, x=ρ sinh ξ the flat density is ρ and g_ρρ=−1. For a profile ψ=f(ρ) the divergence equation reduces to ∂_ρ[−ρ(f′)³]=0. Taking f′=B ρ^(−1/3) solves this exactly with Y>0. Every derivative used here exists on the open wedge. The limit ρ→0⁺ is singular, and no global regular continuation or preparation of a bounded source has been established. One can restrict to any bounded interior region containing the segment below.

The ψ unit ray is (t,x,0,0)/ρ. At x=y=z=0, t>0, it coincides with the φ ray all along the marked comparison worldline. Its neighboring directions vary. At t=L both X and Y equal A². With stable matched readouts the subsequent local and accumulated effects on this same path are

    R(t)=(L/t)^(1/3),            R(L)=1,      R(8L)=1/2,
    Δσ_φ=∫_L^(8L) A dt=7AL,
    Δσ_ψ=∫_L^(8L) A(L/t)^(1/3)dt=(9/2)AL,
    ΔN_ψ/ΔN_φ=9/14.

The intervals are dimensionless, and the coordinate time of the comparison in this representative is 7L/c seconds. Both ideal rates per g proper second are positive, cA/(2π) and cA(L/t)^(1/3)/(2π) on the axis. Common gain changes cancel from R. Unknown but stable species-specific gains cancel from the normalized ratio R(8L)/R(L), if each detector retains its own gain between the two events. Independent time-dependent changes would invalidate the inference. The ratio is a conditional prediction of two assigned trial readouts. It measures **no** reported anomaly of real clocks.

The alignment condition in F02 fails in every open neighborhood of that axis. In Milne coordinates n_ψ=∂_ρ while n_φ is a uniform flat time ray in the original coordinates. On the axis ∂ₓ n_ψˣ=1/t offsets ∂ₜ(Y^(3/2))=−Y^(3/2)/t in the current divergence. The spatial derivative is essential to this cancellation. The shared differential record on one worldline cannot impose the transverse derivatives of a four-dimensional solution. This is the obstruction to applying the open-domain uniqueness argument to a single clock track.

## F05 · What could select a universal law?

The [STO opening definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) accepts dimensionless record ratios transported under common changes of description. The [structural input](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) also asks whether an apparent field supplies a locally fixed structure. Here the two gradients belong to independently variable data. A pair with C=1 everywhere and one with C=5/4 everywhere cannot be related by a coordinate change, ray reversal with transported orientation or positive Weyl rescaling preserving this scalar contraction. To audit each sector separately, the affine and radial profiles can be exchanged between the two fields. In each slot shear vanishes in one admissible profile and is nonzero in another by [R373](../R373/NOTES.md). There is no prescribed preferred timelike direction in this local control. The matter responses, four-dimensional cone, scalar equations and absence of boundary sources are joint hypotheses. No proof of the complete STO matter theory or gravity sector is made.

Three separate restrictions would have distinct consequences.

1. Requiring open-set alignment of the two positive gradients *and* the two vacuum equations leaves only constant relative normalization by F02. One known joint comparison can set that constant. The same trajectories then carry proportional intervals. The origin of the calibration remains an extra operational input.
2. Requiring all material phase laws to contain the same factor H(x) in a count f_i H ds/(2π) with known constant positive f_i enforces constant material rate ratios. Many mathematical candidates could supply this shared H in the trial class. For example H_λ=√[λX+(1−λ)Y] for any constant dimensionless λ∈[0,1] transforms with weight −1. Its norm is real and positive on the stated domain. On the F04 axis the readings coincide at t=L but at t=8L their relative rates compared with the φ scale are √[(1+3λ)/4]. Interchange symmetry of the two fields would force λ=1/2 within this weighted family, leaving other symmetric positive choices such as (XY)^(1/4). A further restriction, such as a specified material action, is needed to choose among them. Fixed dimensionless parameters in a trial law require their own structural audit under the theory's stronger rule.
3. With one externally verified standard responding to X and another to Y as in F01, the measured ratio tests Y/X on the shared portion of the worldline. It does not reconstruct the full gradients. Distinguishing a constant ratio from a nonlinear field-dependent coupling f(φ) in [R401](../R401/NOTES.md) requires further control of the material response, state preparation and gains. In a fully coupled calculation the two scalar equations can receive distinct matter sources as in [R405](../R405/NOTES.md). The source-free alignment theorem cannot then be reused without auditing those terms.

At zero or null gradient the corresponding interval degenerates. Spacelike gradients make the square root imaginary. Reversing the scalar direction preserves the norm but flips the chosen future convention. A negative sensitivity, a vanishing gain or a detector with no shared events violates the comparison model before inversion. A constant phase difference at the starting event can always be set by an additive readout offset, independently of the matched derivative control.

2026-12-25 UTC, 02:58. The tilted affine pair failed as a relative rate witness. Kept its identical readings and inequivalent directions, then used the nonaffine gradient to break the reading equality while preserving exact alignment down the central trajectory.

**Next branch.** Couple both gradients to the same smooth matter flow and bound the induced source terms. Determine whether the stationary aligned branch survives the shared source and whether an internal exchange symmetry can force a measurable material sensitivity beyond the common-factor cancellation. This trial problem would require a separate sourced protocol.

2026-12-25 UTC, 02:59:30. Exact controls passed for both current profiles, the scalar reparametrization obstruction, the common-event ratio and the mixed family. The open-set alignment corollary assumes smooth solutions of both separate equations.
