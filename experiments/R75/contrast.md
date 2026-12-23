# R75/T05 · Finite scale double ratio and channel-gain nuisance

## Pinned source context

R75 is conditional on the two-origin mass model in objectivity S2/S4, pinned `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d`, and the material-time contrast definition in STO `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`docs/material-time.md`). Mass-confusion's pinned `81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f` (`claims/C-0001.md`, `docs/material-time.md`) supplies common-unit invariance and emphasizes that uncalibrated differential gain is indistinguishable from a physical channel offset in its synthetic contrast. These remain source-model claims, not general laws of transition frequencies.

## Exact finite double ratio

For setting j, let positive scales be Λ_j,H_j and `x_j=H_j/Λ_j`. Under the source toy model a transition mass/frequency for clock kind i is proportional to `m_i,j=a_iΛ_j+b_iH_j=Λ_j(a_i+b_i x_j)`, with known nonnegative coefficients and positive masses. A common setting factor g_j multiplies both rates in that setting. The measured double ratio is

`K=(R_A2/R_B2)/(R_A1/R_B1) = [(a_A+b_Ax_2)/(a_B+b_Bx_2)] / [(a_A+b_Ax_1)/(a_B+b_Bx_1)]`.

Both Λ_j and common g_j cancel exactly. Subtracting one gives

`K-1 = (a_B b_A-a_A b_B)(x_2-x_1) / [(a_A+b_Ax_1)(a_B+b_Bx_2)]`.

The sign is fixed by the determinant and setting order. K=1 iff the composition vectors are proportional (`a_A b_B-a_B b_A=0`) or the scale ratio is unchanged (`x_2=x_1`). This is the 2×2 minor/rank statement of S4 in ratio form. Common-scale transformation `(Λ_j,H_j)->(s_jΛ_j,s_jH_j)` changes neither x nor K, matching S1 and the mass-confusion common-unit check.

If x1 and all coefficients are calibrated and the determinant is nonzero, K identifies x2 constructively. First compute `r1=(a_A+b_Ax1)/(a_B+b_Bx1)` and `r2=K r1`. Then the T01 one-ratio inverse is

`x_2=(a_A-r_2 a_B)/(r_2 b_B-b_A)`.

The inverse is valid only if denominator is nonzero, x2 is strictly positive (R205/F03 clarification of the earlier nonnegative example), and both modeled masses are positive; substitution into the original ratio is the sufficiency check. A zero denominator with nonzero numerator is impossible data; if numerator and denominator both vanish, the ratio equation is nonidentifying. If x1 is unknown too, one K supplies one equation for two scale ratios and does not identify both; a second independent setting relation or calibration is required. If the determinant vanishes, K=1 for all x1,x2 and this contrast contains no scale-ratio information.

## Nuisance rank and calibration

Let observed channel rates be `R^obs_ij=g_ij R^model_ij`. The log contrast is

`log K_obs=log K_model + [log g_A2-log g_B2-log g_A1+log g_B1]`.

The common-setting nuisance `g_ij=g_j` has zero projection under contrast weights `(-1,+1,+1,-1)`, so it cancels. Time-independent channel gains `g_ij=g_i` also cancel. But a setting-varying differential gain `d_j=g_Aj/g_Bj` contributes `log(d_2/d_1)` exactly in the same one-dimensional contrast direction as `log K_model`. With one contrast and unrestricted d1,d2, the design has rank one for the physical signal and nuisance together; no estimator can separate them. Independent calibration of `d_2/d_1` (or restrictions/replicates providing additional independent rank) is necessary. A double ratio alone cannot distinguish that gain from a scale change.

This is the finite counterpart of mass-confusion C-0001's calibration warning and STO material-time's statement that shared factors cancel from K. A K different from one is not by itself evidence for a physical scale change. Conversely K=1 can arise from common composition or unchanged x, so its null is also nonidentifying absent calibration/other settings.

## Verification

Run `.venv/bin/python experiments/R75/contrast_check.py`. Exact SymPy identities test cancellation, the determinant formula, T01 inversion, singular/proportional cases and nuisance projection. Rational examples check valid/invalid inversions and common-unit rescaling. No empirical rates are used.
