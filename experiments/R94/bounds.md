# R94/T03–T04 · Polytropic admissibility and local TOV inversion

## Polytropic DEC and causal sound-speed bounds

Take $P=K n^\Gamma$, $K>0$, $n\in[n_-,n_+]$ with $0<n_-\le n_+<\infty$, and $\Gamma>1$. The cold energy density consistent with the T01 integration constant is
\[
\epsilon=Cn+\frac{P}{\Gamma-1},\qquad q(n)=K n^{\Gamma-1}>0.
\]
For nonnegative pressure the dominant energy condition $\epsilon\ge |P|=P$ is exactly
\[
C\ge q(n)\frac{\Gamma-2}{\Gamma-1}.
\]
The adiabatic sound speed in units $c=1$ is
\[
c_s^2=\frac{dP}{d\epsilon}=\frac{\Gamma q(n)}{C+\Gamma q(n)/(\Gamma-1)}.
\]
Stability $c_s^2\ge0$ and causality $c_s^2\le1$ require a positive denominator and give the exact lower bound
\[
C\ge \Gamma q(n)\frac{\Gamma-2}{\Gamma-1}.
\]
For $1<\Gamma<2$, both coefficients are negative and the DEC bound is stronger. Since its right side decreases with n, the interval-wide strongest condition is at $n_-$:
\[
C\ge K n_-^{\Gamma-1}\frac{\Gamma-2}{\Gamma-1}.
\]
For $\Gamma=2$, the common condition is $C\ge0$. For $\Gamma>2$, the causal sound bound is stronger and increases with n, giving
\[
C\ge \Gamma K n_+^{\Gamma-1}\frac{\Gamma-2}{\Gamma-1}.
\]
Each bound is sharp and attained at the indicated endpoint; at equality the dominant or causal cap saturates there. For $\Gamma=4/3,5/3,2,3$ these cases respectively use the low-density DEC cap, low-density DEC cap, $C\ge0$, and high-density causal cap. This finite-interval classification assumes the stated polytropic family and does not establish stellar stability or material realizability. If the interval extended to $n\to0$ for $\Gamma<2$, the limiting DEC condition would instead require $C\ge0$.

A single calibrated sound-speed measurement $s=c_s^2(n_0)$ at $n_0>0$ identifies the offset under these assumptions:
\[
C=\Gamma K n_0^{\Gamma-1}\left(\frac1s-\frac1{\Gamma-1}\right).
\]
It is feasible only for $0<s\le1$ and must also meet the interval-wide DEC/causal bound. $s=0$ is impossible for finite $C$ at $n_0>0,K>0$; at $n=0$ or $K=0$, $dP/dn=0$ and the sound channel cannot recover $C$.

## Local spherical TOV inverse

In units $G=c=1$, the static isotropic TOV equation is
\[
P'(r)=-\frac{(\epsilon+P)(m+4\pi r^3P)}{r(r-2m)}.
\]
At a local point with $r>0$ and untrapped geometry $r>2m$, define $A=m+4\pi r^3P$ and $D=r(r-2m)>0$. If $A\ne0$, the local inverse is
\[
\epsilon=-P'\frac{D}{A}-P.
\]
Positive $m,P$ make $A>0$, so a positive-density static solution requires $P'<0$. If $A=0$, the equation forces $P'=0$ regardless of $\epsilon$ and no local density inverse is available. If $P'=0$ with $A\ne0$, the inverse returns $\epsilon=-P$, incompatible with positive pressure and positive density. If also $P=0$ it returns zero density. With $P=0$ alone and $P'<0$, positive $m$ instead permits positive density locally. This corrects the unqualified zero-pressure sentence. See [R209/F02](../R209/F02.md).

Combining the local density with the polytropic pressure and a calibrated $n>0$ gives
\[
C=\frac{\epsilon-P/(\Gamma-1)}n.
\]
This is a local consistency test of the assumed EOS, not an inference of $m(r)$ from $P,n$ alone. The mass profile remains an independent geometric datum or must be obtained by integrating $m'=4\pi r^2\epsilon$ with a central condition.

The inverse sensitivity to a pressure-gradient error is $|\partial\epsilon/\partial P'|=D/|A|$. As $r\to2m^+$ this coefficient tends to zero at fixed nonzero $A$, but the forward TOV gradient scales as $A/D$ and diverges. Geometry error is then dangerous: $\partial\epsilon/\partial D=-P'/A$ grows with the large gradient, and a small error in $r-2m$ can dominate the inferred density. The inverse is undefined at the horizon itself. These are local coordinate TOV statements, not an extension through a horizon.

An exact algebraic control uses $r=5,m=1,P=0.1,\epsilon=0.8$: the generated $P'=-(0.9)(1+50\pi)/15$ inverts to $\epsilon=0.8$. A positive gradient is rejected for $A>0$. SIRA R74's matter route instead integrates $-dP/(\epsilon+P)$ along a profile to recover a lapse ratio; its interval guarantees rely on ordered readings and within-cell bounds, while its geometry comparison uses a mass/density route. The TOV inverse here uses a local gradient and calibrated $m,r$, a different information requirement. STO E9/E9b relate static lapse and chemical potential under hydrostatic equilibrium; they do not supply a local pressure-gradient measurement or remove the EOS offset without an independent datum.

## Verification

`bounds_check.py` checks exact DEC/sound inequalities and casewise endpoint maximizers for $\Gamma=4/3,5/3,2,3$, a sound-speed inversion, infeasible and derivative-zero cases, the TOV manufactured point, signs and near-horizon conditioning, and 50-digit residuals. Command: `python experiments/R94/bounds_check.py`.

Correction record: an initial pass treated the causal sound bound as dominant for every $\Gamma$. For $1<\Gamma<2$, its negative lower bound is weaker than DEC; the corrected combined bound is the low-density DEC cap. This correction is retained explicitly.
