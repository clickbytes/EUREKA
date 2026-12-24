# R299 · D1 notes

2026-12-24. [Plan](PLAN.md). Cards: [D1.json](../../translation/D1.json). STO at `27f8d868ed16cc121bd908dd641cb5859611d6a4`. This is a translation of known results, not a derivation from nothing. Standard physics below is recalled (standard result, source not opened).

Conventions: signature (-+++), `u^μ = dx^μ/dτ`, `γ = 1/√(1−β²)`. Responses `(v, Λ, M)` in `ħ = c = 1`. `fp` is the share of the proton mass that follows v; `m_e ∝ v`; `m_p` responds as `(fp, 1−fp, 0)`. Binding and the neutron-proton difference are neglected. No card has an M response: no gravity enters.

## F01 · D1-01, momentum and the second law

**Premises.** Point particle; action `S = −∫ m(x) c² dτ + S_ext`; m is a positive smooth scalar; `S_ext` gives an ordinary force (for example a charge in a field).

**Derivation.**
1. In coordinate time `L = −m(x,t) c² √(1−u²/c²) + L_ext`.
2. `∂L/∂u = γ m u = p`.
3. `∂L/∂x = −c² ∇m/γ + F_ext`.
4. So `dp/dt = F − (m c²/γ) ∇ ln m`.
5. In four-vector form `d(m u^μ)/dτ = F^μ − c² ∂^μ m`. Here `F^μ` is the four-force; its space part is `γ` times the three-force `F` of step 4. The time part is `d(γ m c²)/dt = F·u + (c²/γ) ∂_t m`.
6. Expand: `m a^μ = F^μ − c² (∂^μ m + u^μ u^ν ∂_ν m / c²)`. So `a^μ = F^μ/m − c² (η^{μν} + u^μu^ν/c²) ∂_ν ln m`. The extra term is orthogonal to `u`. The form with `F^μ/m` needs `F^μ u_μ = 0` (true for the Lorentz force).
7. At rest with `F = 0`: `a = −c² ∇ ln m` (STO S3).

**Objective content.** Write `m_X = Ω(x) m_X0 + ...`. A part of `∂ ln m` common to all bodies is the geodesic equation of `Ω²g` (STO E2): matter alone cannot call it a force. Light does not read it (E8), so comparing with light can see it. The composition-dependent part is `∂ ln m_A − ∂ ln m_B = (f_A − f_B) ∂ ln(v/Λ)` (S2). At rest the difference of the accelerations is `−c²` times this.

With m uniform in space but changing in time, `F = 0` gives `γ m u = const`: momentum is kept, speed is not.

**Response.** Two bodies, same force, from rest: `a_e/a_p = m_p/m_e`, `(fp−1, 1−fp, 0)`. Momenta at one speed: `p_e/p_p = m_e/m_p`, `(1−fp, fp−1, 0)`. These hold for constant scales and do not use the gradient term.

**Status REWRITTEN.** S3 names the new term. Its scope is smaller than the card: S3 uses `L = ½ m(x) ẋ² − m(x) c²`, released at rest, with no other force (`proofs/scale.py`). `a_e/a_p` moves, but the proton is a second species brought in from outside the objective form. By the strict reference rule that is an extra row, so the status is not RESPONDS; S3 rewrites the gradient term.

**Held fixed.** Same size of charge and same field. If instead the two bodies had the same kinetic energy or the same speed, the acceleration ratio is not the same observable and the momentum ratio changes.

**Limits.** Classical, spinless, no radiation reaction. m(x) is a given external field; its own equation and the energy it exchanges are not included.

## F02 · D1-02, E² = p²c² + m²c⁴

**Premises.** The action of F01 with constant m, no external force.

**Derivation.**
1. `p = γmu`.
2. `H = p·u − L = γ m c²`.
3. `H² − p²c² = γ²m²c⁴(1 − u²/c²) = m²c⁴`.
4. For `m > 0` divide by `m²c⁴`: `(E/mc²)² − (p/mc)² = 1`.
5. `m → 0` at fixed E gives `E = pc`, so the same relation covers light.

**Response.** `E/mc²` at fixed speed: `(0,0,0)`. `m_e/m_p`: `(1−fp, fp−1, 0)`; this is STO S2 about masses, not about the relation. The second species is outside the objective form, so it is an extra row.

**Silent on** the dynamics behind the relation: no mass-shell relation is stated and the point action is input.

**Status IDENTICAL.** STO uses the metric-coupled action (P1) from which the relation follows, and adds no term. No proposition read restates it. FR01 found that the premises tested there do not force `E₀ = mc²`; STO was not found to supply it either. E6 is about a system's total mass, not about this relation.

**Held fixed.** The speed. At fixed momentum in units of another mass, `E/mc²` moves through `p/mc`.

**Limits.** If m depends on position (F01), `E² − p²c² = m(x)²c⁴` still holds locally, but E and p are not separately conserved.

## F03 · D1-03, time dilation

**Premises.** Lorentzian interval; an ideal clock reads τ. FR03 lists what that costs (covariance, one boost constant, clock coupling).

**Derivation.** `c²dτ² = c²dt² − dx²`, with `dx = u dt`, gives `dτ = dt √(1−β²)`.

**Objective form.** The ratio of the readings of two clocks of one kind over one pair of events. No unit and no scale appears. For clocks of two kinds the ratio is `(ν_A/ν_B) √(1−β²)`: the first factor follows S2, the second does not.

**Response.** At fixed β, `(0,0,0)`. A different preparation, which does not decide the status: give a proton, at rest at the start, a fixed voltage from a chemical cell (cell temperature and concentrations neglected). Then `γ − 1 = eV/(m_p c²)`, and `eV ∝ m_e α²` at leading order (standard result, source not opened). So `γ − 1 ∝ m_e/m_p`: `(1−fp, fp−1, 0)`. The formula did not move; β did.

**Status IDENTICAL.** Change 1 keeps intervals and P1 uses τ. L1 quotes `dτ/dt = √(1−v²/c²)` only as a limit statement, so it is not counted as a restatement. That all processes share the factor is assumed, not derived, by STO (FR02, FR03).

**Limits.** Inertial or ideal clocks. No gravity.

## F04 · D1-04, action of a free particle

**Premises.** As F02.

**Derivation.**
1. `S = −mc² ∫dτ`.
2. `ω_C = mc²/ħ`. So `S/ħ = −∫ω_C dτ = −Φ`, Φ the Compton phase.
3. STO P1: `∫(−T) d⁴x = mτ` (c = 1). So `S = −∫(−T) d⁴x`.

**Objective form.** Φ is a pure number for a given worldline segment. To say how it responds one must say which segment, that is, what measures τ. Here: N ticks of an electronic clock carried along, `τ = N/ν`, `ν ∝ m_e α²`.

**Response.** Electron: `Φ ∝ m_e/m_e`, `(0,0,0)`. Proton: `Φ ∝ m_p/m_e`, `(fp−1, 1−fp, 0)`. With another reference clock (for example a molecular vibration) the numbers change; a phase has no response until the clock is named.

**Silent on** the variational law: P1 states the value identity, not that the action is stationary.

**Status REWRITTEN** by P1 (and E3, an identity). The electronic clock and the second species are outside the objective form, so the rows are extra and do not make it RESPONDS. P2 extends it to a gas, P3 gives zero for massless particles.

**Held fixed.** The tick count. This is the choice that carries the response.

**Limits.** Classical point particle. Absolute phase of a single worldline is not measured; differences between paths or species are. Fields in a quantum state are not covered (O2).

## F05 · D1-05, Doppler effect

**Premises.** Special relativity, a plane light wave in vacuum, source speed β in the observer frame, θ between the source velocity and the line from source to observer (observer frame).

**Derivation.**
1. Source period in its rest frame `T₀`; in the observer frame `γT₀` (F03).
2. In that time the source gets closer by `β c γT₀ cos θ`.
3. Arrival period `γT₀ (1 − β cos θ)`.
4. `f_obs/f_src = √(1−β²)/(1 − β cos θ)`. Head on: `√((1+β)/(1−β))`. Transverse (θ = 90°): `√(1−β²)`.

**Objective form.** A ratio with no scale at all, given β and θ. β itself can be measured by light: the two-way ratio from a mirror is `(1+β)/(1−β)`, also without scale.

**Response.** At fixed β, θ: `(0,0,0)`. Held instead: two chosen lines in resonance. A molecular rotation line has `ν_rot ∝ m_e²α²/m_N`, an electronic line `ν_el ∝ m_eα²` (standard scalings, source not opened; nuclear mass ∝ m_p here). The factor `f_obs/f_src` that shifts an electronic line (source) down onto a molecular rotation line (absorber) is `D* = ν_rot/ν_el ∝ m_e/m_p`: `(1−fp, fp−1, 0)`. The required β responds; the formula does not.

**Silent on** the light wave itself: STO supplies no Maxwell equations.

**Status IDENTICAL.** STO keeps the causal and interval structure. E11 is the expansion redshift `1+z = a_obs/a_em`, a ratio of matter scale at two times, not this kinematic formula.

**Held fixed.** β, θ, one kind of clock, equal scales at emitter and observer. If the scales differ between the two places, the observed ratio carries an extra factor `ν(x_em)/ν(x_obs)` (the E9 and E11 type), separate from D(β, θ).

**Limits.** Vacuum, flat space, no recoil. The recoil shift of an atom is of relative size `hν/(2 M_atom c²)`, a correction that does respond.

## Observations

1. **A response belongs to a formula plus a preparation.** D1-03 and D1-05 are exactly scale-free at fixed β. Fixing a voltage or a pair of lines instead makes β move. The panel status should not be read as "no experiment with this formula responds".
2. **Status rules overlapped.** Almost any formula with a mass can be made to "respond" by comparing two species. The strict reference rule (roadmap) now settles it: only quantities in the objective form count as reference.
3. **D1-01, D1-02 and D1-04 are one object.** D1-01 and D1-02 both follow from the action of D1-04. Three cards, one premise; they are not three independent checks of STO.
4. **S3 is narrower than its use.** S3 is derived with a slow-motion Lagrangian at rest. The relativistic term carries `1/γ` in `dp/dt` and the projector in `a^μ`. This note derives it; a transfer note could offer it to the author of STO. It is standard scalar-coupling mechanics, not a new result.
5. **No contradiction inside STO was seen** in the propositions read (S2, S3, E2, E3, E11, P1–P3, and L1). The sign `S = −∫(−T)d⁴x` is consistent with P1 as used here.
6. E2's "common factor is a metric" is for matter only. A universal mass gradient is invisible to matter clocks and rods but not to the comparison with light (E8b bounds it). So the common part of `∇ ln m` in D1-01 is not empty of content.
