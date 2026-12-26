# R545 · Can bounded errors certify the failure of one field without differentiating data?

E-502 · 2026-12-26 · execution of the frozen [plan](PLAN.md) at `54b3900`. Conditional analytical result under the specified homogeneous oscillator and calibrated square readout. No data or experimental inference.

## AP1 · Four normalized gates in an oscillator basis

Let $f,g$ be independent dimensionless solutions of $x''+3Hx'+Qx=0$ on one proper-time interval. Absorb any known positive square normalization in the readout into $x$ by its positive square root. For four nonnegative normalized gate kernels $w_i$ with $\int w_i(t)dt=1$, define
$$F_i=\int w_i f^2dt,\qquad G_i=\int w_i fgdt,\qquad J_i=\int w_i g^2dt.$$
For a calibrated dimensionless log reading $y=y_0+x^2$, write $x=uf+vg$ with constant dimensionless $u,v$. Then the four ideal readings are
$$Y_i=y_0+F_iX+2G_iZ+J_iW,\qquad (X,Z,W)=(u^2,uv,v^2).$$
Set $\vartheta=(y_0,X,Z,W)^T$ and let $C$ have rows $(1,F_i,2G_i,J_i)$. Thus $Y=C\vartheta$. The single-field constraint is exactly
$$X\ge0,\qquad W\ge0,\qquad XW-Z^2=0.$$
The unknown offset is a separate coefficient. $Y_i,y_0,X,Z,W$ and entries of $C$ are dimensionless. Gate normalization is essential for the common offset column to equal one. This basis formula presumes known coefficients $H,Q$ and a common proper-time clock; it does not estimate those coefficients.

## AP2 · Invertible response and deterministic error propagation

Suppose $C$ is invertible and the observed vector is $Y=C\vartheta+e$, with a closed per-reading error budget $|e_i|\le\epsilon$. The unconstrained recovered vector is $\widehat\vartheta=C^{-1}Y$; every coefficient tuple compatible with the error budget has
$$\vartheta=\widehat\vartheta-C^{-1}e.$$
For component $k$, this gives the rigorous interval
$$\vartheta_k\in[\widehat\vartheta_k-\epsilon\| (C^{-1})_{k,:}\|_1,\ \widehat\vartheta_k+\epsilon\| (C^{-1})_{k,:}\|_1].$$
These are outer component intervals; they may forget correlations among coefficients. The exact joint set remains the image of the four-dimensional reading-error cube under $-C^{-1}$. No Gaussian, independence, or statistical interpretation is assumed.

## AP3 · Sufficient robust rejection certificates

Let the component intervals for $X,Z,W$ be $I_X,I_Z,I_W$. Every allowed tuple is excluded from a real single-field square if either $\sup I_X<0$ or $\sup I_W<0$. A second sufficient certificate uses an interval enclosure for the determinant. Form the interval product $I_XI_W=[p_-,p_+]$ by taking the smallest and largest of the four endpoint products. Enclose $Z^2$ by $[z_-^2,z_+^2]$, where
$$z_-^2=\begin{cases}0,&0\in I_Z,\\\min_{z\in\partial I_Z}z^2,&0\notin I_Z,\end{cases}\qquad z_+^2=\max_{z\in\partial I_Z}z^2.$$
Then $XW-Z^2\in[p_- - z_+^2,\ p_+ - z_-^2]$. If this interval excludes zero, every tuple allowed by the reading errors violates the rank-one condition and the single-field model is rejected. This enclosure is sufficient, not necessary: a box that includes zero does not establish a compatible tuple. Exact compatibility requires an actual error vector in the original cube whose recovered $X,W$ are nonnegative and whose determinant vanishes.

## AP4 · Expanding rank-two witness with nonzero error budget

Use the expanding background $H=2/(3t)$, $Q=T^{-2}>0$, and $s=t/T$. Two independent solutions are $f=\sin s/s$ and $g=\cos s/s$. Take four ideal point gates at $s=(\pi,2\pi,\pi/2,\pi/4)$; these are normalized point-evaluation controls, not finite-duration laboratory exposures. Their response matrix in column order $(y_0,X,Z,W)$ is
$$C=\begin{pmatrix}1&0&0&\pi^{-2}\\1&0&0&(4\pi^2)^{-1}\\1&4\pi^{-2}&0&0\\1&8\pi^{-2}&16\pi^{-2}&8\pi^{-2}\end{pmatrix},\qquad \det C=-48/\pi^6\ne0.$$
Take $y=7+f^2+g^2/2$. This is a sum of two independent field squares and has lifted coefficients $(7,1,0,1/2)$, with determinant $XW-Z^2=1/2>0$. The exact inverse has component row $\ell_1$ norms
$$\|(C^{-1})_{X,:}\|_1=2\pi^2/3,\quad \|(C^{-1})_{Z,:}\|_1=13\pi^2/8,\quad \|(C^{-1})_{W,:}\|_1=8\pi^2/3.$$
Set the nonzero reading error budget $\epsilon=3/(64\pi^2)$, so every coefficient interval radius is at most $1/8$. Consequently $X\ge7/8$, $W\ge3/8$, $|Z|\le1/8$, and
$$XW-Z^2\ge(7/8)(3/8)-(1/8)^2=5/16>0.$$
Every coefficient tuple compatible with this error budget remains rank two. Therefore these four readings robustly reject a single field without differentiating the record. The example uses ideal point gates; sufficiently narrow normalized nonnegative finite gates preserve invertibility and a positive determinant margin by continuity, although no conditioning or finite-width numeric claim is made here.

## AP5 · Singular response, gate restrictions, and scope of rejection

If $C$ is singular, $C^{-1}$ and the component error radii above do not exist. The exact feasible set is instead $\{\vartheta: Y-C\vartheta\in E\}$ for the specified joint reading-error set $E$; rejection still requires showing that this set has empty intersection with $X,W\ge0$, $XW=Z^2$. Repeated or linearly dependent gates can make the response rank deficient. Nonnegative normalized gates constrain possible rows $(1,F_i,2G_i,J_i)$; they are not arbitrary signed tests. Overlapping gates or shared raw readings do not imply independent errors. The component intervals are safe for the stated per-reading box; a known shared systematic or other correlated error model must replace that box with its actual joint set.

Failure of a sufficient interval certificate is inconclusive, and even nonempty intersection proves only compatibility with one field under the assumed basis, calibration, offset, and error set. It does not prove that the record came from one field. Zero field ($X=Z=W=0$) and zero coefficient branches must remain in the compatibility set; they cannot be silently divided out. Reproduce with `.venv/bin/python -B experiments/R545/check.py`.
