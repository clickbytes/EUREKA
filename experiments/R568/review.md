# R568 · Independent first-flow critique

Reviewer: bounded independent review for session 75. Reviewed draft at `9cae43a010b31f0f96e6c6a4ba97a0279eac7d51`; no files other than this review and the R564 review were changed. The only executed study check was `.venv/bin/python -B experiments/R568/check.py` (Python 3.12.16, SymPy 1.14.0), exit 0. It printed six PASS lines and the completion line.

## What is established

For four distinct ordered nodes \(x_0<x_1<x_2<x_3\), the barycentric weights have signs \((- ,+,-,+)\), and the identities \(\sum_iw_ix_i^k=0,0,0,1\) for \(k=0,1,2,3\) are correct. Hence the signed third divided difference of \(P=x^3+cx+b\) is exactly 1 for every real \(b,c\). The stated symmetric and evenly spaced norms, \(1/2\) and \(9/16\), are also correct. These facts do not prove global optimality of a four-location design for a minimum adjacent alternating gap.

## Mandatory gap: full-set optimality is not proved

The frozen BM2 objective asks for “the largest possible minimum signed adjacent gap for any four ordered points,” including arbitrary linear term. NOTES replaces that objective with the divided-difference identity and explicitly disclaims node-independent gap bounds and global extremality. That is a scope change, not a proof of the required optimum. Comparing two node sets only establishes a comparison of their amplitude lower bounds, not an optimum over all \(x_0<x_1<x_2<x_3\subset[-2,2]\), \(b\in\mathbb R\), and \(c\in\mathbb R\).

The missing bridge can be made explicit. For an alternating orientation \(y_0-y_1,\ y_2-y_1,\ y_2-y_3\), regrouping the divided-difference contrast yields positive coefficients determined by the nodes (cumulative barycentric weights). One must state which orientation and gap functional is optimized, handle the opposite orientation/sign reversal, and maximize the resulting sharp bound across the entire ordered four-node domain. No such maximization or equality/attainment proof appears. The check proves interpolation identities only; its “no equioscillation asserted” control confirms that the requested optimality claim is absent.

## Other requested challenges

- **Coefficient signs:** the barycentric signs are correct for the declared ordering. The adjacent-gap coefficients and their positivity/normalization are not derived in the draft; they should be shown before using the contrast to bound a minimum gap.
- **Apertures:** the pointwise mean-value bound is correct. Since \(c\) is unrestricted, it is not a uniform aperture perturbation bound. A finite-support four-row result needs a per-row error bound and propagation through the contrast (or a premise bounding \(c\)/the local derivative). The draft acknowledges the obstruction but therefore does not complete a finite-aperture optimality statement.
- **Cubic threshold:** scaling the cubic term as \(d^3\) is correct, but it is not a threshold for detecting a pattern under aperture, drift, or errors. No quantitative contrast-versus-error inequality is derived. A “threshold” claim would require a stated noise/drift model and a sharp minimax gap result.
- **Sign and degeneracy branches:** distinct ordered nodes are covered by interpolation. Coincident-node limits are not covered by the formula, and the requested equal-spacing and sign-reversal branches are not separately adjudicated as optimization cases. The symmetric sample verifies one instance only.

## Disposition

Accept the divided-difference identity and its stated algebraic scope. Mark BM2 global optimality unresolved (and the frozen target unmet) unless the objective is explicitly amended and the whole-domain optimization is proved. Keep aperture calibration conditional; do not promote the two-sample comparison to optimal design or interpret \(d^3\) as a detection threshold.

### Run record

Command: `.venv/bin/python -B experiments/R568/check.py`

Environment: Python 3.12.16; SymPy 1.14.0. Exit code 0. Output:

```text
PASS BM1 normalized cubic; b and c vanish from third derivative
PASS BM2 signed divided difference: constants/linear terms cancel, cubic contrast is 1
PASS BM2 symmetric vs evenly spaced contrast norms: 1/2 9/16
PASS BM2 universal row-amplitude bound; no equioscillation asserted
PASS BM3/BM5 scale: cubic contrast d^3; calibrated support width d/20 -> 1/20
PASS BM4 exact control: symmetric four-reading contrast survives floating baseline and linear drift
R568 complete: 5 frozen targets covered; symbolic controls only
```

No run failure occurred in this review. The unresolved optimization and aperture issues are review findings, not checker failures.
