# R113 proof · coherence, closure and phase

## Conventions and boundary

Use $c=1$, metric $(+,-)$, and target four-momentum $P=(E,p)$ with
$E>0$ and $E^2-p^2=M^2>0$. Photon four-momenta are future null. The target
is free and coasting between zero-duration emission events. Write action in
energy-times-time units; the phase is $S/\hbar$. The target is open at an
emission event. Target-only action is not the action or centroid phase of the
closed target-plus-radiation system.

For a free segment, the plane-wave phase convention is
$S=\int(p\,dx-E\,dt)$. Hamilton's equation gives $dx/dt=p/E$, hence
$$
  \frac{dS}{dt}=\frac{p^2}{E}-E
  =-\frac{E^2-p^2}{E}
  =-\frac{M^2}{E}
  =-M\frac{d\tau}{dt}.
$$
The sign follows from the stated plane-wave convention. The positive target
mass-phase action magnitude is $\int M\,d\tau$; a phase comparison uses
the signed canonical action above. At a fixed common readout event the
observable includes any source and recombiner actions as well.

## Two-photon history witness

Start at $P_0=(10,0)$. The prescribed photons are
$q_a=(1,+1)$ and $q_b=(2,-2)$. Compare histories A and B, which emit one
photon at $t=0$, coast for duration $T$, and emit the other at $t=T$:

| History | First photon | Intermediate target $(E,p)$ | Final target |
|---|---:|---:|---:|
| A | $q_a$ | $(9,-1)$ | $(7,+1)$ |
| B | $q_b$ | $(8,+2)$ | $(7,+1)$ |

All three target states are future timelike. The intermediate signed velocities are
$v_A=-1/9$ and $v_B=+1/4$, and the rest-frame masses are $\sqrt{80}$ and
$\sqrt{60}$. The two target action rates are
$$
 (dS_A/dt,dS_B/dt)=(-80/9,-15/2),\qquad
 d(S_A-S_B)/dt=-25/18.
$$
Thus $\Delta S_T=-25T/18$. If $T=1$ and $\hbar=1$ in the selected
action units, the relative target phase is $-25/18$ rad, which is not zero
modulo $2\pi$. At $T=36\pi\hbar/25$, the phase difference is exactly
$-2\pi$ and the two phases agree modulo $2\pi$. Equal endpoint
four-momenta therefore permit different intermediate actions, while a phase
record at one duration still aliases actions modulo $2\pi\hbar$.

## Spatially closed timing control

Use the same photons and endpoint momenta, but change the emission schedule.
Over total lab duration $T=1$, history A coasts in the initial, intermediate,
and final states for $1/4$, $9/64$, and $39/64$. History B coasts in those
states for $5/7$, $2/7$, and $0$. The times sum to one on each branch. The
position shifts are
$$
\Delta x_A=0\cdot\tfrac14-\tfrac19\cdot\tfrac9{64}
 +\tfrac17\cdot\tfrac{39}{64}=\tfrac1{14},\qquad
\Delta x_B=0\cdot\tfrac57+\tfrac14\cdot\tfrac27
 +\tfrac17\cdot0=\tfrac1{14}.
$$
Both target branches therefore end at the same position $x=1/14$ and the
same momentum $p=1$, without a target recombiner. This schedule has unequal
emission times and is a distinct kinematic control from the equal-slot
witness above. Its integrated canonical actions are
$$
S_A=-10\cdot\tfrac14-\tfrac{80}{9}\cdot\tfrac9{64}
 -\tfrac{48}{7}\cdot\tfrac{39}{64}=-\tfrac{111}{14},\qquad
S_B=-10\cdot\tfrac57-\tfrac{15}{2}\cdot\tfrac27=-\tfrac{65}{7},
\qquad \Delta S_T=S_A-S_B=\tfrac{19}{14}.
$$
For $\hbar=1$ the closed target paths still have a nonzero phase difference
$19/14$ modulo $2\pi$. Spatial closure does not guarantee radiation-mode
overlap: the distinct emission times can remain available as a history
record, and $\eta$ must still be measured or controlled.

For the equal-slot witness, spatial closure is a separate condition.
Starting both target packets at
$x=0$, their centers immediately before the second emission are
$x_A=-T/9$, $x_B=T/4$, with separation $13T/36$. After both emissions
their momenta agree; further equal free coasting leaves this separation
unchanged. Without a recombiner or a suitably timed geometry, the branches
do not reach a common target readout mode. A recombiner must deliver both
branches to the same detector event, and its differential action must be
known or included in the phase reference. It is not justified to compare
their phases at different spacetime events as though they were one
interference measurement.

For equal-width Gaussian target output packets with common momentum, position
variance $\sigma_x^2$, and center separation $d_x$, the spatial overlap
magnitude is
$$
 |\zeta|=\exp[-d_x^2/(8\sigma_x^2)].
$$
This is a declared packet model, not a universal closure law. Exact closure
has $|\zeta|=1$; orthogonal output modes have $\zeta=0$.

## Emitted modes and operational readout

Let $|R_A\rangle,|R_B\rangle$ be the complete unobserved radiation states
for the two histories, including frequency, direction, polarization, timing,
and any recorded apparatus modes. Their complex overlap is
$\eta=\langle R_B|R_A\rangle$, with $|\eta|\le1$. Equal final target
momentum says nothing by itself about $\eta$. If an ideal balanced
two-path preparation and a calibrated recombiner give equal branch weights,
the normalized complex fringe coefficient is
$$
 C=\zeta\eta\exp\{i[\Delta S_T/\hbar+\phi_{\rm cal}]\},\qquad
 P(\chi)=\tfrac12[1+\operatorname{Re}(e^{i\chi}C)].
$$
Here $\phi_{\rm cal}$ contains calibrated source, emission, and recombiner
phases. Unequal branch weights add their known contrast factor; they do not
remove the need for nonzero overlap. Two calibrated quadrature settings
$\chi=0,\pi/2$ recover both components of $C$, not an unwrapped phase.

| Radiation overlap | Spatial overlap | Visibility $\lvert C\rvert$ | Phase information |
|---:|---:|---:|---|
| $\eta=0$ | $\lvert\zeta\rvert=1$ | 0 | none; radiation carries a perfect history record |
| $\eta=1$ | $\lvert\zeta\rvert=1$ | 1 | ideal calibrated phase modulo $2\pi$ |
| $\eta=1/2$ | $\lvert\zeta\rvert=1$ | 1/2 | phase modulo $2\pi$, reduced contrast |
| $\eta=1$ | $\lvert\zeta\rvert=e^{-169/288}$ | $e^{-169/288}$ | reduced contrast from incomplete closure |

The last row uses $T=1$, $d_x=13/36$, and $\sigma_x=1/6$. Unit overlap of
the complete output requires mode matching across all target,
radiation, and apparatus degrees of freedom; coincident packet centers alone
do not establish it. An eraser can remove a history record only under an
explicitly calibrated erasure model, with the eraser phase and residual records
accounted for. The ideal unit-overlap case therefore requires indistinguishable
emitted modes and closed output packets, or a calibrated eraser/recombiner
with the erasure phase and residual records accounted for. If $\eta=0$ or
$\zeta=0$, a two-quadrature scan cannot recover
the history phase. If the complex overlaps or $\phi_{\rm cal}$ are unknown,
their argument is exactly confounded with $\Delta S_T/\hbar$. A known
nonzero overlap and calibrated phase reference permit a conditional
discriminator modulo $2\pi$; several calibrated durations or independent
phase unwrapping are needed to remove action aliases.

## Independent symmetric control

Keep $P_0=(10,0)$, but use $q_+=(1,+1)$ and $q_-=(1,-1)$. Either
order ends at $(8,0)$; the intermediate states are $(9,-1)$ and
$(9,+1)$. Both action rates are $-80/9$, so the target differential
action is exactly zero for equal coasting durations. The packet centers are
$-T/9,+T/9$, however, so the separation $2T/9$ still requires closure
or reduces $|\zeta|$. Under a mirror-symmetric recombiner and matched,
phase-calibrated emitted modes, the control has zero relative phase. It
checks the sign and symmetry of the action comparison independently of the
unequal-energy witness.

## Isolated boundary and scope

The complete initial target-plus-photon energy-momentum is the same in both
orderings and is conserved by the stipulated isolated boundary. Its total
rest energy is 10 in these normalized units. A closed-system centroid phase
based on that fixed total does not encode the target's distinct intermediate
action rates. Applying the target formula across the emissions while omitting
photon and apparatus phases would mix an open-target record with a
closed-system boundary. The result is a conditional kinematic and
measurement-model statement: no material emission mechanism, biological
prediction, empirical visibility, or universal clock coupling is inferred.
