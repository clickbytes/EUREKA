# R573 · Independent review 2

**Scope:** E-530 at plan/input commit `60202b038af80667c6197dc0fd097489c46e8893`, including the signed-transfer and tilted-exposure additions present in the checkout. This review is algebraic and conditional on positive normalized exposures and a fixed nonzero real response `kappa`. It does not validate a physical readout law.

## Findings

**Signed gain and variance.** For every fixed `kappa != 0`,
`T_k[Y]=k log <exp(Y/k)>` is order preserving even when `k<0`: the exponential reverses order and multiplication by the negative outer factor reverses it back. Translation equivariance and the sup-norm 1-Lipschitz bound also hold at either sign. The small-signal expansion is
`T_k[eps f]=eps <f> + eps^2 Var(f)/(2k)+O(eps^3)`; hence the nonzero-variance correction is positive for positive `k`, negative for negative `k`, and its sign is not determined if the sign of `k` is unknown. `k=0` is outside this definition. The check covers the symmetric pair and signed derivative identity; it does not establish a physical interpretation of negative gain or “coherent amplification.” Any amplitude/gain conversion must specify whether it acts before the exponential, after the readout, or as a row-dependent calibration.

**Gate-specific image.** For a uniform symmetric gate of half-width `h`, the affine line image is exactly
`T_k[a+st]=a+s t_c+k log(sinh(sh/k)/(sh/k))` (continuous value at zero). It is not generally the centroid value. Thus the R570 image claim is verified only when each row uses its actual gate and the same specified transfer law. Equal centroids alone do not ensure equal images if widths or transfer parameters differ. The stated finite-aperture correction and zero limit are consistent.

**Affine cancellation and arbitrary signal.** Cancellation applies to the sequence of images of affine input lines under identical translated gates and a common fixed `k`; its common aperture term is a row-independent offset. It does not extend to `a+st+f(t)`. The exact decomposition is
`T_j[a+st+f]-T_j[a+st]=k log <exp(f/k)>_{j,s}`, where the tilted gate is proportional to `exp(st/k) dw_j` and depends on `s`. Therefore subtracting the correct line image leaves a signal-dependent, slope-dependent nonlinear exposure term, not an undrifted arbitrary signal. R573’s two-point edge witness correctly falsifies unrestricted affine removal. A third difference of those residuals need not be invariant to the nuisance slope.

**Exposure and time-origin limitations.** Nonconstant line calibrations or unknown row-specific slopes are not covered by the fixed-common-`k` identities. In particular, row-dependent `k_j` changes both the affine aperture image and the tilted kernel; no cross-row affine invariant follows without a calibration relation or bounded image discrepancy. A free row time origin is equally consequential: replacing `t` by `t-delta_j` changes the line intercept to `a-s delta_j` in row `j`; if each `delta_j` is unrestricted, the row offsets can absorb any finite alternating pattern. The ordered five-gate exclusion therefore requires a shared physical time coordinate or explicit bounds on origin differences, charged into the gate-image/error budget.

The overlapping-support indicator is a valid functional counterexample to inferring ordered row averages from nominal times alone. Its stated rows give contrast zero for `(0,1,0)` and one for `(0,1,2)`. It is not evidence that a specific physical gate has that weighting.

## Verification

Command: `.venv/bin/python -B experiments/R573/check.py`
Result: exit 0; all six printed controls PASS.
Command: `.venv/bin/python -B experiments/R569/check.py`
Result: exit 0; all five printed controls PASS.

These are hand-coded exact identity controls, not independent proofs of the general-order arguments, calibration assumptions, or physical premises.

## Mandatory issues

1. Keep common, fixed, nonzero signed gain adjacent to every multirow transfer claim; unknown sign leaves the variance correction sign unresolved, and unknown or row-varying slopes invalidate the claimed shared affine image unless bounded explicitly.
2. Keep the shared time-origin premise or an explicit row-origin error budget adjacent to R569/R570’s alternating-gate exclusion. A free origin per row removes that exclusion.
3. Do not describe subtraction of the exact affine gate image as recovering an undrifted arbitrary signal. The tilted exposure residual depends on the affine slope and on the signal’s within-gate profile.

No edits were made to controls or run logs; their existing failed attempts remain preserved there.
