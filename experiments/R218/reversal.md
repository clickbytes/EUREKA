# R218/F02–F03 · Charge reversal and neighboring release gradients

[Plan](PLAN.md) and its source pins. Review input STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, `docs/theory.md` S2–S3, E2 and T3. The starting scalar force is R177/F03 and the composition Hessian is R217/F01–F03. Here the additional minimal electromagnetic interaction is stipulated by the R218 protocol. No charge-preparation or field observation enters the result.

## F02 · Charge-even and charge-odd release responses

Use SI units, x⁰=ct, signature (-,+,+,+), a common future-directed four-velocity u with g(u,u)=−c² and P=I+u⊗u♭/c². Write W=F♯(u), where F=dA and the rest-frame spatial components of W equal the electric field E. This W is in N/C. By F01 the force law is

    A(q,m) = −c² P grad ln m + (q/m) W.

Here log mass derivatives refer to mass divided by a fixed reference mass; the derivatives do not depend on the reference. Both terms have units m/s². For an ideal matched pair with opposite charges ±Q, Q>0 in coulombs, and the same positive mass profile m, evaluate each at the same event, with identical u, external field and metric. Define

    B = (A_+ + A_−)/2 = −c² P grad ln m,
    D = (A_+ − A_−)/2 = (Q/m) W.

The same scalar response survives in each member, while the electromagnetic response changes sign. Both vectors are orthogonal to u. If Q=0, D vanishes and B remains the scalar response. If W=0, D vanishes even for Q>0 and no odd-channel mass inference is available at that event. If grad ln m projects to zero, B=0. The comparison is restricted to matched releases, not later trajectories under unequal forces.

### Unequal profiles produce an exact false scalar signal

For charges ±Q but unequal positive mass profiles m_+,m_−, the formula instead gives

    B = −(c²/2)P grad ln(m_+m_−)
        +(Q/2)(1/m_+−1/m_−) W,
    D = −(c²/2)P grad ln(m_+/m_−)
        +(Q/2)(1/m_++1/m_−) W.

The even electromagnetic leakage depends on instantaneous inverse masses. The odd scalar leakage depends on projected log mass-ratio gradients. Equal masses at a point remove the even electromagnetic leakage there, but do not imply matching gradients; neither does opposite charge. If the masses are everywhere constant, the odd scalar leakage is zero even when they differ, but the even channel still contains an electromagnetic force.

An exact flat rest-frame example uses m_+=1 kg, m_−=2 kg, Q=1 C and a prescribed E=2 N/C along the x-axis. Both true mass gradients vanish. The accelerations are +2 and −1 m/s² along x. Thus B=1/2 m/s², D=3/2 m/s². Interpreting B as a scalar-gradient response would falsely assign ∂_x ln m=−1/(2c²) in consistent SI units.

Even equality of the masses and electromagnetic field at one event does not remove a false curvature signal. On a neighborhood let m_±=m₀ exp(±x/L), L>0 in m and m₀>0 in kg, with E a nonzero constant along x. At x=0 both masses equal m₀. The average log gradient is zero everywhere. Nevertheless

    B_x = [Q E/(2m₀)] [exp(−x/L)−exp(x/L)],
    ∂_x B_x at zero = −Q E/(m₀ L).

That derivative in s⁻² would survive in an apparent even-channel curvature measurement despite the vanishing mean scalar Hessian. These mismatched mass profiles can be realized by taking Λ=m₀ exp(x/L), v=m₀ exp(−x/L), and pure nonnegative composition rows. They deliberately violate the matched-profile premise. Equal mass functions throughout the neighborhood imply the required equality of their gradients and Hessians. The weaker pointwise requirements are these. Equal values remove the field term in B. Reading B as one common log gradient also needs equal first derivatives. Equal values and first derivatives remove the field term in J(B), but J(B) is then only minus c squared times the mean of the two log-mass Hessians. Reading J(B) as the Hessian of one common profile needs equal second-order jets (values, first and second derivatives). When charge magnitudes differ, an even arithmetic mean likewise leaves the sum of the signed charge-to-mass factors. The exact matched-velocity premise also matters: a different velocity changes both P and F♯(u), removing the simple parity argument.

## F03 · Scalar Hessian and electromagnetic odd-channel gradient

For every species i assume the matched profile m_i and fixed known charge magnitude Q_i>0. Compare independent neighboring releases at rest on the same flat-frame spatial slice. Use Cartesian spatial coordinates and define the Jacobian of a vector V by J(V)_{pq}=∂_q V_p. Then

    B_i = −c² grad ln m_i,
    J(B_i) = −c² Hess ln m_i,
    D_i = Q_i E/m_i,
    J(D_i) = (Q_i/m_i) J(E) − D_i⊗grad ln m_i.

Here the outer product is ordered as vector components (rows), derivative direction (columns). Both Jacobians have units s⁻². Even-channel differences therefore reproduce R217 exactly:

    J(B_i−B_j) = −c²(f_i−f_j)[H+(1−f_i−f_j)g g^T],

where f_i=b_i r/(a_i+b_i r), r=v/Λ, g=grad ln r and H=Hess ln r. This invokes the nonnegative, nonzero fixed composition rows of the two-scale mass law. Unknown common scalar contributions to individual B_i cancel in the difference. Three distinct calibrated fractions allow the R217 second-order inverse; if first-order differential acceleration is also measured, two distinct fractions suffice. The even-channel differences and their spatial gradients retain the plan's rest-release interpretation.

The odd field-gradient contribution is independent of the mass-gradient contribution. Even when J(E)=0, D_i can vary because 1/m_i varies. A spatially constant mass with varying field also gives nonconstant D_i. At E=0 the mass-gradient term of J(D_i) is zero, while the field-gradient term may survive. The log-norm gradient given below excludes such points and does not infer a mass ratio gradient from the single zero-field event.

### A second local path to the differential acceleration

At a point and neighborhood with a common nonzero E, each D_i is nonzero and collinear with E (Q_i>0). The norms satisfy

    ln(||D_j||/||D_i||) = ln(Q_j/Q_i) + ln(m_i/m_j).
    grad ln(||D_j||/||D_i||) = grad ln(m_i/m_j).

One may equivalently use the signed aligned vectors and divide by a common nonzero component. The norm formula does not require the field direction to be fixed in space. Write the derivative using the measured vectors and Jacobians as

    G_ij = J(D_j)^T D_j / ||D_j||²
           − J(D_i)^T D_i / ||D_i||²
         = grad ln(m_i/m_j)
         = (f_i−f_j)g.

The units of G_ij are m^−1. The sign follows from the inverse-mass dependence of the odd acceleration. This predicts B_i−B_j = −c² G_ij under the matched conditions. If f_i−f_j is known and nonzero, G_ij reconstructs g. Otherwise the differential mass-ratio gradient is still identified but a common or uncalibrated composition response does not determine the scale-ratio gradient itself.

This identity has a limited gain invariance. If measured odd vectors are multiplied by species-specific positive constants γ_i and an arbitrary common positive spatial readout factor η(x), then

    D_i^obs = γ_i η(x) D_i,
    J(D_i^obs)^T D_i^obs / ||D_i^obs||²
       = grad ln||D_i|| + grad ln η,

and both gain contributions cancel in G_ij. Constant unknown positive charge magnitudes also cancel in the logarithmic derivative. If species-specific gains vary in space, their log-ratio gradient contaminates G_ij. Separate gains on the original + and − acceleration readings need not even produce a purely multiplicative gain on D_i, and the argument does not apply to them. Unknown vector rotation or anisotropic gains require their own calibration. The gain-independent result concerns the odd channel at matched samples, not integrated trajectories or arbitrary acceleration measurements.

If E is zero or one charge vanishes, division by a norm squared is forbidden. If the two fields are different, an additional gradient of their log-norm ratio appears. Collinearity, same-event preparation and a common external field are therefore test premises. A charge-even mismatch can be checked against this odd-channel relation, but agreement at one point cannot certify all preparation assumptions.

The scalar signal is defined relative to the prescribed laboratory metric g. For these test actions, a universal mass profile is equivalent to a constant mass in the metric Omega squared g ([F05](action.md)). The F02 and F03 reading therefore needs g to be the metric of the laboratory clocks and rulers.

## Exact controls

Run `.venv/bin/python experiments/R218/reversal.py` from the repository root. Tests check the formula by symbolic expansion, exact mismatched-constant and mismatched-gradient witnesses, vector Jacobians with genuinely spatially varying field direction and common mass scale, the two-scale log-gradient identity, gain cancellation, and violations of the zero-field and species-dependent-gain conditions. These are exact checks of the stipulated force model and its branches, not field simulations or empirical validation.
