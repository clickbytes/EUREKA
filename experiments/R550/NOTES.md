# R550 · Weighted inverse bounds for four correlated reading errors

E-507 · Conditional analytical result under the calibrated oscillator and gate assumptions inherited from R545. No data, fitting, or experimental inference.

## R550.1 · Offset and row inverse

Use the R545 dimensionless response $Y=C\vartheta+e$, with $\vartheta=(y_0,X,Z,W)^T$ and normalized gate rows $(1,F_i,2G_i,J_i)$. When $C$ is invertible, $\widehat\vartheta=C^{-1}Y$ and the coefficient error is $-C^{-1}e$. For a deterministic ellipsoid $e^T\Sigma^{-1}e\le\rho^2$, Cauchy–Schwarz in the $\Sigma^{-1}$ inner product gives, for each coefficient row $r_k=(C^{-1})_{k,:}$,

$$|\vartheta_k-\widehat\vartheta_k|\le \rho\sqrt{r_k\Sigma r_k^T}.$$

This is a row-weighted inverse bound and is sharp for that coordinate when $\Sigma$ is positive definite. The coefficient intervals are outer bounds; their endpoints need not be jointly attainable. $C$, $\vartheta$, $Y$, $e$, $\Sigma$ and $\rho$ are dimensionless here. The budget describes deterministic correlated errors, not a probability distribution.

## R550.2 · Shared additive bias

For normalized gates, $C e_0=(1,1,1,1)^T$, where $e_0=(1,0,0,0)^T$. Thus $C^{-1}\mathbf1=e_0$: a common additive reading bias changes only $y_0$, while the $X,Z,W$ inverse rows annihilate it. If $e=b\mathbf1+\eta$, the non-offset coefficient errors depend only on $\eta$. This cancellation does not apply to gate-dependent bias, a nonconstant calibration error, or non-normalized gate kernels.

## R550.3 · Exact R545 weighted witness

Reuse R545 AP4's point-gate matrix and lifted record $(7,1,0,1/2)$. Let $\Sigma=\operatorname{diag}(1,4,9,16)$ and use $e^T\Sigma^{-1}e\le\rho^2$. Its exact inverse rows give weighted squared norms for $(y_0,X,Z,W)$ of
$$\frac{65}{9},\quad \frac{73\pi^4}{72},\quad \frac{749\pi^4}{256},\quad \frac{80\pi^4}{9}.$$
At $\rho=1/(100\pi^2)$ each non-offset radius is less than $1/8$ (checked exactly). The R545 conservative rank certificate therefore remains $XW-Z^2\ge(7/8)(3/8)-(1/8)^2=5/16>0$. This is a sufficient rejection certificate for every error in the ellipsoid; it does not assert that interval bounds are jointly sharp.

## R550.4 · Singular obstruction

If two normalized gates are duplicated, $C$ is singular and no inverse-row bound exists. In particular, a nonzero vector in $\ker C$ leaves all four ideal readings unchanged when added to $\vartheta$. The data then cannot identify the coefficient tuple without extra restrictions; a singular matrix alone does not reject the single-field condition $X,W\ge0$, $XW=Z^2$. One must test intersection of the actual error-feasible affine set with that nonlinear set. The exact duplicate-row rank loss is checked, not repaired by a pseudoinverse.

## R550.5 · Scope and traceability

The result assumes a prescribed expanding homogeneous oscillator, known positive square response, a constant free offset, normalized gates, and a single common field explaining all readings. It retains zero branches and the rank condition; no amplitude or statistical assumptions are added. The comparison to R545 is exact at its point-gate limit. The bound is inapplicable at rank loss and does not model finite-width conditioning or determine $H,Q$.

Source pins: frozen plan `fe588473b2f971c7ce58a85d24097c40fbf66efc` (R550); EUREKA upstream R545–548 at `93cf91af597d1b0db880c2ef7c65a7caaad2b828`, especially R545 AP1–AP5; STO `docs/theory.md` at `27f8d868ed16cc121bd908dd641cb5859611d6a4` (lines 68, 152, 154, 159), used only as contextual pinned input. Reproduce from repository root with `.venv/bin/python -B experiments/R550/check.py`.
