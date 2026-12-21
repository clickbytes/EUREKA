# R85/T04 · Boundary, wall and finite-window audit

## Result and scope

For a fixed finite volume \(\Omega\), flat-frame momentum conservation
\(\partial_t g_i+\partial_jT^{ji}=0\), and centroid \(X(t)\), define
\(G_\Omega=\int_\Omega(x-X)\cdot g\,d^3x\) and the signed weighted surface
traction \(B_\Omega=\oint_{\partial\Omega}(x-X)_iT^{ji}n_j\,dA\). Direct
integration by parts gives

\[
 \dot G_\Omega=\int_\Omega T^{ii}\,d^3x-B_\Omega-\dot X\cdot P_\Omega,
 \qquad L_\Omega=\int_\Omega(T^{00}-T^{ii})d^3x
 =E_\Omega-\dot X\cdot P_\Omega-\dot G_\Omega-B_\Omega.
\]

Repeated spatial indices are summed. In the closed rest frame, with vanishing
weighted boundary traction, this is STO's \(L=E-\dot G\). Its time-window
form is \(\int_{t_1}^{t_2}Ldt=E\Delta t-(G_2-G_1)\) when E is constant.
Matched endpoint G removes the correction; mismatched endpoints leave it.
For a finite subsystem, \(B_\Omega\) must also be retained. No stationary
limit was used to obtain these statements.

## Cavity control

Take a static isotropic interior with energy density \(\epsilon\), pressure
\(p\), volume \(V=4\pi a^3/3\), and a thin spherical shell with surface
tension \(\sigma\) (positive tension means negative tangential stress).
Cutting through a hemisphere balances pressure force \(p\pi a^2\) against
the tension force \(2\pi a\sigma\), hence \(\sigma=pa/2\). The interior
spatial stress trace integrates to \(3pV\); the shell has two tangential
stresses and contributes \(-2\sigma(4\pi a^2)=-3pV\). Thus total spatial
stress integrates to zero, and the closed static system has \(L=E_{tot}\).
This applies at \(p=0\) (zero tension) and for radiation \(p=\epsilon/3\).
The shell energy is not fixed by force balance: its surface energy density,
thickness, equation of state and any other support energy are independent
constitutive inputs. Therefore equality of total energy between two cavity
preparations cannot be asserted without matching those inputs or adjusting
the preparation. The trace cancellation does not erase the interior field
contrast as a local measurement; it cancels it in the complete static
integral when the support stress is included.

## Periodic and open controls

R84's periodic pair at \(m=3\) has equal \((E,\mathbf P)=(100,0)\) but
integrated field traces \(-100\) and \(-36\). This is an open field-only
comparison: periodic boundary conditions do not supply a localized isolated
support shell, and the coordinate-weighted virial integration cannot discard
the boundary contribution on a torus. An isotropic cavity cannot inherit the
anisotropic stress of this counterpropagating pair. No whole-apparatus trace
or frequency shift follows from the R84 contrast alone.

An externally supported subsystem likewise has nonzero boundary traction in
general. Omitting its support stress or surface traction breaks the closed
identity. Count interior, field, shell and support tensors once each; do not
add a separate “wall correction” after they are already part of the total
tensor. The three boundary statuses are consequently distinct: the interior
contrast can survive inside, its value across a cut needs the traction and
support accounting, and the static closed virial sum cancels the pressure
part in this isotropic example. For a finite time window the endpoint-G
term remains unless matched; stationary balance alone says nothing about
unequal endpoint G.

## Verification and pinned input

`boundary_check.py` checks the integration-by-parts identity symbolically,
hemisphere balance and stress cancellation exactly, and the R84 totals.
Inputs read at their frozen revisions: STO
`27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/moving-calorimeter.md`
SHA-256 `b6671610f48f1cb5f0cfda445f67056e8c8c343586b7581f17da103246c44916`,
`proofs/correspondence.py` SHA-256
`fd52523ab6efea7e2cb7a7e1eaab53430623fb0a3d239d82f1ce5f9722beee8d`;
R84 modes are from the repository input at baseline `ab592546842e8b77a407c1612b2b73b24e99d92d`.

This is a classical flat-space stress accounting result. It supplies neither
a local clock coupling nor a constitutive model for shell energy, and it
does not identify the trace of an unspecified localized preparation.
