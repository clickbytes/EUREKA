# R90/T01–T02 · Diagonal two-level clock phase

## Gap, common scale and energy zero

Take the plan's Hamiltonian
\[
H(\psi)=M_0e^{s\psi/\psi_{ref}}I+
\frac{\Delta_0e^{K\psi/\psi_{ref}}}{2}\sigma_z,
\qquad \Delta_0>0,\;\psi_{ref}>0.
\]
The two eigenenergies are \(E_\pm=M_0e^{s\psi/\psi_{ref}}\pm
\Delta_0e^{K\psi/\psi_{ref}}/2\). At \(\psi=0\), their slopes are
\(\partial_\psi E_\pm=M_0s/\psi_{ref}\pm K\Delta_0/(2\psi_{ref})\),
while the gap slope is \(\partial_\psi(E_+-E_-)=K\Delta_0/\psi_{ref}\).
The reference mean energy and reference gap do not determine K.

For a diagonal state with populations \(w_+,w_-\), \(w_++w_-=1\),
the mean-energy slope is
\(M_0s/\psi_{ref}+(w_+-w_-)K\Delta_0/(2\psi_{ref})\). A coherent Ramsey
superposition has both levels populated equally, so its mean-energy slope
is the common identity contribution; the phase-sensitive gap slope remains
K dependent. Changing \(M_0e^{s\psi/\psi_{ref}}I\) alone multiplies the
state by a common phase. It does not change an isolated two-level Ramsey
probability, though an energy comparison to an external reference is a
different experiment. Thus energy origin and relative transition phase are
separate observables, consistent with P001's offset example.

The universal conformal baseline has one common scale for all matter
energies and dimensional frequencies; it cannot change a local cross-species
ratio. A nonzero differential ratio slope requires an extra species-dependent
response such as different K values. If K=0 the gap has no linear response;
if \(\Delta_0=0\), the two-level reference degenerates and this transition
clock is absent. \(s,K\) are dimensionless and \(M_0,\Delta_0,\psi_{ref}\)
have energy units.

## Exact diagonal evolution

For \(H(t)=\bar E(t)I+\Delta(t)\sigma_z/2\), Hamiltonians at different
times commute. With \(\theta=\hbar^{-1}\int_{t_0}^{t_1}\Delta(t)dt\) and
\(\gamma=\hbar^{-1}\int\bar E(t)dt\),
\[
U(t_1,t_0)=e^{-i\gamma}\exp(-i\theta\sigma_z/2).
\]
If \(\Delta_{loc}\) is specified per unit proper time and \(d\tau=N(t)dt\)
along the prescribed trajectory, use
\(\theta=\hbar^{-1}\int\Delta_{loc}(\tau)d\tau
=\hbar^{-1}\int N(t)\Delta_{loc}(t)dt\). This is a trajectory integral,
not an endpoint-only function of lapse or a clock species law.

Prepare \(|+x\rangle=(|+z\rangle+|-z\rangle)/\sqrt2\). After evolution,
\(\langle\sigma_x\rangle=\cos\theta\) and
\(\langle\sigma_y\rangle=\sin\theta\) under the stated Pauli convention.
The respective positive-outcome Ramsey probabilities are
\(P_{x+}=(1+\cos\theta)/2\) and \(P_{y+}=(1+\sin\theta)/2\). A common
energy shift \(\bar E\) changes only \(\gamma\) and neither probability.
At rest with constant gap and lapse one, \(\theta=\Delta T/\hbar\). Zero
gap gives \(\theta=0\) and both positive outcomes have probability 1/2.

STO E3 and P033 distinguish angular phase \(\theta\) from full cycles
\(n=\theta/(2\pi)=\int\Delta d\tau/h\), using \(h=2\pi\hbar\).
Confusing these conventions inserts a factor \(2\pi\). A single quadrature
is periodic and does not by itself recover an unwrapped phase. Equal
time-weighted gap integrals produce identical diagonal unitary relative
phase and identical readout, even if the detailed histories differ.

## Verification

`diagonal_check.py` checks the eigenenergy slopes and common-shift invariance
symbolically. It independently evaluates a varying gap and lapse by scalar
quadrature and ordered products of diagonal matrix exponentials at 50-digit
precision, then compares both Ramsey quadratures and angular/full-cycle
conversions. No empirical approximation or physical clock realization is
claimed.
