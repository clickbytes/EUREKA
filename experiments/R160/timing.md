# A and B · Why paired timing errors can cancel to first order

## Signed channels

Work with dimensionless signed velocity β=v/c, r=√(1−β²), measured energy transfer E and signed momentum transfer L=cΔp in J. For one matched trial the R159 model gives

    P(r)=Q−m−j/2+mr+jr²/2,
    L=β[(m+s)/r+j],     E=P(r)+βL.

Here P is the polynomial, not the scaled impulse used in R159. The signed stress change s (J) is the P086 paired longitudinal term. All trials use the same true endpoints. A common momentum zero z in L gives no change to the signed difference L(+β)−L(−β) measured at equal magnitudes. The reversed even average of E−βL cancels that zero even if s differs between trials. A rest trial has L=0 under this model, and gives a direct offset control if the apparatus state is preserved. The scaled impulse L/β is undefined there.

For signed speed readings b₊, b₋ with different magnitudes, a simple mean leaves −z(b₊+b₋)/2. Instead use weights −b₋/(b₊−b₋) and b₊/(b₊−b₋). They remove a shared z exactly for measured opposite signs. The expected polynomial is then the same weighted combination of **two** predicted values. Treating it as a single value at the average r generally loses the quadratic variance. Direction-dependent offsets and unmatched side terms require independent bounds.

## Coupled timing identity

Use b for the measured signed speed ratio, t=√(1−b²), δ=b−β. Form the observed ordinate with that same b. Its exact residual relative to the predicted polynomial at the observed abscissa is

    E−bL−P(t)
      = m[(1−bβ)/r−t] + jδ²/2 − δβs/r
      = δ²[m/{r(1−bβ+rt)} + j/2] − δβs/r.

The second equality follows by multiplying the radical difference by its conjugate. The denominator stays positive at all subluminal speeds. With s=0 the entire linear timing error cancels. Equivalently dP(r(β))/dβ=−L, the Legendre envelope identity. With stress, incomplete impulse accounting or a channel not conjugate to velocity the first-order error can reappear. This cancellation is distinct from differentiating the estimator at fixed raw data. An energy bias e and momentum error l add e−bl to the residual. Offset corrections must use the actual measured b, including its sign.

Let |δ|≤d and both r and t exceed or equal r₀>0. For a flight over known distance D with true duration T and displayed duration T̂, |δ|≤D|T̂−T|/(c T_min²) when both exceed T_min and direction is known. Because 1−bβ≥r₀², a per-row radius is

    η = δE + |b|δL + d²(|m|/r₀³+|j|)/2 + d |β| |s|/r₀.

Independent upper bounds on physical parameters must be supplied, or retain them in a feasibility inequality. A common additive energy zero drops out of all curvature rows. A common momentum zero should be propagated once with signed coefficients. Errors in motion during the flight require an endpoint model.

## Certified example

At measured t=(4/5,3/5,1/2), curvature weights are (100/3,−100,200/3). The sum of magnitudes is 200. With an additional 2/5 the four triple gains are computed by timing.py. Distinct measured nodes are required. The exact R159 transfers for Q=10, m=8, j=2 J are (201/25,154/25,21/4,109/25) J. If every row has error at most η then the absolute j error for the first triple is bounded by 200η. For a fourth point test its residual against the sum of its radius and the radii of the first three multiplied by absolute Lagrange weights. Any violation excludes this error model. For any measured nodes the signed curvature weights are 2 divided by the product of the two differences from each node.

Use independent premises r₀=1/3, |m|≤8 J, |j|≤2 J, d=1/1000, δE=δL=1/10000 J. With zero stress, η≤309/1000000 J and the three-node error is at most 0.0618 J. With |s|≤1 J an extra 0.003 J per ordinate raises that bound to 0.6618 J. Both bounds are conditional and conservative.

For a concrete false signal set Q=10, m=8, j=s=0. Only the middle measured t=3/5 is mistimed, with true r=5/13 and β=12/13. The measured b=4/5 is used in **both** coordinates. The positive residual is 8[(1−48/65)/(5/13)−3/5]=16/25 J, hence the inferred j is −64 J. This deliberately large error shows a false curvature even with the linear term absent. The earlier −16/3 J example in the review perturbed just the node label and applies only if Y was obtained from an independent true speed.
