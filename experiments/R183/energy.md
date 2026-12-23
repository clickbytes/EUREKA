# R183/F03 · Integrating the least wall energy

[Plan](PLAN.md) · [R181](../R181/RUN-001.md). Write $W=\int_S\eta\,dA$ and $U=3pV=4\pi p a^2 b$. This is a wall-to-radiation ratio. The total-to-radiation ratio is $1+W/U$. All results below use the stated surface inequality with compression admitted.

## Reduction

For the reflection-symmetric axisymmetric average, cutting at colatitude $\theta$ balances the axial pressure force $p\pi a^2\sin^2\theta$ against the meridional resultant $2\pi a\sin\theta\,n_s b\sin\theta/\sqrt D$. The outward curvature equation $\kappa_s n_s+\kappa_\phi n_\phi=p$ then fixes the other tension. Put $x=\cos\theta$, $\lambda=b/a$, $d=D/a^2=\lambda^2+(1-\lambda^2)x^2$. Away from the poles, and there by continuity,

$$
n_s=\frac{pa\sqrt D}{2b},\qquad n_\phi=n_s(2-1/d).
$$

Both tensions are in N/m, the same units as surface energy density. Averaging cannot increase the operator norm relative to the average of the norms, so the averaged equilibrium gives a lower bound for all patterns at the same total energy. The continuous choice $\eta=\max(n_s,|n_\phi|)$ reaches this bound. Smooth attainability requires the separate F04 test.

Integrate $dA=a\sqrt D\,|dx|\,d\phi$ over azimuth and both hemispheres. Since $d>0$, the least ratio reduces to

$$
w(\lambda)=\frac{1}{2\lambda^2}\int_0^1\max\{d,2d-1,1-2d\}\,dx.
$$

## Switches and primitives

The maximum equals $2d-1$ for $d\ge1$, $d$ for $1/3\le d\le1$, and $1-2d$ for $d\le1/3$. A zero hoop tension at $d=1/2$ does not change the maximum. On oblate shapes the equator is the minimum of $d$. Compression first occurs for $\lambda<1/\sqrt2$ and the extra energy branch first appears for $\lambda<1/\sqrt3$. At the latter threshold the two limiting branches only touch at the equator. All finite shapes have $d=1$ at the poles.

Use $\int_0^1 d\,dx=(1+2\lambda^2)/3$. For the flattest regime put $x_* = \sqrt{(1-3\lambda^2)/(3(1-\lambda^2))}$. The excess over the $d$ integrand is supported on $0\le x<x_*$, giving

$$
\int_0^{x_*}(1-3d)\,dx=(1-3\lambda^2)x_*-(1-\lambda^2)x_*^3
=\frac{2}{3}(1-3\lambda^2)x_*.
$$

Consequently

$$
w(\lambda)=
\begin{cases}
(4\lambda^2-1)/(6\lambda^2), & \lambda\ge1,\\
(2\lambda^2+1)/(6\lambda^2), & 1/\sqrt3\le\lambda\le1,\\
(2\lambda^2+1)/(6\lambda^2)+(1-3\lambda^2)x_*/(3\lambda^2), & 0<\lambda<1/\sqrt3.
\end{cases}
$$

The exact controls for $\lambda=2,1,1/\sqrt2,1/\sqrt3,1/2$ are respectively $5/8,1/2,2/3,5/6,10/9$. At $1/2$ the crossing lies at $x_*=1/3$ and the extra term contributes $1/9$. The last two controls require a material model permitting compression. No material law is inferred.
