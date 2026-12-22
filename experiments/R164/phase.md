# R164 · Arm 5: phase and apparent compensated transfer

## The held variable fixes the observable

Use the R159 conditional Legendre model, with internal coordinate `x` and `B,M,J` in joules:

    L(v,x)=−B(x)−M(x)r+J(x)β²/2,
    p=L_v=v( M/r + J)/c²,       H=pv−L,
    r=√(1−β²),  β=v/c.

Require `|β|<1`, `M/r³+J>0` for a regular velocity-to-momentum map, and `H_x|p>0` if the response is to be interpreted as a positive clock rate. With `B'=b`, `M'=1−b`, the fixed-canonical-momentum derivative is

    H_x|p = −L_x|v = b+(1−b)r−J'β²/2.

The first equality is the Legendre envelope identity; the derivative is taken with `p` held fixed, which makes `β` change with `x` in general. In the compensated differential model `J'=b`, this becomes

    R_comp(r)=r+b(1−r)²/2.

It is not the affine process rate `b+(1−b)r` unless extra conditions hold. R160's time-matters input is a first-order phase-rate family under its own generator premise; it does not identify a real clock's phase generator with this subsystem's `H_x`.

## Finite phase at fixed momentum

For two coherent internal levels at the same canonical momentum `p`, assume independently calibrated lab duration `T`, corrected recoil and external phases, and choose the beat sign so `Δφ=TΔH(p)/ℏ`. Then

    ℏΔφ/(Q T) = (1/Q)∫_(x₁)^(x₂) H_x(p,x) dx,
    Q=x₂−x₁>0.

This is a finite secant average along the fixed-`p` path. Its local integrand uses the speed `β(x)` solving

    c p = β[M(x)/r+J(x)],
    β_x = −β[(1−b)/r+J']/(M/r³+J).

So one cannot hold `r` fixed inside this phase integral merely because the endpoints share momentum. Phase reported modulo `2π` leaves unwrapped values separated by `2πℏ/(QT)` in the normalized rate. A clock test therefore also requires a phase-unwrapping bound or a sufficiently constrained interval, coherence, and the specified level coupling.

## Apparent transfer at fixed velocity

For endpoint states compared at the same calibrated velocity, the finite transfer quantity from the Legendre transform is instead

    Y(v)=−ΔL(v)=ΔB+rΔM−β²ΔJ/2.

Under constant compensated share `ΔB=ΔJ=bQ`, `ΔM=(1−b)Q`,

    Y(v)/Q = b+(1−b)r−bβ²/2 = r+b(1−r)²/2.

This is the apparent compensated-transfer coefficient at that fixed velocity. It is an endpoint difference of `L` at held `v`, not the fixed-`p` phase integral. A calibrated interferometric phase can read `TY/ℏ` only with a common-path plane-wave comparison: choose the sign convention `Δφ=(TΔH−Δp Δx)/ℏ`, control the same lab path `Δx=vT`, and account for all endpoint momenta and external phases. Then `ΔH−vΔp=−ΔL=Y`. A same-momentum internal beat instead has `Δp=0` and reports `TΔH/ℏ`; it is generally a different quantity.

## Exact counterexample to identifying the two

Set `c=1`, `Q=1 J`, `b=1/2`, with `B₁=J₁=0`, `M₁=81/70 J`. At the second endpoint take `B₂=J₂=1/2 J` and `M₂=58/35 J`. Choose endpoint speeds `(β₁,r₁)=(4/5,3/5)` and `(β₂,r₂)=(3/5,4/5)`. Both have exactly the same momentum:

    p₁=β₁(M₁/r₁+J₁)=54/35,
    p₂=β₂(M₂/r₂+J₂)=54/35.

The fixed-momentum endpoint phase gap is `ΔH=513/700 J`; the normalized phase rate is therefore `513/700` for `Q=1 J`. At the second endpoint's fixed velocity, the compensated transfer is `Y/Q=81/100`. These differ exactly, despite sharing endpoints and obeying the compensated increments. The two measurements hold different variables fixed.

The symbolic controls are in `phase.py`; reproduce using `.venv/bin/python experiments/R164/phase.py`. The witness checks positive curvature-domain denominator and exact same-momentum equality, but no actual clock coupling or phase measurement is claimed. Without an independently justified phase generator and controlled path/readout, an observed phase cannot be assigned the apparent transfer coefficient `J` by algebra alone.
