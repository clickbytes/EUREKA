# R149 · A vacuum Maxwell realization of directional stress ambiguity

## Result and scope

Consider vacuum Maxwell theory in SI units on a fixed ball \(V=B_R(0)\). Let \(0<a<R\), and let \(\psi:[0,\infty)\to\mathbb R\) be a nonzero smooth function supported in \([0,a)\), with \(\psi(r)=\Psi(r^2)\) near zero for smooth \(\Psi\). For a unit vector \(n\), set

\[
 \phi_n(x)=\psi(|x|),\qquad E_n(x,0)=\nabla\phi_n(x)\times n,
 \qquad B_n(x,0)=0.
\]

These are smooth, compactly supported, divergence-free electric initial fields. Compare \(n=e_z\) and \(n=e_x\). Their total energies, volume-averaged scalar pressures, initial total momenta, and complete outer traction histories agree for \(0\le t<T<(R-a)/c\), while their integrated directional stresses differ at \(t=0\) and on some nonzero interval after it. This establishes a Maxwell realization of the boundary-data ambiguity, for this field class and this time window. It does not construct an elastic wall or claim a stationary object.

Use energy density \(u=\epsilon_0|E|^2/2+|B|^2/(2\mu_0)\), momentum density \(g=\epsilon_0 E\times B\), Maxwell stress \(T_{ij}=\epsilon_0(E_iE_j-|E|^2\delta_{ij}/2)+\mu_0^{-1}(B_iB_j-|B|^2\delta_{ij}/2)\), and outward momentum flux \(\Pi=-T\). Then \(\partial_t g_i+\partial_j\Pi_{ij}=0\), and \(\partial_tu+\nabla\cdot S=0\), with \(S=E\times B/\mu_0\). Here \(T,\Pi\) are Pa, \(g\) is kg m\(^{-2}\) s\(^{-1}\), and \(\int_V\Pi\,dV\) is J. Define scalar pressure as \(p=\operatorname{tr}\Pi/3=u/3\); no local isotropy is implied.

## Initial tensor calculation

Write \(q(r)=\psi'(r)/r\), smoothly extended through zero. For \(n=e_z\), direct differentiation gives \(E_z=0\), \(E_x=q y\), and \(E_y=-q x\). Radial symmetry gives

\[
 A=\int_V E_x^2dV=\int_V E_y^2dV
 =\frac{4\pi}{3}\int_0^a r^4 q(r)^2dr>0,
 \qquad \int_V E_xE_y dV=0.
\]

Thus \(\int E_iE_jdV=A\operatorname{diag}(1,1,0)\), and

\[
 \int_V T^{(z)}dV=\epsilon_0 A\operatorname{diag}(0,0,-1),
 \qquad \int_V \Pi^{(z)}dV=\epsilon_0 A\operatorname{diag}(0,0,1).
\]

Rotating the whole preparation through a right angle to \(n=e_x\) preserves the energy-density profile under the same rotation, and preserves its integral \(U=\epsilon_0 A\) in J; it does not assert equal pointwise \(|E|^2\) at fixed coordinates. The rotated tensor is \(\int\Pi^{(x)}dV=\epsilon_0 A\operatorname{diag}(1,0,0)\). In the chosen order \(I(t)=\int_V(\Pi^{(z)}-\Pi^{(x)})dV\), so \(I(0)=\epsilon_0 A\operatorname{diag}(-1,0,1)\), in particular \(I_{zz}(0)=+\epsilon_0 A\). Both preparations have \(\int p dV=U/3\), where \(U=\epsilon_0 A\) is their common conserved total field energy. Both have \(\int g dV=0\) initially.

**R202/F02 SI correction.** The original text at c6efa58 called the energy integral \(A\). Here \(A\) is a transverse squared-field integral in V² m. The energy includes the factor \(\epsilon_0\) as in [P095 §05](../../papers/P095/paper.pdf). See the [independent derivation](../R202/F02.md).

## Maxwell evolution and boundary

The vacuum initial-value problem is
\[
 \partial_tE=c^2\nabla\times B,\quad \partial_tB=-\nabla\times E,
 \quad \nabla\cdot E=\nabla\cdot B=0.
\]
The divergence constraints hold initially: \(\nabla\cdot(\nabla\phi\times n)=0\), and \(B=0\). The smooth compactly supported data therefore evolve as the smooth vacuum Maxwell solution; the constraints are preserved by taking the divergence of both evolution equations. Finite propagation speed \(c\) puts the support at time \(t\) inside \(B_{a+c|t|}\). Since \(a+cT<R\), fields vanish in a neighborhood of the wall for all \(0\le t\le T\), so the complete traction \(\Pi n_{\partial V}\) is identically zero for both preparations, pointwise and for all times in the interval. Integrating the local energy law gives conserved \(U\); hence the volume-averaged scalar pressure \(U/(3|V|)\) agrees at every such time.

The solution is smooth in time and space, so \(I(t)=\int_V(\Pi^{(z)}-\Pi^{(x)})dV\) is continuous. Since \(I_{zz}(0)=+\epsilon_0 A\), continuity gives an \(\eta>0\), \(\eta\le T\), on which \(I_{zz}(t)>0\). Consequently the time-integrated difference has \(\int_0^\eta I_{zz}(t)dt>0\). No numerical estimate of \(\eta\) is claimed. This continuity argument supplies finite-time persistence without a simulation or a stationary-boost argument.

## Controls and relation to R145

Zero field gives zero energy, pressure, traction, momentum, and stress in every direction. If \(\psi\) is time-independent as a potential in the initial-data specification, it still does not make the Maxwell solution stationary: with \(B(0)=0\), stationarity would require \(\nabla\times E=0\), whereas this compact nonzero field has a nonzero curl somewhere (a compact harmonic field would vanish). A truly stationary compact vacuum field in a simply connected ball is therefore not a substitute witness. The proposed pair uses transient free evolution only.

R145's smooth perturbation satisfies the balance equations but was not a Maxwell field. Here the fields satisfy Maxwell's PDE and the tensor identity by construction. At each point Maxwell stress has the fixed quadratic form above and trace \(\operatorname{tr}\Pi=u\). In R145's witness, \(\delta\Pi=\epsilon\phi D\) has zero trace but \(\delta u=\tfrac12\epsilon t^2D:\nabla^2\phi=4\epsilon t^2(x^2-y^2)\) in the unit-ball coordinates, which is not identically zero for nonzero \(t\). Thus that pair fails the necessary Maxwell identity \(\operatorname{tr}\Pi=u\), independently of any PDE check. Its independently specified \(g,u,\Pi\) are not constrained to arise from one pair \((E,B)\). This rejects treating the R145 perturbation itself as a Maxwell witness while retaining the R145 balance-equation result.

The only measured equality claimed is equality of these specified scalar summaries and boundary histories. Directional integrated stress remains distinguishable in principle by a directional stress measurement. Material wall response, sources or forces outside the ball, and inference from finite-resolution pressure measurements are outside scope.

## Independent balance check

Here free-space initial data with zero charge and current everywhere are restricted to the ball. A perfect conducting wall also sees zero fields until the support arrives. Pointwise initial g is zero in both preparations. Initial field orientation is unknown. Specifying both initial fields and the same closed homogeneous boundary instead forces coincidence by the energy identity on the difference. Equal averaged pressure is weaker than equal pressure at each spatial point. Using the first moment in R145 §3 and R144 (the tensor version of SPECIAL-THEORY-OF-OBJECTIVITY docs/moving-calorimeter.md at 27f8d86), zero outer flux and force give
$$\int_0^T I_{zz}(t)\,dt=\Delta\int z(g_z^{(z)}-g_z^{(x)})\,dV.$$
Both sides are J s. The initial slope of the right-hand moment is positive, which is consistent with the wall record. It is the field contribution that differs. No difference of intrinsic wall material properties was inferred.
