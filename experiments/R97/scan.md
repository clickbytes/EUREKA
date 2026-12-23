# R97/T01–T02 · Boosted absorber kernel and distribution scan

## T01 · Lorentz transformation of each beam

Use units \(c=1\) in the boost algebra, with lab beam energy density
\(E\,dw(\mu)\), axial direction cosine \(\mu\in[-1,1]\), and absorber
velocity \(\beta\) along the positive normal. A beam has stress components
\(T^{00}=e\), \(T^{0z}=e\mu\), \(T^{zz}=e\mu^2\). Under the boost to the
absorber frame,
\[
e'=T'^{00}=\gamma^2(1-\beta\mu)^2e,
\qquad \mu'=\frac{\mu-\beta}{1-\beta\mu},
\qquad T'^{zz}=\gamma^2(\mu-\beta)^2e.
\]
The middle identity is aberration and the last follows independently from
the Lorentz tensor transformation. The ideal two-sided absorber receives
normal momentum with the sign of \(\mu'\), so its signed pressure increment
is \(T'^{zz}\operatorname{sgn}(\mu')
=\gamma^2(\mu-\beta)|\mu-\beta|e\). Restoring units, the lab beam flux
is \(cE|\mu|\), the normal momentum per energy is \(\mu/c\), and force per
area has units of energy density. The normalized scan is
\[
K(\beta)=\frac{F_{rest}(\beta)}{E\gamma^2}
=\int_{[-1,1]}(\mu-\beta)|\mu-\beta|\,dw(\mu).
\]
At \(\beta=0\), \(K(0)=h=\int\mu|\mu|dw\), the N13/R96 force moment.
For a beam parallel to the motion (\(\mu=1\)), its contribution is
\((1-\beta)^2\); for an antiparallel beam it is \(-(1+\beta)^2\).
As \(\beta\to1^-\), a parallel beam's contribution vanishes;
the negative beam contribution tends to \(-4\). The reverse holds as
\(\beta\to-1^+\). Transverse azimuth does not alter this axial formula;
an axisymmetric 3D ensemble has uniform azimuth and corresponding transverse
stress components that transform with the same Lorentz tensor.

## T02 · Exact distributional inversion, including atoms

For each fixed \(\mu\), the kernel is continuously differentiable in beta
and its first derivative is \(-2|\mu-\beta|\). Therefore
\[
K'(\beta)=-2\int|\mu-\beta|dw,
\qquad K''(\beta)=2\int\operatorname{sgn}(\mu-\beta)dw
=2[1-2F(\beta)]
\]
at continuity points of the CDF \(F(\beta)=w([-1,\beta])\). K is \(C^1\);
K' is locally absolutely continuous and K'' is understood almost
everywhere. At an atom at \(\beta\), the one-sided limits are
\[
K''(\beta^-)=2[1-2F(\beta^-)],\quad
K''(\beta^+)=2[1-2F(\beta)],\quad
K''(\beta^+)-K''(\beta^-)=-4w\{\beta\}.
\]
Extend the kernel formula mathematically to all real arguments. Then
\(K'''=-4w\) as distributions on the real line, with support in
\([-1,1]\). Restriction to the open interval alone drops endpoint atoms. At the support endpoints the exterior one-sided values
are \(K''(-1^-)=2\) and \(K''(1^+)=-2\); the endpoint jumps therefore
encode masses at \(-1\) and \(+1\), respectively. A scan only on the open
interval recovers endpoint atoms only if these boundary limits are
calibrated or inferred from the limiting interior derivatives. Exact
continuous-velocity scans identify the measure in the ideal calibrated
model, but no finite third derivative is claimed as a practical sensor.

For a finite discrete measure \(w=\sum_j a_j\delta_{\mu_j}\),
\(K''\) is a descending step function with jump \(-4a_j\) at every atom;
thus \(a_j=-\Delta K''/4\), including endpoint jumps. This is a finite
distributional reconstruction once jump locations are resolved. It
requires calibrated \(\beta\), force normalization and ideal absorption.

Controls: for uniform density \(dw=d\mu/2\), \(-1\le\beta\le1\),
\(K''=-2\beta\), \(K'=-(1+\beta^2)\), and
\(K=-\beta-\beta^3/3\). For the R96 zero-flux witness
\(w=(1/3)\delta_{1}+(2/3)\delta_{-1/2}\), the second derivative jumps
by \(-4/3\) at +1 and \(-8/3\) at −1/2, recovering the weights. At
\(\beta=0\), \(K=1/6\), the R96 sharp force value.

## Verification

`scan_check.py` checks the boost of the full beam stress tensor against the
aberration/energy formula, the normalized absorber force, endpoint beams,
uniform scan and atomic jump reconstruction. It uses exact rational
mixtures and a 50-digit independent angular integral for continuous data.
The source model is a prescribed nonnegative geometric-optics angular
measure and ideal absorber; reflection, re-emission and body acceleration
are outside scope.
