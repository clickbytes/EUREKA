# R415 · Two measured speeds leave a free constitutive parameter

E-370 · Conditional · [plan](PLAN.md) · [check](check.py) · [journal](../ORR/JOURNAL.md). Coordinator, 2026-12-25 UTC, 03:02. Starting inference rejected during development. Two measured speeds need not be two independent constraints, even for an ideal detector resolving both modes. Parent [R412](../R412/NOTES.md). See the plan for source pins.

## F01 · What is assumed measured?

Use the flat, homogeneous, co-moving, linear, isentropic, no-entrainment model of [R411](../R411/NOTES.md). Suppose an independent readout can identify both longitudinal sectors and measure speeds by comparison with the same causal cone. Total stress does not suffice. Use s as the positive relative-wave speed in units c, y=s², λ=h/(4K), b=zF″/F′. In this note restrict to K>0, 0<λ<1, b>0, 1−3λb>0. These are local coefficient restrictions. The two measured squared speeds are

    1/3,     y=b(1−λ)/(1−3λb).

The first yields no further coefficient. Demand y≤1 for a subluminal or luminal relative characteristic. No claim follows about arbitrary moving states.

## F02 · Inverse family

For any 0<λ<1 the second equation gives

    b=y/(1−λ+3λy),   1−3λb=(1−λ)/(1−λ+3λy)>0.

Each choice yields the same speed. At z=1 and K=C=1 a local positive polynomial equation of state realizing the coefficients is

    F(z)=4λ[1+(z−1)+b(z−1)²/2].

Then F(1)=F′(1)=4λ and F″(1)=4λb. F and its first derivative stay positive in a neighborhood. This construction prescribes local derivatives. It imposes no global equation of state, high-density completion or microscopic variation of the material clocks.

## F03 · Matched witnesses

For y=1/5 and the same A, ρ₀=A³, C, K and four-velocities, compare

| λ | h | G | b | D | −p/R on the relative wave |
|---|---|---|---|---|---|
| 1/4 | 1 | 3 | 2/9 | 10/3 | 1/18 |
| 1/2 | 2 | 2 | 1/4 | 5/2 | 1/8 |

Both have the same total background stress A⁴ diag(3,1,1,1) in action units. At equal dimensionless R amplitude the pure relative modes have zero linear stress but unequal p amplitudes. Calibrated access to partial enthalpy or a tagged perturbation would be new information.

## F04 · Conditional recovery

Assume a pure relative eigenmode with P=J=0, R≠0 and a calibrated, independently referenced instantaneous fractional rate perturbation p of a constant-f test phase ∫fH ds. A separate probe measures the fractional perturbation R of ρ/H³. Matching phases, events and directions is essential. The response ratio d=−p/R=λb lies strictly between 0 and 1/3. Then

    b=d+y(1−3d),     λ=d/b.

At fixed y=1/5 the two d predictions differ by 5/72. Closed absolute uncertainty intervals of equal half-width ε are disjoint if ε<5/144. This bound treats y and the model as exact and applies to the ratio itself. Unknown gains, nonconstant phase coupling, a shared reference tracking H, mixed eigenmodes or unresolved gates invalidate the interpretation. Any finite rate errors at R near zero can make the ratio useless.

## F05 · Zero, coincidence and clock ambiguity

For y=1/3 one recovers b=1/3 at every allowed λ. Separating modes by speed then fails. Preparing P=J=0 would need independent information. At y=0 the domain fails, covering stationary or singular limits including pressureless matter. At λ=1 or D=0 division must be revisited from R411. For R=0 the ratio is undefined. Even measured b,λ at one z do not fix F away from the point. Adding a small multiple of (z−1)³ at z=1 leaves all coefficients here unchanged. A prescribed test clock can also have any constant positive f without affecting the wave speeds in the test limit.

**Obstruction.** Equal cone, background stress and both acoustic speeds fail to determine even the local material coefficients. A calibrated relative amplitude fixes two local dimensionless combinations. No universal ticking law follows.
