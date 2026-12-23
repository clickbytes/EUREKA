# R196 · Source audit and F05 alternatives

[Plan](PLAN.md) 5c50c88700b49a459ff35387c2d7ef7df7d890bf. EUREKA inputs 25eaa4275da1a4e78bbbaccb4b8bcc8852930fab. [STO S1–S2](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L67-L68) and [the source model](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py#L3-L15) use masses linear in two scales and assume rates proportional to mass. A common scale cancels from simultaneous ratios. The thermal or mass response powers in [R191](../R191/RUN-001.md) and [R195](../R195/RUN-001.md) are separate assumptions. Here x is a dimensionless state, with no identification with v/Λ, temperature, mass or inverse Lorentz factor.

## F01–F04 · Fixed units and the time measure

On one co-located proper-time window T in seconds, divide each unwrapped cycle count by its calibrated frequency in Hz. The readings in seconds are integrals of λ times 1, x and x² against dτ. Changing a unit must transform both frequency and time consistently. Here λ changes the rates at fixed proper-time measure. The normalized measure λ dτ/∫λ dτ is a weighting for ratios, with no independent claim about spacetime geometry. A common constant readout gain as in [R193](../R193/RUN-001.md) cancels even after integration.

Because λ is bounded away from zero, vanishing weighted variance forces constancy almost everywhere in proper time. A different assigned value at an isolated jump or endpoint does not change any integral. Pointwise constancy would require a further regularity convention.

## F05 · When the channels drift separately

Allow unknown positive factors λ_A, λ_B, λ_C multiplying 1, x, x². Even within [1,4], take x = 3/4 and 5/4 on equal halves and factors (2, 2/x, 2/x²). The three effective normalized rates are identically 2. A constant x = 1 with all factors 2 gives the very same record.

Conversely, for constant x = 1 take factors (2,2,17/8). Dividing the second and third normalized counts by the first gives apparent moments 1 and 17/16. These exactly match the two-half varying example with common multiplier 2. Thus either verdict about constancy can fail under separate uncalibrated responses.

## What additional calibration supplies

Even knowing T and the whole multiplier function does not generally suffice with only total counts. Take λ = 1 for the first 2T/3 and λ = 2 for the last T/3. The two pieces have equal weighted duration. Assign x = 1/2 then 3/2, or reverse those values while keeping λ fixed. Every integrated channel of the form λ f(x) agrees, yet the proper-time means are 5/6 and 7/6.

An independent calibrated elapsed time and absolute first-channel count give the mean multiplier. To undo weighting directly, resolve the second channel in time and divide its increments by the corresponding λ before integrating. Alternatively, paired dense cumulative records indexed by proper time give x almost everywhere from their calibrated derivative ratio, as in [R194](../R194/RUN-001.md). This requires a shared multiplier or known channel corrections.
