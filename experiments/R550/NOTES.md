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

## AU3 amendment · feedback through an uncertain response

The [first review](review.md) found that the execution at ab55abe covered only the fixed operator. This completes the original AU3 with a componentwise enclosure. Let $p=(X,Z,W)^T$ and let $C_0$ be a nonsingular nominal response. L denotes the last three rows of $C_0^{-1}$. Suppose

$$Y=b\mathbf1+(C_{0,+}+\Delta)p+e,\quad |\Delta_{ij}|\le U_{ij},\quad |\ell_i e|\le d_i,$$

where $C_{0,+}$ omits the constant column and $\ell_i$ is row i of L. The full operator has a normalized first column under all allowed perturbations. For closed ellipsoids use the weighted d above. For an error set E one may take $d_i=\sup_{e\in E}|\ell_i e|$. A common drift-free additive bias contributes zero. The joint reading and operator budgets may even be dependent. Enclosing each by its own bounds is conservative.

Put $\hat p=LY$, $v=|p-\hat p|$ componentwise and $B=|L|U$ with entrywise absolute values. Then

$$v\le d+B|p|\le d+B|\hat p|+Bv.$$

The presence of the unknown p in the first inequality matters. For any strictly positive vector w with $Bw\le q w$ and $0\le q<1$, measure size by $\|v\|_w=\max_i|v_i|/w_i$. The nonnegative matrix B is a contraction in this norm. Consequently

$$0\le v\le(I-B)^{-1}(d+B|\hat p|)\le w\,\frac{\|d+B|\hat p|\|_w}{1-q}.$$

The middle inverse is entrywise nonnegative by the convergent geometric series. The same condition proves actual invertibility. Indeed a null vector has $|p|\le B|p|$, hence p vanishes and so does its offset. One can use the [R549](../R549/NOTES.md) row ceilings here. At $q\ge1$ this certificate can be inconclusive. An uncertain unnormalized offset column would introduce an unbounded term unless the offset were separately controlled.

### A closed witness with both error sources

At the R545 reference take $U_{ij}=1/(3000\pi^2)$ and $w=(1,1,1)^T$. The three row sums of B are $1/1500,13/8000,1/375$. The reading ellipsoid above gives $\max d_i<3/100$. For the stated center $(1,0,1/2)$ the common radius is below

$$\frac{3/100+1/375}{1-1/375}=\frac{49}{1496}<\frac1{24}.$$

This permits every error in both sets. Even the looser radius $1/8$ retains the original strict determinant margin. At zero operator budget the first bound becomes the exact row enclosure above. The frequency and support ranges need a model-specific U. [R551](../R551/NOTES.md) obtains a sharper phase-sensitive bound for one ensemble. The PSD lift is a positive-square hypothesis, so zero signal or a vanishing coefficient stays eligible whenever feasible. The accepted clock calibration here has no time-dependent gain uncertainty.

For phase $s=\omega t$ the normalized density in physical proper time is $\omega^3t^2/(2hV_i)$ per unit time. The cosine branch assumes a local interval away from the origin. A regular origin removes it.
