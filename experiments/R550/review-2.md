# Independent review 2 · R550

**Reviewed input:** correction at `8384d0e`, including the AU3 operator-uncertainty addition. **Replay:** `.venv/bin/python -B experiments/R550/check.py`, Python 3.12.16 / SymPy 1.14.0, exit 0; all five exact checks and the appended AU3 check passed.

## Checks

- For `Y=b 1 +(C_{0,+}+Delta)p+e`, with the nominal inverse rows `L`, the common normalized offset is annihilated by `L`. The inequalities `v<=d+B|p|<=d+B|p_hat|+Bv`, `B=|L|U`, have the correct signs and account for the unknown true coefficient vector rather than silently bounding it by the estimate.
- If `w>0` and `Bw<=q w`, `q<1`, the weighted sup norm gives the displayed enclosure and Neumann inverse. The same condition proves injectivity of the perturbed coefficient map. At or above the certified threshold the argument is inconclusive, as stated.
- The exact R545 weighted inverse row norms, `rho=1/(100*pi^2)` radii, common-bias cancellation, rank margin `5/16`, and duplicate-row singular obstruction are consistent. The direct calculation's `49/1496` common radius is below `1/24`; its looser `1/8` determinant propagation is conservative.
- All quantities are dimensionless under the stated normalized-log convention. The operator perturbation `U` is not supplied by R549 automatically: a specific frequency/support range must be inserted before this is an apparatus-level certificate. The notes state that limitation.

## Mandatory fixes

None found for the revised claims. The result is a sufficient deterministic enclosure, not a sharp joint feasible set or a probability statement. It does not impose a field-amplitude cap, and it correctly retains the nonlinear PSD constraint as a separate feasibility question when the operator certificate fails.

**Disposition:** corrected R550 algebra and feedback inequality are sound under the declared componentwise operator and closed reading budgets. No physical or empirical acceptance follows.
