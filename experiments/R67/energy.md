# R67/T03 · Sharp interval for peak kinetic energy

**Status:** DERIVED under the frozen R67 assumptions. Proper velocity is `w=gamma v`; `a=alpha_max`, cap `C` (possibly infinity), and `v(w)=w/sqrt(1+w²/c²)`. Assume `T>0`, `a>0`, `m>0`, rest endpoints, forward motion, and fixed feasible displacement `D`.

## Peak proper-velocity interval

For a profile with peak `W`, rest endpoints and `|w'|<=a`, every level in `(0,W)` is traversed at least twice. Define the compulsory ramp distance and ramp time

`A(W)=(2/a) integral_0^W v(y)dy = (2c²/a)(sqrt(1+W²/c²)-1)`,

`R(W)=2W/a`.

The remaining duration is `T-R(W)`. The ramps consume distance `A(W)`; all remaining distance is at speed at most `v(W)`. Therefore a necessary condition is

`A(W) <= D <= M(W) := A(W)+(T-2W/a)v(W)`,

with `0<=W<=U:=min(C,aT/2)`.

It is sufficient too: take a maximum-slope ramp `0 -> W`, plateau at W for `p=(D-A(W))/v(W)`, ramp `W -> 0`, and rest for `r=T-2W/a-p`. The inequalities are exactly `p>=0` and `r>=0`. This is a witness with peak exactly W. D=0 has only rest and peak zero.

Both A and M are increasing: `A'=2v/a>0` and `M'=(T-2W/a)v'(W)>=0` on `[0,aT/2]`. `M` is strictly increasing below the terminal point. Thus for D>0 define `W_lo` by `M(W_lo)=D` if D<=M(U), and define `W_hi` by `A(W_hi)=D` if D<A(U), otherwise `W_hi=U`. Feasibility of the trip is exactly `D<=M(U)`. The sharp peak interval is `[W_lo,W_hi]`. (At limiting equality, use the unique endpoint root.) Every intermediate W is reachable by the explicit ramp/plateau/rest witness above; it is not merely an outer bound.

A useful explicit lower endpoint can be obtained by solving the monotone scalar equation. The upper endpoint is explicit:

`W_hi = min(U, c*sqrt((1+aD/(2c²))²-1))`.

For the uncapped arm, U=aT/2. For D=0, set both endpoints to zero. A cap C=0 also forces D=0. Distances above `M(U)` are infeasible; the cap must be a proper-velocity cap (a finite value corresponds to a subluminal speed cap).

## Energy image and meaning

For standard relativistic dispersion at fixed inertial mass,

`K(w)=mc²(sqrt(1+w²/c²)-1)`.

Since `K'(w)=m w/sqrt(1+w²/c²)=m v(w)>=0`, the exact peak kinetic-energy range is the closed interval `[K(W_lo),K(W_hi)]`. Dimensions are joules; W endpoints are m/s. In the nonrelativistic limit `W/c -> 0`, `K(W)=mW²/2 + O(mW⁴/c²)`, and `A(W)=W²/a+O(W⁴/(ac²))`; the interval maps continuously to the Newtonian peak-energy interval.

Peak energy is not total positive work. With rest endpoints the signed net work is zero by the work-energy theorem, while positive work depends on the force history and braking/re-acceleration. A monotone ramp from rest to W requires work K(W); an arbitrary profile may revisit levels, so cumulative positive work can exceed the peak energy.

## Independent controls

`energy_check.py` evaluates the closed forms and quadrature at 50 decimal digits, solves the lower endpoint, tests both endpoint witnesses and a midpoint peak witness, checks displacement, duration and endpoint speeds, and verifies energy monotonicity and the low-speed expansion. It also checks infeasible distance and degenerate rest. Absolute normalized integral tolerance is `1e-8`; residual controls are tighter.

## Provenance and limitations

This target uses the R67 frozen assumptions and the R66 rest-to-rest acceleration envelope as mathematical context. The proof is repeated here. No empirical data are involved. It does not cover reversals, transverse motion, variable mass, nonstandard dispersion, or force/energy storage inside an apparatus.
