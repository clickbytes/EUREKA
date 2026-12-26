# R570 · Independent review

**Scope:** independent audit of E-527 at EUREKA `0bf0967c255144825154c66bb80f30f0e9f43bcb` and its use of R569 as the connected one-field exclusion theorem. The result is a conditional existence construction; the chosen dynamics, sensitivities, calibration, phase, and error scale are assumptions, not measured facts.

## Five-gate shape and arithmetic

The phase identities are consistent: at `ωt_c=nπ`, the first sine-square is `(1−cos x)/2`; with `λ=2+1/(2n)`, the second is `(1+cos(λx))/2`. Both `sin(μωt)/t` fields solve `u''+2u'/t+(μω)²u=0` and are regular at the stipulated finite origin. The positive response is their sum with no cross term.

For the specified `b` and `C`, the constant, linear, quadratic, and quartic terms cancel as claimed after lifting the affine reference by `(1+βx)²`. The residual quartic is `C d⁴(v⁴−4v²+2)`. On the five supports `v∈[-2.05,-1.95]`, `[-1.4642,-1.3642]`, `[-.05,.05]`, `[1.3642,1.4642]`, `[1.95,2.05]`, its sign is `+−+−+`; the stated conservative lower magnitude `6/5` is valid. The cubic, denominator, tangent-log curvature, and sixth-order Taylor costs are bounded by the expressions in BO3–BO4. The checker’s rational expression is greater than `1/20`; after the fractional-log correction the margin remains greater than `1/25`. The script’s coefficient interval checks cover the whole declared box, rather than only the nominal point.

The phase budget is also closed on every gate: `3 U d + 2 U β d/(1−Uβd) < 1 < π/2` for `U=41/20`, `d≤1/100`, and `β≤10⁻³`. The five supports are strictly ordered and disjoint. Since pointwise strict signs hold throughout each support, any positive normalized exposure, regardless of its internal weighting, preserves the corresponding sign relative to the line’s gate image.

Independent scale check: converting `67.4 km s⁻¹ Mpc⁻¹` to inverse years using `1 Mpc/c = 977.8 billion years` gives `H*=67.4/977.8e9 yr⁻¹`. Then `t_c=2/(3H*)`, `ω=1200π/t_c`, `d=ωL`; using `L=5,20 yr` reproduces `d≈1.94895695e−6, 7.79582779e−6`. Substitution in the stated `N`, `b`, and `A=N/[2ω²(1+λ²b)]` yields the printed `b≈0.2498958791`, `A≈1.2559604724e−10`. The budgets `A d⁴/100` and perturbation limits `d²/1000` reproduce `1.81211166e−35`, `4.63900585e−33`, `3.79843318e−15`, and `6.07749310e−14`. All are dimensionless as defined. The budget values are rounded display values; for certification use the unrounded expressions or round budgets downward, as the notes say.

## Connected comparator and nonlinear drift

The five alternating signs exclude a one-field rival by R569 only if the residuals are formed against the **same row-wise gate image** of the selected line, with the two closed per-side errors summed (here `2/100 < 1/25`). This is the right comparator for arbitrary rival slope and zero; fitting or subtracting a common midpoint line is insufficient.

For a nonlinear ordered kernel, the gate image of an affine proper-time line is generally not its centroid value. For `T_k[Y]=k log⟨e^{Y/k}⟩`, a uniform window of half-width `h` has image `a+s t_c+k log(sinh(sh/k)/(sh/k))`; the extra term varies with slope and aperture. Thus nonlinear transfer can leave a row-dependent drift relative to a naive reference even when centroids agree. R570 correctly makes common image (or a discrepancy covered by the stated budget) an explicit premise and cites R573’s transfer analysis. Its arithmetic-log centroid statement is valid only for arithmetic averaging of the log-level, not for averaging a positive ratio before taking a logarithm. **Mandatory scope correction:** keep this gate-image/budget premise adjacent to any claim of nonlinear-kernel exclusion; do not state that matching centroids alone suffices. No numerical correction to the reported budgets was found.

## Verification

Command: `.venv/bin/python -B experiments/R570/check.py`
Result: exit 0; PASS BO1 phases and origin; PASS BO2 cancellation/residual; PASS BO3 whole-window margin and phase ceiling; PASS BO4 fractional convention, exposure mismatch in two boxes, coefficient radius; BO5 outputs exactly as recorded; PASS BO5 fixed calibration. No failed controls in this requested replay. The checker proves hand-coded identities and inequalities, not the physical interpretation or actual calibration.
