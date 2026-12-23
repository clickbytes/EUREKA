# R100/T01–T02 · Emission order and intermediate mass phase

## T01 · Same final four-momentum, different coasting state

Use the plan's normalized \(c=1\) control. An initially resting target has
four-momentum \((E,p)=(10,0)\). It emits photon 1 with
\((e_1,p_1)=(1,+1)\) and photon 2 with \((e_2,p_2)=(2,-2)\), separated by
a lab coasting interval T. Compare the two allowed emission orders.

Order A emits photon 1 first. During the interval,
\((E,p)=(9,-1)\), invariant rest mass \(M_A=\sqrt{9^2-1^2}=\sqrt{80}\),
and velocity \(v_A=-1/9\). Order B emits photon 2 first. During its interval,
\((E,p)=(8,+2)\), \(M_B=\sqrt{8^2-2^2}=\sqrt{60}\), and \(v_B=1/4\).
Both states are strictly timelike. After both emissions each target has
\((E,p)=(7,+1)\), \(M_f=\sqrt{48}=4\sqrt3\), independent of order.
Both histories emitted the same photon four-momenta, so complete-system
four-momentum is conserved and their escaped-radiation totals agree.

This is a kinematic construction with prescribed photon events. It does not
assign a microscopic lifetime or transition probability. The target is an
open subsystem during emission. No impossible mass state is used: each
intermediate rest energy is the positive square root of its timelike
four-momentum.

## T02 · Proper time and stipulated mass phase

For a coasting target with lab energy E and momentum p, \(d\tau/dt=M/E\)
in units c=1. The coasting proper-time intervals are
\[
\Delta\tau_A=T\frac{\sqrt{80}}9,\qquad
\Delta\tau_B=T\frac{\sqrt{60}}8,
\quad
\Delta\tau_A-\Delta\tau_B
=T\left(\frac{4\sqrt5}{9}-\frac{\sqrt{15}}4\right)>0.
\]
Under the explicitly stipulated Compton mass phase
\(\Phi=\hbar^{-1}\int M c^2d\tau\), the mass-weighted integrand in this
normalized control is \(M d\tau/dt=M^2/E\). Thus
\[
I_A=T\frac{80}{9},\qquad I_B=T\frac{60}{8}=\frac{15T}{2},
\qquad I_A-I_B=\frac{25T}{18}.
\]
Restoring units, use \(M c^2d\tau\) with energy-times-time units, angular
phase \(\Phi=I_E/\hbar\), and full cycles \(N=I_E/h=\Phi/(2\pi)\).
Final target four-momenta, lab duration and total emitted photon four-momenta are
identical. The second release is at a different position in each order.
Both the proper-time interval and stipulated target mass
phase differ. The phase ansatz is not an operational transition clock.

**[R210/F03 correction](../R210/F03.md).** For equal positive photon energies and opposite directions, reversing the order reverses the intermediate momentum. The earlier claim of unchanged intermediate four-momentum was incorrect. Intermediate energy, invariant mass and speed magnitude are unchanged, so both rate differences are zero. If emission occurs as a simultaneous balanced pair, the target remains
at rest throughout and likewise has no recoil-history difference. These
controls isolate order-dependent recoil rather than total emitted energy.
Any initial or final coasting segment common to both histories adds the
same proper time and phase and cancels in the differences.

## Verification

`order_check.py` checks exact four-momentum conservation, all invariant
masses and velocities, timelike conditions, proper-time and mass-integral
differences, and the equal-photon/symmetric controls. It independently
evaluates the radical expressions at 50-digit precision and verifies the
positive signs and cycles conversion. This is special-relativistic
bookkeeping for the prescribed history, not an empirical clock claim.
