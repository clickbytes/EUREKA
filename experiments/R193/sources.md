# R193 · Source audit and F05 limits of inference

[Plan](PLAN.md) 2d3d041be0b7707d544cd5f6c83d1797e3b4f119. EUREKA inputs f16677a17045fddc6285dc83fca1f5568a093d83. [STO E3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/correspondence.py#L25-L27) supplies the cycle convention only. The [P098/F08 question](../../docs/NEXT-FIVE.md) concerns impulse and timing channels with different error sources.

## F01–F04 · Raw readings and calibration

As in [R190](../R190/RUN-001.md) and [R192](../R192/RUN-001.md), Nⱼ = ΔΦⱼ/(2π) is a real unwrapped count on a common proper-time interval of T > 0 seconds. Divide by the calibrated rate νⱼ₀ in Hz to obtain seconds. With x = θ/θ₀, uniform proper-time mean ⟨·⟩ and one dimensionless gain g > 0, the log signal before individual readout error is

$$
s_j=\ln\frac{gN_j}{\nu_{j0}(1\,\mathrm{s})}
=h+\ln\langle x^{k_j}\rangle,\qquad
h=\ln\frac{gT}{1\,\mathrm{s}}.
$$

For a constant x = z the null prediction is h + kⱼ ln z. With no gain prior h is free even when T is known. A common shift of all logs is absorbed in h. A change θ₀′ = λθ₀ requires νⱼ₀′ = λ^kⱼ νⱼ₀. Divide the band and endpoints by λ and subtract kⱼ ln λ from each log reading and both interval edges. This leaves h unchanged and preserves compatibility.

- [R172](../R172/RUN-001.md) compares reciprocal states and shared gain across events. Here one gain applies across channels. The earlier separation thresholds do not apply to fitting one record.
- [R173](../R173/RUN-001.md) supplies the shared-denominator constraint. Independent raw intervals mean every tuple in their Cartesian product is allowed. No probability distribution is assumed. The resulting ratio intervals share a denominator and cannot be varied freely. Arbitrary unbounded channel-specific log errors would let any permitted constant fit.
- With endpoints withheld, test every z in the band. With both known, unequal endpoints already exclude a constant, and equal endpoints fix z. For unit endpoints, A = 1 s and C = 9/8 s would need B = 1 s and B = 9/8 s respectively. Both values are allowed separately, but one B cannot equal both.

## F05 · A rejection need not identify a history

With exponents 0,1,2,3 and gT = 1 s, the profiles x = 1 ± sin(2πτ/T)/2 in [1/2,3/2] yield the same normalized readings (1,1,9/8,11/8) s. Odd sine moments vanish and the second is 1/2. These histories reverse the time order while preserving unit endpoints. At zero error a constant fails even without endpoints because the first two channels force z = 1 and the last two disagree.

**Changed calibration.** If the true reference rates equal the assumed ones times (1,1,9/8,11/8), a constant x = 1 gives exactly those nominal readings. This violates the fixed calibrations. A single shared gain cannot implement it.

**Inconsistent data.** At zero error (1,1,1,2) s exclude every history in the stated power model. The first three readings force ⟨x⟩ = ⟨x²⟩ = 1 and zero variance, so the fourth must also be 1 s. The null test alone cannot establish that a varying solution exists.

A follow-up could ask which separately timed subwindow counts distinguish a history from its reversal. Full-window counts alone lose that ordering.
