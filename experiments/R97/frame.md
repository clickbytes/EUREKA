# R97/T04 · Force-free and energy-flux-free frames differ

## Moving-absorber kernel and unique zero

For the R96 positive extremizer at (m_1=0,m_2=s\), with
\(0<s<1\), put weight \(p=s/(1+s)\) at \(\mu=1\) and
\(q=1/(1+s)\) at \(\mu=-s\). The normalized force kernel in the absorber
frame is
\[
K_+(\beta)=p(1-\beta)^2-q(s+\beta)^2,
\qquad -s<\beta<1.
\]
It vanishes at
\[
\beta_* =\frac{\sqrt{s}-s}{1+\sqrt{s}}
         =\frac{\sqrt{s}(1-\sqrt{s})}{1+\sqrt{s}}>0.
\]
For every angular measure, \(K'(\beta)=-2\int|\mu-\beta|dw\le0\).
For this nondegenerate two-atom measure it is strictly negative for all
\(\beta\), proving the force-free speed is unique. The mirror distribution
has its unique zero at \(-\beta_*\). At \(\beta=0\) their kernels are
\(\pm s(1-s)/(1+s)=\pm1/6\) for both (s=1/3) and (s=1/2); the
corresponding moving frame removes the ideal absorber force without
changing the prescribed lab angular distribution. The detector-frame directions are aberrated.

## Explicit values and transformed stress flux

At \(s=1/3\), the weights are (1/4) at (+1), (3/4) at (-1/3),
and
\(\beta_*=0.15470053837925152902\). Its mirror root is the negative of
this value. At \(s=1/2\), the weights are (1/3) at (+1), (2/3) at
\(-1/2\), and
\(\beta_*=0.12132034355964257320\), again with opposite mirror root.
Both pairs have the identical lab tensor for their fixed (s), with
\(T^{00}=E,T^{0z}=0,T^{zz}=Es\).

Under the boost to absorber velocity \(\beta\),
\[
T'^{00}=\gamma^2E(1+\beta^2s),\quad
T'^{0z}=T'^{z0}=-\gamma^2\beta E(1+s),\quad
T'^{zz}=\gamma^2E(s+\beta^2),
\]
while \(T'^{xx}=T'^{yy}=E(1-s)/2\). At either force-free speed,
\(T'^{0z}\ne0\). For the positive extremizer it is approximately
\(-0.2113248654051871E\) at (s=1/3) and
\(-0.1846990312590646E\) at (s=1/2); for the mirror roots the signs
reverse. The Landau energy-flux-free frame is the lab frame \(\beta=0\),
because \(T^{0z}=0\) there and \(T'^{0z}=0\) only at β=0. Thus the
force-free frame is not the energy-flux-free frame.

There is no contradiction: the absorber force is the boundary-weighted
hemisphere momentum transfer, \(F_{rest}/(E\gamma^2)=K(\beta)\), with
the sign of incidence retained. The energy-frame flux is the first angular
moment of the boosted beams and does not apply the same incident-side
weight. A moving boundary can have zero net absorbed force while the
radiation stress tensor carries nonzero momentum density in that frame.
Under a further change of observer the full tensor transforms covariantly,
but the detector world-tube, normal, and incoming-side condition must also
be transformed. Neither (K) nor the absorber force is being treated as a
Lorentz scalar.

At the endpoints, as (s\to0) the extremizer collapses to a beam at
\(\mu=0\) and \(\beta_*\to0\); at (s\to1\) it tends to equal beams at
\(\pm1\), also with root zero. A symmetric pair at \(\pm a\) has
\(K(\beta)=-2a\beta\) on its support interval and is force-free at zero.
A single beam at \(\mu=1\) has \(K=(1-\beta)^2>0\) for every
\(-1<\beta<1\), reaching zero only at the boundary \(\beta=1\);
the \(\mu=-1\) case is mirrored.

## Verification

`frame_check.py` checks the root formula and mirror sign exactly, transforms
the full diagonal radiation tensor, and evaluates force and energy-flux
values at 60 digits. Command: `.venv/bin/python experiments/R97/frame_check.py`.

```text
s= 0.333333333333 beta_plus= 0.15470053837925152902 beta_mirror= -0.15470053837925152902 K residuals= -3.8893845e-62 3.8893845e-62 Tprime0z/E= -0.21132486540518711775 0.21132486540518711775
s= 0.5 beta_plus= 0.1213203435596425732 beta_mirror= -0.1213203435596425732 K residuals= 3.8893845e-62 -3.8893845e-62 Tprime0z/E= -0.18469903125906463937 0.18469903125906463937
s=0 and s=1 endpoint root beta=0; symmetric two-beam law K=-2 beta
single beam at mu=+1/-1 has zero only at beta=+1/-1 boundary
PASS unique force-free roots, mirrored contrast, transformed stress flux and boundary controls
```
