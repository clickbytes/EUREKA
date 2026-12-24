# R218/F01 and F05 · Minimal electromagnetic coupling and conformal comparison

[Plan](PLAN.md) fd49406. Inputs: STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, S2, S3, E2 and T3; EUREKA P031/F01, [R177/F03](../R177/force.md) and [R217/F02](../R217/tidal.md), base 987dd05b4b823e9975eeaefc20c3f0b4e9d692c8. Minimal electromagnetic coupling, fixed charges and an external shared field are additional premises. The sources are read-only.

## F01 · Action and force

Use metric signature $(-+++)$ and $x^0=ct$. In a local inertial Cartesian frame take covector $A_\mu=(-\varphi/c,\mathbf A)$, with scalar potential $\varphi$ in volts, vector potential $\mathbf A$ in V s/m and signed constant charge $q$ in C. The field tensor is $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$. Thus

$$
F_{i0}=E_i/c,\qquad F_{ij}=\epsilon_{ijk} B_k,
\qquad
\mathbf E=-\boldsymbol\nabla\varphi-\partial_t\mathbf A,
\qquad \mathbf B=\boldsymbol\nabla\times\mathbf A.
$$

All components of $F$ have units tesla (V s/m²). Let a positive mass $m(x)$ be prescribed, $V=dx/d\lambda$ and $w=d\tau/d\lambda=\sqrt{-g(V,V)}/c>0$. The total action is

$$
S=\int(-mc^2w+qA_\mu V^\mu)\,d\lambda.
$$

Both integrated terms are in J s. Under $A\mapsto A+d\chi$, $\chi$ has units V s, and the change in action is $q[\chi]_{\rm endpoints}$, which does not affect the equations with fixed endpoints and fixed charge. The mechanical momentum is $mU_\mu$ while the canonical momentum is $mU_\mu+qA_\mu$.

Defining $U=V/w$, with $g(U,U)=-c^2$, the Euler–Lagrange equation yields

$$
\frac{d}{d\lambda}(mU_\mu+qA_\mu)
=-c^2w\partial_\mu m+
\frac{m}{2w}(\partial_\mu g_{\alpha\beta})V^\alpha V^\beta
+q(\partial_\mu A_\nu)V^\nu.
$$

Divide by $w$, expand the derivative of $A_\mu$, and move the metric derivative to the left as the Levi-Civita connection term. Then

$$
\nabla_U(mU_\mu)=-c^2\partial_\mu m+q F_{\mu\nu}U^\nu.
$$

Let $P^\mu{}_{\nu}=\delta^\mu{}_{\nu}+U^\mu U_\nu/c^2$. Expanding the derivative of mass gives the four-acceleration

$$
\boxed{
a^\mu=-c^2P^\mu{}_{\nu}\nabla^\nu\ln m
+\frac{q}{m}F^\mu{}_{\nu}U^\nu.}
$$

The dimension of each term is m/s². Log mass always denotes a derivative relative to a fixed mass unit. $P U=0$, so the mass term is orthogonal to $U$. The electromagnetic term is orthogonal since $U^\mu F_{\mu\nu}U^\nu=0$. Hence $g(U,U)$ is preserved. Neutral charge yields the R177 scalar force and constant mass yields the ordinary covariant Lorentz force. A spacetime-constant mass and $F=0$ give a geodesic. A mass gradient parallel to $U$ after raising indices has zero projected scalar force at that event. Time gradients can affect moving probes.

At rest in one flat inertial lab, $U=(c,0,0,0)$ and the spatial acceleration coincides with coordinate acceleration:

$$
\boxed{\mathbf a=-c^2\boldsymbol\nabla\ln m+\frac q m\mathbf E.}
$$

For a moving probe $F^i{}_{\nu}U^\nu=\gamma[\mathbf E+\mathbf u\times\mathbf B]^i$, where $\mathbf u$ is coordinate velocity, not four-velocity. This is the spatial proper-time force contribution; coordinate acceleration at nonzero velocity requires a separate conversion. The projected mass term can exchange energy and momentum with the prescribed mass field. No closed energy ledger or field equation for the scalar source has been assumed.

## F05 · Exact action and force comparison with one conformal metric

Let $m=m_0\Omega$, with $m_0>0$ constant and smooth dimensionless $\Omega>0$, and define $\widetilde g=\Omega^2 g$. Then $d\widetilde\tau=\Omega d\tau$. Keep electromagnetic one-form $A$ and charge $q$ fixed. The following actions agree on every time-oriented timelike path:

$$
-c^2\int m\,d\tau+q\int A
=-c^2\int m_0\,d\widetilde\tau+q\int A.
$$

Fixed endpoint variations then give identical paths as a consequence of action equality. To verify the dynamics, write $\phi=d\ln\Omega$, $\widetilde U=U/\Omega$ and note that $F^\mu{}_{\nu}$ uses one raised index, so $\widetilde F^\mu{}_{\nu}=\Omega^{-2}F^\mu{}_{\nu}$. The standard conformal connection difference follows directly from differentiating $\Omega^2g$:

$$
\widetilde\Gamma^\mu_{\alpha\beta}-\Gamma^\mu_{\alpha\beta}
=\delta^\mu_\alpha\phi_\beta+\delta^\mu_\beta\phi_\alpha-g_{\alpha\beta}\phi^\mu.
$$

Consequently

$$
\begin{aligned}
\widetilde\nabla_{\widetilde U}\widetilde U
&=\Omega^{-2}[a+U\phi(U)+c^2\phi^\sharp]\\
&=\Omega^{-2}\frac{q}{m_0\Omega}F^\sharp(U)
=\frac q{m_0}\widetilde F^\sharp(\widetilde U).
\end{aligned}
$$

Here $F^\sharp(U)$ means the one-index-raised tensor contracted with $U$. This establishes equivalence of the charged **test action and its force** with a constant mass in the conformal metric, conditional on the given transformation and charges. Fixed charges of different magnitudes do not interfere with the action identity. A common conformal metric for several species with prescribed positive constant reference masses requires every ratio $m_i/m_{i0}=\Omega$ so the neutral action densities agree at all timelike tangent vectors. If reference masses may be chosen freely this is possible exactly when all mass ratios are constant over the patch. This follows by cancellation of the identical one-form term from the proposed action equality. Equality of selected trajectories under different forces is a separate, weaker condition. Composition-dependent scale ratios generally obstruct a common action equivalence. The statement does not enforce transformation of arbitrary electromagnetic sources or matter constitutive laws.

## F05 · Maxwell control and source transformation

The external electromagnetic field is a two-form $F=dA$. In coordinate components it stays fixed under $\widetilde g=\Omega^2g$. The source-free equations in four dimensions are $dF=0$ and $d\star_g F=0$. The Hodge map on two-forms scales by $\Omega^{n-4}$ in $n$ dimensions. In four dimensions this factor equals one, so the source-free equations agree exactly under the conformal transformation. Direct coordinate verification uses

$$
\sqrt{|\widetilde g|}=\Omega^4\sqrt{|g|},\qquad
\widetilde F^{\mu\nu}=\Omega^{-4}F^{\mu\nu},
\qquad
\widetilde\nabla_\mu\widetilde F^{\mu\nu}
=\Omega^{-4}\nabla_\mu F^{\mu\nu}.
$$

With the above convention $A_0=-\varphi/c$ and action coupling $+q\int A$, the sourced Maxwell equation is $\nabla_\mu F^{\mu\nu}=-\mu_0 J^\nu$, equivalently $\nabla_\nu F^{\mu\nu}=\mu_0 J^\mu$, where $J^\mu=(c\rho,\mathbf j)$ in a local Minkowski frame. The sign follows from the static equation $F^{i0}=-E_i/c$ and $\nabla\cdot\mathbf E=\rho/\epsilon_0$, with $\mu_0\epsilon_0c^2=1$. If the same numerical $\mu_0$ is stipulated and the transformed sourced equations are to hold, their source must satisfy $\widetilde J^\mu=\Omega^{-4}J^\mu$. Then

$$
\widetilde\nabla_\mu\widetilde J^\mu=\Omega^{-4}\nabla_\mu J^\mu,
\qquad
\sqrt{|\widetilde g|}\widetilde J^\mu=\sqrt{|g|}J^\mu.
$$

The second identity implies matching directed charge flux on a shared coordinate hypersurface with the same orientation. The proper-frame charge density of a normalized observer scales by $\Omega^{-3}$, since $\widetilde U_\mu=\Omega U_\mu$ and $\rho_U=-g(J,U)/c^2$. These are required transformation laws conditional on holding $F$ and $\mu_0$ fixed. Free source-free Maxwell covariance doesn't by itself specify how a material source, charge density, current, boundary condition or detector law should transform. With a fixed nonzero vector current on the same coordinate basis the sourced equations generally fail after a nonconstant conformal change. A dynamical coupled solution needs its own source action and gravitational equations.

## Verification

Run `.venv/bin/python experiments/R218/action.py`. The control derives the flat one-dimensional coordinate Euler–Lagrange equation including a time-dependent mass and arbitrary potential, tests the sign of a static electric field, demonstrates gauge variation as a total derivative, and compares projected and conformal forces at exact symbolic coordinates. A four-dimensional coordinate divergence test checks the sourced scaling with a nonconstant conformal factor, a dimension-dependent density factor and a source-free example. The exact action proof and geometric assumptions above are additional to these controls. No data or claim of empirical electromagnetic equivalence is made.

The initial four-dimensional Maxwell control expected −2 for the temporal component of the divergence. That accounted for the chosen scalar potential but omitted the time-dependent third spatial potential, whose contribution is +1. The corrected exact expected sum is −1. The static electric sign is checked separately by the coordinate action. The correction changes the test expectation and does not change the derived sourced Maxwell convention or conformal identity.
