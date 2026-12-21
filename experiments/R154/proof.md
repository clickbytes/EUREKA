# R154 · Pressure maps, flux moments and Maxwell stress

P095/F04 and [R149](../R149/proof.md) at fccf67e. Use SI in the same fixed lab ball of radius R, smooth source-free initial data supported inside radius $a<R$, $0\le t\le T<(R-a)/c$. Preparations are unknown. Maxwell evolution is unique for specified complete initial fields. Both curl equations and the divergence constraints imply the wave equation with propagation speed $c=1/\sqrt{\epsilon_0\mu_0}$ for each component. Thus both fields vanish near the wall over this interval. No wall response or stationary slicing assumption is used.

## Boundary identity

Write $u=(\epsilon_0 E^2+B_m^2/\mu_0)/2$, $S=E\times B_m/\mu_0=c^2g$, $\Pi=-T=uI-\epsilon_0 EE^T-B_m B_m^T/\mu_0$, $p=\operatorname{tr}\Pi/3=u/3$. With outer normal n put $b_{ij}=\oint x_i x_j S\cdot n\,dA$. Multiplying $\dot u=-\nabla\cdot S$ by $x_ix_j$ gives
$$\dot I_{ij}=\int(x_i S_j+x_j S_i)\,dV-b_{ij},\qquad I_{ij}=\int x_i x_j u\,dV.$$
Use $\dot g_j=-\partial_k\Pi_{jk}$ and integrate each linear weight by parts. Symmetry gives
$$I''_{ij}=2c^2\int\Pi_{ij}\,dV-c^2\oint[x_i(\Pi n)_j+x_j(\Pi n)_i]\,dA-\dot b_{ij}.$$
Hence in this class
$$\int\Pi_{ij}\,dV=\frac{3}{2c^2}\frac{d^2}{dt^2}\int x_i x_j p\,dV\quad(\mathrm J).$$

A full u history supplies $\nabla\cdot S$ and total outward power $-\dot U$, not generally its angular distribution. On a sphere this fixes the trace of b. Nonzero traction alone cannot specify energy flux (reverse the magnetic field at an instant). In vacuum $\Pi S=uS$ by orthogonality, so even the special zero-traction implication for normal power requires a constitutive argument. Here both vanish by support. R155 can drop side terms only within the empty wall interval, including any wedges between cuts. Knowing the stress integral does not supply flux on arbitrary interior surfaces.

A small additive moment error $\epsilon\sin(\omega t)$ can give curvature error $\epsilon\omega^2$. Thus differentiation on unrestricted noisy records is unstable in uniform norm. This does not construct an allowed Maxwell field for each error. A derivative bound or instrument bandwidth would be extra information.

## Three data classes

1. **Mean history.** R149 fields $E_n=\nabla\psi\times n$ give the same total U and zero wall data after rotation. For $n=e_z$ the integrated zz flux is U. For $n=e_x$ radial symmetry gives $\epsilon_0\int E_z^2=U$ so it is zero. In that order $\Delta I''_{zz}=2c^2 U$. The mean identifies neither local nor integrated directional stress.
2. **Snapshot.** Choose torus major radius B and $0<r_0<r_1<B$, $B+r_1<a$. Put $H=B+r\cos\theta$, positions $(H\cos\phi,H\sin\phi,r\sin\theta)$, scale factors $(1,r,H)$. Set $A=f(r)e_\phi/H$, $C=f(r)e_\theta/H$ for nonzero smooth compact support in $(r_0,r_1)$. Both electric initial fields extend smoothly by zero and have zero initial magnetic field. The divergence numerator is $\partial_r(rHE_r)+\partial_\theta(HE_\theta)+\partial_\phi(rE_\phi)$, identically zero for each. Equal pointwise norms give the same pressure snapshot, $U=\pi\epsilon_0\int r f^2/H\,dr\,d\theta$. Yet
$$\int(\Pi_{zz}^A-\Pi_{zz}^C)=2\pi\epsilon_0\int r f^2\cos^2\theta/H\,dr\,d\theta>0.$$
The local difference is also nonzero on an open set. Their histories must differ by the moment identity.
3. **Map history.** Instead take $(A\pm C)/\sqrt2$. For cylindrical radius s and axial coordinate z, the axisymmetric curl has components $(-\partial_z E_\phi,\partial_z E_s-\partial_s E_z,s^{-1}\partial_s(sE_\phi))$. It interchanges azimuthal and meridional subspaces, extending by smoothness across the axis. The equations $\dot E=c^2\nabla\times B_m,\ \dot B_m=-\nabla\times E$ preserve each paired sector by uniqueness. A evolves with azimuthal E and meridional magnetic field, C with the opposite assignment. Their respective electric fields remain orthogonal and so do their magnetic fields. Linearity gives identical u everywhere for both signs throughout the interval. Initially the local stress difference is $-\epsilon_0(AC^T+CA^T)$ with nonzero $\phi\theta$ entry $-\epsilon_0 f^2/H^2$. The full symmetric cross term averages to zero in Cartesian coordinates around each azimuth, since the azimuthal–radial product is antisymmetric after averaging and the azimuthal–axial product averages to zero. This applies also to the later sector pairs. Independently the moment identity forces equal integrated tensors. Thus history fixes the integral but leaves local directional stress ambiguous.

These are analytical tests of the supplied torus proposal. R149 provides the conventions. No scalar isotropic material or laboratory field realization is inferred.
