# R132 proof · Pressure on a shell and the unknown core

## Model and shell identity

On a spherical shell $a\le r\le b$ with $a>0$, assume isotropic Newtonian hydrostatic equilibrium, fixed $G>0$, no rotation or external body force, and a $C^1$ nonincreasing pressure $P(r)$. Let the enclosed mass be $m(r)$ and the continuous nonnegative density be $\rho(r)$. The equations are

$$m'(r)=4\pi r^2\rho(r),\qquad P'(r)=-\frac{Gm(r)\rho(r)}{r^2}.$$

Eliminating $\rho$ gives

$$\frac{d(m^2)}{dr}=2mm'=-\frac{8\pi}{G}r^4P'(r).$$

Therefore the observed pressure fixes only the squared-mass increment

$$S(r)=\frac{8\pi}{G}\int_a^r s^4[-P'(s)]\,ds,\qquad m(r)^2=m_a^2+S(r),\quad m_a=m(a).$$

Units: $P'$ is Pa/m, $G$ is m$^3$ kg$^{-1}$ s$^{-2}$, so $S$ is kg$^2$. No centre term can be set to zero when $a>0$.

## Exact image and mass range

For every chosen finite $m_a>0$, the shell solution is

$$m(r)=\sqrt{m_a^2+S(r)},\qquad \rho(r)=\frac{-r^2P'(r)}{G\sqrt{m_a^2+S(r)}}.$$

It is continuous and nonnegative. It reproduces both hydrostatic equations. Conversely, every solution with positive core mass has this form. If a core mass is independently known, the outer mass is uniquely $m(b)=\sqrt{m_a^2+S(b)}$.

If the core is unknown and only constrained to be nonnegative, the formal shell image is parameterized by $m_a\ge0$ and the same equations. The zero-core endpoint is admissible exactly when the limiting density

$$\lim_{r\downarrow a}\frac{-r^2P'(r)}{G\sqrt{S(r)}}$$

exists, is finite, and can be assigned continuously at $a$ (with the zero-density flat branch treated directly). Thus the sharp outer-mass range is $[\sqrt{S(b)},\infty)$ when that zero-core endpoint is regular, and $(\sqrt{S(b)},\infty)$ when it is singular. There is no finite upper bound from shell pressure alone. These are shell-model ranges; they do not prove that every boundary mass has a regular, stable, isotropic physical core. An equation of state and a core model could narrow them.

At an interior radius $r_0>a$ with $S(r_0)>0$ and $P'(r_0)<0$, the pointwise density across the core family decreases strictly with $m_a$:

$$0<\rho(r_0;m_a)<\rho(r_0;0)=\frac{-r_0^2P'(r_0)}{G\sqrt{S(r_0)}}\quad(m_a>0).$$

The zero-core upper endpoint is included only when the boundary regularity condition above holds. The lower endpoint zero is approached as $m_a\to\infty$, not reached at finite core mass. If $P'(r_0)=0$, the density is zero for every admissible core at that point. With known $m_a$, the density profile is unique.

## Boundary and flat-gradient cases

If $P'(a)<0$, then $S(r)\sim (8\pi/G)a^4[-P'(a)](r-a)$. For $m_a=0$, $\rho$ diverges as $(r-a)^{-1/2}$, violating continuity on the closed shell. So the lower outer-mass endpoint is only an infimum in this case.

If $P'(a)=0$, zero core is not automatically regular; the displayed limit is the criterion. For example $P(r)=P_0-\kappa(r-a)^2/2$ gives $S(r)\sim4\pi\kappa a^4(r-a)^2/G$ and a finite limiting density $\sqrt{\kappa}/(2\sqrt{\pi G})$. A flat pressure profile has $S=0$, $m(r)=m_a$ and $\rho=0$ on the shell; it supplies no core mass information. These cases distinguish a zero inner mass from an assumed vacuum-centre continuation.

## One local reading repairs the shell ambiguity

At an interior point $r_0$ with $P'(r_0)<0$, one calibrated density reading $\rho_0>0$ determines

$$m(r_0)=\frac{-r_0^2P'(r_0)}{G\rho_0},\qquad m_a^2=m(r_0)^2-S(r_0).$$

The reading is feasible iff $m(r_0)^2\ge S(r_0)$ and the resulting core endpoint is regular. Equality gives $m_a=0$ and is allowed only under the boundary limit condition. A value below $S(r_0)$ is impossible. A local enclosed-mass reading gives the same inversion directly. A reading where $P'=0$ cannot calibrate the mass. Once $m_a$ is set, the outer mass follows from $S(b)$.

## Exact control profile and scope

For $P(r)=P_0-\kappa(r-a)$ with $P_0>\kappa(b-a)>0$,

$$S(b)=\frac{8\pi\kappa}{5G}(b^5-a^5).$$

The same pressure shell with two positive core masses $1$ kg and $2$ kg has outer mass squares differing by $3$ kg$^2$. With zero core the inner density diverges. The quadratic flat-gradient profile above instead has a finite zero-core boundary density. These are exact controls, not fitted bodies.

P025/P027 are relativistic TOV controls and are not substituted for the Newtonian shell equations here. The pinned SIRA mass inverse integrates pressure from a regular centre, assumes monotone pressure and matter-only Newtonian equilibrium; it does not license dropping the unknown inner mass for a shell beginning at $a>0$. MATTER I-0005 is used only as context on keeping unknown, absent, inapplicable and contradictory states distinct. No upstream code was run. No whole-body core realizability, equation of state, relativistic correction, empirical support or novelty is claimed.

### Coordinator clarification on initial plateaus

If S stays zero on a nontrivial initial segment [a,d] and then increases, zero core forces m and density to vanish throughout that segment by the mass equation. The displayed positive-S ratio applies beyond d and must have right limit zero at d. A finite nonzero limit, admissible at an isolated left endpoint, would make a jump at an interior onset. Continuity then suffices by integrating the mass equation from the onset. The zero-core test at a alone presupposes S positive immediately beyond a. A fully flat shell was treated separately.
