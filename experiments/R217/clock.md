# R217/F04–F05 · Local clock curvature and composition calibration

## Sources and scope

Frozen protocol cf6864148e13ad9b7e909998f624f950d072827f; base 987dd05b4b823e9975eeaefc20c3f0b4e9d692c8. STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4, `docs/theory.md` S1–S3 and `proofs/scale.py` S1–S4. R175/F03 already identifies a first-derivative relation under mass-proportional rates. R177 concerns the effective metric. This note extends the log-ratio comparison to second derivatives and investigates finite-point and composition-calibration ambiguities. All results are conditional on the specified mass, action and rate models. The rates below are instantaneous and co-located.

## F04 · Clock curvature and finite-point identification

Let both scales be strictly positive masses in kg, set z=v/Λ and δ=ln z, and write q_i(z)=a_i+b_i z. Every coefficient row (a_i,b_i) is nonnegative, nonzero and dimensionless. Assume the instantaneous rate R_i=κ_i m_i with fixed κ_i>0 in Hz/kg and m_i=Λ q_i(z). A common positive factor multiplying the compared rates at each event cancels. Relative gains κ_i/κ_j can be unknown. Define ℓ_ij=ln(R_i/R_j), f_i=b_i z/q_i(z), g=grad δ and H=Hess δ on a common spatial slice of the flat laboratory. The same derivatives apply with known or unknown spatially constant species gains.

d f_i/dδ=f_i(1−f_i). Consequently

    grad ℓ_ij=(f_i−f_j)g
    Hess ℓ_ij=(f_i−f_j)[H+(1−f_i−f_j)g g^T].

The Hessian has units m^−2; its negative times c² is in s^−2. From F02 the rest-release acceleration-gradient contrast is −c² Hess ℓ_ij. This gives a local clock/force comparison even when constant relative clock gains are unknown. The sign of the nonlinear term changes when f_i+f_j crosses one. At f_i+f_j=1 that term disappears. Identical fractions yield zero gradient and Hessian. If δ is constant in a neighborhood, g=0 and H=0. At an isolated stationary point g=0 alone leaves H arbitrary. Fields may vary with time; these are spatial derivatives at fixed coordinate time in the prescribed rest laboratory. Species-specific gain drift in space adds the Hessian of its log ratio. A time-varying gain that is spatially constant at the observation time leaves the spatial Hessian unchanged but invalidates the two-event formula unless the relative gain agrees at both events. Integrated counts or unmatched time windows require additional assumptions (R215).

### One calibrated pair at one event

If κ_i/κ_j is calibrated, define r=(R_i/R_j)/(κ_i/κ_j). Then r=q_i(z)/q_j(z), and

    z=(a_i−r a_j)/(r b_j−b_i).

For nonproportional rows the determinant b_i a_j−a_i b_j is nonzero. The function r(z) is strictly monotone, its derivative being that determinant divided by q_j(z)^2. Its range is the open interval between the limiting values at zero and infinity, with extended endpoints when a_j=0 or b_j=0. Finite positive z cannot attain either endpoint. At proportional rows there is only one possible ratio for every z and the inverse is undefined. The expression is valid only for finite strictly positive reconstructed z and nonzero denominator. A ratio with an uncalibrated constant gain cannot fix z at one event. Multiplying both scales by an arbitrary positive common field preserves all ratios; absolute scale requires additional data.

### Three calibrated composition rows and unknown constant clock gains at two events

This provides a finite-point comparison distinct from direct absolute-rate inversion. Take known pairwise nonproportional rows i,j,k. Each rate has an unknown constant species factor and arbitrary common event factor. At distinct events P,Q, define z_P,z_Q and the observable positive quantities

    D_s = [R_s(Q)/R_j(Q)]/[R_s(P)/R_j(P)],   s=i,k
    d_s = b_s a_j−a_s b_j.

An expansion gives

    D_s−1 = d_s (z_Q−z_P)/(q_s(z_P) q_j(z_Q)).

Thus if D_i=1, nonproportionality and positivity imply z_Q=z_P and D_k=1; the common value is unidentified. If both D_i,D_k differ from one, put

    R = (d_k/d_i) (D_i−1)/(D_k−1) = q_k(z_P)/q_i(z_P)
    z_P = (a_k−R a_i)/(R b_i−b_k).

Then r_Q=D_i q_i(z_P)/q_j(z_P), and the calibrated-pair inverse with r=r_Q gives z_Q. Require all denominators nonzero, both reconstructed z positive and finite, and both observed double ratios reproduced. If only one D equals one the model fails. This supplies endpoint consistency, not a reconstruction of the field between endpoints. A pair alone with unknown gains has an admissible interval of candidate values z_P when the original point lies strictly inside the positive domain; the same D fixes z_Q conditionally by continuity of the inverse. The stationary branch loses even the difference information with proportional rows.

Exact witness: rows i=(1,1), j=(1,0), k=(1,2), z_P=1, z_Q=2. Then d_i=1, d_k=2, D_i=3/2, D_k=5/3. R=3/2. The inversion gives z_P=1 and r_Q=3, hence z_Q=2, regardless of constant species gains and positive common scale at each endpoint. Tests also cover pure response rows, signed determinants, reversal of endpoints and proportional-row obstruction.

## F05 · A composition-calibration ambiguity that changes gradients

An exact linear transformation of the two mass scales and the coefficient rows preserves each mass function on the domain of positivity. Put X=(Λ,v)^T. For any constant invertible 2×2 matrix B, replace X by X'=BX and row C_i=(a_i,b_i) by C_i'=C_i B^−1. Then C_i'X'=C_i X pointwise, provided the new scales stay positive and every transformed row is nonnegative and nonzero.

A family that applies even to pure nonnegative response rows on a bounded positive-ratio neighborhood is

    Λ'=Λ−ε v,     v'=v,
    a_i'=a_i,      b_i'=b_i+ε a_i,

where ε>0 is dimensionless and εz<1 throughout the neighborhood. All transformed rows satisfy the required nonnegative cone. The transformed log ratio and its derivatives are

    z'=z/(1−ε z),     δ'=δ−ln(1−εz)
    grad δ'=g/(1−ε z)
    Hess δ'=H/(1−ε z)+ε z g g^T/(1−ε z)^2.

For matching fields the mass fractions also transform: f_i'=f_i+ε z(1−f_i). Hence (f_i'−f_j')=(1−ε z)(f_i−f_j). The first and second derivatives of every log mass ratio agree directly because every mass function agrees. Substitution of the transformed Hessian, fraction and gradient confirms the F04 second-derivative identity explicitly. The point actions, accelerations and mass-proportional clock rates all remain identical. Even if absolute masses were independently known, unknown response coefficients would allow these alternative scale profiles.

For an exact spatial witness take Λ=1 kg, v=exp(x/L) kg, L>0 fixed in m, ε=1/2, and restrict to x<L ln 2. At x=0, δ=0, g=1/L, H=0. In the alternate parameterization δ'=ln 2, g'=2/L and H'=2/L². Each of the same three row masses in F04 is unchanged at every point. Thus force and clock curvature comparisons cannot recover a unique grad δ or Hess δ while the composition coefficients remain free. The local restriction is necessary for this specific transformation, and one must reject the singular boundary εz=1 and all negative scales. Even an unbounded z domain always admits independent positive constant rescalings of the two scales with inverse column rescalings, shifting δ by a constant and preserving its derivatives.

Two known, linearly independent coefficient rows held numerically fixed and calibrated require C B^−1=C for the full-rank 2×2 submatrix C, hence B=I. One known row alone need not remove the remaining freedom. Separate physical definitions of the strong and Higgs scales, or a decisive coupling law or measurement that fixes them, may impose extra constraints; no such law enters this proof. This ambiguity belongs to the free two-scale response model and does not establish a redundancy of an upstream field theory.

## Reproduction

Run `.venv/bin/python experiments/R217/clock.py` from the repository root. Tests use exact SymPy identities and rational witnesses. They check algebra and reject specified degenerate cases. No simulations, observations or new physical claim are included.
