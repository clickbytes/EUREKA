# E-041 · Detector scan stability and angular resolution

For calibrated ideal absorber response $K(\beta)=\int(\mu-\beta)|\mu-\beta|\,dw$, fixed normalized mass, zero flux and stress $s=1/3$ do not stabilize the energy in the fixed band $[0,1]$. A common endpoint mixture makes the first two moments exactly constant as a cluster of opposing beams shrinks. The band contrast tends to $1/3$ while the whole scan discrepancy tends to zero quadratically. At any positive uniform error, even adaptive sensors share a worst-case absolute band-mass error of at least $1/6$ in the limit.

For smooth acceptance $A\in C^3[-1,1]$, matching the first two moments instead gives $\Delta_A=\frac14\int A'''K_{P-Q}$. This includes endpoint atoms. Hence $|\Delta_A|\le\|A'''\|_1\|K_{P-Q}\|_\infty/4$. Finite midpoint cell weights yield a certified error at most $(2h+\epsilon/4)\|A'''\|_1$ for noisy difference scans. Exact universal finite-probe identification holds for the span of moment polynomials and the sampled kernels, the globally C1 piecewise-quadratic splines with those knots.

These conclusions are conditional on the absorber model. The spline representation is established mathematics. Literature query on 2026-12-21: "truncated power basis quadratic spline C1 representation spline de Boor". Search surfaced [Berkeley B-spline notes](https://www.stat.berkeley.edu/~ryantibs/statlearn-s24/lectures/bsplines.pdf) and [SAS truncated power basis](https://support.sas.com/documentation/cdl/en/statug/68162/HTML/default/statug_introcom_sect022.htm). Search excerpts inspected, full literature priority awaits review.

[P054](../papers/P054/paper.pdf) · [R102 protocol](../experiments/R102/PLAN.md) · [Run record](../experiments/R102/RUN-001.md). Reproduce with `python experiments/R102/check.py`.
