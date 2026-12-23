# R177/F03 · Force and conformal geodesics

[Plan](PLAN.md) · [R176](../R176/RUN-001.md). Write $m=m_0\Omega$ with $m_0>0$ constant and $\Omega>0$. Use $x^0=ct$ in metres, signature $(-+++)$ and the Levi-Civita connection of $g$. Take a future-oriented timelike curve with an increasing parameter $\lambda$, $V=dx/d\lambda$ and

$$
w=\frac{d\tau}{d\lambda}=\frac{\sqrt{-g(V,V)}}{c},\qquad
U=V/w,\qquad g(U,U)=-c^2.
$$

## Vary with fixed endpoints

Keep $w$ inside $\mathcal L=-mc^2w$ during variation. Setting $w=1$ before varying would lose its dependence on velocity. The derivatives are

$$
\partial_{V^\mu}\mathcal L=mU_\mu,\qquad
\partial_{x^\mu}\mathcal L=-c^2w\partial_\mu m+
\frac{m}{2w}(\partial_\mu g_{\alpha\beta})V^\alpha V^\beta.
$$

Divide the Euler–Lagrange equation by $w>0$. The metric derivative term moved to the left is precisely the connection correction for a covector, since
$\Gamma^\rho_{\alpha\mu}U_\rho U^\alpha=(\partial_\mu g_{\alpha\beta})U^\alpha U^\beta/2$.
Hence $\nabla_U(mU_\mu)=-c^2\partial_\mu m$. Set $\phi=d\ln\Omega$, and use $g$ to raise its index. Expanding the derivative gives

$$
a=\nabla_U U=-c^2\phi^\sharp-U\phi(U).
$$

Both terms have units of metres per second squared. Contraction with $U$ gives zero, preserving normalization. A constant scale gives geodesic motion. A gradient parallel to the velocity after index raising also gives zero projected force for that direction alone.

## Compare proper parameters

For $\widetilde g=\Omega^2 g$, $d\widetilde\tau=\Omega\,d\tau$ gives $\widetilde U=U/\Omega$ with $\widetilde g(\widetilde U,\widetilde U)=-c^2$. Substitution in the Levi-Civita formula yields
$\widetilde\Gamma^\mu_{\alpha\beta}-\Gamma^\mu_{\alpha\beta}=\delta^\mu_\alpha\phi_\beta+\delta^\mu_\beta\phi_\alpha-g_{\alpha\beta}\phi^\mu$.
Differentiating $U/\Omega$ contributes $-U\phi(U)$ inside the brackets, while the connection contributes $2U\phi(U)+c^2\phi^\sharp$. Thus

$$
\widetilde\nabla_{\widetilde U}\widetilde U
=\Omega^{-2}[a+U\phi(U)+c^2\phi^\sharp]=0.
$$

## Recover the moving-probe formula

In flat $(ct,z)$ coordinates write $V_z=dz/dt$, $\gamma=(1-V_z^2/c^2)^{-1/2}$, $T=\partial_t\ln\Omega$ and $G=\partial_z\ln\Omega$. The symbol $U$ here is a four-velocity. R176 used $U$ for the coordinate speed $V_z$. Now $U=\gamma(c,V_z)$, $\phi=(T/c,G)$ and $\phi(U)=\gamma(T+V_z G)$. The spatial equation gives
$\gamma^4 dV_z/dt=-c^2 G-\gamma^2 V_z(T+V_zG)=-\gamma^2(c^2G+V_zT)$.
This recovers the R176 coordinate acceleration for $|V_z|<c$,

$$
\frac{dV_z}{dt}=-(1-V_z^2/c^2)(c^2G+V_zT).
$$
