# R372 · When do three freely moving markers make a clock?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-327. Conditional classical result. Development parents [R367](../R367/NOTES.md) and [R368](../R368/NOTES.md). Source pins EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. All proof steps below use the stated kinematic premises only.

**Question.** Three labelled air-table markers coast in a plane. Can an ordered film reduced to simultaneous pair distances recover a common time parameter and their relative trajectories? Suppose the film preserves order and every intermediate frame, while the sample rate is unknown. The answer depends on whether the triangle ever changes shape beyond a uniform rescaling.

**Scope.** The domain is a compact interval with distinct ordered endpoints, exact continuous observations and an initially noncollinear triangle. A free model assumes existence of one affine parameter shared by the markers, with constant Cartesian velocities in one inertial plane. No individual velocity, elapsed time, preferred origin or external bearing is given. Metres are calibrated independently. Let t be elapsed affine time divided by the unknown positive duration of the entire record. Thus 0≤t≤1. Velocities per t are displacements in metres. To recover m/s divide by an independently measured span in seconds. A common affine translation of all paths is unobservable. Compare relative paths up to one constant orthogonal transformation including reflection. An increasing relabelling of frame numbers preserves the same film. A new set of initial velocities describes a different preparation. No propagation, interaction or quantum clock model is claimed.

## F01 · External reference as a control

Suppose first that the camera also records a scalar signed coordinate ℓ along a known straight track for a free reference with ℓ₁≠ℓ₀. In any admissible affine parameter,

    ℓ(t) = ℓ₀ + (ℓ₁−ℓ₀)t,     t = (ℓ−ℓ₀)/(ℓ₁−ℓ₀).

A second parameter u making the same reference affine and normalized at both endpoints must equal this fraction. Without endpoint normalization the two labels differ by positive affine scaling and translation. For ℓ₀=2 m and ℓ₁=−6 m the mark ℓ=0 m fixes t=1/4. Both differences reverse sign on reversing the spatial axis. The result also follows by differentiating twice with respect to another smooth label u. Zero acceleration for the observed coordinate in both labels implies (ℓ₁−ℓ₀)d²t/du²=0. The direct fraction proof covers labels without differentiability.

Removing the moving reference matters. A stationary ℓ permits t=u and t=(u+u²)/2 with the same readings. The formulas assume a signed projection, and a direction is an extra input. A single measured length through a turnaround can fold. F02 onward discards this external reference. The internal free law itself supplies a dynamical calibration premise.

## F02 · From three ranges to a normalized matrix

Form X=[x₁−x₀, x₂−x₀] in metres. Free motion gives X=X₀+tV. Given the three ranges rᵢⱼ of [R367 F02](../R367/NOTES.md), construct

    G = XᵀX,    G₁₁=r₀₁²,    G₂₂=r₀₂²,
    G₁₂=G₂₁=(r₀₁²+r₀₂²−r₁₂²)/2.

Take any X₀ with X₀ᵀX₀=G(0), for example the triangular construction there. An overall constant orthogonal transformation aligns every candidate at the initial event since the two columns are independent. In those axes define L=VX₀⁻¹ and

    H(t) = X₀⁻ᵀ G(t) X₀⁻¹
         = (I+tL)ᵀ(I+tL)
         = I + 2tS + t²C,
    S=(L+Lᵀ)/2,     C=LᵀL.

H, S, C and L are dimensionless. Replacing the representative X₀ by QX₀ conjugates the normalized matrices by Q. Their eigenvalues and linear dependence are unchanged. A change of length units cancels between the measured G and the two inverse factors. Only X₀ needs an inverse. A later collinear event or coincident pair is allowed by the polynomial law. If every frame is collinear this two-dimensional inversion cannot start. A noncollinear interior frame can serve as origin instead, shifting the parameter and renormalizing afterwards.

## F03 · With time labels, test existence before uniqueness

If t is available, set B=H(1)−I and D=H(1/2)−I. Then B=2S+C and 4D=4S+C, so

    S=(4D−B)/2,    C=2B−4D.

Require the entire film to agree with the resulting polynomial. C must be positive semidefinite. This alone is insufficient. Every candidate has L=S+ωJ with J=[[0,−1],[1,0]] and dimensionless signed ω. Substitution gives

    C = S² + ω(SJ−JS) + ω²I,
    ω² = tr(C−S²)/2.

The trace of the commutator is zero by cyclicity. A negative inferred square rules out free motion. For a nonnegative square try each real root in the **matrix** equation. A passing root constructs actual paths X(t)=(I+tL)X₀, e.g. with point 0 fixed. No trajectory fitting remains. As a failed control H(t)=I+t²diag(1,2) consists of valid snapshots with C positive and ω²=3/2. For S=0 every skew generator has C=ω²I, ruling out both signs. The film cannot come from the stated free model in that t.

## F04 · Uniqueness and the remaining spin

Write S=[[p,h],[h,q]]. Then M=SJ−JS=[[2h,q−p],[q−p,−2h]]. For M≠0 the matrix equation projected on M gives

    ω = tr[Mᵀ(C−S²)] / tr(MᵀM).

Here tr M=0 and the denominator is 2(p−q)² + 8h². Test this value in F03. For S=diag(1,2) and ω=3 one gets C=[[10,3],[3,13]]. Reversing the spin changes C₁₂ to −3, detectable in r₁₂ for X₀=I m. For M=0, S=sI, C must be (s²+ω²)I. A vanishing ω leaves one solution. Otherwise two signs remain. With X₀=I m and L=±J the entire film has H=(1+t²)I. Both start at the same full labelled triangle, so the sole constant orthogonal map preserving the two initial columns is the identity. It cannot exchange the two later histories. At t=1 the first column points to (1,±1) m. A tagged mark on a nearby table would distinguish these motions.

Thus even in a free model a constant change of axes cannot always identify the two preparations. Reflection of axes changes the coordinate sign of ω and the orientation of X₀ together. It preserves the relative handedness of spin with respect to the labelled initial triangle.

## F05 · When the camera supplies only order

Compare two affine free realizations of one ordered record with normalized parameters t and u. Their relation t=t(u) is an increasing homeomorphism fixing 0 and 1. Both use the same initial triangle after alignment. Write their film as

    I + 2S t(u) + C t(u)² = I + 2S′u + C′u².

**Case 1 · S and C linearly independent.** Two linear functionals on the symmetric matrices can select the coefficients of 2S and C separately. Applying them to H−I shows that t(u) and t(u)² are each polynomials of degree at most two in u. A nonzero quadratic term in t(u) would produce a quartic leading term in its square. Thus t is affine. The endpoints force t=u. This also supplies an operational inversion. Choose any two independent displacement matrices H_i−I in the film as a basis of its span. In these coordinates the curve is a linear image of (t,t²). Projection by a functional annihilating the quadratic direction gives t after unit normalization. To find that direction from the film, solve for a linear functional ℓ on the span with ℓ(H_end−I)=1 such that [ℓ(H−I)]² is itself a linear functional of H−I over the whole record, where the square applies to the scalar output. The true t supplies existence and the degree argument supplies uniqueness. The kernel of that projection is the quadratic direction. Since S cannot be scalar in this case, F04 fixes spin too.

**Case 2 · S and C dependent and the film has a nonscalar H.** S=0 would imply L skew and C scalar. C=0 would imply L=0. Thus S≠0 and C=kS for a real k, with S nonscalar. Diagonalize S by orthogonal axes. Its unequal eigenvalues make M purely off-diagonal and nonzero. Since C=kS has zero off-diagonal entries in these axes, F03 forces ω=0. Consequently S²=kS. Its two distinct eigenvalues belong to {0,k}, so k≠0 and S=kP with P an orthogonal rank-one projector. The data reduce to

    H = I−P + (1+kt)²P.

The observed span is one dimensional, because 2t and t² are independent functions on any nontrivial interval. Every alternative free realization must therefore have dependent coefficients on the same matrix line. It too has this stretch form with the same P, found as the image projector of any nonzero H−I. Read q=tr(PH), start √q with positive sign and reverse the sign after an interior zero. This signed root is forced since a nonconstant affine factor has at most one zero and changes sign across it. For endpoint zero take the continuous limit. Calling the signed result z, recover k=z_end−1 and t=(z−1)/k. If k=−2 the endpoints have identical H, yet the interior zero at half travel still distinguishes a crossing from a static record. A turn back along the positive square root would violate constant velocity.

**Case 3 · H always scalar.** Comparing coefficients gives S=sI and C=(s²+ω²)I in every admissible affine realization. The identity film implies C=0, hence all relative velocities vanish. Every normalized increasing time assignment survives. In a varying example take X₀=I m and J as above.

    X₁(t)=(1+t)I m,
    X₂(u)=[(1+u/2)I + (√7/2)uJ] m,
    H₁(t)=(1+t)²I,      H₂(u)=(1+u+2u²)I.

Set t(u)=√(1+u+2u²)−1. It fixes 0 and 1 and has strictly positive derivative (1+4u)/(2√(1+u+2u²)). At u=1/2 the reading is √2−1 rather than 1/2. Every triangle stays noncollinear. The first preparation keeps the first baseline's direction fixed while the second changes it. Constant axes changes and affine shifts of clocks cannot turn one into the other. The same ordered distances are compatible with two inequivalent choices of motion and relative time scale. Some special scalar histories can add constraints, e.g. total coincidence at an interior event forces ω=0. This witness refutes unrestricted uniqueness on the scalar branch.

**Conclusion.** Given a free realization and a noncollinear starting frame, a change beyond uniform rescaling suffices to select normalized affine time and the relative trajectories up to a single orthogonal change. Shape-preserving free films defeat a general extension of that implication. The free law is input. The triangle alone supplies no time unit or total centre motion.

**Next branch.** Which finite ordered observations can force a unique affine fit when the camera drops frames? Start with four versus five samples on the nondegenerate quadratic curve. The continuum proof uses a degree-four obstruction. A separate branch could compare a second free triangle sharing the same unknown clock but with no mutual distances.

## Recording log · UTC

- 2026-12-25 02:39:50 · Read the frozen plan and separated known-time ambiguity from the free-label question. A pure rotating constant-length witness from R367 fails here because its second derivative is nonzero. Replaced that development candidate with a linearly drifting pair of baselines. Split independent and dependent matrix coefficients.
- 2026-12-25 02:42:16 · First replay with `.venv/bin/python -B experiments/R372/check.py` from repository root failed at line 27 on native division versus SymPy Rational comparison. Changed the initial fraction to exact Rational. The retry failed at line 32 on structural equality of expanded and factored matrix coefficients. A second worker observed that failure at 02:42:22. Rewrote both as simplified matrix differences.
- 2026-12-25 02:42:29 · Same command passed. PASS R372 F01-F05: reference, Gram, rejected films, spin, crossing, nonlinear rival. The general shape-dependent uniqueness and signed crossing proofs remain analytical.
