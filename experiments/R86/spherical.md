# R86/T01–T02 · Spherical finite-range charge

## Conditional model

Assume the frozen plan's static flat-space ansatz
\((\nabla^2-\mu^2)\psi=-gT\), \(\mu\geq0\), and the decaying Green
function. For a spherical compact signed trace density \(T(r)\), the exterior
solution for \(r\geq R\) is

\[
 \psi(r)=g\frac{e^{-\mu r}}{4\pi r} Q_\mu,\qquad
 Q_\mu=4\pi\int_0^R r'^2T(r')\frac{\sinh(\mu r')}{\mu r'}dr'.
\]

This follows by angular integration of
\(g\int e^{-\mu|\mathbf x-\mathbf x'|}T(\mathbf x')/(4\pi|\mathbf x-\mathbf x'|)d^3x'\).
The regular homogeneous radial solution for \(\mu>0\) inside a source-free central ball is proportional to \(\sinh(\mu r)/r\), with a finite central limit. A volume source requires a particular solution. Both \(\psi\) and \(\psi'\) are continuous across a bounded volume-density step. A surface delta instead requires the derivative jump below. This corrects the unrestricted interior statement at a0d7f0b. See [R207/F04](../R207/F04.md). For \(\mu=0\),
\(Q_0=\int T d^3x\) and \(\psi=gQ_0/(4\pi r)\). Expanding the kernel gives
\(Q_\mu=Q_0+\mu^2\int r'^2T d^3x/6+O(\mu^4R^4\int|T|d^3x)\).
There is no linear-in-\(\mu R\) correction for a compact regular source.

For uniform \(T_0\) on a ball of radius \(R\),
\(Q_\mu=4\pi T_0[R\cosh(\mu R)/\mu^2-\sinh(\mu R)/\mu^3]\), with
limit \(4\pi T_0R^3/3\) and relative correction \((\mu R)^2/10\).
For a thin spherical shell with integrated trace \(S\) at radius \(a>0\),
\(T=S\delta(r-a)/(4\pi a^2)\) and
\(Q_\mu=S\sinh(\mu a)/(\mu a)=S[1+(\mu a)^2/6+O((\mu a)^4)]\).
The exact radial jump follows by integrating
\((r^2\psi')'-\mu^2r^2\psi=-gr^2T\) through \(a\):
\([r^2\psi']_{a-}^{a+}=-gS/(4\pi)\). Match the regular interior
\(C\sinh(\mu r)/r\) to the decaying exterior \(D e^{-\mu r}/r\), imposing
continuous \(\psi\) and this derivative jump. It gives
\(D=gS\sinh(\mu a)/(4\pi\mu a)\), agreeing with the Green integral.
The surface delta is included by distributional matching; no point source
at the singular origin is used. A signed two-shell source with integrated
traces \(+S,-S\) at distinct radii has \(Q_0=0\) but generally \(Q_\mu\ne0\).
Thus zero massless monopole does not imply zero finite-range exterior field.

## Matched-energy, mechanically supported example

Use a static spherical radiation interior, \(p=\epsilon/3\), radius \(a\),
and a thin shell with surface tension \(\sigma=pa/2\), as obtained by
hemisphere force balance. Choose shell surface energy density \(\eta=\sigma\).
This saturates the surface dominant energy condition \(\eta\geq|\sigma|\);
the total energy is positive. The interior energy is
\(E_i=\epsilon(4\pi a^3/3)=4\pi pa^3\), shell energy
\(E_s=4\pi a^2\eta=2\pi pa^3=E_i/2\), and total \(E=6\pi pa^3\).
Interior trace is zero (\(-\epsilon+3p=0\)). The shell integrated trace is
\(S_s=-E_s-2\sigma(4\pi a^2)=-E_s-3pV=-E\). Consequently

\[
 Q_\mu(a)=-E\frac{\sinh(\mu a)}{\mu a},\qquad P=0.
\]

Two such preparations at radii \(a_1\ne a_2\), with \(p_i=E/(6\pi a_i^3)\),
have exactly equal total energy and momentum, but
\(\Delta Q_\mu=-E[\operatorname{sinhc}(\mu a_1)-
\operatorname{sinhc}(\mu a_2)]\), where \(\operatorname{sinhc}(x)=\sinh(x)/x\).
The difference is exactly zero at \(\mu=0\) and begins
\(-E\mu^2(a_1^2-a_2^2)/6+O(\mu^4)\). Each state includes its balancing
wall once. Size and pressure differ; matching energy does not match geometry
or shell constitutive state. This is a mechanically balanced ideal shell
model, not a claim that radiation plus a shell realizes a material clock.

For a numerical exact check take \(E=1,a_1=1,a_2=2,\mu=1/10\).
The charges are \(-\sinh(0.1)/0.1\) and
\(-\sinh(0.2)/0.2\); their difference is nonzero while both sources have
\(E=1,P=0\). For \(p=0\), the force-balanced shell has \(\sigma=\eta=0\);
for radiation, \(\eta=\sigma\) as above. No unsupported pressure-only
interior is treated as a static solution.

## Checks and boundaries

`spherical_check.py` verifies Green-kernel integration, regular and shell
limits, zero-integral signed-source behavior, exact force/energy/DEC relations,
matched-energy charge differences, and 50-digit residuals. The mediator,
coupling and trace source are stipulated; no local clock response or
gravitational backreaction follows. Upstream tensors remain the pinned R85
boundary accounting inputs; the mediator equation itself is a new conditional
ansatz from the frozen R86 plan.

## Correction record

The first draft used \(gQ_\mu e^{-\mu r}/r\) while defining
\(Q_\mu=4\pi\int r^2T\,\mathrm{sinhc}(\mu r)dr\), missing a factor
\(4\pi\) in the exterior field. It also carried an erroneous factor
\(1/3\) into the shell charge despite deriving shell integrated trace
\(S_s=-E\). Both normalizations are corrected above; the exact shell jump
and checks now use the same Green normalization. Charge values and numeric
controls depended on these factors, so the prior values are withdrawn.
