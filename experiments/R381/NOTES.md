# R381 · How much timing information survives frame loss?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-336. Inputs [R372](../R372/NOTES.md) and its [four-frame development argument](../R372/review.md), [R367](../R367/NOTES.md), [R368](../R368/NOTES.md). Base 06e5d53. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. The four-frame approach was known when the protocol was written. Conditional result in ideal free kinematics.

**Answer.** Four ordered frames are sufficient and sometimes necessary when the Gram **changes** span two dimensions. When those changes span one dimension, a missed collinearity can defeat every finite count, even for changing shapes. Three suffice for a triangle known to retain nonzero area throughout. Three photographs of nonzero area alone do not ensure that premise. If every recorded matrix is proportional to the same shape, a total coincidence can select a clock, but arbitrarily many positive samples generally leave it open. All statements presume existence of a free realization.

## F01 · Detector, calibration and target

Label three test markers 0,1,2 coasting with fixed velocities in a Euclidean plane. A calibrated camera supplies all three simultaneous distances in metres for each of N≥2 strictly ordered snapshots. The marks persist across coincidences. Each frame has negligible exposure. No bearing, external velocity, orientation sign, exposure cadence, elapsed duration or bound on speeds is supplied. The physical input is that the marker positions are affine in one common parameter, as in [R372](../R372/NOTES.md). This is a free-motion premise. Merely changing the frame labels cannot enforce it.

Normalize the first and last times to 0 and 1, respectively. Unknown interior times are dimensionless fractions 0<t₁<…<t_{N−2}<1 of the unknown span. Leaving the endpoints unnormalized would permit a common positive affine change. No inference of seconds is claimed. With xᵢ in metres put X=[x₁−x₀, x₂−x₀]. It is affine, X(t)=X₀+tV. A common affine translation drops out. One orthogonal change of axes acts on the entire history. Labels are fixed. In particular swapping the positions of two uniquely marked points is a different preparation.

At every frame expand the squared length of the difference of baselines. This yields the symmetric Gram matrix, with entries in m²,

    G₁₁=r₀₁²,  G₂₂=r₀₂²,  G₁₂=(r₀₁²+r₀₂²−r₁₂²)/2.
    G(t)=X(t)ᵀX(t)=G₀+tB+t²C,
    B=X₀ᵀV+VᵀX₀,   C=VᵀV.

Negative ranges or a nonpositive-semidefinite Gram matrix fail the snapshot test. Zero determinant permits collinearity. The Gram equation uses no inverse, including for total coincidence. For proposed times recover B,C from the endpoints and one interior frame r using B+C=G_end−G₀ and rB+r²C=G_r−G₀. The determinant r(r−1) is nonzero. Verify every frame, then verify realizability. If X₀ is invertible use [R372 F03](../R372/NOTES.md) on X₀⁻ᵀGX₀⁻¹. Otherwise rebase at any nonsingular recorded matrix and shift t by that frame's label. On the noncollinear branch this checks both the inferred spin square and the full tensor. F05 treats permanent singularity.

## F02 · Why four are enough for independent coefficients

The linear span of G_i−G₀ over at least three ordered samples equals span{B,C} since even one interior frame and the last frame invert the coefficients. Test this span by the measured entries. Assume dimension two. Suppose the same film admits assignments t and u, each normalized at the endpoints. Select linear functionals on the displacement span which extract the B and C coefficients separately. The second realization is quadratic in u. On the measured samples this gives

    t=A u+D u²,       t²=E u+F u²,       A+D=1.

Here A,D,E,F are dimensionless constants. These equations hold at the samples only. Replacing the film by a continuum at this stage would lose the finite-data question.

Take four frames at u=0,a,b,1 with 0<a<b<1. If D≠0 the polynomial (Au+Du²)²−Eu−Fu² has four distinct roots and leading coefficient D². It equals D²u(u−a)(u−b)(u−1). Comparing the cubic terms gives 2A=−D(1+a+b). Put s=1+a+b. The endpoint condition is D(2−s)=2. At s=2 this is impossible. Otherwise

    t(u)=u(s−2u)/(s−2),
    t(a)=a(1−a+b)/(s−2),
    1−t(b)=(1−b)(a−b−1)/(s−2).

The last two quantities have opposite signs for every allowed a,b. Both must be positive in an ordered assignment. Therefore D=0 and t=u at all recorded events. This is the order obstruction developed in the parent review. Five distinct labels would instead rule out the quartic just by root count. For N>4 the same four-frame argument can use any two interior samples since endpoints and coefficients are shared.

To recover the times from readings, take two independent displacements as a basis. Seek a linear functional ℓ on those coordinates with ℓ(G_end−G₀)=1 and a second linear functional equal to [ℓ(G_i−G₀)]² on all frames. Reject every candidate whose ℓ values fail strict order. This amounts to solving linear conditions on the second functional and quadratic equations on the remaining first-functional coefficient. Existence is guaranteed for a free data set in this branch. The proof gives a single ordered time vector. In F01, the recovered Gram coefficients then determine the path up to constant axes by R372 if an invertible frame exists and shape varies.

## F03 · The one-dimensional displacement span

A line of **changes** need not mean a single shape. Suppose G_i−G₀ span one dimension but the G_i themselves span two. First take an invertible frame. Align there, use it for the origin of a shifted affine variable y=t−t_ref, and normalize the Gram data by the aligned X_ref. The normalized matrix H=I+2Sy+Cy² has dependent coefficients. Its line through I contains a nonscalar matrix. The same holds for any other free history through these records, because the two independent sample equations fix the displacement span.

As in [R372 F05](../R372/NOTES.md), write L=S+ωJ with J a quarter-turn. C=S²+ω(SJ−JS)+ω²I. In eigenaxes of S the off-diagonal part of C is ω times the eigenvalue difference. Scalar S would give scalar C. Nonscalar S and C proportional to S force ω=0. Thus S²=kS with k≠0 and distinct eigenvalues 0,k. Let P be the rank-one projector onto the image of any nonzero H−I. Hence

    H=I−P+z²P,    z=1+ky,    q=tr(PH)=z².

At a finite sample with q>0 the sign of z can be hidden. A sign change can occur in an unsampled gap. The following criterion requires only the sample order. Read the nonnegative square roots l_i=√q_i. Choose signs so that the resulting z_i are strictly monotone, fixing the sign at the reference to be positive. Allowing a common reversal of signs would have no effect on t_i=(z_i−z_first)/(z_last−z_first). Every such choice realizes a free film by X_i=(I−P+z_i P)X_ref. Conversely any realization is of this form. If a zero is observed, z must change sign there when interior. The ordered signed sequence is unique up to reversal. With all q positive and N≥3 an admissible sequence strictly decreases then strictly increases, allowing either segment to be empty and allowing a bottom tie of length two. For a unique lowest l, either sign at that lowest sample gives an increasing signed sequence after putting negatives on the earlier branch and positives on the later branch. For two equal adjacent minima they must have opposite signs, giving a unique cut. Distinct signed sequences here give distinct normalized times since they agree at two or more other indices. This gives a finite inversion without pretending that an unobserved zero has been located by continuity.

## F04 · Three ordered photographs can mislead

Use a noncollinear reference X₀=[[1,2],[1,3]] m. Compare

    X(t)=diag(1−t/2,1−3t) X₀,
    Y(u)=diag(1−3u/2,1−3u) X₀.

Both are affine in their own normalized times. At zero they coincide. At their middle exposures t=1/2 and u=1/6 the diagonal factors are (3/4,−1/2) and (3/4,1/2). At the end they are (1/2,−2) and (−1/2,−2). Squaring these factors gives exactly the same ordered Gram data. Every sampled frame has nonzero area. Every marker remains distinct even at an unrecorded singularity because the rows of X₀ each have two distinct nonzero entries and the two factors never vanish together. In the first history det X changes sign once. The second has two sign changes. The coefficient pair in the first normalized history is B=diag(−1,−6), C=diag(1/4,9), linearly independent. Removing the middle frame retains endpoint agreement but cannot identify which path was used. This is a physical ambiguity in the inverse, since no affine change matching the ordered endpoints sends 1/2 to 1/6. Combined with F02 it proves a sharp worst-case four-frame guarantee for independent coefficients. **The dependent branch must be checked separately** because its gap ambiguity can survive four exposures.

A second witness keeps the same parity change in both histories. For X₀=I m choose endpoint maps

    U(c) = [[2c, s/2], [2s, −c/2]],   s=√(1−c²).
    X(t)=[(1−t)I+tU(9/16)]X₀,   Y(u)=[(1−u)I+uU(−9/16)]X₀.

Both have endpoint Gram diag(4,1/4), each reverses parity, and both are full rank at the sampled middle exposures t=1/3 and u=2/3. Their normalized intermediate Grams coincide by direct multiplication. Knowing only that a crossing happened may still be too little.

## F05 · When crossings are excluded or unavoidable

**No hidden parity reversal.** Suppose three frames have noncollinear first and last triangles and an independent physical premise ensures the endpoint map U=X_end X₀⁻¹ has positive determinant. This includes every history remaining noncollinear. In orthogonal axes diagonalizing H_end=UᵀU=diag(a²,b²), a,b>0, write U=Rot(φ)diag(a,b). Because X=[(1−t)I+tU]X₀,

    H₁₁/a−H₂₂/b = (1/a−1/b)(1−t)²+(a−b)t².

The difference cancels the shared cosine term. For a≠b its derivative is 2(a−b)[(1−t)/(ab)+t], which never vanishes in [0,1]. It fixes every intermediate time. If a=b the whole film is scalar under this parity premise. A pair of endpoint frames alone fixes no angular choice. For example interpolate from I to diag(2,3) or to a quarter-turn times diag(2,3). Both determinants stay strictly positive since the latter path has determinant (1−t)²+6t². These trajectories have the same endpoints in Gram space and different interior motion. With endpoints normalized there is no interior time coordinate to estimate from just two images.

**First failed shortcut.** The R372 continuous rank-one proof uses a signed root reversing at a zero. Applying that rule directly to a sparse record silently assumes every crossing was observed. For any finite N≥3 take the labelled end factors l_i=1+i/(N−1), i=0,…,N−1, and H_i=diag(l_i²,1). The free paths diag(1+t,1) and diag(1−3u,1) give those frames at t_i=i/(N−1), u₀=0, u_i=(1+l_i)/3 for i>0. The latter passes through rank loss at u=1/3 between exposures. All frames preserve shape information beyond a scalar factor. **There is no uniform finite threshold for all changing triangles if hidden rank loss is allowed.** In this witness the missing premise is whether a zero occurred in the first gap.

**Permanently collinear alternatives.** If all of at least three frames are singular, det X(t) is a polynomial of degree at most two with three distinct roots. It vanishes identically. For a nonzero initial X₀=nrᵀ and final X₁=msᵀ of rank one, the determinant of their affine interpolation is t(1−t)det[n m]det[r s]. If r,s are independent, n and m must be parallel. Then X(t)=n[(1−t)r+ts′]ᵀ after absorbing the common direction scale in s′ and taking unit n. A functional d with d·r=0 and d·s′≠0 gives dᵀG(t)d=t²(d·s′)². Thus t=√[(dᵀG_i d)/(dᵀG_end d)] even for a sparse record. For instance use r=(1,3) m and s′=(1,4) m with d=(3,−1) dimensionless. A known Gram at an interior time fixes the sign of s′ relative to r by the cross term. If r and s are proportional, every G is proportional to one matrix. An identically zero endpoint matrix puts the data in the scalar class too.

**Scalar and zero branches.** If all observed G_i are proportional and there are at least three frames, the polynomial on any candidate clock lies on that same matrix line by interpolation. Select any nonzero frame and write G(t)=q(t)G_ref. A squared baseline gives q(t) as a squared norm of an affine vector divided by its fixed reference norm. Thus q≥0 on the entire real line. A sampled zero at t_z forces all relative baselines to vanish there, so G(t)=(t−t_z)²VᵀV. For an interior zero read signed square roots with opposite signs on either side. For an endpoint zero use the positive square root from that end. This determines all normalized times unless the film vanishes identically. A zero film forces zero relative motion while every time assignment survives.

If q_i>0 at all frames, rescale to q(0)=1 and let q(1)=e>0. Every quadratic with these endpoint values reads

    q_K(t)=(1−t)+et−K t(1−t).

Nonnegativity on the entire real line is precisely (√e−1)²≤K≤(√e+1)². Indeed writing s=(e−1−K)/2 gives q=1+2st+Kt², requiring s²≤K, including the constant case. Every such polynomial is realizable by X(t)=[(1+st)I+√(K−s²)tJ] X₀, including rank-one starts. For a nonconstant positive sample set pick a compatible K. If K is below the upper end, increase it slightly. At every old interior mark q decreases strictly, so each level q_i is crossed slightly earlier on the descending side or slightly later on the ascending side, with two nearby choices for an interior minimum. One can retain order since finitely many distinct old times have positive gaps. If K is the upper end, its vertex has q=0 and every interior sample is away from it. Reducing K slightly preserves each simple root locally. Changing K changes the value at every interior mark, hence changes every admissible old interior time. If all q_i are equal the quadratic is constant by three distinct readings. Every time label again fits.

**Open edge.** For the twofold finite ambiguity of the nonscalar dependent branch, which extra signed area measurement resolves the gap using the fewest tagged events? Can one bound the inferred time errors near equality of the two stretch factors?

## UTC record

- 2026-12-25 02:46:11 · Started from the parent quartic obstruction. Found an exact three-frame pair by reflecting one signed stretch, checked endpoint orientation separately, and rejected the initial shortcut of silently interpolating the parity of missing frames. A continuous crossing in R372 can lie entirely inside a gap.
- 2026-12-25 02:48:12 · Ran `.venv/bin/python -B experiments/R381/check.py` from repository root. PASS R381 F01-F05: order, two three-frame rivals, hidden crossing, parity, collinearity, scalar bounds. Corrected the working summary to limit the four-frame guarantee to independent *changes*. The order, continuity and exceptional-case arguments are independent of the sample checks.
