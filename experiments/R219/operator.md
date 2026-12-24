# R219/F01 and F05 · When does conformal mass absorption extend to scalar waves?

[Plan](PLAN.md) b2d325e. Inputs: STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2, E2, T2–T3, E6d and E11. EUREKA P031/F01, P036–P037, [R177/F03](../R177/force.md), [R218/F05](../R218/action.md) at the declared campaign base 987dd05 and the separate frozen protocols. The stipulated complex scalar wave equation is a new conditional model.

## F01 · Exact operator transformation

Use a smooth four-dimensional Lorentzian metric with signature $(-+++)$ and curvature convention $R(X,Y)Z=\nabla_X\nabla_Y Z-\nabla_Y\nabla_X Z-\nabla_{[X,Y]}Z$. Coordinates are in metres. Define

$$
D_{g,\xi,m}=\Box_g-\xi R_g-\frac{m^2c^2}{\hbar^2},
\qquad \Box_g f=\frac{1}{\sqrt{|g|}}\partial_\mu
(\sqrt{|g|}g^{\mu\nu}\partial_\nu f).
$$

Take a positive smooth dimensionless $\Omega$ and $\widetilde g=\Omega^2g$, $\widetilde\psi=\Omega^{-1}\psi$. The reference mass $m_0>0$ is constant, and $\xi$ is dimensionless and held fixed. Since $\widetilde g^{\mu\nu}=\Omega^{-2}g^{\mu\nu}$ and the volume density acquires $\Omega^4$, direct expansion of the divergence gives

$$
\Box_{\widetilde g}f=\Omega^{-2}\Box_gf+
2\Omega^{-3}g(\mathrm{grad}\Omega,\mathrm{grad} f),
\qquad
\Box_{\widetilde g}(\Omega^{-1}\psi)=\Omega^{-3}
[\Box_g\psi-\Omega^{-1}(\Box_g\Omega)\psi].
$$

For curvature, set $\phi=d\ln\Omega$. The connection difference is
$C^\rho_{\mu\nu}=\delta^\rho_\mu\phi_\nu+\delta^\rho_\nu\phi_\mu-g_{\mu\nu}\phi^\rho$.
Substitute into
$\widetilde R_{\mu\nu}=R_{\mu\nu}+\nabla_\rho C^\rho_{\nu\mu}-\nabla_\nu C^\rho_{\rho\mu}+C^\rho_{\rho\lambda}C^\lambda_{\nu\mu}-C^\rho_{\nu\lambda}C^\lambda_{\rho\mu}$.
In four dimensions this yields

$$
\widetilde R_{\mu\nu}=R_{\mu\nu}-2\nabla_\mu\phi_\nu
-g_{\mu\nu}\nabla_\rho\phi^\rho+2\phi_\mu\phi_\nu-2g_{\mu\nu}\phi^2.
$$

Contract with $\widetilde g^{\mu\nu}$ and use
$\nabla_\mu\phi^\mu+\phi^2=\Omega^{-1}\Box_g\Omega$.
The resulting scalar curvature is

$$
\Omega^2R_{\widetilde g}=R_g-6\Omega^{-1}\Box_g\Omega.
$$

Every curvature and wave-operator coefficient here has units m⁻². With $K=\Omega^{-1}\Box_g\Omega$ and $\mu_0=m_0c/\hbar$ an inverse length, the exact identity is

$$
\boxed{
D_{\widetilde g,\xi,m_0}(\Omega^{-1}\psi)
=\Omega^{-3}\left[D_{g,\xi,m}\psi+
\left(\frac{m^2c^2}{\hbar^2}-\Omega^2\mu_0^2+(6\xi-1)K\right)\psi\right].}
$$

The residual coefficient must vanish identically for operator equivalence on all smooth local test functions. Thus the general criterion is

$$
\frac{m^2c^2}{\hbar^2}=\Omega^2\mu_0^2+(1-6\xi)K.
$$

The right side must be positive for the positive mass arm. For $\xi=1/6$ this reduces to $m=m_0\Omega$. For the point-action substitution $m=m_0\Omega$, the general residual reduces to $(6\xi-1)K$. At any fixed $\xi\ne1/6$ exact equivalence with this substitution holds if and only if $\Box_g\Omega=0$. Curvature need not vanish for that exception, since $R_{\widetilde g}=\Omega^{-2}R_g$ then. These statements compare the same curvature coupling in both descriptions. Equality on one selected wave can occur when its zeros annihilate the residual locally; that is weaker than operator equality. Actual domain equivalence with boundaries or initial data requires carrying the data through the invertible field/metric map. Untransformed boundary conditions and detector couplings are not guaranteed equivalent.

### Exact checks in a flat background

For $g=\eta$, let $z$ denote a spatial coordinate and $\ell>0$ a fixed length. Use a patch on which $\Omega>0$. Then

| Profile | $K$ | $R_{\widetilde g}$ |
|---|---|---|
| constant positive $\Omega$ | 0 | 0 |
| $1+z/\ell$ | 0 | 0 |
| $1+z^2/\ell^2$ | $2/(\ell^2+z^2)$ | $-12\ell^4/(\ell^2+z^2)^3$ |
| $\ell/z$, $z>0$ | $2/z^2$ | $-12/\ell^2$ |

The affine profile changes the metric and yet gives zero scalar residual at every $\xi$. In curved spacetime the corresponding exception is the covariant wave equation for $\Omega$ rather than a statement of flatness. A direct Christoffel computation for a symbolic positive spatial profile confirms the sign and factor of six, and a separate time-dependent profile reverses the sign of the curvature derivative as required by the Lorentzian signature.

A weight $\Omega^w$ instead of $\Omega^{-1}$ gives

$$
\Box_{\widetilde g}(\Omega^w\psi)=\Omega^{w-2}\left[\Box_g\psi+2(w+1)\,g(\mathrm{grad}\ln\Omega,\mathrm{grad}\psi)+\Omega^{-w}(\Box_{\widetilde g}\Omega^w)\Omega^2\psi\right].
$$

The first-order term cannot be cancelled by curvature or mass terms. For nonconstant $\Omega$, an operator identity with a power weight (up to the overall factor) therefore forces $w=-1$.

## F05 · An exact obstruction for the stipulated field map, with Maxwell covariance

Keep the flat background $g=\eta$ and take $\Omega=\ell/z$ on $z>0$. Prescribe $m=m_0\Omega$ using $m_0c\ell/\hbar=\sqrt2$. This gives $m^2c^2/\hbar^2=2/z^2$. It can be represented by one of the positive two-scale mass laws, e.g. a pure row using this mass profile as its scale. For a real spatial wavenumber $k$ in m⁻¹,

$$
\psi=(z/\ell)^2\exp[ik(x^1-x^0)]
$$

solves $D_{g,\xi,m}\psi=0$ for every $\xi$, since $R_g=0$, the plane-wave contribution to $\Box_g$ cancels between $x^1$ and $x^0$, and $\partial_z^2(z/\ell)^2=2/\ell^2$. This is an exact local nonzero complex solution, without claims about normalizable global states, positive-frequency preparation or WKB validity. Transform it to $\widetilde\psi=(z/\ell)^3\exp[ik(x^1-x^0)]$. Direct substitution or F01 gives

$$
D_{\widetilde g,\xi,m_0}\widetilde\psi
=2(6\xi-1)\frac{z^3}{\ell^5}\exp[ik(x^1-x^0)].
$$

The expression vanishes at conformal coupling $\xi=1/6$. For minimal coupling $\xi=0$ it is nonzero everywhere on the patch.

This obstruction is for the stipulated map $\widetilde\psi=\Omega^{-1}\psi$ only. Take instead $\widetilde\psi=(z/\ell)^n\exp[ik(x^1-x^0)]=\Omega^{2-n}\psi$. Then

$$
D_{\widetilde g,\xi,m_0}\widetilde\psi=(n^2-3n+12\xi-2)\frac{z^n}{\ell^{n+2}}\exp[ik(x^1-x^0)].
$$

At $\xi=0$ this vanishes for $n=(3\pm\sqrt{17})/2$. So this massive solution does have a solution-by-solution image in the constant-mass minimal equation. That image does not come from an operator identity with a power weight. At affine positive $\Omega$, $K=0$ and the operator identity is restored at arbitrary $\xi$; this is an exact exception without taking a wavelength limit.

Under the separate classical assumption of source-free four-dimensional Maxwell equations, fixed two-form $F=dA$ obeys $dF=0$ and $d\star F=0$ in both metrics. For the same inverse-linear $\Omega$ background, the exact null plane field $A=A_0\cos[k(x^1-x^0)]dx^2$ with constant amplitude $A_0$ solves these equations in both descriptions because the Hodge map on two-forms is unchanged. For example its divergence in the conformal metric obeys
$\widetilde\nabla_\mu\widetilde F^{\mu\nu}=\Omega^{-4}\nabla_\mu F^{\mu\nu}=0$ as derived in R218/F05. The Maxwell model contains no mass-squared term. The same geometry therefore absorbs this scalar mass profile at conformal coupling. At minimal coupling it fails under the stipulated map $\widetilde\psi=\Omega^{-1}\psi$, while source-free electromagnetism retains its mapping. The Maxwell vector potential in this paragraph is independent of the neutral scalar solution. The case $k=0$ is allowed algebraically for the scalar; choose $k\ne0$ for a nonzero Maxwell field.

| Comparison | Condition in this model |
|---|---|
| Timelike point actions | $m=m_0\Omega$ |
| Scalar wave operator, general mass | F01 residual coefficient equals zero |
| Scalar wave operator with $m=m_0\Omega$ | $(6\xi-1)K=0$ |
| Free Maxwell field in four dimensions | positive smooth $\Omega$, fixed two-form and correspondingly mapped data |
| Joint massive-wave/Maxwell comparison with point-action substitution | $(6\xi-1)K=0$ and the declared wave and electromagnetic premises |

The example concerns operator and solution mapping. The local frequency $-U^\mu\partial_\mu S/\hbar$ for a prescribed observer and scalar phase action $S$ would transform by $\Omega^{-1}$ for an observer with $\widetilde U=U/\Omega$ and unchanged phase. Physical source preparation, detector coupling, clock transitions and amplitude normalization need their own calibrated laws to interpret this. Gauge-invariant Maxwell field flux and scalar phase-current flux are distinct measurements. The result introduces no universal quantum clock law or dynamics for $\Omega$.

## Reproduction and limits

Run `.venv/bin/python experiments/R219/operator_check.py`. The control computes scalar curvature directly from Christoffels, checks the scalar divergence identity for a nonflat starting metric and a general field, validates the four flat-background profiles and computes both scalar residuals for the explicit solution. It verifies Maxwell divergence of an independent plane field on the example background. These are exact local equations under the protocol, not an experiment or a claim that the scalar model follows from the STO principle.

The initial control filename `operator.py` shadowed Python's standard-library `operator` module, causing a circular import through SymPy's mpmath dependency before the symbolic calculation ran. Renaming it to `operator_check.py` fixed the import. The complete exact control then passed with Python 3.12.16 and SymPy 1.14.0. No mathematical expression was changed by this correction. The inverse Compton length $\mu_0$ used in F01 is distinct from the vacuum permeability denoted by the same symbol in R218; the Maxwell comparison here is source-free.
