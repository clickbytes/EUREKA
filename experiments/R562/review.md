# Independent review · R562

Reviewed at source commit `cc4ced7d45f2ad618069f33087bc6617c34747a1`, without changing other files. Scope was limited to the R562 local checker and cited nominal R513 rows. No simulations or external sources were used.

## Result

**Mandatory correction: BG2–BG3's slope-matched gain budget is false as stated.** Consequently the displayed `E2` envelope and both illustrative error boxes are not established by this derivation. The local checker passes, but its seven hand-picked rational slope pairs do not cover the claimed sign cases.

Let the positive normalized gains be `B1,B2`, slopes `v1,v2`, and `D=B1 v1+B2 v2`. A candidate at mode `i` with matched slope has gain `B=D/v_i` and residual coefficient L1 norm

`|B_i-B|+B_j = B_j(1+|v_j/v_i|)`.

The notes assert this is at most `N=B1+B2`. Counterexample: `B1=1/10`, `B2=9/10`, `v1=1`, `v2=1/2`. Both slopes and `D=11/20` are positive, and the prescribed largest-slope choice is mode 1. Its fitted gain is `11/20`; residual norm is `|1/10-11/20|+9/10=27/20`, greater than `N=1`. Choosing mode 2 instead gives fitted gain `11/10` and residual norm `11/10`, also greater than N. All gains are nonnegative and both modes active.

The second-derivative calculation itself checks:

`q''=(t*/t)^2[2w² cos(2wt)-4w sin(2wt)/t+6 sin²(wt)/t²]`.

On `[t_-,t_+]`, the stated absolute envelope per unit normalized gain is bounded by `(t*/t_-)²(2+4/(w_- t_-)+6/(w_- t_-)²)`. Taylor's integral remainder contributes `L²/2`. But multiplying this by residual L1 norm requires a valid gain bound. The supplied proof does not give `N`; a universal repair from the present selection argument is `2N`: when same-sign slopes are selected, the ratio is at most one and the norm is at most `2B_j`; when opposing slopes have `|v_j/v_i|>1`, `D`'s sign implies `B_j|v_j|<B_i|v_i|`, so the norm is less than `2B_i`. Thus a conservative envelope is `2 E2`, and the corresponding common-midpoint per-hypothesis box threshold is `E2`, not `E2/2`. This is a safe correction to the argument, not a sharp bound.

## Arithmetic and controls

Command run: `.venv/bin/python -B experiments/R562/check.py` (Python 3.12.16 / SymPy 1.14.0, per plan). Exit status 0; all printed controls passed. It verifies the ODE substitution, cadence witness and branches, a symbolic second derivative, scale-to-zero obstruction, conditional SI conversions, and the displayed numerical caps. It does **not** check the disputed gain inequality: the helper tests only seven slope pairs, and its assertion is not a quantified proof. Its numerical cap assertions check that the computed values lie below rounded-up caps, not that the approximation premise is valid.

Independent nominal conversions agree with R513's cited inputs: `m/hbar` gives `1.12425791e-14 s^-1` and `7.71787864e-14 s^-1`; multiplying by 10 Julian years gives `3.54788815e-6` and `2.43557727e-5`, and the 40-year phases are four times these. R562's `H*=67.4/(977.8e9) yr^-1`, matter-era `t*=2/(3H*)`, and `N=6H*²(0.315)(0.0085)` reproduce the reported raw computed caps `9.5469278076e-22` and `1.52750845396e-20` for spans 10 and 40 years. Their halves are `4.77346390382e-22` and `7.63754226981e-21`, correctly rounded upward in the table. These arithmetic checks do not rescue the invalid gain factor. If only the conservative factor-2 repair above is applied, the table's valid sufficient box thresholds become the full computed caps (about `9.55e-22` and `1.53e-20`), subject to the same explicitly illustrative physical premises.

## Specific fixes

1. Replace or repair the slope-selection proof with a valid gain-norm bound; add the exact counterexample above as a preserved negative control. Do not retain `≤N` for this construction.
2. Update the continuous envelope and midpoint error-box statement consistently. Under the conservative `2N` bound, double `E2` and replace `epsilon >= E2/2` by `epsilon >= E2` when `E2` denotes the currently displayed formula.
3. Re-run the R562 local checker after adding controls that assert the gain inequality across symbolic sign/weight cases or directly test a proved bound. Keep nominal SI calculations labeled conditional as they are.

Until these changes are made, the R562 constructive local-span obstruction and its numerical error boxes should be marked unresolved. No project-wide or component checks were run.
