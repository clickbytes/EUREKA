# R367 · Which motion can a triangle report?

[Protocol](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-322. Conditional Euclidean kinematics. Base cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. See [R355](../R355/NOTES.md) for the different problem of relativistic sampling. The present geometry imports a common time slice and a clock.

## F01 · Detector and admissible changes

Three distinguishable points in a plane follow continuously differentiable paths x₀,x₁,x₂ on 0 ≤ t ≤ 1 s. The detector supplies all three simultaneous distances in metres with exact time stamps in seconds. Think of three fiducials on a flat inspection table and a calibrated overhead image reduced to three ranges. The reduction discards the table axes. Signal delay, noise, dynamical laws, ranges to external bodies and the original image lie outside the data. A two-way light time in an accelerating laboratory would require an additional propagation model.

Set a=x₁−x₀, b=x₂−x₀, X=[a b] and dᵢⱼ=‖xᵢ−xⱼ‖. We ask for relative paths in a fixed plane up to **one constant** orthogonal transformation. Translation of all three points at any time drops out. Rotation and reflection of the coordinate axes preserve the ranges since

    ‖Q(xᵢ−xⱼ)‖² = (xᵢ−xⱼ)ᵀ QᵀQ (xᵢ−xⱼ) = dᵢⱼ².

A time-dependent change of axes also preserves these records. It changes the formula for a derivative by an extra term. In an active comparison, keep the same external table and rotate the actual points relative to it. This changes their bearings against the table. The admissible passive changes for comparing the target relative paths are fixed orthogonal axes and arbitrary common origin. Labels travel with the points. The clock calibration stays fixed.

## F02 · Step from distances to shape

Expand d₁₂²=(a−b)·(a−b)=d₀₁²+d₀₂²−2a·b. Form the Gram matrix in m²,

    G = XᵀX = [[d₀₁², h], [h, d₀₂²]],
    h = (d₀₁²+d₀₂²−d₁₂²)/2.

Take d₀₁>0, orient the first axis along a and project b on it. Its other component follows by subtracting the squared projection. A canonical matrix is

    C = [[d₀₁, h/d₀₁], [0, √det(G)/d₀₁]].

For det G>0, CᵀC=G and Q=XC⁻¹ satisfies QᵀQ=C⁻ᵀGC⁻¹=I. Conversely every QC realizes those distances. Thus a single snapshot determines a triangle up to a rigid placement, including the mirror choice. With distances 3, 4 and 5 m for 01, 02 and 12, h=0 and C=diag(3,4) m. As a failed inversion, 1,1,3 m gives h=−7/2 m² and det G=−45/4 m⁴. There is no real triangle. At det G=0 a collinear snapshot still has a representative but C⁻¹ is unavailable. Coincident 0 and 1 require a different nonzero baseline. If all coincide, no direction survives. This proof assumes noncollinearity throughout for trajectory inversion.

## F03 · Time derivatives and the missing component

Differentiate dᵢⱼ² for noncoincident points, with dot denoting the shared seconds calibration.

    ḋᵢⱼ = (xᵢ−xⱼ)·(ẋᵢ−ẋⱼ)/dᵢⱼ,
    Ġ = ẊᵀX + XᵀẊ.

The first line has units m/s. Only the radial relative velocity is read directly. Write the spatial velocity gradient of the two independent baselines as L=ẊX⁻¹ in s⁻¹. Substitution gives Ġ=Xᵀ(Lᵀ+L)X. In axes where X is specified, the symmetric part is X⁻ᵀĠX⁻¹/2. Every other solution differs by a skew matrix ωJ with J=[[0,−1],[1,0]]. Conversely Xᵀ(ωJᵀ+ωJ)X=0. Thus there is exactly one free instantaneous angular rate in the noncollinear planar case. At a collinear instant transverse velocities can be invisible to first order even if they deform the line.

Positive control independent of any bearing. If every distance grows as 1+t/(1 s), then G(t)=(1+t/(1 s))²G(0). Hence L_sym=I/(1 s+t), so a genuine change of scale survives even an arbitrary time-dependent rotation. A common length-unit change rescales G and Ġ equally and cancels in L_sym.

## F04 · Even the entire history misses a rotation

On the same table hold point 0 at the origin. Preparation I keeps C=diag(3,4) m fixed. Preparation II uses X(t)=Rot(ωt)C with ω=1 rad/s. They agree initially. The three recorded distances are identically 3,4,5 m and all their time derivatives agree. No single orthogonal matrix relates a constant trajectory to a rotating one. Speeds relative to point 0 in II are 3 and 4 m/s, both zero in I. A comparison to a fixed table mark detects the rotation. Material forces and angular momentum are outside the observation map. This construction establishes a failure of inversion without a claim about whether rotation is absolute.

More generally for any two full-rank histories X and Y sharing G, Q(t)=Y(t)X(t)⁻¹ is differentiable and orthogonal by F02. Continuity fixes the sign of det Q. Translation plus a possibly varying rotation and a fixed parity choice exhaust the ambiguity. If time-dependent rotations are declared equivalent for the target, the same data do recover the curve of shapes.

## F05 · How much additional information is sufficient?

Measure the directed bearing φ(t) of a relative to an external nonrotating axis and the initial sign σ of det X in the same oriented axes. A continuous bearing can be tracked without choosing numerical multiples of 2π. For a noncollinear triangle the sign cannot change. Then

    X(t)=Rot(φ(t)) diag(1,σ) C(t),
    Ẋ(t)=φ̇(t) J X(t)+Rot(φ(t)) diag(1,σ) Ċ(t).

This restores both baselines and their velocities in the chosen table axes. Relative paths up to constant orthogonal transformations need only the bearing increments in axes with the parity convention tied to the triangle. Without that convention a fixed directed baseline history permits either side for b. A tracked x₀ is separately needed for absolute table positions. At rank loss the side choice after the event can require a new measurement.

**Outgoing branch.** Can a dynamical assumption replace the bearing instrument? Test just three freely coasting points, X(t)=X₀+tV. Their quadratic Gram coefficients give X₀ᵀX₀, X₀ᵀV+VᵀX₀ and VᵀV. Determine all compatible skew parts, including the equal-stretch case. A different branch should remove the imported seconds calibration via [R368](../R368/NOTES.md). Shape data alone imply no preference among inertial laws.

## Recording log · UTC

- 2026-12-25 02:36:20 · Read both frozen questions and the shared journal. Restricted the detector to a simultaneous planar range census. Selected a fixed table as the comparison instrument.
- 2026-12-25 02:37:18 · Completed Gram and velocity inversion. The rotation witness survives all derivatives. Added a collinear first-order control. Ran `.venv/bin/python -B experiments/R367/check.py` from the repository root. PASS R367 F01-F05: Gram, invalid triangle, hidden spin, dilation, parity, rank loss. The proof covers continuously differentiable histories. Higher derivatives in the witness exist because that example is smooth.
