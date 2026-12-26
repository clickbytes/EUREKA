# Independent review 2 · R549

**Reviewed input:** correction at `8384d0e` (including `experiments/R549/check.py` and the revised notes/run record). **Replay:** `.venv/bin/python -B experiments/R549/check.py`, Python 3.12.16 / SymPy 1.14.0, exit 0. All six printed controls passed. Scope is the stated conditional row bounds and exact controls; no claim about physical gate realization.

## Checks

- The dimensionless variable is `s=t/T`, and the equation becomes `x_{ss}+2x_s/s+lambda^2 x=0`; the two basis functions are dimensionless and the Wronskian sign is `-1/(lambda*s^2)`. The response columns `(f^2,2fg,g^2)` and lifted coefficients `(X,Z,W)=(u^2,uv,v^2)` have consistent signs and dimensions.
- Substitution at the four phases reproduces the stated R545 matrix, including the positive `W` entries and positive mixed term; its determinant is `-48/pi^6`. The rank-loss example is valid.
- For `q=lambda*s`, the displayed first and second derivatives are correct. On `q>=m_i`, the absolute-value ceilings follow termwise from `|sin|,|cos|<=1` and `|1±cos|<=2`, with the required factors `lambda`, `s`, and `lambda^2`. Splitting the path from `(a_i,1)` to `(a_i,lambda)` and then to `(s,lambda)` justifies the `delta` and `h` contributions for arbitrary normalized nonnegative profiles.
- Centering removes the linear spatial term only at fixed frequency; the stated second-order remainder and separate frequency term are valid. No centering is inferred from support or normalization alone. The closed-support endpoint and `h<a_i`, `delta<1` conditions keep the domain away from zero.

## Mandatory fixes

None found in the corrected mathematical claims. The script now checks the formulas and the symbolic coefficient ceilings, but it does not mechanically prove the integral inequalities or certify a numerical `(h,delta)` invertibility threshold; the notes correctly leave both conditional and avoid claiming such a threshold. If later profiles are expressed in physical `t`, state their density convention and units as the first review requested.

**Disposition:** corrected R549 derivation is internally consistent within its declared hypotheses. Independent scientific acceptance remains open.
