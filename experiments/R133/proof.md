# R133 · Integrated stress, boosts, and closure

## Variables and transformation

Work in flat spacetime with signature $(-,+,+,+)$ and $x^0=ct$. In a selected rest frame let the symmetric stress-energy tensor be stationary with $T^{0i}=0$. Assume finite energy and first spatial moments. Define
$$E_0=\int T^{00}\,d^3x,\qquad \Sigma_{ij}=\int T^{ij}\,d^3x.$$
The matrix $\Sigma$ is symmetric. Its entries, as well as $E_0$, are in joules. Under a uniform boost of speed $\beta c$ in unit direction $n$, the moving slice has volume element $d^3x'=d^3x/\gamma$, $\gamma=(1-\beta^2)^{-1/2}$. Direct tensor transformation gives
$$
E'=\gamma(E_0+\beta^2 n^T\Sigma n),\qquad
cP'_\parallel=\gamma\beta(E_0+n^T\Sigma n),\qquad
c\mathbf P'_\perp=\beta\big(\Sigma n-(n^T\Sigma n)n\big).
$$
At $\beta=0$, $E'=E_0$ and $\mathbf P'=0$, regardless of integrated stress. Relative to the four-vector result based on $E_0$, the longitudinal momentum residual is $\gamma\beta\Sigma_{nn}$; the transverse residual is $\beta(\Sigma n-\Sigma_{nn}n)$. A nonzero spatial stress is observable through some boost direction, but no single component or direction is sufficient in general.

## Isotropic radiation and an anisotropic field

For isotropic radiation in its rest frame, $\Sigma=(E_0/3)I$. Then
$$E'=\gamma E_0(1+\beta^2/3),\qquad c\mathbf P'=(4/3)\gamma\beta E_0 n.$$
This is the familiar field-only $4/3$ momentum factor. A confining wall is outside this subsystem; the result does not say that the closed apparatus fails to transform as a four-vector.

For an idealized bounded field region with a static electric field of integrated energy $W>0$ and uniform orientation at 45 degrees in the $x$-$y$ plane, the Maxwell spatial stress in this convention is
$$\Sigma_{\rm EM}=W\begin{pmatrix}0&-1&0\\-1&0&0\\0&0&1\end{pmatrix},\qquad \operatorname{tr}\Sigma_{\rm EM}=W=E_0.$$
The field is specified only in that finite subsystem; its boundary charges, supporting material, and external field are outside the subsystem. This is not a globally localized source-free electrostatic solution. The four-dimensional Maxwell trace is zero, consistent with P036/F03. A boost along $x$ gives $E'=\gamma W$, $cP'_x=\gamma\beta W$ but $cP'_y=-\beta W$. Thus the longitudinal $x$ momentum alone matches the four-vector value while a transverse momentum exposes the omitted stress. The same holds with $x,y$ interchanged.

For the abstract symmetric-matrix limitation, $\Sigma=S(e_xe_y^T+e_ye_x^T)$ has zero diagonal and nonzero off-diagonal entries. Longitudinal checks along all three coordinate axes see $n^T\Sigma n=0$ and miss it. This matrix is a linear-algebra counterexample, not a claim that it is the stress of a positive-energy Maxwell field. An off-axis direction $(e_x+e_y)/\sqrt2$ detects it.

For an arbitrary symmetric $3\times3$ integrated stress, six independent longitudinal readings are necessary in general because the space has six dimensions, and sufficient: use $e_x,e_y,e_z$ and $(e_x+e_y)/\sqrt2,(e_x+e_z)/\sqrt2,(e_y+e_z)/\sqrt2$. The first three give diagonal entries; the latter three recover each off-diagonal entry. If the full three-vector momentum is measured, three independent boost directions suffice because their transverse and longitudinal residuals recover the columns of $\Sigma$; two directions cannot suffice for arbitrary $\Sigma$ since a nonzero $ww^T$ can annihilate both.

## When total integrated stress vanishes

Let $T^{\mu\nu}$ instead describe the complete stationary device: field, walls, supports, and any interacting material. Require a symmetric conserved tensor, $\partial_\mu T^{\mu i}=0$, finite energy and first moments on the common rest-frame slice, and a vanishing weighted surface traction at spatial infinity (or an explicit closed boundary included in the system). Multiplying conservation by $x^j$ and integrating gives
$$\partial_0\int x^jT^{0i}\,d^3x+\oint x^jT^{ki}n_k\,dS-\int T^{ji}\,d^3x=0.$$
Stationarity and the stated boundary condition imply $\Sigma^{ji}_{\rm total}=0$. Therefore the total boosts satisfy $E'=\gamma E_{0,\rm total}$ and $c\mathbf P'=\gamma\beta E_{0,\rm total}n$. This is a closure theorem for the whole, not a property of the electromagnetic field sector alone. If walls or supports are omitted, their boundary forces and stresses must not be silently set to zero.

The proof uses tensor transformation and conservation, not a free-particle Hamiltonian or a detector model. Objectivity's physical-sector proposal is representation context, not evidence for a new sector; P070's receiver example likewise keeps an open subsystem distinct from the isolated total. No simulation or physical measurement is used.
