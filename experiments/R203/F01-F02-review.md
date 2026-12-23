# R203 · Independent review of E-001 and E-002

## F01 · Conditional pass

Checked [the new proof](F01.md) against [P001](../../papers/P001/final-equations.tex) and [its assumptions](../../papers/P001/registry.json). At fixed internal state the slope of $v(p)$ at rest is $1/m$. For $H=Uf(pc/U)$ this gives $U=mc^2 f''(0)$. Holding $m$ fixed in the variable-curvature family cancels the scale parameter in $H-U$, leaving an undetermined constant. For the two normalized laws one can expand their slopes directly. The difference $\tanh z-z/\sqrt{1+z^2}=z^3/6-29z^5/120+O(z^7)$ integrates to the reported $z^4/24-29z^6/720+O(z^8)$. At fixed speed the comparison would change. Indeed $K_L/(mc^2)=-\ln(1-v^2/c^2)/2$ and $K_R/(mc^2)=\gamma-1$, so the fourth-order difference in $v/c$ is negative. The fixed-momentum qualification matters.

Under A06, strict positivity of $f''$ licenses the division that yields the root. The counterexample does not meet that additional norm. The two-pulse energy difference in C has second derivative $L/c^2$ at zero speed. A common shift of both material Hamiltonians cancels exactly, including for boosted balances, since this arm imposes no absolute four-vector rule on those shifted energies. D fixes the rest normalization by its own premise. The A/B freedom in signed mass difference requires independent positive masses and excludes the upper endpoint $m_i$. No empirical selection or unique interaction follows.

## F02 · Conditional pass

Checked [the new proof](F02.md) against [P016](../../papers/P016/paper.tex) and [P069 revision 2](../../papers/P069/paper.tex). Constancy of the target on every nonempty fibre defines the factor on the record image. Requiring values off that image would be an extra problem. For a nonempty bounded real feasible target set of diameter $d$, two targets arbitrarily close to realizing $d$ force worst absolute error at least $d/2$ by the triangle inequality. The midpoint attains that risk even when the feasible set is open or disconnected, provided real estimates are unrestricted. A singleton has zero risk and an empty set is rejected.

For two bins with fixed sum, maximizing their square sum pushes one bin to 0 or 1. This gives the two increasing upper branches, meeting at $r=1/2$. Convexity of the noisy feasible region and continuity give the whole target interval. A global worst-case risk equal to half the modulus at twice the tolerance further needs compatible observation balls. The restricted two-record example correctly exhibits the strict gap if the midpoint is unavailable.

Replayed both exact controls at 1513c97 with the R203 working files. Both passed.

~~~sh
.venv/bin/python -B experiments/R203/F01.py
.venv/bin/python -B experiments/R203/F02.py
~~~
