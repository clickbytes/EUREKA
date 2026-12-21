# R73/T05 · Joint gap and affine-share inversion from two speeds

## Source and conditional scope

This result combines time-matters D1-069 and D1-068, pinned at `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`. D1-069 gives the positive-branch lattice gap-coupled rate at group speed v as `D(v,θ)=sqrt(1-v²/cos²θ)` for `|v|<cosθ`; D1-068 gives the first-order affine process rate `R=b+(1-b)D`, with share `b∈[0,1]` constant across conditions. Their statuses and coupling assumptions are inherited. This inversion is conditional on those lattice/first-order formulas and exact common calibration of both readouts. It does not identify a physical clock or universal gap empirically.

Use the plan's common normalized speed unit, set `u=v²` in that unit, and put `t=sec²θ`. Then `t>1`, `tu<1`, and

`R(u)=b+(1-b)sqrt(1-tu)`.

For b<1 define `a=1-b∈(0,1]`, `q(u)=1-R(u)=a f_t(u)`, `f_t(u)=1-sqrt(1-tu)`. For two speed magnitudes ordered `0<u1<u2`, exact data q1,q2 obey

`ρ:=q1/q2=f_t(u1)/f_t(u2)`.

This ratio is independent of b. Rationalizing gives `ρ=(u1/u2)(1+s2)/(1+s1)`, `sj=sqrt(1-tu_j)`. Its log derivative is

`d ln ρ/dt = [(1+1/s1)-(1+1/s2)]/(2t) < 0`,

because s1>s2>0. Therefore ρ is strictly decreasing on the full physical interval `1<t<1/u2`, establishing injectivity. Given a feasible ρ, there is exactly one t, obtained as the unique root of this monotone equation (bisection is a constructive sharp inversion). Then `θ=acos(1/sqrt(t))`, `a=q1/f_t(u1)`, `b=1-a`. The recovered pair is unique.

## Exact admissibility and degeneracies

Necessary and sufficient conditions for two exact rates from a nondegenerate pair `0<u1<u2` are:

1. `0<R2<R1<1`, equivalently `0<q1<q2<1`. The larger speed loses more rate, so its q is larger and its R smaller.
2. `ρ=q1/q2` lies strictly between the endpoint limits
   `ρ_edge=1-sqrt(1-u1/u2)` at `t→1/u2` and
   `ρ_rest=f_1(u1)/f_1(u2)` at `t→1`.
3. The unique root gives `a=q1/f_t(u1) in (0,1]`.

The endpoint limits are open because θ=0 is excluded and `tu2=1` is excluded by the strict speed domain. The direct condition `R1>R2` holds since u2>u1 and `a>0`. A candidate root whose recovered share is outside `[0,1]` is invalid even when the ratio alone matches. These conditions are sufficient by direct substitution into both rate equations.

If b=1, then a=0 and `R1=R2=1` at every speed; the gap is wholly unidentifiable. Equal speed magnitudes provide only one equation and cannot jointly identify t and b. A zero-speed reading has `u=0`, f=0 and R=1 regardless of b, so it is a useful normalization check but contributes no gap/share inversion. If both speeds are zero there is no information. For positive speeds but b=1 both readouts again equal one. Rates outside [0,1], violated ordering, or invalid `tu>=1` are rejected.

A more explicit feasibility range for `q1/q2` is useful: because ρ decreases strictly, it must satisfy `ρ_edge < ρ < ρ_rest`. Once the root is found, the share condition gives `q1<=f_t(u1)`, equivalently `a<=1`. The signal scale q1 then determines b. This ratio plus scale test is both necessary and sufficient.

## Conditioning at low speed

For `tu<<1`, `f_t(u)=tu/2+t²u²/8+O(t³u³)`, so

`ρ=(u1/u2)[1+t(u1-u2)/4+O(t²u2²)]`.

At small speeds, the ratio's t derivative is about `-u1(u2-u1)/(4u2)`. Thus gap inversion becomes ill-conditioned when either speed is small or the two squared speeds are close; `|dt/dρ|` grows approximately as `4u2/[u1(u2-u1)]`. Share recovery uses `a=q1/f_t(u1)`, and its noise sensitivity also grows as `1/u1` at low speed. Recovering θ from t adds `dθ/dt=1/[2t sqrt(t-1)]`, which diverges as θ→0. These are conditioning statements, not failures of exact injectivity away from the excluded/degenerate boundaries.

## Verification

Run `.venv/bin/python experiments/R73/calibration_check.py`. SymPy verifies the rate transform, derivative sign reduction and limiting expansion. A 50-digit monotone bisection check reconstructs t and b from generated valid rates and rejects out-of-range ratios, impossible share scale, equal speeds and b=1 gap ambiguity. Tolerance for normalized forward/inverse round trips is `1e-8`. Exact symbolic identities and numerical controls do not establish that the lattice share model applies to nature.

Coordinator corrected an earlier text-only reversal of the R1,R2 inequality; the domain condition and checker already used R1>R2.
