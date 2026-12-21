# R70 · Uniform-star trace and conformal clock cycles (T03–T04)

Frozen plan `experiments/R70/PLAN.md` at `30f7b79a9f21f267a19833760b9c62620a0fae0a`; execution checkout is the frozen plan revision. Pinned inputs: STO `27f8d868ed16cc121bd908dd641cb5859611d6a4`, especially `proofs/correspondence.py` E9/E10 and `docs/correspondence.md`; time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, especially `proofs/D3-001.md` and `D3-008.md`. Files changed in this delegated branch: `experiments/R70/trace.md` and `trace_check.py` only. No commit.

## T03 · Exact uniform-density star trace ratio

### Direct transformation from STO E10 and E9

Take a static, isotropic, constant-energy-density Schwarzschild interior with areal radius `R`, mass `M`, and compactness `u=2GM/(Rc²)`. Define `x=r/R`, `A=√(1−u)`, and `s(x)=√(1−u x²)`. For `0<u<8/9`, the exact interior solution is

`N(x)=(3A−s)/2`, `P(x)/ε=(s−A)/(3A−s)`,
`dV=4πR³x² dx/s`, `Mc²=4π εR³/3`.

The source E9 implementation verifies `N(1+P/ε)=A` exactly. E10 states the static-star trace integral (negative spacetime trace) is the Tolman mass minus six times pressure-lapse integral: `∫(−T)N dV=Mc²−6∫PN dV`. Multiply the exact `P` and `N`: `PN=ε(s−A)/2`. Thus

`I_P=∫PNdV=2π εR³ ∫₀¹x²(1−A/s)dx`,
`Q_trace/(Mc²) := 1−6I_P/(Mc²) = 1−9∫₀¹x²(1−A/s)dx`.

The integral has a closed form. With
`J_s=∫₀¹ x²/s dx=[asin(√u)−√u√(1−u)]/(2u^(3/2))`,
we get

`q(u)=Q_trace/(Mc²)=−2+9√(1−u)J_s`
`=−2+(9/2)√(1−u)/u^(3/2) [asin(√u)−√u√(1−u)]`.

Every term in `q` is dimensionless. `I_P` has units Pa·m³=J; `Mc²` is J. This is a whole-star global trace ratio, not the local lapse or the rate of an individual clock.

### Weak field, sign zero, DEC and physical scope

Expansion about `u=0` gives
`q(u)=1−3u/5−12u²/35−8u³/35−64u⁴/385+O(u⁵)`.
The leading deficit `3u/5=6GM/(5Rc²)` agrees with the weak-field E10 result `2|W|/(Mc²)` for `W=−3GM²/(5R)`.

The sign has a rigorous bracket. In the integral form, for each `0≤x<1`,
`A/s=√[(1−u)/(1−ux²)]` strictly decreases as `u` increases because
`d ln(A/s)/du=(x²−1)/(2(1−u)(1−ux²))<0`.
Therefore `1−9∫x²(1−A/s)dx` is strictly decreasing for `0<u<8/9`. It begins at `q(0)=1`; the high-precision controls give `q(3/4)=0.1275987284684357>0` and `q(8/9−)=−0.3592500043520200<0`. There is exactly one zero, `u₀≈0.7963477801380618941`, so `q>0` below `u₀` and `q<0` above it until the Buchdahl endpoint. The exact zero is equivalently the root of
`(9/2)√(1−u)[asin(√u)−√u√(1−u)]−2u^(3/2)=0`.

The dominant energy condition (DEC) for this constant-ε perfect fluid requires `P≤ε` everywhere; pressure is largest at the center. There `P_c/ε=(1−A)/(3A−1)≤1` iff `A≥1/2`, i.e. `u≤3/4`. Thus the DEC subset has a strictly positive global trace ratio, at least `q(3/4)`; the zero lies outside DEC but below Buchdahl's `8/9` regularity limit. At `u→8/9`, central pressure diverges, so the endpoint is excluded. The constant-density exact solution is an idealization with infinite sound speed and nonzero surface density jump; no realistic stellar equation of state is claimed.

STO `proofs/correspondence.py::e10_bound_clock_with_gravity` explicitly presents the Tolman-minus-pressure identity and verifies the weak-field limit symbolically. E10's mathematical result is conditional on a static spherical solution; the source correspondence describes stationary closed-system E6 as classically proved and nonstationary/general clock interpretations as open. E9 gives the local static lapse from matter data, while E10 is a global trace estimator. They are not interchangeable. In particular, `q(u)` can approach or cross zero in the idealized non-DEC domain while `N(r)>0` for every regular `u<8/9`; a zero global trace ratio is not a vanishing local lapse or an individual clock stopping.

### Literature screen

Screened 2026-12-21 for “uniform density Schwarzschild interior solution central pressure Buchdahl compactness exact.” The classical Buchdahl paper summarizes the interior-solution inequalities ([Buchdahl, *General Relativistic Fluid Spheres*, Phys. Rev. 116, 1027 (1959)](https://journals.aps.org/pr/abstract/10.1103/PhysRev.116.1027)); an accessible review states the constant-density solution requires compactness below `4/9` in `GM/(Rc²)` notation and notes the infinite sound-speed idealization ([Lattimer, compact stars notes](https://www.astro.sunysb.edu/lattimer/PHY521/compact.pdf#page=3)). The novel algebraic target here is only the E10 trace ratio/sign from that standard solution; no priority claim is made.

## T04 · Conformal cycle invariance and nonuniversal rates

### Exact D3-001 transformation

For `g̃=Ω²g` with positive spacetime-dependent `Ω`, a timelike interval transforms as `dτ̃=Ωdτ`. D3-001 assumes every rest mass and every clock proper frequency shares the universal inverse scaling, `ν̃=ν/Ω`. Hence the local cycle increment transforms exactly as

`dC̃=ν̃dτ̃=(ν/Ω)(Ωdτ)=νdτ=dC`,

and the integral between the same events is unchanged. Null cones and null curves are unchanged under the conformal map, so cycle counts attached to light/worldline coincidences are invariant under these stated universal-unit assumptions. The dimensional cancellation is exact: `Ω` is dimensionless, `ν` has s⁻¹, and `dτ` has s. It is not a prediction that every conceivable matter species must realize this scaling; universality is an explicit premise.

### Conditional species-dependent scaling and measurable comparison

For a static clock at rest with lapse `N`, proper time is `dτ=Ndt`. D3-008 parameterizes a possible non-GR local-position-invariance alternative by coordinate-time rate
`dC_A/dt=ν_A N^(1+β_A)`, where `β_A` is a constant species exponent and GR is `β_A=0`. For two species at the same place,
`(dC_A/dt)/(dC_B/dt)=(ν_A/ν_B)N^(β_A−β_B)`.
Between locations 1 and 2, the double ratio cancels the reference frequencies:

`[(rate_A/rate_B)_1]/[(rate_A/rate_B)_2]=(N_1/N_2)^(β_A−β_B)`.

For `β_A≠β_B` and `N_1≠N_2`, this is a dimensionless, measurable relative-clock discrepancy while optical geometry/light paths are held fixed. For small `Δβ=β_A−β_B`, its log is `Δβ ln(N_1/N_2)`. With common exponent `β_A=β_B=β`, local comparison is constant, though redshift between locations becomes `(N_1/N_2)^(1+β)` under the proposed law; a universal exponent is therefore not a differential species signal. D3-008 labels this a parametrization of a possible violation, not a consequence or empirical finding; the programme's own predicted species differences are zero.

The transformation law in D3-001 is exact invariance under universal changes of description. The `β_A` extension is a distinct conditional clock law, and cannot be inferred merely from rewriting units. The resulting comparison concerns measured cycle rates, not a gravitational potential as such: `N` is the specified static lapse, frequency standards are calibrated at a reference point, and the same optical geometry is assumed in the comparison. At `N=1` everywhere, all predicted double ratios return 1, regardless of `Δβ`.

### Source status and literature screen

D3-001 proves cycle invariance from conformal proper-time scaling plus universal inverse frequency scaling and identifies Dicke's change of units; its checked test is `test_cycle_counts_do_not_depend_on_the_units`. D3-008 derives the relative-species observable from its explicitly assumed `N^(1+β_A)` law, calls the exponent a possible LPI violation, and states there is no proposed mechanism. It reports no new measurement. The related correspondence summary calls E9 proved within its static-fluid premises; quantum and nonstationary extensions remain open.

Screened 2026-12-21 for “Dicke 1962 conformal transformation units clock frequency cycle count.” D3-001 cites Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962), and Wald, *General Relativity* (1984), Appendix D. These are provenance for the conformal/unit framework, not evidence for nonuniversal exponents. D3-008 itself cites the experimental literature separately and states its programme predicts `β_A−β_B=0`; this turn performed no empirical data fit or bound.

## Independent controls and run record

The script uses mpmath 1.3.0 at 50 decimal digits. It compares analytic `q(u)` against direct quadrature at multiple compactness values, checks the DEC/sign bracket and unique root by monotonicity plus bisection, tests the weak-field coefficients, verifies universal cycle cancellation, and evaluates a nonuniversal double ratio. Numerical checks corroborate the transformations; analytic derivations above establish them.

Command: `.venv/bin/python experiments/R70/trace_check.py`

```text
PASS exact trace integral and analytic form
PASS weak-field limit and DEC/sign bracket
PASS universal conformal cycle invariance
PASS conditional nonuniversal rate discrepancy
trace fraction u=.75 = 0.1275987284684357011881565152843114645681
trace fraction u=8/9 = -0.359250004352020031395063140524126348861
zero compactness = 0.7963477801380618940687432931031201699994 residual = 5.3455294e-51
weak-field coefficients = -0.600003428594 -0.342859428588
universal cycles original/transformed = 2.1 2.1
nonuniversal double ratio = 1.0901383575693510276
```

The root residual is below `1e-50`; all normalized comparisons meet the plan's `1e-8` tolerance. No failures or empirical claims were removed.
