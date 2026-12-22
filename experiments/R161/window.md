# R161 · Arm 3: finite cap windows and changing time origins

## Conventions and exact identity

Use the R160 dynamic signs. In the common material rest frame let `x=n·x`, `h(x)=-βx/c`, and let `V` be the selected fixed spatial region. The energy equation is `∂t u+∇·S=s`. The tilted-cap energy is

    A(β,t0)=∫V [u+β S_n/c](t0+h(x),x) dV,
    Y(β,t0)=E-vp_parallel=r A(β,t0).

The co-measured untilted baseline is `U(t0)=∫V u(t0,x)dV`. Integrating local energy conservation through each oriented interval from `t0` to `t0+h` gives the exact difference

    W(β,t0)=A(β,t0)-U(t0)
      =∫V∫₀ʰ s(t0+τ,x)dτ dV
       -∮∂V∫₀ʰ S(t0+τ,x)·n_out dτ dA.

The endpoint flux `S_n(t0+h)` from differentiating the spatial flux integral cancels the explicit `βS_n/c` cap term. Negative `h` means oriented integration. This identity does not require stationarity. It gives the paired even ordinate `Y_even=r[U(t0)+W_even]`, where `W_even=(W(β,t0)+W(-β,t0))/2`. Thus the baseline removes changes of the selected rest energy at the cap center, while `W_even` records only the wedge source and side exchange. A closed isolated whole with `s=0` and no side flux has `W=0` exactly.

For two center times `t_a,t_b`, the finite-window change is exactly

    W(β,t_b)-W(β,t_a)
      =∫V∫₀ʰ [s(t_b+τ,x)-s(t_a+τ,x)]dτ dV
       -∮∫₀ʰ [S(t_b+τ,x)-S(t_a+τ,x)]·n_out dτ dA.

This compares cap anomalies after subtracting the separately co-measured `U(t_a)` and `U(t_b)`. If both `s` and the boundary normal flux are periodic in time with period `T`, then `W(β,t0+T)=W(β,t0)` and the corresponding paired readout repeats. The sum of finite-window changes over an integer number of periods telescopes to zero. Neither identity implies `W=0` at an individual origin.

## Bound and sharp example

Suppose `|∂t s(t,x)|≤L_s(x)` and `|∂t(S·n_out)(t,x)|≤L_F(x)` throughout each wedge. The time-independent parts cancel in reversal. Since `h0=|βx|/c`, the mean-value bound on the odd-in-time part gives

    |W_even(β,t0)| ≤ β²/(2c²)
        [∫V L_s(x) x² dV + ∮∂V L_F(x) x² dA].

The right side is in joules: `L_s` is power-density per second and `L_F` is power-flux per second. It is sharp for the source term. Take zero side flux and `s(t,x)=k ρ(x)(t-t0)` with `k>0` and a smooth compact density profile `ρ≥0`. Then

    W(β,t0)=W_even(β,t0)=k β²/(2c²) ∫V ρ(x)x²dV.

For a normalized thin smooth shell concentrated near `x=±a`, this approaches `k β² a²/(2c²)`; an exact smooth shell uses its actual second moment. This same source saturates the bound with `L_s=kρ`. The signed reversal convention is essential: a time-independent source contributes oppositely on the two oriented wedges and cancels in the even average.

For an explicit periodic nonzero example, use `s(t,x)=kρ(x) sin(2πt/T)` and zero side flux. Its wedge anomaly is periodic in `t0` and generally nonzero at a selected origin; shifting the cap center by `T` repeats the reading. The periodic identity therefore permits a persistent periodic alias between the selected subsystem and its complement.

## Average over center times on one history

Now average the cap over all center times `τ∈[0,T]`, without resetting or preparing a new history. For fixed `h=-βx/c`,

    Ā_β(T)=∫V { T⁻¹∫_h^{T+h}u(τ,x)dτ
                   + β/(cT)∫_h^{T+h}S_n(τ,x)dτ }dV.

Relative to the co-measured baseline `Ū(T)=T⁻¹∫₀ᵀU(τ)dτ`, the exact endpoint term is

    Ā_β−Ū = (1/T)∫V { ∫_T^{T+h}u dτ − ∫₀ʰu dτ
                         +(β/c)∫_h^{T+h}S_n dτ }dV.

All integrals are oriented, including `h<0`. The first two terms are the finite-window boundary correction for the time-shifted energy average. A single boost also retains the mean selected flux term; it need not decay with `T`.

For the same history, pair `+β` and `−β` before bounding. Put `h0=|βx|/c`, and suppose the shifted windows overlap (`T≥2h0` throughout the bounded region). Their paired energy averages differ from the baseline only at the two interval edges, of total measure at most `2h0`. The paired flux difference compares the intervals `[h,T+h]` and `[-h,T-h]`; their symmetric difference has measure at most `4h0`, with the reversal factor `1/2` leaving `2h0`. If the complete rest-frame tensor is a static dust total with density `w(x)`, and both selected and complementary tensors satisfy the dominant energy condition, then pointwise `u_sel≥|S_sel|/c` and `u_sel≤w`, so `|u_sel|≤w` and `|S_sel|/c≤w`. Therefore

    |Ā_even(T)−Ū(T)| ≤ (2/T)∫V h0(x) w(x)[1+|β|]dV.

This is an `O(1/T)` edge bound with known spatial support and co-measured baseline. It includes a potentially nonzero time-independent net flux in the selected part: its integrals over equal-length shifted windows are identical, so reversal cancels it exactly. DEC is used only for the energy and flux magnitude bound; no equation of state or identification with canonical momentum is inferred.

The distinction between averaging and strobing matters. If `u` and `S` are periodic with period `P`, an average over a complete period `T=P` is independent of the shift `h` in each time integral. Thus the paired average equals the baseline exactly, even when a single-origin/stroboscopic cap anomaly is nonzero and repeats every `P`. For a noninteger observation window the boundary estimate above applies. Periodic strobing alone does not force stationarity or eliminate the repeated anomaly.

## Scope and exact controls

`window.py` checks the oriented linear-source integral, saturation of the temporal-slope bound, periodicity of the sinusoidal wedge integral, the sign `Y=rA`, the paired finite-window edge coefficient, and steady-flux cancellation. Reproduce with `.venv/bin/python experiments/R161/window.py`. The witness is a conservation-ledger example, not a proposed material mechanism. A whole closed system has no such net source or side exchange; the selected open region can. A bound on total unsigned power alone does not provide the spatially weighted temporal derivative bounds above. R160's dynamic construction and signs are the source conventions; this arm adds no empirical inputs or inferred equation of state.
