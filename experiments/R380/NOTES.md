# R380 · How many velocity preparations identify a ray and a gain?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-335 · conditional E1. Pinned dependencies in the plan. [Response precedent](../R369/NOTES.md) · [sampling geometry](../R375/NOTES.md) · [field direction](../R371/NOTES.md). The target is a state direction in one local experiment. Its dynamical origin remains outside the inverse.

2026-12-25 UTC, 02:42. Started from the exact phase law with fixed coefficient a. The first design used a redundant pair on every axis. The question is whether fewer physical preparations still force the same ray and calibration.

## F01 · Fix the model before inverting

In 3+1 flat spacetime with signature −+++ take uᵢ=Uᵢ/c and n future unit timelike. Use a single event or a stationary repeatable state. Assume a common n, matched detector physics and a known analytic law for all probes. For each velocity the measured ratio of two phase increments, including the electronics gain, is

    Yᵢ=g f(Xᵢ),     Xᵢ=−uᵢ·n≥1,     f(X)=C−a/X²,     C=1+a,     0<a≤1.

Here g>0 is dimensionless, stable and common. Inputs are exact dimensionless readings and known physical velocities relative to a marked tetrad with independently calibrated cone speed. One receiver reused in several runs requires a common prepared state, with no speed-dependent offset or gain drift. Directions carry signs. A coordinate change affecting all vectors together leaves the contractions invariant. Reading a different velocity at fixed n is a different preparation. No symmetry of detector dynamics follows from labelling the probes.

The derivative 2a/X³ is positive for finite X≥1, and 1≤f(X)<C. For a=0 only g is measurable. If each probe carries an independent unrestricted gain, every proposed n fits positive readings by gᵢ=Yᵢ/f(Xᵢ). Thus a gain restriction matters even with many probes.

## F02 · Known positive gain

For a fixed g the necessary interval g≤Yᵢ<Cg gives the unique positive contraction

    Xᵢ=√[a g/(Cg−Yᵢ)].

Use four preparations consisting of rest u₀ and positive speed h along each of three orthonormal axes, 0<h<1, Γ=(1−h²)^(−1/2). At u₀, X₀=n⁰. On axis j, Xⱼ=Γ(n⁰−h nʲ), so nʲ=(X₀−Xⱼ/Γ)/h. Check (n⁰)²−Σ(nʲ)²=1 and n⁰>0. These equations suffice because they reproduce all contractions. With noisy records a failed norm test needs an error model. Rescaling the ray after inversion would change the readings.

Four independent rows are necessary for a universal fixed design with known gain. If the span of actual probe velocities has dimension below four, its orthogonal complement contains a unit spacelike w. This follows by going to the rest frame of any probe u₀. Take n₊=cosh t u₀+sinh t w and n₋=cosh t u₀−sinh t w for t>0. They are distinct future unit rays with identical projections. Special records may still force a unique answer, such as a known-gain reading Y₀=g fixing n=u₀. Counting three independent velocity parameters alone would have suggested three probes and misses the reflected pair.

## F03 · Lower bound when the common gain is unknown

A direct count of three velocity parameters plus one gain suggests four probes. That argument proves no global uniqueness. For **any fixed four** subluminal preparations, parametrize n=(√(1+|p|²),p) by all p∈ℝ³. Here p is a dimensionless spatial four-velocity component. Remove the common gain by writing

    Q(p)=(f(X₁)/f(X₀), f(X₂)/f(X₀), f(X₃)/f(X₀)).

Equal Q means the two positive reading arrays differ by a common multiplier, absorbable by selecting g′=g f(X₀)/f(X₀′). A unique inverse would require Q continuous and injective from ℝ³ to ℝ³. Every fixed future probe has

    Xᵢ ≥ (uᵢ⁰−|uᵢ,space|)|p|,

with positive coefficient. Thus Q tends uniformly to (1,1,1) in every direction as |p|→∞. If Q is constant, injection already fails. Otherwise one component differs from 1 somewhere. Change its sign if needed after subtracting 1. This continuous scalar function is positive somewhere and tends to zero at infinity. It attains a strictly positive global maximum in a finite closed ball, since outside a sufficiently large ball it is less than half the witness value.

By [Brouwer's invariance of domain](https://mathworld.wolfram.com/DomainInvarianceTheorem.html), a continuous injection from open ℝ³ into ℝ³ has open image. A point maximizing a signed coordinate cannot belong to such an open image. This contradiction proves that four fixed probes cannot recover the unrestricted ray with unknown positive common gain. Fewer probes can be padded by repetitions. This hand proof uses the whole future hyperboloid and a saturating common law. A restricted compact prior on p or sequential velocity choices depending on previous readings require a separate lower bound.

## F04 · Five readings suffice

Use the four settings in F02 plus the opposite direction on axis 1. The five observer vectors obey u₁₊+u₁₋=2Γu₀. For a trial gain G in

    maxᵢ(Yᵢ/C) < G ≤ minᵢ Yᵢ

form the projections Xᵢ(G) from F02. Eliminate the unknown time component by requiring

    q₊(G)+q₋(G)=2Γ,     q_±(G)=X₁±(G)/X₀(G)=√[(CG−Y₀)/(CG−Y₁±)].

A first trial inverted this sum by assuming each q decreased separately. A slow probe close to the ray can have Y₁₋<Y₀, causing that term to increase. Instead consider the derivative **at a root**. Log differentiation and 1/(CG−Y₁±)=q_±²/(CG−Y₀) yield

    (q₊+q₋)′ = C [(q₊+q₋)−(q₊³+q₋³)]/[2(CG−Y₀)].

At any root the cube sum is at least 2Γ³ by convexity. Since Γ>1 the derivative is strictly negative. To see global uniqueness set t=1/(CG−Y₀)>0. Then q_±=[1+(Y₀−Y₁±)t]^(−1/2). The sum is convex on the entire admissible segment extended to t=0, where it equals 2<2Γ. If there were two positive roots, interpolating the earlier one between zero and the later root gives a strict upper bound below 2Γ, a contradiction. This also covers ties. At zero speed the strict inequality is lost.

For model data a root exists by construction. For arbitrary reported data, reject an empty gain interval, a missing root in the interval, any invalid projection, or a failed norm test. Recover n with F02 at the unique G, then the signed sum ensures the opposite reading agrees. Thus five are necessary and sufficient for global exact recovery among fixed designs. The norm is an independent consistency constraint after this linear-relation inversion.

At h=3/5, a=1/2, g=2 and n=(5/4,3/4,0,0), the ordered projections for rest, +1, −1, +2, +3 are 5/4,1,17/8,25/16,25/16. The readings are 59/25,2,803/289,1619/625,1619/625. The first moving receiver is at rest with the ray. Replacing the negative-axis receiver with another positive-axis one removes the signed-sum control.

## F05 · How accurately could this work?

For fixed g the inverse has ∂X/∂Y=X³/(2ag). Near X=1 the arithmetic remains regular for positive a, but the reading is insensitive to first-order velocity differences at coincidence since f(cosh t)=1+a tanh²t. Recovering a small speed from one channel then involves a square root and leaves its sign unknown. Near X→∞ all fixed probes see gC. Independent velocity directions can then produce arbitrarily close readings. For g=0 every signal vanishes. At h→0 the signed reconstruction divides by h and the derivative bound in F04 loses its uniform separation since Γ³−Γ=Γ³h². The null endpoint h=1 is excluded. No finite noise threshold follows without bounds on g, a, ray rapidity, velocity calibration and the detector covariance.

A concrete failed four-probe choice uses four distinct 3D directions at the same speed. For the six directions ± along the axes, the obvious equal-projection state is the lab time axis, illustrating [R375](../R375/NOTES.md). For an explicit four-reading ambiguity take coplanar velocities along ±x and ±y. The pair n=(5/4,0,0,±3/4) has identical projections for all of them at the same gain. The general F03 proof also covers designs with full linear rank.

**Next branch.** Determine whether a bounded prior or adaptive choice can make four preparations sufficient. Separate loss of absolute gain from a further unknown a. If independent field stress fixes n through [R371](../R371/NOTES.md), compare how many kinematically distinct states are needed to identify g and a and how this fails as the field approaches a single ray.

2026-12-25 UTC, 02:44:50. Exact controls passed. They cover the signed projection example, derivative and convexity identities and a coplanar witness. The open-image obstruction for four arbitrary fixed velocities is a separate topological argument.
