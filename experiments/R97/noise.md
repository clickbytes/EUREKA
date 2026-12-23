# R97/T03 · Finite noisy force scans and CDF enclosures

## Directional force kernel

For a normalized nonnegative angular measure $w$ on $[-1,1]$, the calibrated moving-absorber force record is $K(\beta)=\int(\mu-\beta)|\mu-\beta|\,dw(\mu)$, normalized by the known lab energy density and Lorentz factor as in T01. Direct differentiation gives
\[
K'(\beta)=-2\int|\mu-\beta|\,dw,\qquad
K''(\beta)=2[1-2F(\beta)]
\]
at continuity points of the CDF $F(\beta)=w([-1,\beta])$. At an atom, the one-sided curvatures are $K''(\beta^-)=2[1-2F(\beta^-)]$ and $K''(\beta^+)=2[1-2F(\beta)]$. In the distributional sense, $K'''=-4w$. Thus exact continuous velocity scans determine the measure, but a finite noisy scan only bounds it.

## Central differences smooth the CDF

For $h>0$ define
\[
\widehat D_hK(\beta)=\frac{K(\beta+h)-2K(\beta)+K(\beta-h)}{h^2}.
\]
The exact integral identity is
\[
\widehat D_hK(\beta)=\frac1{h^2}\int_{-h}^{h}(h-|u|)K''(\beta+u)\,du
=2-4\bar F_h(\beta),
\]
where $\bar F_h$ is the triangularly weighted CDF average. Monotonicity gives the sharp enclosure
\[
F(\beta-h)\le\bar F_h(\beta)\le F(\beta+h).
\]
If each measured $K$ value has deterministic absolute error at most $\epsilon$, then the second-difference error is at most exactly $4\epsilon/h^2$ by the coefficient $1,-2,1$, and the inferred smoothed-CDF error is at most $\epsilon/h^2$. At an interior scan point, two adjacent triangular averages give
\[
\max(0,\widehat{\bar F}_h(\beta-h)-\epsilon/h^2)\le F(\beta)
\le\min(1,\widehat{\bar F}_h(\beta+h)+\epsilon/h^2).
\]
Hats denote the averages inferred from noisy readings. This conservative enclosure uses monotonicity and requires both three-point stencils to lie in the calibrated velocity domain. Near $\beta=\pm1$, use known endpoint CDF values or report the one-sided interval only; do not extrapolate a stencil beyond the calibrated domain.

If the angular measure has a density bounded by $L$, the one-stencil smoothing discrepancy is at most $Lh/3$ because the triangular kernel's mean absolute offset is $h/3$. The former width $2Lh+2\epsilon/h^2$ accounts for padding about exact averages only. For the actual measured enclosure, noise can also separate the two estimated centers. With the shared central reading the resulting width is at most $2Lh+7\epsilon/(2h^2)$. The unconstrained balancing step for this bound is $h=(7\epsilon/(2L))^{1/3}$ when $L,\epsilon>0$. See [R209/F05](../R209/F05.md) for a sharp counterexample and domain limits. Without a density bound, atoms can make the smoothing error order one for any stencil straddling a jump; reducing $h$ improves localization but does not remove force noise amplification.

## Controls and scope

For uniform angular measure on $[-1,1]$, $F=(1+\beta)/2$ and $K''=-2\beta$; the triangular average is exact, so $\bar F_h=F(\beta)$ away from boundaries for every admissible step. For a two-atom measure, the same average is a weighted local CDF across the stencil. If a probe interval straddles either atom, the enclosure remains wide until the stencil separates the jump. This is uncertainty due to finite spatial/velocity resolution, not non-identifiability of the exact continuous scan.

The noise coefficient and enclosure concern only the ideal absorber model. The pressure/moment record $(m_1,m_2)$ from R96 does not determine $F$ or the odd directional force moment in general. A moving-force scan supplies additional directional information, but no real detector response, re-emission, or body dynamics is asserted.

`noise_check.py` verifies the kernel derivatives and triangular identity, evaluates uniform and two-atom records, tests the CDF enclosure with and without bounded noise, and checks the $4\epsilon/h^2$ coefficient and the historical padding-only bandwidth scale. R209 supersedes that scale for measured interval width. It uses exact rational controls and 50-digit quadrature. Command: `python experiments/R97/noise_check.py`.

Correction record: an initial draft stated that one central second difference directly encloses $F(\beta)$. It encloses the triangular average $\bar F_h(\beta)$ instead. The corrected CDF bound uses adjacent stencils at $\beta-h$ and $\beta+h$ and explicitly states the interior-domain requirement.
