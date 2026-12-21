# R99/T04 · Asymmetric emission and invariant mass loss

## Four-momentum balance

Let an object initially at rest have invariant mass $M_i$ and rest energy $M_0=M_i c^2$. It emits two collinear photons in opposite directions with energies $L_1,L_2\ge0$. Define total emitted energy $L=L_1+L_2$ and signed imbalance $J=L_1-L_2$, so $|J|\le L$. Conservation of four-momentum gives final object energy $E_f=M_0-L$ and momentum $p_f=-J/c$ along the first photon's axis. Therefore
\[
M_f^2c^4=(M_0-L)^2-J^2,\qquad
M_fc^2=\sqrt{(M_0-L)^2-J^2}.
\]
A massive final object requires $M_0-L>|J|$, or $L+|J|<M_0$. Equality is a null final four-vector boundary, not a massive remnant; outside this domain the stipulated emission is impossible by energy-momentum conservation. The symmetric case $J=0$ gives $M_f=M_i-L/c^2$ exactly and no recoil, the premise used in Einstein's 1905 symmetric-emission argument.

## Exact recoil correction and small-emission limit

The object's invariant mass decrement is
\[
\Delta M=M_i-M_f=\frac L{c^2}+\frac{K_{recoil}}{c^2},\qquad
K_{recoil}:=M_0-L-\sqrt{(M_0-L)^2-J^2}\ge0.
\]
The second term is the final object's kinetic energy in the original rest frame. Equivalently,
\[
K_{recoil}=\frac{J^2}{M_0-L+\sqrt{(M_0-L)^2-J^2}}.
\]
Thus asymmetric emission makes the rest-mass loss strictly greater than $L/c^2$ whenever $J\ne0$ in the allowed domain. At small $L/M_0$ and $|J|/(M_0-L)$,
\[
\Delta M c^2=L+\frac{J^2}{2(M_0-L)}+O\!\left(\frac{J^4}{(M_0-L)^3}\right),
\]
and if both are small relative to $M_0$, the leading correction is $J^2/(2M_0)$. The exact expression, not this expansion, controls near the null boundary.

## Moving-frame photon energies

Under a Lorentz boost with velocity $+\beta c$ along the first photon's direction, $\gamma=(1-\beta^2)^{-1/2}$ and
\[
L_1'=\gamma(1-\beta)L_1,\qquad
L_2'=\gamma(1+\beta)L_2,\qquad
L'=\gamma(L-\beta J),\qquad J'=\gamma(J-\beta L).
\]
The asymmetric case generally has nonzero recoil already in the original frame. For symmetric emission $J=0$, the two boosted photon energies become unequal and the object also has boosted momentum; the four-vector transforms consistently and no frame-independent claim should equate the lab photon-energy sum with a rest-mass decrement without the object's kinetic energy. This is a modern special-relativistic conservation derivation. It assumes an initial rest frame and positive-energy photons, and does not posit a separate mass law or operational clock response.

## Verification

`emission_check.py` verifies the invariant, massive-remnant domain, symmetric and collinear controls, positive recoil correction, small-imbalance expansion, and boost formulas symbolically. A 50-digit rational example reports the mass decrement, recoil energy and residuals. Command: `python experiments/R99/emission_check.py`.

Correction record: an initial note compared the emitted energy $L$ directly with invariant mass loss for $J\ne0$, omitting the remnant's recoil kinetic energy. That equality is valid only for symmetric emission. The corrected relation above retains the recoil term.
