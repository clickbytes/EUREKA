# R568 · Local cubic four-row contrast

## Scope and exact record

The only record used here is the normalized dimensionless local model
\[
P(x)=x^3+cx+b,\qquad x\in[-2,2],\quad b,c\in\mathbb R.
\]
The constant \(b\) is a floating zero and \(c\) is an unrestricted linear term. No physical law is inferred from this normal form. The five frozen targets are addressed as algebraic controls; the finite-support and calibration statements below are conditional consequences of this stipulated record.

## BM1–BM2 · Four ordered rows and the exact alternation contrast

Take any four distinct ordered locations \(x_0<x_1<x_2<x_3\), and set
\[
w_i=\left(\prod_{j\ne i}(x_i-x_j)\right)^{-1}.
\]
Lagrange interpolation, or the coefficient of \(x^3\) in the interpolant through the four values, gives
\[
\sum_iw_i=0,\qquad \sum_iw_ix_i=0,\qquad \sum_iw_ix_i^2=0,\qquad \sum_iw_ix_i^3=1.
\]
Thus \(\sum_iw_iP(x_i)=1\) for every \(b,c\). The signs of \(w_i\) alternate. Equivalently, writing \(y_i=P(x_i)\), this is a signed third divided difference fixed exactly at one. This is the universal sharp contrast identity: its value cannot be improved or weakened within the stated monic cubic class. It does not assert that the four values equioscillate or that a particular node set optimizes another criterion.

If the alternating signed row differences are bounded in magnitude by \(G\) in a particular application, the identity can be regrouped in those differences; the resulting coefficients depend on the node gaps. Without specifying which gap functional is called an “alternation gap,” no node-independent sharp numerical bound on each adjacent gap is claimed. A safe row-amplitude consequence is
\[
\max_i|P(x_i)|\ge\frac1{\sum_i|w_i|},
\]
by the triangle inequality. This consequence is generally not shown sharp over the restricted two-parameter family \(x^3+cx+b\).

For comparison on \([-2,2]\), nodes \((-2,-1,1,2)\) have weights \((-1/12,1/6,-1/6,1/12)\), so \(\sum|w_i|=1/2\). The evenly spaced nodes \((-2,-2/3,2/3,2)\) have absolute weight sum \(9/16\). The symmetric sample therefore gives the stronger row-amplitude lower bound (2 versus 16/9). This comparison is only between these two samples; it is not a global extremal-node theorem.

## BM3 · Curvature and scale

The exact derivatives are \(P'=3x^2+c\), \(P''=6x\), \(P'''=6\). The four-row contrast removes the arbitrary baseline and linear component without estimating either. Under a centered rescaling \(x=du\), the monic cubic coefficient becomes \(d^3u^3\); hence the normalized third contrast scales as \(d^3\). This is an algebraic scale statement, not an approximation to an unspecified physical signal.

## BM4–BM5 · Calibrated dimensionless readings and width

If a calibrated reading is a normalized nonnegative average of \(P\) over support within \(d/20\) of its nominal \(x\), then its dimensionless support radius is \(1/20\) after scaling by \(d\). For a point \(x_0\) and support displacement \(h\), the exact mean-value bound is
\[
|P(x_0+h)-P(x_0)|\le |h|\sup_{\xi\text{ between }x_0,x_0+h}|3\xi^2+c|.
\]
The same bound holds for the normalized average by positivity and unit total weight. Since \(c\) is unrestricted, there is no uniform numeric calibration-error bound over all records: the right side depends on \(c\) and the location. The four-row identity applies directly to point readings; for finite-width readings, it needs an explicit exposure correction or a bound on these per-reading deviations. A common fixed gain multiplies the contrast; independent drift is not canceled by this identity unless it lies in the removed affine subspace in \(x\).

## Disposition

All five frozen targets received exact algebraic treatment or an explicit limitation. The executable verifies interpolation identities, two sample weight norms, scaling and cancellation. No equioscillation theorem, physical calibration, data fit, novelty or experimental claim is made. Failed hand-coded controls are retained in `RUN-001.md`.
