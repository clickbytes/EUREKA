# R68 · Work-history results (T01–T03)

**Status:** DERIVED under the frozen point-particle assumptions. Let `w=gamma v>=0`, `v(w)=w/sqrt(1+w²/c²)`, `K(w)=mc²(sqrt(1+w²/c²)-1)`, and `|w'|<=a`. Lab force is `F=m w'`; instantaneous lab power is `P=Fv=dK/dt`. `W_plus=integral max(P,0)dt` is cumulative positive mechanical work only.

## T01 · Exact minimum positive work

For any absolutely continuous history, `W_plus` is the positive variation of K. If its peak proper velocity is W, then `W_plus>=K(W)` because it starts at K(0)=0 and reaches K(W). Every level `y∈(0,W)` is crossed on the ascent; `w'<=a` implies the ascent distance is at least `(1/a)integral_0^W v(y)dy`. The return to rest requires the same lower distance. Therefore `D>=A(W)=(2/a)integral_0^W v(y)dy`. Also `W<=C` and `2W/a<=T`. The maximum possible peak under fixed D,T is the R67 upper endpoint

`W_hi=min(C,aT/2,A^{-1}(D))`, `A(W)=2c²/a*(sqrt(1+W²/c²)-1)`.

The residual time after the two ramps is `T-2W/a`. The corresponding residual distance cannot exceed `(T-2W/a)v(W)`, so `D<=M(W)`. Since M increases on the permitted peak interval, every admissible peak W is at least W_lo. Thus `W_plus>=K(W_lo)`. This is sharp: the R67 minimum-peak witness has one monotone acceleration ramp, a top-speed plateau if needed, and one monotone braking ramp. Its only rise in K is 0 to K(W_lo), so `W_plus=K(W_lo)`. Thus

`min W_plus = K(W_lo)`, where `W_lo` is the unique solution of `M(W)=D`, `M(W)=A(W)+(T-2W/a)v(W)`, in `0<=W<=min(C,aT/2)`.

Units: A,M,D in m, W in m/s, K and W_plus in J. D=0 gives zero work. For U=min(C,aT/2), distances D>M(U) admit no history. The proof uses the standard dispersion relation and the acceleration constrained distance bound; no material acceleration-energy term is included.

## T02 · Upper bound and equality

Decompose the motion into upward and downward variations in w. Since endpoints are zero, `integral_{w'>0} v(w)w'dt = integral_{w'<0} v(w)|w'|dt = W_plus/m` (the chain rule applied to the primitive `integral_0^w v(y)dy=K(w)/m`). Apply the acceleration cap directly to the travel distance, `D=integral v dt >= (1/a) integral_{w'≠0} v(w)|w'|dt`, because `|w'|<=a`. The integral over both signs is `2W_plus/m`. Therefore

`W_plus <= maD/2`.

Equality holds exactly when (i) `|w'|=a` almost everywhere on the set where `w>0` and `w'!=0`, and (ii) there is no positive distance spent at `w>0` where `w'=0`. Zero-speed waiting is allowed. A nondegenerate equality regime is a single triangular proper-velocity pulse, `w(t)=at` to `W`, then `a(T-t)` back to zero, with `T=2W/a`, `D=A(W)` and `W<=C`. It has `W_plus=K(W)=maD/2`. More generally concatenate such triangular pulses, provided no positive-speed dwell is added. A positive-speed plateau makes the inequality strict.

## T03 · Equal records, equal peak, different work

Use normalized `a=c=m=1`. On a duration-1 interior subinterval, history A makes one maximum-slope triangular pulse of height `hA` and waits at zero for the remaining time. History B ramps `0->hB`, holds at `hB`, then ramps `hB->0`; set `hB=.1`, so its hold lasts `.8`. Choose `hA` as the unique root `A(hA)=A(hB)+(1-2hB)v(hB)`. Thus both subhistories start/end at rest, have equal duration and displacement. The check gives `hA=0.30262874684313` and displacement `0.089578099440977`.

Their positive works are `K(hA)` and `K(hB)`, differing by `0.0398014876084` in normalized energy units. Append an identical main triangular pulse of peak `W=.7` and identical zero-speed waiting to both histories. Since `.7>hA`, full records have equal T,D and peak kinetic energy, but unequal cumulative positive work. The lower-speed plateau in B supplies displacement without adding positive work. The discrepancy formula is exactly `K(hA)-K(hB)>0`; the check evaluates the defining root and difference at 50 digits.

## Source context and boundaries

The model definitions and acceleration envelope are inherited from frozen R68 and R66/T01–T04; the peak-energy relation is R67/T03. No empirical claims are made. This is a point-particle mechanical work definition; it excludes fuel, heat, internal energy and energy returned during braking. T03 concerns cumulative positive work, not signed net work (which is zero for rest endpoints).

## R204/F02 clarification

The [audit](../R204/F02.md) supplies the residual-distance step for the lower peak bound and removes an unfinished sign-set comparison from the original text at c8f06ae. The valid distance argument already used both signs. The numerical example is retained above and evaluated exactly in the audit.
