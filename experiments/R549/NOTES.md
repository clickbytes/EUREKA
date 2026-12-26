# R549 · Finite-gate row bounds around R545

E-506 · Execution of frozen plan fe588473b2f971c7ce58a85d24097c40fbf66efc. Conditional analytical result; no data or experimental inference.

## AT1 · Dimensionless basis

For $s=t/T>0$, $H=2/(3t)$ and $Q=(\lambda/T)^2$, take
$$f_\lambda(s)=\frac{\sin(\lambda s)}{\lambda s},\qquad g_\lambda(s)=\frac{\cos(\lambda s)}{\lambda s}.$$
They solve $x''+3Hx'+Qx=0$. Both are dimensionless; the field coefficients $u,v$ and the calibrated log response coefficients are dimensionless. The Wronskian with respect to dimensionless $s$ is $f g_s-g f_s=-1/(\lambda s^2)$ (the sign follows from the definition $f g_s-f_s g$). The response row without its offset column is
$$r(s,\lambda)=(f_\lambda^2,\,2f_\lambda g_\lambda,\,g_\lambda^2).$$
The field-square constraint remains $(X,Z,W)=(u^2,uv,v^2)$ and $XW-Z^2=0$, with $X,W\ge0$. This is a prescribed homogeneous model and common proper-time coordinate, not an inferred cosmology.

## AT2 · Fixed R545 reference and dimensions

At phases $a=(\pi,2\pi,\pi/2,\pi/4)$ and $\lambda=1$, the normalized point-gate matrix in columns $(y_0,X,Z,W)$ is exactly
$$C_0=\begin{pmatrix}1&0&0&\pi^{-2}\\1&0&0&(4\pi^2)^{-1}\\1&4\pi^{-2}&0&0\\1&8\pi^{-2}&16\pi^{-2}&8\pi^{-2}\end{pmatrix},\qquad \det C_0=-48/\pi^6.$$
This is the R545 reference, including its signs and column convention. All entries and readings are dimensionless; normalization of each gate fixes the offset coefficient to one. The determinant is nonzero. No amplitude, offset, or other sensitivity is refit in the row-variation inequalities below.

## AT3 · Direct normalized bounds for arbitrary profiles

Let gate $i$ be any nonnegative normalized measure/profile $w_i$ on dimensionless $s$, with support $|s-a_i|\le h$, and let the one shared hypothesis frequency obey $|\lambda-1|\le\delta<1$. Assume $h<a_i$ for all gates, so the compact rectangles $D_i=[a_i-h,a_i+h]\times[1-\delta,1+\delta]$ have $s>0$. Put $m_i=(a_i-h)(1-\delta)>0$, $S_i=a_i+h$, and $L=1+\delta$. With $q=\lambda s$, the three components are $R_1=(1-\cos 2q)/(2q^2)$, $R_2=\sin(2q)/q^2$, $R_3=(1+\cos 2q)/(2q^2)$. Direct product-rule differentiation gives
$$R'_1=\frac{\sin 2q}{q^2}-\frac{1-\cos2q}{q^3},\quad R'_2=\frac{2\cos2q}{q^2}-\frac{2\sin2q}{q^3},\quad R'_3=-\frac{\sin2q}{q^2}-\frac{1+\cos2q}{q^3},$$
$$R''_1=\frac{2\cos2q}{q^2}-\frac{4\sin2q}{q^3}+\frac{3(1-\cos2q)}{q^4},\quad R''_2=-\frac{4\sin2q}{q^2}-\frac{8\cos2q}{q^3}+\frac{6\sin2q}{q^4},\quad R''_3=-\frac{2\cos2q}{q^2}+\frac{4\sin2q}{q^3}+\frac{3(1+\cos2q)}{q^4}.$$
Since $q\ge m_i$, $|\sin|,|\cos|\le1$, and $|1\pm\cos 2q|\le2$, explicit ceilings on the entire rectangle are
$$M^{(s)}_{i1},M^{(s)}_{i3}\le L(m_i^{-2}+2m_i^{-3}),\quad M^{(s)}_{i2}\le L(2m_i^{-2}+2m_i^{-3}),$$
$$M^{(\lambda)}_{i1},M^{(\lambda)}_{i3}\le S_i(m_i^{-2}+2m_i^{-3}),\quad M^{(\lambda)}_{i2}\le S_i(2m_i^{-2}+2m_i^{-3}),$$
$$M^{(ss)}_{i1},M^{(ss)}_{i3}\le L^2(2m_i^{-2}+4m_i^{-3}+6m_i^{-4}),\quad M^{(ss)}_{i2}\le L^2(4m_i^{-2}+8m_i^{-3}+6m_i^{-4}).$$
These are conservative but fully explicit; they make each supremum quantitative for any stated $a_i,h,\delta$. Chain-rule factors are $\partial_s r_j=\lambda R'_j(q)$, $\partial_\lambda r_j=sR'_j(q)$, and $\partial_s^2r_j=\lambda^2R''_j(q)$. The exact formulas and Wronskian are checked in `check.py`.
The actual row is $(1,\int w_i r\,ds)$. By normalization, nonnegativity and the fundamental theorem along the two coordinate segments, componentwise
$$\left|\int w_i(s)r_j(s,\lambda)\,ds-r_j(a_i,1)\right|\le hM^{(s)}_{ij}+\delta M^{(\lambda)}_{ij}=:b_{ij}.$$
This is a direct normalized row bound for general profile shape; it uses no symmetry or assumed profile formula. Equivalently, if $B=(b_{ij})$ and $E=C-C_0$, the offset column of $E$ is zero and $|E_{i,j+1}|\le B_{ij}$. Thus for any vector $q\in\mathbb R^4$, $|(Eq)_i|\le\sum_{j=1}^3b_{ij}|q_{j+1}|$. Bounds are valid for closed supports and include equality. They do not alone guarantee invertibility: for example, the sufficient test $\|C_0^{-1}E\|_\infty<1$ implies it, and can be checked using the displayed component bounds.

## AT4 · Centered exposures

At fixed $\lambda$, if the profile has first moment $\int(s-a_i)w_i(s)ds=0$, Taylor's theorem with integral remainder improves the spatial contribution to
$$\left|\int w_i r_j(s,\lambda)ds-r_j(a_i,\lambda)\right|\le\frac{h^2}{2}\sup_{D_i}|\partial_s^2r_j|.$$
Adding frequency variation gives a valid bound relative to $C_0$ by adding $\delta\sup_{D_i}|\partial_\lambda r_j|$ (the spatial second-derivative supremum may be taken over the same rectangle). Centering is a substantive moment condition, not implied by nonnegative normalization. For arbitrary profiles the linear $h$ bound in AT3 applies. No cancellation is claimed for a profile whose center shifts with frequency unless that shift and its moment are specified.

## AT5 · Limit and rank loss

As $h,\delta\to0$, the bounds vanish and the rows tend to $C_0$. Exact point gates reproduce R545. Repeating any gate row makes the four-row matrix singular; then inverse-based coefficient bounds are unavailable, and a separate feasible-set analysis is required. The compact-rectangle suprema are finite for $s>0$ and $\lambda$ in the stated interval. These bounds concern response rows only; gate calibration errors or shared reading systematics need their own joint error set. Small-response interpretation still requires the positive-square calibrated log model and the same field to explain all readings. No claim of empirical identification or scientific acceptance follows.

Reproduce: `.venv/bin/python -B experiments/R549/check.py`. Source pins and full run trace are in [RUN-001.md](RUN-001.md).

[Challenge 1](review.md) · [Challenge 2](review-2.md) · [Full replay](results.txt)
