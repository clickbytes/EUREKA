# R564 · Independent first-flow critique

Reviewer: bounded independent review for session 75. Reviewed draft at `9cae43a010b31f0f96e6c6a4ba97a0279eac7d51`; no files other than this review and the R568 review were changed. The only executed study check was `.venv/bin/python -B experiments/R564/check.py` (Python 3.12.16, SymPy 1.14.0), exit 0. It printed six PASS lines. This checks the listed identities, not the monotonicity claims below.

## Mandatory correction: phase need not increase

The displayed phase derivative is correct, as is the upper bound
\[
\theta'\leq \Omega+\tfrac32|H|.
\]
But the assertion in NOTES that “the sign of \(\theta'\) is positive even for either sign of \(H\)” is false. The convex-combination term is positive, while the cross term has either sign and is not bounded below by zero.

Exact counterexample: take constant \(Q=\Omega^2\), \(H=\Omega\), and initial data \(x=z>0\) at the point in question. Then
\[
\theta'=\Omega+\tfrac32 H=\tfrac52\Omega>0
\]
there, but with the equally valid initial direction \(z=-x\),
\[
\theta'=\Omega-\tfrac32 H=-\tfrac12\Omega<0.
\]
For negative large \(H\), choose \(z=x\) to get the same negative value. These are valid nonzero initial states of the regular linear ODE. Thus no unconditional increasing lift follows, including for large \(|H|\). The upper integral budget \(\Delta_I\) only bounds positive advance if monotonicity is independently established; it cannot be used as a monotone phase travel theorem in the stated model.

## Angle budget and gate representatives

The phase locations are correct: zeros are \(\pi/2+k\pi\) and turning points are \(k\pi\). A zero and its neighboring turning point differ by \(\pi/2\); successive zeros or successive turning points differ by \(\pi\). The NOTES phrase “zero and turning point separated by a full phase half-turn” conflates these two budgets. Even if monotonicity were added, a budget below \(\pi\) does not exclude one zero plus one turning point; excluding such a pair needs a \(\pi/2\) threshold. A budget below \(\pi\) is the relevant threshold for excluding two same-type extrema, subject to a monotone lift.

For arbitrary ordered positive gate readings there is no canonical unwrapped phase representative implied by the values. Positive values alone carry no order/phase information: for any finite ordered positive values \(v_i\), the continuous positive piecewise-linear interpolant through \((t_i,v_i)\) realizes them, and its pointwise square-root representative is continuous and positive. This is a direct control against inferring phase winding or alternating extrema from positive readings alone. For actual gate averages, the notes’ convex-box statement is valid, but it does not supply the boxes or a phase/order theorem. A free additive baseline and arbitrary widths further prevent the claimed pattern from being a phase witness without quantitative localization and separation assumptions.

## Disposition

Keep the exact derivative and upper envelope as conditional algebra. Withdraw or repair the positive-lift sentence and every downstream use of monotone phase travel; distinguish the \(\pi/2\) zero-to-turning-point budget from the \(\pi\) same-type budget. The box-separation limitation is appropriate. The study check passed but does not detect the sign error because it tests only upper-bound and pointwise identities.

### Run record

Command: `.venv/bin/python -B experiments/R564/check.py`

Environment: Python 3.12.16; SymPy 1.14.0. Exit code 0. Output:

```text
ENV Python 3.12.16 · SymPy 1.14.0
PASS phase derivative from x'=Omega*z, z'=-Q*x/Omega-3H*z
PASS 0<Q<=Omega^2 convex bound and |xz|/r^2<=1/2
PASS sharp upper equality and opposite-sign tightening
PASS turning point Q/Omega and zero crossing Omega
PASS closed-box equality is not exclusion; strict gap is
PASS normalized nonnegative averaging stays in pointwise convex hull
```

No run failure occurred in this review. The mathematical counterexample above is retained as the review finding, not a checker failure.
