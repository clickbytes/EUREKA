# R85/T03 · Spectral moment bounds for the interior trace

**Result:** an energy-weighted mean of (x=|k|^2/m^2) narrows the allowed
trace but does not generally determine it. A calibrated energy-weighted
speed-squared measurement determines the trace in the stipulated free-mode
model. These are conditional statements about the interior periodic field;
they do not supply a transition response or a complete-apparatus trace.

## Model, pins, and dimensions

Use the common positive mass (m), orthogonal free modes, positive
time-and-space averaged mode energies (E_j), fixed rest frame, and one
uniform spatial average and a common full temporal period when it exists,
or a long-time mean for the finite incommensurate mixtures (P037/F04). Set

\[
w_j=E_j/E,\quad x_j=|\mathbf k_j|^2/m^2,\quad \sum_jw_j=1,
\quad \mu=\sum_jw_jx_j,\quad
r=\overline{\mathcal T}/E=-\sum_jw_j f(x_j),\quad f(x)=\frac1{1+x}.
\]

Here (w,x,\mu,r) are dimensionless; (E,\overline{\mathcal T}), and
(m) have mass dimension one in natural units. The sign is the P037 trace
sign; STO's (L=-\mathcal T) is not substituted. Net momentum can remain
zero by assigning equal energy to each (+\mathbf k,-\mathbf k) pair.
This changes none of the bounds because the trace depends on (|\mathbf k|).

Read-only input pins and hashes:

| Input | Revision | SHA-256 |
|---|---|---|
| EUREKA P037 registry, F04–F05 | baseline `ab592546842e8b77a407c1612b2b73b24e99d92d` | `c3125ea9673e1cbae7ec395e60e582493c793ece8c8480b417ca9157cf2b16ab` |
| EUREKA P017 registry, F01/F04 | same baseline | `1176f33e6df997d01edbdba51d7c5f72112a6d5db0b54a19569c11b37f3d90a6` |
| EUREKA R84/modes.md | same baseline | `339f263d0d4fdd5aabc6c0729ca1eeace2bac0c81e58d64c84264df7fd1e840b` |
| SPECIAL-THEORY-OF-OBJECTIVITY | `27f8d868ed16cc121bd908dd641cb5859611d6a4` | only used through pinned P037/R84 statement |

No external data or upstream execution was used.

## Continuum of allowed frequencies

For (0\le x\le b), (f''(x)=2/(1+x)^3>0). Jensen gives

\[
 f(\mu)\le \sum_jw_jf(x_j).
\]

The chord joining ((0,1)) to ((b,1/(1+b))) lies above the convex
function, so

\[
 \sum_jw_jf(x_j)\le 1-\frac{\mu}{1+b},\qquad
 -1+\frac{\mu}{1+b}\le r\le-\frac1{1+\mu}.
\]

Both bounds are tight for every (0\le\mu\le b). The right endpoint is
attained by all energy at (x=\mu). The left endpoint is attained by the
mixture on (x=0,b) with weights (1-\mu/b,\mu/b). At μ=0 and
μ=b the two constructions coincide. If an endpoint of the spectral
domain is only a limit, its bound is only approached. Means outside
([0,b]) are infeasible.

For example, with (b=4), the allowed trace intervals at
μ=0,1,2,4 are respectively ([-1,-1]), ([-4/5,-1/2]),
([-3/5,-1/3]), and ([-1/5,-1/5]). The mean measurement therefore
does not identify the trace in the interior.

## Fixed periodic grid

For (m=3) restrict the periodic preparation to collinear wave numbers with
magnitudes (0,3,4,6). This selected grid is

\[
 x\in\{0,1,16/9,4\},\qquad f(x)\in\{1,1/2,9/25,1/5\}.
\]

All means in ([0,4]) remain feasible by mixtures, while means outside
that interval are impossible. For each fixed feasible μ the extrema of
(\sum w f(x)) are a finite linear program with constraints
(\sum w=1,\sum wx=\mu,w\ge0). Its vertices have support on at most two
grid points. Convexity makes the minimum the interpolation between the
adjacent grid points surrounding μ (or the single point when μ is a
grid point). The maximum is the endpoint mixture (0,4). Checking every
feasible one- and two-point mixture gives:

| μ | minimum of (\langle f\rangle) | maximum of (\langle f\rangle) | allowed (r) |
|---:|---:|---:|---:|
| 0 | 1 | 1 | ([-1,-1]) |
| 1 | (1/2) | (4/5) | ([-4/5,-1/2]) |
| (16/9) | (9/25) | (29/45) | ([-29/45,-9/25]) |
| 2 | (43/125) | (3/5) | ([-3/5,-43/125]) |
| 4 | (1/5) | (1/5) | ([-1/5,-1/5]) |

At μ=2 the minimum of the positive function average uses (x=16/9,4)
with weights (9/10,1/10). The maximum uses (x=0,4) with equal weights.
[R207/F03](../R207/F03.md) corrects the former prose witness (1,16/9)
with weights (10/27,17/27), whose mean is below two. The table is unchanged.
All displayed extrema are attained. Means at grid points need not force a
single-frequency state: other mixtures can have the same mean and different
trace. In the discrete interior the continuum Jensen/chord interval remains
a valid envelope, but it is generally wider than the grid-specific range.

## Additional sensors and controls

The allowed record ((E,\mathbf P)) alone leaves a continuum of spectral
weights and does not fix (r). R84's equal-((E,\mathbf P)) witness has
(r=-1) for the rest mode and (r=-9/25) for the balanced (k=\pm4)
pair. Both have (E=100,\mathbf P=0). This is an interior-field
counterexample under the periodic-mode assumptions.

An energy-weighted mean μ supplies one moment, with the bounds above, but
not enough information to choose among spectra. A calibrated
energy-weighted speed-squared sensor instead returns

\[
s=\sum_jw_jv_j^2=\sum_jw_j\frac{x_j}{1+x_j},\qquad r=-1+s.
\]

This exactly recovers the model's normalized interior trace. The
calibration must independently measure the mode energy fractions and
speed-squared values. Calling a direct trace readout “speed-squared” would
not establish that this extra sensor is minimal. Any claim of minimality
also depends on the declared sensor class; an unrestricted sensor could
encode the trace directly.

For uncertain mean (|\delta\mu|\le\epsilon), intersect first with the
feasible domain: (I=[\max(0,\hat\mu-\epsilon),\min(b,\hat\mu+\epsilon)]).
If (I\) is empty there is no compatible record. Otherwise monotonicity of
both sharp endpoints gives the continuum envelope

\[
 -1+\frac{\inf I}{1+b}\le r\le-\frac1{1+\sup I}.
\]

For (b=4,\hat\mu=2,\epsilon=1/10), this is
([-31/50,-10/31]). For the grid, intersect the uncertainty interval with
([0,4]) and take the minimum and maximum of the finite-mixture envelopes
over that intersection; feasibility is exactly nonempty intersection.
For (\\mu\\in[19/10,21/10]), this gives
([-31/50,-421/1250]). An exact reported mean 5 has no feasible spectrum on
either the grid or continuum with (b=4), while a report (5\\pm1) has the
single feasible mean (\\mu=4). In the degenerate (b=0) limit, only
(\\mu=0) is feasible and (r=-1).

P017/F01 and F04 describe an occupation/time-weighted proper-time
quantity, with integrand (h(v)=\sqrt{1-v^2}). T03 instead uses an
energy-weighted average of (1-v^2), because (m^2/\omega^2=1-v^2).
Both the weights and nonlinear functions differ, so a P017 proper-time
integral is not a substitute for either μ or (s).

## Verification

Command: `.venv/bin/python experiments/R85/spectral_check.py`.
The check uses exact rational arithmetic, enumerates every feasible
one/two-node mixture at each listed grid mean, and asserts both continuum
equality constructions, the speed-moment identity, the R84 witness, and
the uncertainty envelope. Successful complete output:

```text
grid mu=0: <f>=[1, 1], r=[-1, -1], mixtures=1
grid mu=1: <f>=[1/2, 4/5], r=[-4/5, -1/2], mixtures=3
grid mu=16/9: <f>=[9/25, 29/45], r=[-29/45, -9/25], mixtures=3
grid mu=2: <f>=[43/125, 3/5], r=[-3/5, -43/125], mixtures=3
grid mu=4: <f>=[1/5, 1/5], r=[-1/5, -1/5], mixtures=1
continuum mu=0: r=[-1, -1] (both attained)
continuum mu=1: r=[-4/5, -1/2] (both attained)
continuum mu=2: r=[-3/5, -1/3] (both attained)
continuum mu=4: r=[-1/5, -1/5] (both attained)
speed-squared control: s=29/60, reconstructed r=-31/60, direct r=-31/60
R84 control: (E,P) equal, r_rest=-1, r_pair=-9/25
continuum |delta_mu|<=1/10: mu=[19/10,21/10], r envelope=[-31/50,-10/31]
grid |delta_mu|<=1/10 about 2: r envelope=[-31/50,-421/1250]
infeasible control: grid/continuum mean 5 with zero error rejected
b=0 limit: only mu=0 is feasible and r=-1
P017 comparison: time occupation averages sqrt(1-v^2); T03 averages 1-v^2 with energy weights
PASS exact continuum/grid bounds, speed sensor, R84 witness, and uncertainty envelope
```

No complete-apparatus conclusion follows. T04 boundary and support stress,
and T05 transition response, remain separate questions.
