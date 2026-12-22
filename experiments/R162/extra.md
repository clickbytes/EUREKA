# R162 · Arm 5: a measured edge aggregate closes the average

## Exact identity and sufficient additional record

Use the R161 conventions: `h(x)=−β(n·x)/c`, with support radius `R`, `T≥2R/c`, and exactly matched histories. At each rest-frame position define the signed edge record

`K_β(x) = ∫_T^{T+h} u(t,x)dt − ∫_0^h u(t,x)dt + (β/c)∫_h^{T+h} S_n(t,x)dt`.

Integrals are oriented, including for negative `h`. The R161 finite-window identity gives

`Ā_β(T)−Ū(T) = T⁻¹∫_V K_β(x)dV`.

For paired speeds, the a sufficient additional spatially resolved record is

`K_even(x) = [K_β(x)+K_{−β}(x)]/2`,

so `Ā_even−Ū = T⁻¹∫_V K_even dV` exactly. Measuring the weighted spatial integral `Q_edge=T⁻¹∫_V K_even dV` suffices to subtract the complete edge alias, leaving zero residual relative to this identity. A spatially resolved record is stronger than needed if only the total integral is sought; it also permits reweighting by other speed contrasts. The record consists of beginning/end edge energy integrals and the signed longitudinal flux integral over the shifted window. It does not require resolving the source or assigning canonical momentum.

`K_even(x)` has units J·s/m³, and `Q_edge` has units J. The identity requires the same history and center-time window for cap and baseline, both reversal signs, and consistent flux orientation. If only energy-edge records are added while the flux term is unmeasured, a time-independent selected flux still aliases a single signed cap; it cancels in the paired even average but not in an unmatched or one-sided record. If the measured edge aggregate has bounded error `ε_edge`, subtraction leaves at most that error (plus the existing channel errors). This is an exact accounting identity, not a stationarity test.

## Positive and negative controls

For `u(t,x)=u₀(x)+a(x)t²/2`, `S_n=0`, one obtains exactly

`K_even(x)=a(x)T h(x)²/2`, `Q_edge=∫_V a(x)β²(n·x)²/(2c²)dV`.

This is nonzero for nonzero nonnegative `a` supported where `n·x≠0`. It saturates the R161 temporal-slope bound at center time zero because `s=∂ₜu=a(x)t` and `|∂ₜs|=a(x)`. Measuring and subtracting the edge aggregate removes this deliberately sharp alias.

For constant `u=u₀(x)` and constant selected flux `S_n=S₀(x)`, the energy edge terms cancel and `K_even=0`. A single signed cap retains `K_β=βTS₀/c`, so a one-sided flux record is not an adequate replacement for the paired aggregate. This is the negative control: no paired edge residual is inferred from a constant history even when the selected subsystem carries nonzero steady flux.

Both examples can be embedded in the allowed open-part ledger with a sufficiently large static dust total and an opposite complement source; they assert no material dynamics. The extra aggregate closes the specified finite-window alias class but cannot distinguish a real exchange mechanism from a bookkeeping split. If the goal is to test stationarity itself, one needs additional independent dynamical or spatially resolved information.

## Exact verification

Run `.venv/bin/python experiments/R162/extra.py`. It checks the paired edge identity controls by exact integration, the nonzero single-cap steady-flux term, and the sharp quadratic-energy positive control. It uses no sampling or grids.
