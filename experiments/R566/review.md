# Independent review · R566

Reviewed as the proposed additional record `a62e8aa` against corrected R562 at EUREKA `6507683`. Scope: R566 plan, notes, checker and output. The R562 signed gain counterexample was considered. Only the two requested exact check commands were run. No simulations or external research.

## Finding

The one-turn direction coverage is valid under the stated continuous-band conditions. With `n=ceil(s_-/π)`, `[nπ,(n+1)π]` lies in the band when its width is at least `2π`; the phase vector completes a turn and the correction from the exact vector to v is continuous, has positive dot product, and vanishes at both node endpoints. Thus every ray is attained. The stated norm estimate is conservative: `γ=(2π+2)/s_-+1/s_-² < 1/300` for `s_-≥3000`; the selected-turn norm is at least `1-γ`, while the global upper norm is bounded by `1+2/s_-+1/s_-²`. The fit coefficient consequently satisfies the displayed strict `B_*<1.004N` bound.

The mandatory limitation is the strength budget. This proves overlap only when the rival may use up to `1.004N`, or when the true total is separately restricted to at most `N/1.004` under a shared hard cap. It does not prove overlap under a strict competitor budget `B_*≤N` for every allowed true mixture. In that regime the derivative ray may match direction only at a norm too small to supply the required vector. State the conclusion as conditional on the relaxed budget or add a strict-budget obstruction/proof before asserting strict-budget coverage. This is the key requested revision.

At `U=0` or `N=0`, the zero-field/constant branch matches exactly. At nonzero U, the selection has positive fitted gain and never divides by a reading, field value or derivative component. The branch at a phase node is covered: v is `(0,1)` there. The cited fixed-frequency node versus half-node example is a valid obstruction when the competitor frequency is fixed; it does not contradict the continuous-band turn result. The lower-frequency premise is essential; as `ω_-` tends to zero the displayed derivative scaling and lower-norm argument do not give a uniform band result. The common proper-time origin, fixed calibration, regular square readout and continuous allowed mass interval are substantive conditional premises.

## Dimensions, derivatives and endpoints

For dimensionless y, `B_i,N` have units `time⁻²`, `f` has units `time²`, and the defined vector v is dimensionless. Both transformed coordinates (`2ω_- f'` and `f''+4f'/t_*`) are dimensionless, and the linear map from the measured first and second derivatives is invertible for positive `ω_-` and `t_*`. The displayed third derivative has units `time⁻¹`; multiplying by `N L³` makes `E3` dimensionless. Taylor's integral factor `1/6` and the total residual coefficient bound `N+B_*<2.004N` are consistent.

Using the exact rational endpoint inputs, the checker yields distance caps `1.552544924898559e-26` (full 10 Julian years) and `9.936287550173728e-25` (full 40 Julian years). Half-cap values are `7.762724624492794e-27` and `4.968143775086864e-25`, correctly rounded upward to the notes' sufficient per-side values `7.8e-27` and `5.0e-25`. These remain conditional bounds, with no empirical precision claim. The illustrative phase and band-width premises in the notes exceed the required `3000` and `2π` thresholds as the checker confirms.

## Exact reproduction

Command: `.venv/bin/python -B experiments/R566/check.py`
Environment: Python 3.12.16; SymPy 1.14.0, as recorded by the plan.
Exit: 0. Six PASS lines: derivative pair; full-turn/norm and 1.004 ceiling; exact third derivative and remainder factor; both conditional endpoints; fixed-mass and zero-branch obstructions. No checker source was changed.
