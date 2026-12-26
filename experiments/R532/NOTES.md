# R532 · Can a profile be inferred from its changing force slope?

E-489 · 2026-12-26 · execution of the frozen [plan](PLAN.md) at `8819035`. Conditional analytical result; no observations, simulations, or numerical search. The R525 signed-force normalization and canonical coordinate convention are development inputs, not evidence that a pointwise profile law holds in nature.

## AD1 · Exact pointwise profile premise

Let \(x=\phi/M\) be a dimensionless canonical coordinate and \(u(x)\) a dimensionless log ratio. Define \(g(x)=du/dx=M\,du/d\phi\). Assume on a connected field interval \(J\) that an independently specified, exact pointwise relation is known:
\[
P(u(x))=g(x)^2,
\]
where \(P\) is dimensionless, continuous, and strictly positive on the range considered. This is the general form of R525's \(P=\|\nabla u\|^2\) one-field law. It is an assumption on the whole interval, not a consequence of finitely many readings or a single trajectory. Source/clock force signs and calibration must first produce this same normalized \(P\) in the same canonical coordinate.

## AD2 · Canonical field distance, signs, and zero branches

On an interval where \(P>0\), \(u'\) cannot vanish, so its sign \(s\in\{-1,+1\}\) is constant. Fix \(u_*\) and set
\[
\chi(u)=\int_{u_*}^u\frac{dq}{\sqrt{P(q)}}.
\]
Since \(P\) is positive and continuous, \(\chi\) is strictly increasing and \(C^1\). The chain rule gives \(d\chi(u(x))/dx=s\), hence
\[
x-x_*=s\int_{u_*}^{u(x)}\frac{dq}{\sqrt{P(q)}},\qquad
u(x)=\chi^{-1}(s(x-x_*)+\chi(u_*)).
\]
The only freedom on this connected positive branch is field-coordinate translation and reflection. This does not fix a potential, time evolution, field initial condition, or elapsed time. If \(P\) is only continuous, the reconstructed profile is guaranteed \(C^1\); stronger regularity requires corresponding regularity of \(P\).

If \(P(u_0)=0\), the inverse integral may converge or diverge. At the zero, \(u'=0\); the sign need not pass through unchanged. For a profile that reaches the zero at finite \(x\), it may turn, cross, or stay at \(u_0\) for a while and then leave, subject to the regularity of the resulting join. The positive-branch uniqueness statement alone does not choose these branches.

## AD3 · Isolated power-law zero

Let \(P(u)=C|u-u_0|^p\), with \(C>0\), \(p>0\), and \(C\) dimensionless. Write \(\delta=|u-u_0|\). The field-distance element is
\[
|dx|=\frac{d\delta}{\sqrt C\,\delta^{p/2}}.
\]
It is integrable at \(\delta=0\) exactly when \(0<p<2\). In that range, a nonzero branch ending at \(x_0\) is
\[
u(x)=u_0+\sigma\left[\frac{(2-p)\sqrt C}{2}|x-x_0|\right]^{2/(2-p)},\qquad \sigma\in\{-1,+1\}.
\]
The sign \(\sigma\) specifies the side of \(u_0\); independent signs on the two sides permit either a turn or a crossing. At \(p=2\), \(\delta=Ae^{\pm\sqrt C x}\) on a nonzero branch, so zero lies at infinite canonical distance. For \(p>2\), the distance to zero also diverges (as a power). Neither case reaches or crosses zero at finite \(x\); a constant solution \(u\equiv u_0\) remains possible.

## AD4 · Waiting and differentiability

For \(0<p<2\), take a branch on each side of an interval \([x_1,x_2]\) and set \(u=u_0\) on that interval. The branch formula with \(|x-x_1|\) and \(|x-x_2|\) gives a nonconstant solution of \((u')^2=P(u)\) with an arbitrary waiting width \(x_2-x_1\ge0\). Every such join is \(C^1\), because the branch exponent \(q=2/(2-p)>1\) and \(u'\to0\).

The second derivative on a nonzero branch scales as \(|x-x_0|^{q-2}\), where \(q-2=2(p-1)/(2-p)\). Therefore:

- For \(0<p<1\), a nonconstant branch has unbounded second derivative at a finite zero. It cannot be part of a \(C^2\) profile through that zero; a finite waiting join is also excluded.
- For \(p=1\), branches are quadratic and have finite nonzero one-sided curvature. A turn that uses the same \(\sigma\) on both sides is \(C^2\), but a crossing changes the curvature sign. A nonzero wait has curvature 0 on the plateau and nonzero curvature on the departing branch, so is not \(C^2\).
- For \(1<p<2\), the branch curvature tends to zero. Crossings, turns, and finite waiting joins are all \(C^2\), so \(C^2\) does not restore uniqueness.

Thus \(C^2\) does not give a single rule for all fractional powers: it rules out finite zero contact for \(p<1\), permits only a matched-curvature turn for the simple power \(p=1\), and still permits arbitrary waiting and branch choices for \(1<p<2\). These claims concern the field-space profile \(u(x)\), not its time history.

## AD5 · Finite samples and elapsed time

Even exact samples of \(P\) at finitely many field values do not determine canonical width. For sample locations \(u_j\in[0,1]\), define
\[
P_0(u)=1,\qquad P_\lambda(u)=1+\lambda\prod_j(u-u_j)^2,\quad \lambda>0.
\]
Both functions are positive and agree at every sampled value, but \(P_\lambda>P_0\) off that finite set, so
\[
\int_0^1\frac{du}{\sqrt{P_\lambda(u)}}<\int_0^1\frac{du}{\sqrt{P_0(u)}}=1.
\]
The field-space width changes despite identical sampled values. For example, even with \(P=1\) known everywhere and \(u=x\), a trajectory \(x(t)=v t\) traverses a fixed \(\Delta u\) in \(\Delta t=\Delta u/v\); any positive \(v\) gives a different elapsed time. Dynamics or a kinetic/clock history is needed to infer duration. A trajectory that waits at a zero supplies another obstruction when the corresponding profile regularity permits it.

## Scope

The positive-profile inverse is exact under a full pointwise \(P(u)\) premise. Isolated zeros introduce branch and waiting freedoms, with the thresholds above. Finite observations determine neither the interpolating profile nor time spent traversing it. No result here establishes the proposed force law, a scalar potential, cosmological dynamics, or a measured clock response. Next action: independent review of the zero-branch differentiability cases and the distinction between canonical field distance and time.

Reproduce: `.venv/bin/python -B experiments/R532/check.py`.
