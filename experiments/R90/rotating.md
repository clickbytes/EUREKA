# R90/T03 · Noncommuting equal-gap witness

## Model and exact rotating-frame evolution

Take the plan's externally specified Hamiltonian
\[
H(t)=\frac{\Delta}{2}[\cos(\omega t)\sigma_z+
                         \sin(\omega t)\sigma_x],\quad
\Delta>0,\ \omega>0,
\]
and the standard Pauli convention. Its instantaneous eigenvalues are
\(\pm\Delta/2\), constant in time. Define
\(R(t)=\exp(-i\omega t\sigma_y/2)\); the rotation identity is
\(R\sigma_zR^\dagger=\cos(\omega t)\sigma_z+
\sin(\omega t)\sigma_x\). With \(|\psi\rangle=R|\chi\rangle\),
the rotating-frame equation is
\[
i\hbar\partial_t|\chi\rangle=H_{rot}|\chi\rangle,\qquad
H_{rot}=\frac12(\Delta\sigma_z-\hbar\omega\sigma_y).
\]
This follows from \(-i\hbar R^\dagger\dot R=-\hbar\omega\sigma_y/2\).
The propagator is exact:
\[
U(t,0)=R(t)e^{-iH_{rot}t/\hbar}.
\]
Let \(T=2\pi/\omega\), \(\delta=\Delta/(\hbar\omega)\), and
\(\Theta=\pi\sqrt{1+\delta^2}\). The spinor rotation contributes
\(R(T)=-I\), so
\[
U(T,0)=-\left[\cos\Theta\,I-i\sin\Theta\,
\frac{\delta\sigma_z-\sigma_y}{\sqrt{1+\delta^2}}\right].
\]
The leading minus sign is the spin-1/2 sign after a (2\pi) frame
rotation and is part of the propagator. It is a global sign for a single
cycle, but matters when comparing propagator phases or composing turns.
For \(\Delta=0\), the lab Hamiltonian vanishes and this expression gives
\(U(T)=I\): the frame factor \(-I\) cancels the rotating-frame
propagator \(-I\). Dropping either factor would incorrectly give \(-I\).

## Operational distinction from a fixed axis

Prepare the instantaneous \(|+z\rangle\) state at \(t=0\) and measure the
occupation of \(|-z\rangle\) after one complete axis turn. The transition
probability is
\[
P_{+z\to-z}=\frac{1}{1+\delta^2}
\sin^2\!\left(\pi\sqrt{1+\delta^2}\right).
\]
For the fixed-axis control \(H_f=\Delta\sigma_z/2\), the instantaneous
eigenvalues and duration are the same, but the prepared eigenstate remains
in \(|+z\rangle\), so this transition probability is exactly zero.
At \(\delta=1\), the rotating result is
\(\tfrac12\sin^2(\pi\sqrt2)\approx0.4645540464\), a direct occupation
counterexample to inferring evolution from the gap alone. It is a
conditional two-level model, not a universal clock prediction.

The fast-drive limit \(\delta\to0\) has
\(P=\pi^2\delta^4/4+O(\delta^6)\to0\). In the slow-drive limit
\(\delta\to\infty\), the oscillatory factor is bounded by one and
\(0\le P\le1/(1+\delta^2)\to0\); this bound, rather than a pointwise
expansion of the oscillatory phase, states the adiabatic limit. At
intermediate ratios the occupation is generally nonzero.

## Independent numerical control

`rotating_check.py` derives the exact frame result symbolically and
independently integrates the lab-frame Schrödinger ODE
\(d\psi/d\tau=-i\delta[\cos\tau\sigma_z+\sin\tau\sigma_x]\psi/2\),
\(\tau=\omega t\), using mpmath at 60 and 70 decimal working precision.
For \(\delta=0.5,1,2\), it compares the final occupation against the exact
formula, checks state norm, and reports the absolute error and the change
between precision runs. Both are below \(10^{-45}\). The finite-period
ODE integration is numerical; the rotating-frame propagator and limits
are exact. No matter action, field coupling, empirical frequency law,
or actual clock realization is supplied by this witness.
