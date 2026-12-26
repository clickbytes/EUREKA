# Independent review · R550

Review target: R550 at `ab55abe` (full frozen-plan commit recorded in its run log), against the frozen `experiments/R550/PLAN.md`. This is an adversarial algebraic review, not scientific acceptance. Only this review file is changed.

## Findings

**Mandatory correction · AU3 is not executed as frozen.** AU3 requires joint coefficient movement under *operator and reading uncertainty*. The derivation in NOTES and `check.py` uses one fixed, exact matrix (C) and varies only (e) in the reading equation (Y=C\vartheta+e). No uncertainty set for (C), no perturbed response matrix, and no operator-error term is introduced. Thus the ellipsoid result establishes only the fixed-response reading-error bound. The prose in R550.5 calling the response known makes the actual assumption clear, but it does not satisfy AU3 as written. The claim that no amplitude assumptions are added also matters: the offset (y_0) is free and unbounded.

**Weighted example independently recomputed.** For the R545 AP4 matrix and \(\Sigma=\operatorname{diag}(1,4,9,16)\), direct exact evaluation of \(r_k\Sigma r_k^T\), with \(r_k\) the rows of \(C^{-1}\), gives, in \((y_0,X,Z,W)\) order,
\[
\frac{65}{9},\quad \frac{73\pi^4}{72},\quad \frac{749\pi^4}{256},\quad \frac{80\pi^4}{9}.
\]
At \(\rho=1/(100\pi^2)\), the coordinate radii are
\[
\frac{\sqrt{65}}{300\pi^2},\quad \frac{\sqrt{146}}{1200},\quad
\frac{\sqrt{749}}{1600},\quad \frac{\sqrt5}{75}.
\]
Each of the last three is strictly below \(1/8\). Given the stated center \((7,1,0,1/2)\), the box-based lower bound is \((7/8)(3/8)-(1/8)^2=5/16>0\). This is a valid sufficient certificate under exact \(C\). The four coordinate radii are individually sharp for a positive definite ellipsoid; their endpoints need not occur jointly. Exact control rerun: `.venv/bin/python -B experiments/R550/check.py` — exit 0, full output matches `RUN-001.md`.

## Missing response-uncertainty premise and offset feedback

To make AU3 meaningful, define the uncertain operator explicitly. Write the nominal response as \(C=[\mathbf1\ B]\), let \(q=(X,Z,W)^T\), and let each allowed response be \(C+\Delta C\). If the reported nominal inverse is applied to
\[
Y=(C+\Delta C)\vartheta+e,
\]
then exactly
\[
\widehat\vartheta-\vartheta=C^{-1}(\Delta C\,\vartheta+e).
\]
For componentwise bounds \(|\Delta C_{ij}|\le d_{ij}\), \(|e_i|\le\epsilon_i\), the direct outer bound is
\[
|\widehat\vartheta_k-\vartheta_k|
\le \sum_i |(C^{-1})_{ki}|\left(\epsilon_i+\sum_j d_{ij}|\vartheta_j|\right).
\]
This is finite only after the relevant \(|\vartheta_j|\) are bounded, or the corresponding response columns are exact. In particular, if the offset column itself varies by row, \(d_{i0}>0\), its contribution is
\[
|y_0|\sum_i |(C^{-1})_{ki}|d_{i0}.
\]
Because \(y_0\) is free and unbounded, this gives no finite robust coefficient radius in general. It is the offset-feedback term missing from R550 AU3. If offset response uncertainty is instead a *single common gain* \(\Delta C_{i0}=\alpha\) for all rows, it remains in the span of \(\mathbf1\) and affects only the offset coordinate; this special case must be stated, and a gain bound is still needed for a finite offset bound. Exact gate normalization (\(\Delta C_{i0}=0\)) removes the feedback term, but then AU3 covers uncertainty only in the three response columns and still needs bounds on \(|X|,|Z|,|W|\), or another finite joint mechanism.

An alternative, stronger formulation avoids linearizing around the nominal inverse: specify a compact admissible set \(\mathcal D\) for \(\Delta C\), and prove \(C+\Delta C\) is invertible for every \(\Delta C\in\mathcal D\). Then use
\[
\widehat\vartheta-\vartheta=(C+\Delta C)^{-1}e
\]
if the inverse is computed with the true response, or the preceding \(C^{-1}(\Delta C\vartheta+e)\) formula if the nominal response is used. These are different estimators and must not be conflated. A componentwise box on \(\Delta C\) alone does not ensure nonsingularity or a useful uniform inverse bound.

## Singular case

The duplicated-row control correctly shows that the inverse-row method fails at rank loss. It does not settle compatibility. At singular response the proper test remains
\[
\{\vartheta:Y-C\vartheta\in E\}\cap
\{\vartheta:X\ge0,\ W\ge0,\ XW-Z^2=0\}
\]
being empty or nonempty. For the zero-error duplicated-gate case, any null vector \(n\in\ker C\) gives the same readings for \(\vartheta+tn\); whether some member is a real single-field tuple depends on this intersection, not on rank alone. With operator uncertainty the feasible set must additionally quantify over the allowed \(\Delta C\); singularity can occur inside the uncertainty set even if nominal \(C\) is invertible. No pseudoinverse fixes identifiability or supplies the missing robust bound.

## Precise recommended correction

Either amend AU3 before claiming completion to **“bound coefficient movement under deterministic reading uncertainty for a fixed, exactly known response matrix”**, and label R550.1–3 as that narrower result; or retain AU3 and add a defined componentwise operator-error set, an explicit rule for whether the offset column is exact/common-gain/row-varying, bounds or cancellation conditions for every coefficient multiplying uncertain columns, and a uniform invertibility condition (or an exact singular-feasibility analysis). Under the current free, unbounded offset, row-varying uncertainty in the offset response must be excluded or separately bounded through a finite \(y_0\) premise. Recompute the rank certificate over the resulting *joint* feasible set; the present fixed-matrix ellipsoid radii cannot be reused as though they included operator uncertainty.

No study, script, plan, run log, index, branch, or commit was changed by this review. Scientific acceptance remains with the author/coordinator.
