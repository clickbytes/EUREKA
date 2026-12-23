# R87/T01–T02 · Pressure redistribution at fixed energy and radius

## Source model and charge normalization

Use the frozen flat leading-order construction at radius \(a>0\), with
fixed positive interior energy \(E_i=\epsilon V\), shell energy
\(E_s=4\pi a^2\eta\), \(V=4\pi a^3/3\), uniform isotropic interior
pressure \(p\), and shell tension \(\sigma=pa/2\). The signed trace source
for the stipulated mediator is \(T=T^\mu{}_\mu\), signature \((-+++ )\).
The interior density is \(T_i=-\epsilon+3p\). The shell integrated trace
is \(S_s=-E_s-2\sigma(4\pi a^2)=-E_s-3pV\). R86's correctly normalized
Yukawa charge is \(Q_\mu=4\pi\int r^2T(r)\,\mathrm{sinhc}(\mu r)dr\),
with exterior \(\psi=gQ_\mu e^{-\mu r}/(4\pi r)\). Define \(x=\mu a\),
\(h(x)=\sinh(x)/x\), and the uniform-ball form factor
\(f(x)=3(x\cosh x-\sinh x)/x^3\), continuously extended by \(f(0)=1\).
Then

\[
 Q_\mu(p)=(-E_i+3pV)f(x)+(-E_s-3pV)h(x).
\]

The p=0 and radiation \(p=\epsilon/3=E_i/(3V)\) preparations share
\((a,E_i,E_s,P=0)\). Their difference is
\(\Delta Q_\mu=E_i[f(x)-h(x)]\), exactly zero at \(\mu=0\), and begins
\(-E_i x^2/15+O(x^4)\), since \(f=1+x^2/10+O(x^4)\) and
\(h=1+x^2/6+O(x^4)\). The total integrated trace is \(-E_i-E_s\) at
every pressure. Thus this contrast concerns radial redistribution and
finite-range weighting, not a change in the massless monopole.

For general two pressures, \(\Delta Q=3V\Delta p[f-h]\). We assume \(p\geq0\). The interior DEC requires \(|p|\leq\epsilon\), and shell surface DEC
requires \(\eta\geq|\sigma|=pa/2\), or \(p\leq 2E_s/(3V)\). Choose
\(E_i=E_s=1,a=1\) for explicit controls: radiation pressure
\(p=1/(3V)\) obeys both bounds and has positive total energy. More generally
the radiation endpoint is allowed when \(E_i\leq2E_s\). Pressure remains a
constitutive input; this idealized force-balanced family is not evidence
that a material can be reversibly tuned along this path.

## Linearized weak metric

In asymptotically flat static linearized GR, define \(g_{00}=-(1+2U)\),
with \(\nabla^2 U=4\pi G(T_{00}+T_{11}+T_{22}+T_{33})\) and \(U(\infty)=0\).
The active density is \(\epsilon+3p\) in the interior. On the shell its
integrated value is \(E_s-2\sigma(4\pi a^2)=E_s-3pV\). Their sum is
\(E_i+E_s=E\), so every complete spherical preparation has
\(U_{out}(r)=-GE/r\), independent of pressure. Both total energy and the
exterior weak time potential are matched. The reference time is fixed at infinity.

At an interior radius \(0\leq r<a\), the shell is a spherical layer with
potential \(-G(E_s-3pV)/a\). Integrating the uniform interior source gives

\[
 U_{in}(r)=-4\pi G(\epsilon+3p)(a^2/2-r^2/6)
             -G(E_s-3pV)/a.
\]

The pressure-dependent difference from p=0 is
\(\Delta U_{in}(r)=2\pi Gp(r^2-a^2)\); it vanishes at the boundary and
differs in the interior. If shell stress is omitted, the inferred exterior
potential becomes \(-G(E+3pV)/r\), spuriously pressure dependent. This
missing-wall control is not a conserved complete apparatus and cannot
replace the total-source result. The first-order metric neglects
self-gravitating re-equilibration and scalar backreaction.

## Verification

`pressure_check.py` checks exact form factors, integrated trace and active
mass, both DEC bounds, p=0 and radiation cases, interior potential and its
boundary match, the missing-wall failure, and 50-digit quadrature against
the closed form. It uses no upstream execution or external data. All
mediator-response statements remain conditional on the frozen Helmholtz
ansatz; the weak metric is a first-order field of the prescribed source.

[Revision R207/F05](../R207/F05.md) separates the pressure sign assumption from DEC and the fixed component split from a fixed total alone.
