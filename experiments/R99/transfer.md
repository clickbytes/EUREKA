# R99/T03 · Selective transfer with fixed angular and spectral marginals

## Transportation parameter

Take two collinear directions \(\mu_+=1,\mu_-=-1\) and two frequencies
\(\nu_H>\nu_L>0\), with equal energy marginals in direction and
frequency. Let the normalized joint energy table be
\[
W(t)=\begin{pmatrix}t&1/2-t\\1/2-t&t\end{pmatrix},
\qquad 0\le t\le1/2.
\]
Every table has row and column sums (1/2). Thus angular and spectral
readings separately do not reveal (t), while one joint fraction does.
For per-cell absorption efficiencies \(a_{ij}\in[0,1]\), define
\[
A(t)=\sum_{ij}a_{ij}W_{ij},\quad
G(t)=\sum_{ij}\mu_i a_{ij}W_{ij},\quad
Q(t)=\sum_{ij}\frac{a_{ij}W_{ij}}{\nu_j}.
\]
Absorbed power per area is \(cE A\), normal force per area is \(E G\),
and absorbed photon rate per area is \(cE Q/h\). All three are affine
functions of (t). Their slopes are respectively
\[
\Delta_A=a_{11}-a_{12}-a_{21}+a_{22},\quad
\Delta_G=a_{11}-a_{12}+a_{21}-a_{22},\quad
\Delta_Q=\frac{a_{11}-a_{21}}{\nu_H}
                 -\frac{a_{12}-a_{22}}{\nu_L}.
\]
Each exact attainable interval is the min/max of its two endpoint values
at (t=0,1/2). If a calibrated joint readout has
\(|\delta t|\le\epsilon_t\), its normalized linear-response error is
at most \(|\Delta|\epsilon_t\), intersected with the feasible range of
(t). For pure spectral selection \(\Delta_G=2\), giving force error
\(2E\epsilon_t\); absorbed energy remains fixed. For zero slope the
corresponding marginal determines that observable exactly but gives no
information about (t).

## Controls

* **Grey absorber**, \(a_{ij}=1\): \(A=1\), \(G=0\), and
  \(Q=\tfrac12(1/\nu_H+1/\nu_L)\), independent of (t). Absorbed power
  is (cE), force is zero, and mean absorbed photon energy is
  \(2h/(1/\nu_H+1/\nu_L)\).
* **Frequency-only selection**, \(a_{iH}=1,a_{iL}=0\):
  \(A=1/2\) and \(Q=1/(2\nu_H)\), both fixed by spectral marginals,
  but \(G=2t-1/2\) spans \([-1/2,1/2]\). Power is (cE/2), force
  spans \([-E/2,E/2]\), and mean absorbed photon energy is (h\nu_H).
* **Direction-only selection**, absorb only \(\mu_+\):
  \(A=G=1/2\), independent of (t), while
  \(Q=t/\nu_H+(1/2-t)/\nu_L\) varies. The selected energy is fixed,
  but the mean absorbed photon energy moves between (h\nu_L) and
  (h\nu_H) as the frequency composition within the positive direction
  changes.
* **Joint positive/high selection**, \(a_{+H}=1\) and all other
  efficiencies zero: \(A=G=t\), \(Q=t/\nu_H\). Power, force, and
  photon rate each vary over their sharp endpoint intervals.

This compares energy transfer and signed momentum separately. Spectral
selection can preserve total absorbed energy and photon count while changing
force. Direction-only selection can preserve energy and force while
changing photon count. A joint sensor is needed to resolve their
correlation in this model.

## Verification

`transfer_check.py` verifies the table marginals, general response slopes,
all four controls, and energy-per-photon identities at 60 digits. Command:
`.venv/bin/python experiments/R99/transfer_check.py`.

```text
PASS fixed-marginal transport interval and affine response coefficients
grey: absorbed-energy fraction=1, force/E=0; spectral-only: energy fraction=1/2, force/E in [-1/2,1/2]
angular-only: energy fraction=1/2, force/E=1/2, photon rate varies with t; joint positive/high selector: fraction t in [0,1/2]
spectral-only absorbed photons = E/(2 h nu_H); mean photon energy = h nu_H
grey photon rate = cE/(2h nu_H)+cE/(2h nu_L); mean energy= 1.76695204e-19 J
bounded |delta t|<=eps gives spectral force error <=2 E eps; energy/count error follows respective slopes
PASS 50-digit energy and photon-count controls
```
