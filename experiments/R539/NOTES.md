# R539 · Can four equal finite gates identify an unknown oscillator frequency?

E-496 · 2026-12-26 · execution of the frozen plan [PLAN.md](PLAN.md) at `8a9276f`. This is a conditional calculation for the undamped harmonic model. The mistaken alternating label in the first execution is withdrawn in [the run log](RUN-001.md). No experiment availability, data, or frequency estimate is claimed.

## Model, units, and gate average

Let the calibrated dimensionless log ratio be
$$y(t)=y_*+U\cos^2(\omega t+\psi),\qquad U\ge0,\quad \omega>0,$$
with unknown phase $\psi$, unknown additive calibration $y_*$, and one common proper time. A gate of width $\delta>0$ centered at $t_n=t_0+nT$, $T>0$, reports the uniform average. Direct integration gives
$$\bar y_n=A+V\cos(x+2nz),\quad A=y_*+\frac U2,\quad V=\frac U2\,\operatorname{sinc}(\omega\delta),\quad x=2(\omega t_0+\psi),\quad z=\omega T,$$
where $\operatorname{sinc}(q)=\sin(q)/q$ and $\operatorname{sinc}(0)=1$. The signed transfer $\operatorname{sinc}(\omega\delta)$ is retained: it can be negative, and it is zero at nonzero $\omega\delta=k\pi$. Replacing it by its absolute value without also shifting the unknown phase is not an identity. $A,U,V,x,z$ are dimensionless; $\omega$ is inverse time; $T,\delta$ are times. The initial phase $x$ is not known or set to zero.

## AJ1 · Four equally spaced finite-gate readings

The average follows from
$$\frac1\delta\int_{t_n-\delta/2}^{t_n+\delta/2}\cos^2(\omega t+\psi)\,dt=\frac12+\frac12\operatorname{sinc}(\omega\delta)\cos(2(\omega t_n+\psi)).$$
Thus finite gating preserves the harmonic form, but changes its signed amplitude. The unknown constant $A$ includes both the calibration offset and the mean $U/2$; it must not be discarded by treating any one reading as the oscillatory component.

Define the three first differences $q_n=\bar y_{n+1}-\bar y_n$, $n=0,1,2$. Then
$$q_n=-2V\sin(x+(2n+1)z)\sin z,$$
and the exact recurrence is
$$q_{n+2}+q_n=2c q_{n+1},\qquad c=\cos(2z)=\cos(2\omega T).$$
This recurrence eliminates the unknown offset, amplitude and phase without identifying them. It holds for every $V$ and $z$, including the zero branches.

## AJ2 · Four-reading inversion and zero central difference

If the central difference $q_1\ne0$, then
$$c=\frac{q_0+q_2}{2q_1}.$$
Exact data from this model require $|c|\le1$. This identifies only $\cos(2\omega T)$, not a unique positive frequency. For $c\in[-1,1]$, all positive aliases are
$$\omega=\frac{2\pi k\pm\arccos(c)}{2T}>0,\qquad k\in\mathbb Z,$$
with duplicate endpoint branches removed. The gate width adds no independent frequency constraint when $U$ is unrestricted and nonnegative: each candidate with nonzero $\operatorname{sinc}(\omega\delta)$ can absorb its magnitude into $U$ and its sign into the unknown phase.

If $q_1=0$, the four-reading model requires $q_0+q_2=0$.

- If $q_0\ne0$, then $q_2=-q_0$ and the readings form a palindrome $(a,b,b,a)$ with $a\ne b$. Every $-1<c<1$ with nonzero gate transfer admits this pattern by the dimension argument of [R540](../R540/NOTES.md). Neither endpoint is admissible.
- If $q_0=0$, consistency gives $q_2=0$, so all four readings are equal. The recurrence and the sinusoidal form imply every later reading is equal as well. This includes $V=0$ and $\sin z=0$; no finite number of equally spaced readings recovers frequency from a constant record.
- If $q_1=0$ but $q_0+q_2\ne0$, the exact four-reading record is inconsistent with this model.

These are exact statements. A nearly zero denominator is an ill-conditioned inversion, not an exact zero branch.

## AJ3 · Fifth-reading rescue and all branches

Add the fifth reading and its difference $q_3=\bar y_4-\bar y_3$. The second recurrence equation is
$$q_1+q_3=2c q_2.$$
For a nonconstant palindromic four-reading branch $q_1=0$, $q_2=-q_0\ne0$, it gives the unique cosine value from the five readings:
$$c=\frac{q_3}{2q_2},\qquad |c|\le1.$$
The fifth reading fixes the cosine for this branch. Aliases remain. For generic data, the two recurrence equations must agree on one $c$: where their denominators are nonzero, $(q_0+q_2)/(2q_1)=(q_1+q_3)/(2q_2)$. If $q_1=0$ and $q_2\ne0$, the second equation is the usable one. If $q_1\ne0$ and $q_2=0$, the first is usable and the second requires $q_3=-q_1$. If $q_1=q_2=0$, consistency forces $q_0=q_3=0$; all five readings are constant and $c$ remains unrestricted. Any violated available recurrence rejects the exact harmonic branch.

At $c=1$ the sequence must be constant. At $c=-1$ it must repeat two parity levels, $(a,b,a,b,\ldots)$. If the levels differ, $q_1=a-b$ is nonzero and the four-reading formula returns $-1$. The recurrence alone admits false positives at both endpoints. A constant sequence can also arise with nonzero transfer at $c=-1$ and $\cos x=0$. Gate zeros always require constant readings. With unrestricted amplitude including zero, a constant sequence cannot exclude any candidate.

The five readings do not recover $x$ in every branch, and the unknown $y_*$ remains mixed into $A$. In particular, a constant sequence has no phase or frequency information. This is not remedied by assuming a phase that the measurements do not supply.

## AJ4 · Aliases, amplitude sign, and zero transfer

For any identified $c$, the cadence aliases above remain even with arbitrarily many equally spaced readings. At any positive-frequency alias with nonzero gate transfer, the signed amplitude $V$ can be chosen by a phase shift and a nonnegative $U$; thus an unrestricted amplitude does not break the alias. At $U=0$, or at a gate-transfer zero $\operatorname{sinc}(\omega\delta)=0$, one has $V=0$ and a constant gate record regardless of the initial phase. At $\sin(\omega T)=0$, the sampled centers repeat the same oscillatory phase, so the center sequence is constant even when $U$ and the gate transfer are nonzero. These are distinct ways to lose frequency information. The gate-transfer zero is caused by averaging over an integer number of periods of the doubled-angle cosine (equivalently, full periods of $\cos^2$); the center-sampling zero is a cadence alias.

The full model also contains an unknown phase and offset. Therefore a cosine value or finite sequence must not be read as a unique $\omega$, $\psi$, $U$, or calibration. If $V<0$, changing $x$ by $\pi$ gives the same sequence with positive amplitude; that equivalence does not license deleting the signed sinc from the gate-average formula.

## AJ5 · Bounded reading errors and an exact example

Let observed readings be $\hat y_0,\ldots,\hat y_3$, with independent but otherwise unrestricted absolute errors $|e_j|\le\epsilon$. Define $\hat q_j=\hat y_{j+1}-\hat y_j$, $\hat N=\hat q_0+\hat q_2$, and $\hat D=2\hat q_1$. Each of $N=q_0+q_2$ and $D=2q_1$ differs from its hatted value by at most $4\epsilon$, since its four reading coefficients have absolute values summing to four. Hence
$$I_N=[\hat N-4\epsilon,\hat N+4\epsilon],\qquad I_D=[\hat D-4\epsilon,\hat D+4\epsilon].$$
A conservative, denominator-safe outer set is
$$C_{\rm out}=\{c\in[-1,1]:I_N\cap cI_D\ne\varnothing\}.$$
Every true cosine $c$ under the bounded-error model lies in this set. This set may include false candidates because the two intervals forget correlations among shared readings. If $0\notin I_D$, ordinary interval division also gives the outer enclosure $(I_N/I_D)\cap[-1,1]$; if $0\in I_D$, do not divide by an interval containing zero. The corresponding frequency outer set is $\{\omega>0:\cos(2\omega T)\in C_{\rm out}\}$. It can be empty (model rejection), broad, or unbounded through aliases. At $\epsilon=0$ and $q_1=0$, use the exact branch analysis above rather than division.

Exact control: set $T=1$ time unit, $z=\pi/6$, $x=0$, $A=0$, $V=1$. The four gate averages are $(1,1/2,-1/2,-1)$, giving $(q_0,q_1,q_2)=(-1/2,-1,-1/2)$ and $c=(-1)/( -2)=1/2=\cos(\pi/3)$. The fifth value is $-1/2$, so $q_3=1/2$ and $q_1+q_3=-1=2c q_2$. Taking any $\delta$ with nonzero sinc and $U=2/|\operatorname{sinc}(\omega\delta)|$ realizes $|V|=1$; if that sinc is negative, shift the unknown phase by $\pi$. For $\epsilon=0$, $C_{\rm out}=\{1/2\}$, but the positive-frequency alias set is still infinite.

## Scope

These results concern exact or bounded-error gated readings of one homogeneous, undamped, constant-frequency oscillator with fixed other drivers and calibrated dimensionless log ratio. They do not establish this model, select an initial phase, supply a frequency prior, or infer experimental sensitivity. A nonzero alpha response, damping, time-varying frequency, nonuniform gate weights, or other time-dependent drivers require a changed model. Reproduce with `.venv/bin/python -B experiments/R539/check.py`.
