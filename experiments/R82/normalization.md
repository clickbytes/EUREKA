# R82/T01 and T03 · Scalar exchange normalization and Cassini inversion

**Status:** exact conditional coupling algebra plus inversion of a historical Cassini input. This is not a new scalar model or an updated experimental fit. The E8b number is retained as the pinned source's two-sigma arithmetic.

## Pinned source review

STO `proofs/trace_coupling.py` at `27f8d868ed16cc121bd908dd641cb5859611d6a4` (SHA-256 `58528449ff81143724c50c35e05a9871864dd653901b418e0a22433b06f63c55`) records TC1–TC7. It labels the Damour–Donoghue 2010 equations 2, 3, 5–8, 12, 26–27, 30, 72, 77, 86, 111–112 as the structural source. Here TC1 fixes the exchange normalization from the scalar kinetic action and source/probe couplings; TC6 gives the exact universal PPN expression. STO `proofs/correspondence.py` at the same pin (SHA-256 `fd52523ab6efea7e2cb7a7e1eaab53430623fb0a3d239d82f1ce5f9722beee8d`) records E8/E8b: a scale share (f) maps to γ=1−2f and the historic Cassini value is γ−1=(2.1±2.3)×10⁻⁵ at one sigma. Objectivity `proofs/scale.py` S1–S3 distinguishes a common rescaling of both mass origins (ratios unchanged) from spatially varying composition-sensitive mass ratios and gives (a_X=-c^2\partial_x\ln m_X). These conventions supply interpretation; no added empirical premise is introduced here.

## T01 · Kinetic coefficient and source/probe normalization

In DD natural units (c=\hbar=1), let (\varphi) and scalar charges (\alpha_E,\alpha_B) be dimensionless. Multiplying the canonical scalar kinetic term by (k>0) changes the static sourced equation to

\[
\nabla^2\varphi=\frac{4\pi G}{k}\alpha_E M\delta^3(\mathbf x),\qquad
\varphi(r)=-\frac{\alpha_E GM}{kr}.
\]

The second expression follows from (\nabla^2(1/r)=-4\pi\delta^3(\mathbf{x})), with the solution vanishing at spatial infinity. A probe whose mass varies as (m_B(\varphi)=m_B(1+\alpha_B\varphi)) has potential energy, to first order in the scalar field,

\[
V_B=-\frac{GMm_B}{r}+m_B\alpha_B\varphi
=-\frac{GMm_B}{r}\left(1+\frac{\alpha_E\alpha_B}{k}\right).
\]

Thus the scalar-exchange coefficient is (1/k). DD's action has (k=1) and coefficient one. Setting (k=1/2) produces coefficient two, but also changes the kinetic normalization and fails to reproduce the pinned DD action and equation 2. Source and probe supply one charge each; adding a separate factor two to their product is not an allowed normalization change without changing the action. This exact check is the preserved wrong-normalization negative control.

Restoring SI in the Newtonian potential gives (V=-GMm_B/r\,[1+\alpha_E\alpha_B/k]), energy in joules. In DD conventions (G\) has inverse-energy-squared units and (r^{-1}) energy units, so the natural-unit potential is also energy; (\varphi,\alpha,k) remain dimensionless. TC1's acceleration correction inherits the same coefficient. The field solution requires (r>0); the point source is represented distributionally at (r=0). No claim about nonlinear or strong fields follows.

## T03 · Exact Cassini inversion

The pinned E8b input is (\gamma-1=(2.1\pm2.3)\times10^{-5}) (one sigma). Its stated two-sigma lower endpoint is

\[
\gamma_{\rm low}=1+2.1\times10^{-5}-2(2.3\times10^{-5})=0.999975.
\]

Under the E8 map (\gamma=1-2f), for the stipulated nonnegative universal scale share (f\ge0), this means

\[
f\le f_{\max}=\frac{1-\gamma_{\rm low}}2=1.25\times10^{-5}=\frac1{80000}.
\]

TC6 instead writes the exact scalar relation (\gamma-1=-2d_g^2/(1+d_g^2)). Equating the two gives (f=d_g^2/(1+d_g^2)), not (f=d_g^2). This function is monotone for (d_g^2\ge0), so inversion yields

\[
d_g^2\le\frac{f_{\max}}{1-f_{\max}}=\frac1{79999}=1.2500156251953\ldots\times10^{-5}.
\]

Using the pinned TC5 normalization (d_g^2=2M_{\rm Pl}^2/M_*^2), the lower bound is

\[
\frac{M_*}{M_{\rm Pl}}\ge\sqrt{\frac{2(1-f_{\max})}{f_{\max}}}=399.997499992187451\ldots.
\]

The weak-(f) substitution (d_g^2\approx f_{\max}) instead gives (M_*/M_{\rm Pl}\approx400), a relative excess of (6.25005859436\times10^{-6}). The coupling-square linearization differs by relative (1.2500156252\times10^{-5}). Both are small at this endpoint, but the exact inverse is used above. At (f=0), the inverse gives (d_g=0) and the scale bound tends to (M_*/M_{\rm Pl}\to\infty), as expected. The reconstruction (1-2d_g^2/(1+d_g^2)=0.999975) is exact. This inherits E8b's historic input and confidence convention; it is not a present-day data analysis.

## Reproduction

Run `.venv/bin/python experiments/R82/normalization_check.py`. It proves the (1/k) coefficient symbolically including the (k=1/2) control, reconstructs the exact two-sigma endpoint, and compares exact and linearized inversions at 50 decimal digits. Successful output:

```text
PASS DD TC1 exchange coefficient 1/k; k=1/2 negative control returns 2
PASS exact E8b two-sigma inversion and endpoint reconstruction
gamma_low, fmax, d_g^2_max = 39999/40000 1/80000 1/79999
Mstar/M_Pl exact, linearized, linear relative excess = 399.997499992187451 400.0 6.25005859436e-6
d_g^2 linear relative correction = 1.2500156252e-5
```

A first check draft incorrectly attempted a symbolic limit using the constant numerical (f_{max}) as the limit variable; SymPy rejected that assertion. Replacing it with an independent symbolic (f\to0^+) variable fixed the test. The derivation itself was unaffected. Current run exits 0. No commits or upstream edits were made.
