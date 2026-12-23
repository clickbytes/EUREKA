# R93/T01–T02 · Convex dual and finite rate sensors

## T01 · Sign-correct dual reconstruction

Assume \(H=Uf(z)\), \(z=pc/U\), with even \(C^2\) strictly convex
\(f\), \(f(0)=1\), \(f'(0)=0\), and define matched-speed rate
\(g(\beta)=f(z)-\beta z\) at \(\beta=f'(z)=v/c\). **[R209/F01 correction](../R209/F01.md).** The earlier derivative argument assumed strict convexity guaranteed positive curvature. For $\beta_1<\beta_2$, minimization of $f(y)-\beta_i y$ gives $-z_2\le(g_2-g_1)/(\beta_2-\beta_1)\le-z_1$. Continuity gives $g'=-z$ and the strict increase of $z$ implies strict concavity. Only where $f''>0$ may one differentiate the inverse to write $g''=-1/f''$. For every $z$ with $f'(z)\in I$, the inverse is
\[
f(z)=\sup_{\beta\in I}\{\beta z+g(\beta)\},
\]
where the maximizer satisfies \(g'(\beta)=-z\). If \(I=(-1,1)\), the
endpoint map must cover the required z range; if it does not, the formula
reconstructs only the corresponding restricted domain or uses a limiting
supremum. The normalizations imply \(g(0)=1\), \(g'(0)=0\), and
\(g''(0)=-1\) when \(f''(0)=1\). z and beta are dimensionless, while
\(f,g\) are dimensionless energy ratios.

For the root model \(f(z)=\sqrt{1+z^2}\), \(\beta=z/\sqrt{1+z^2}\),
so \(z=\beta/\sqrt{1-\beta^2}\) and
\(g_{root}(\beta)=\sqrt{1-\beta^2}\). Its dual supremum returns
\(\sqrt{1+z^2}\). For \(f(z)=1+\ln\cosh z\), \(\beta=\tanh z\),
\(z=\operatorname{atanh}\beta\), and
\(g_{log}(\beta)=1-\frac12\ln(1-\beta^2)-\beta\operatorname{atanh}\beta\).
Then \(g'=-\operatorname{atanh}\beta\), \(g''=-1/(1-\beta^2)<0\), and
the dual returns \(1+\ln\cosh z\). Both rate functions are strictly
concave on \((-1,1)\), have \(g''(0)=-1\), and tend to zero at the speed
endpoints only for the root case; the logcosh rate tends to \(1-\ln2>0\).
These are model transformations, not evidence for a clock law beyond the
matched-speed phase assumption.

## T02 · Sparse sensor bounds and nonidentifiability

Suppose calibrated sensors give intervals
\(g(\beta_j)\in[\ell_j,u_j]\) at finitely many \(\beta_j\) in a compact
domain \(I_c=[-\beta_{max},\beta_{max}]\subset(-1,1)\). The dual immediately
gives the rigorous lower bound
\[
 f(z)\geq \max_j\{\beta_j z+\ell_j\}.
\]
It is a finite collection of supporting lines; no interpolation is assumed.
The same lower bound holds for the restricted supremum $f_c$ over $I_c$. The old test comparing $|z|$ directly to $\beta_{\max}$ is withdrawn. For this closed interval $f_c(z)=f(z)$ exactly when $|f'(z)|\le\beta_{\max}$. The root example has $z=1>0.8$ but $f'(1)=1/\sqrt2<0.8$.

Even concavity with rest normalization implies $g\le1$, hence $f_c(z)\le1+\beta_{\max}|z|$. For a tighter estimate one can use further information. If \(g\) is L-Lipschitz on \(I_c\),
then for each j and every \(\beta\in I_c\),
\(g(\beta)\leq u_j+L|\beta-\beta_j|\). Therefore
\[
 f_c(z)\leq \min_j\left[u_j+
 \max\{\beta_{max}z+L|\beta_{max}-\beta_j|,
 -\beta_{max}z+L|\beta_{max}+\beta_j|\}\right].
\]
The inner maximum is attained at a compact interval endpoint because it is
convex in beta. The bound is conservative and depends explicitly on the
assumed slope cap L. Alternatively, a declared concave interpolant/tangent
envelope can supply an upper bound, but point values alone do not supply
tangents. Measurement intervals widen the lower/upper bounds through
\(\ell_j,u_j\) as shown.

Sparse readings do not identify the dispersion. A single rest sensor gives
\(g(0)=1\) for both root and logcosh models, yet their dual energies at
\(z=1\) are \(\sqrt2\) and \(1+\ln\cosh1\), respectively. Even exact
rates can therefore agree on the measured fibre and differ away from it.
Derivative-based momentum inference is also unstable without regularity:
small-amplitude, high-frequency smooth perturbations can preserve finite
sample values while changing slopes between sensors. A convexity or
curvature bound is additional information, not a consequence of sparse
rates alone.

## Verification

`inverse_check.py` checks the dual derivative signs, inverse maps, concavity,
Newton normalization, sparse lower/upper sensor bounds on a compact domain,
and the explicit two-model counterexample. It also checks strict loss
when the true maximizing speed is outside the compact domain and 50-digit numerical dual recovery
for root and logcosh controls. All upper bounds retain their stated
Lipschitz assumption; there is no unsupported interpolation claim.
