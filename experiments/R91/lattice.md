# R91/T04 · Native-walk matched-speed phase secant

## Dispersion and fixed-speed inversion

Use the positive central-zone branch $\omega(k,\theta)=\arccos(\cos k\cos\theta)$, $0<\theta<\pi/2$, $|k|<\pi/2$. Lattice $k,\theta,\omega$ are dimensionless in site/step units. The group speed is
\[
v=\partial_k\omega=\frac{\sin k\cos\theta}{\sin\omega}.
\]
For fixed $|v|<\cos\theta$, solving for $k$ gives
\[
\sin k=\frac{v\tan\theta}{\sqrt{1-v^2}},\qquad
k(\theta,v)=\arcsin\!\left(\frac{v\tan\theta}{\sqrt{1-v^2}}\right),
\]
with the principal branch $k\in(-\pi/2,\pi/2)$. This agrees with the native inverse in P026/F01 after using $D=\sqrt{1-v^2/\cos^2\theta}$. The strict inequality excludes the zone edge.

Define the phase accumulated by a carrier along a path with the same speed as its group velocity, per lattice step,
\[
\varphi(\theta;v)=\omega(k(\theta,v),\theta)-v k(\theta,v).
\]
At fixed $v$, the chain rule gives $\partial_\theta\varphi=\partial_\theta\omega=D$, since $\partial_k\omega=v$. Directly,
\[
D=\partial_\theta\omega=\frac{\cos k\sin\theta}{\sin\omega}>0,
\qquad D^2=1-\frac{v^2}{\cos^2\theta}.
\]
Consequently a finite matched-speed gap secant is the exact average
\[
\frac{\varphi(\theta_2;v)-\varphi(\theta_1;v)}{\theta_2-\theta_1}
=\frac1{\theta_2-\theta_1}\int_{\theta_1}^{\theta_2}\sqrt{1-\frac{v^2}{\cos^2\theta}}\,d\theta.
\]
The integrand is real on the entire interval when $|v|<\cos(\max(\theta_1,\theta_2))$. For $v\ne0$ it decreases strictly with $\theta>0$; for a positive finite gap the secant lies strictly between its endpoint values. At rest $v=0$, $k=0$, $\omega=\theta$ and the secant is exactly one.

## Comparison with P026/F03

P026/F03's continuum expression is $D^2+v^2-1=-v^2\tan^2\theta$, equivalently $D=\sqrt{1-v^2/\cos^2\theta}$. The Lorentz-like continuum factor is $\sqrt{1-v^2}$; at every finite $\theta>0$ and nonzero admissible speed,
\[
D^2=1-v^2-v^2\tan^2\theta<1-v^2.
\]
Thus the native instantaneous phase derivative and its finite-gap secant both lie below the continuum factor for $v\ne0$. As $\theta\to0$ at fixed $|v|<1$, $D\to\sqrt{1-v^2}$ and the secant converges to the same limit if the whole interval shrinks to zero. At fixed nonzero $\theta$, approaching the speed boundary $|v|\uparrow\cos\theta$ sends $D\to0$; the exact edge is excluded by $|k|<\pi/2$. The finite gap has no single local derivative value: its value is the average above, not $D$ at an arbitrarily selected endpoint or midpoint.

These are dimensionless phase-per-step statements. Assigning physical momentum, energy, speed in SI or a clock period requires a separate calibration of lattice spacing and step duration. The phase relation does not identify a physical momentum transfer or emission law.

## Verification

`lattice_check.py` verifies the fixed-speed inversion, group derivatives, $D^2$ identity and endpoint signs exactly, then compares the phase secant against an independent 50-digit quadrature of the positive integrand. It includes rest, small-gap, finite-gap and near-boundary controls, with absolute and normalized errors. Command: `python experiments/R91/lattice_check.py`.

Correction record: an initial trial used $k=v\tan\theta/\sqrt{1-v^2}$ directly. The correct relation is for $\sin k$; omitting $\arcsin$ underestimates the nonzero momentum magnitude on this branch and fails the group-speed identity. [R208/F04](../R208/F04.md) corrects the former direction of the magnitude error. The corrected inverse is exact and checked below. Pins: P026 registry at the EUREKA baseline and time-matters D1-043/D1-060/D1-065/D1-084 revisions recorded in `docs/pins.json`.
