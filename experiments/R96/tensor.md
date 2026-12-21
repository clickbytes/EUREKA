# R96/T02 and T04 · Fixed second moment, same tensor, different force

## T02 · Sharp zero-flux force interval at fixed normal stress

Let \(\mu\in[-1,1]\) have a normalized nonnegative angular measure, with
\(m_1=\mathbb E[\mu]=0\), \(m_2=\mathbb E[\mu^2]=s\in[0,1]\), and
\(h=\mathbb E[\mu|\mu|]\). The sharp interval is
\[
-\frac{s(1-s)}{1+s}\le h\le\frac{s(1-s)}{1+s}.
\]
To see the upper bound, define for \(0\le s\le1\)
\[
Q_s(x)=\frac{2s^2+4sx+(1-2s-s^2)x^2}{(1+s)^2}.
\]
For (x\ge0),
\[
Q_s(x)-x^2=\frac{-2s(x-1)(sx+s+2x)}{(1+s)^2}\ge0,
\]
and for (x\le0),
\[
Q_s(x)+x^2=\frac{2(s+x)^2}{(1+s)^2}\ge0.
\]
Therefore \(x|x|\le Q_s(x)\) on \([-1,1]\). Averaging and using
\(m_1=0,m_2=s\) gives \(h\le\mathbb E Q_s=s(1-s)/(1+s)\).
Reflection \(\mu\mapsto-\mu\) gives the lower bound.

Both endpoints are attained with two atoms. The positive extremizer has
\[
\Pr(\mu=1)=\frac{s}{1+s},\qquad
\Pr(\mu=-s)=\frac1{1+s};
\]
its mirror attains negative (h). Both have (m_1=0,m_2=s). At (s=0)
the measure collapses to μ=0; at (s=1) it is equal weights at
\(\pm1\), and both bounds are zero. The global largest absolute force
moment over (s\in[0,1]) occurs at \(s=\sqrt2-1\) and is
\(3-2\sqrt2\approx0.1715728753\). This equals the exact N13 minimax
error using (m_1) alone, but it answers a different question: here the
mean flux is fixed to zero and the normal second moment is also supplied.
The rounded N13 coefficient has its stated small conservative excess.

## T04 · Axial 3D lift and full stress-tensor degeneracy

Lift each μ-atom to directions
\[
\boldsymbol n=(\sqrt{1-\mu^2}\cos\varphi,
\sqrt{1-\mu^2}\sin\varphi,\mu)
\]
with uniform azimuth \(\varphi\in[0,2\pi)\). For radiation energy
density (E>0), azimuthal averaging gives the contravariant rest-frame
stress-energy tensor
\[
T^{00}=E,\quad T^{0z}=T^{z0}=E m_1,\quad
T^{xx}=T^{yy}=\frac E2(1-m_2),\quad T^{zz}=E m_2,
\]
with all other components zero. The trace is
\(-T^{00}+T^{xx}+T^{yy}+T^{zz}=0\).

For each fixed (s), the two extremizers from T02 and their mirrors
therefore have identical entire local tensor, since both share (m_1=0)
and (m_2=s). Their forces on the stated two-sided ideal absorber at rest
are instead \(\pm E s(1-s)/(1+s)\), because its signed incident momentum
transfer is (E h). At (s=1/3), the weights are (1/4) at (+1) and
\(3/4) at (-1/3), or the mirror; the common tensor is
\(\operatorname{diag}(E,E/3,E/3,E/3)\), while the absorber force difference
is \(E/3\). At (s=1/2), the weights are (1/3) at (+1) and (2/3)
at (-1/2), or the mirror; the tensor is
\(\operatorname{diag}(E,E/4,E/4,E/2)\), and the force difference is again
\(E/3\). Thus even a locally isotropic second-moment tensor at (s=1/3)
does not determine the hemisphere imbalance relevant to this boundary
interaction.

The tensor law under a common Lorentz transformation is
\(T'^{\mu\nu}=\Lambda^\mu{}_{\alpha}\Lambda^\nu{}_{\beta}
T^{\alpha\beta}\). Identical rest-frame tensors remain identical for
every common boost. The force statement is tied to the absorber rest frame
and its two incident hemispheres. Under a boost, the detector world-tube,
normal, and incident-side condition must also be transformed; (h) is not
being asserted to be a Lorentz scalar. Re-emission, body acceleration, and
the absorber's own stress-energy are outside the stipulated ideal boundary
model. This is a boundary/detector distinction, not a violation of the
Maxwell trace-free identity.

## Verification

`tensor_check.py` verifies the polynomial majorant, sharp two-atom endpoint
laws, (s=1/3,1/2) force values, 3D azimuthal tensor entries, trace, and
equality after a common rational boost. It evaluates the global extremum at
60 digits and compares it with the N13 minimax value. Command:
`.venv/bin/python experiments/R96/tensor_check.py`.

```text
s= 0.33333333 h_max= 0.166666666666666667 force extrema/E= -0.166666666666666667 0.166666666666666667 force difference/E= 0.333333333333333333
s= 0.5 h_max= 0.166666666666666667 force extrema/E= -0.166666666666666667 0.166666666666666667 force difference/E= 0.333333333333333333
global T02 worst |h|= 0.171572875253809902 at s= 0.414213562373095049 N13 m1-only minimax= 0.171572875253809902
PASS sharp moment envelope, extremal two-atom laws, axial full-tensor lift and boost equality
```
