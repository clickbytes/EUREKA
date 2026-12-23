# R192 · Calibration audit and F05 comparison

[Plan](PLAN.md) 2507dc0fb41122e9cc90533ffb69b1b154076dfb. EUREKA inputs 6609807d5ad23c88479fd4068f1ac4c782ccdd6f. [STO E3](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/correspondence.py#L25-L27) supplies a phase convention. No mass coupling or [P071/F03](../../papers/P071/registry.json) fixed-momentum inference enters these local response laws.

## F01 · Common window

Use [P099/F02](../../papers/P099/registry.json) and [R191/F01–03](../R191/RUN-001.md). Real cycles are unwrapped phase increments in radians divided by 2π. All four positive rates in Hz share the same T > 0 seconds of proper time. Write Mⱼ = ⟨xʲ⟩ for uniform proper-time moments of dimensionless x = θ/θ₀, with both temperatures in kelvin. For normalized fourth rate g, dividing counts after integration gives

$$
X=1/\mu,\quad Y=M_2/\mu,\quad Z=\frac{N_D\nu_{B0}}{N_B\nu_{D0}}=\frac{\langle g(x)\rangle}{\mu},\qquad \mu=M_1.
$$

Equivalently average g(x)/x with weight x dτ/(Tμ). Reject nonpositive readings and apply R191 band, endpoint and variance feasibility before testing Z. In the cubic arm the third central moment is Z/X − 3μV − μ³, with V = M₂ − μ². At V = 0 only the compatible constant works, so Z = μ² for the cubic.

## F05 · A redundant channel

For g(x) = (1+x²)/2 the entire fourth-channel compatibility test after R191 is

$$
Z=(X+Y)/2.
$$

Failure rejects the assumed law and observation model together. Equality preserves every R191 witness, since the added reading contains no third moment. In contrast, the cubic can distinguish different third moments. Neither response generally recovers time order.

For example, take x(Ts) = 1 ± sin(2πs)/2 on 0 ≤ s ≤ 1. Both smooth paths run from 1 to 1 in [1/2,3/2]. The sine and its cube integrate to zero, its square to 1/2. Thus μ = 1, V = 1/8, M₃ = 11/8. Both paths give X = 1 and Y = 9/8. The cubic gives Z = 11/8 and the redundant channel gives Z = 17/16. Time reversal exchanges the paths without changing any count.

## Change of calibration

A common temperature unit conversion leaves x unchanged. Moving the calibration point to θ₀′ = λθ₀, λ > 0, instead requires x′ = x/λ. Divide the band, endpoints and μ by λ, V by λ² and the third central moment by λ³. Keep T, actual temperatures, frequencies and counts fixed. For any normalized law f with f(λ) defined and positive, use ν₀′ = ν₀ f(λ) and f′(x′) = f(λx′)/f(λ), where primes denote reparametrization. Thus the first three reference rates acquire factors 1, λ, λ². X′ = λX and Y′ = Y/λ.

- Cubic D acquires factor λ³, giving Z′ = Z/λ².
- Redundant D acquires factor (1 + λ²)/2. Its new response is (1 + λ²x′²)/(1 + λ²), giving Z′ = 2λZ/(1 + λ²) = (X′ + λ²Y′)/(1 + λ²). Reusing the original coefficient pair would change the physical law.

At λ = 3/2 the new calibration point lies at the original upper edge. The example has band [1/3,1], both endpoints 2/3, V′ = 1/18 and (X′,Y′) = (3/2,3/4). The cubic gives Z′ = 11/18 and the redundant channel gives Z′ = 51/52.
