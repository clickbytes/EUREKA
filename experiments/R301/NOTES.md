# R301 · D3 · Electromagnetism and optics: notes

2026-12-24. [Plan](PLAN.md), [cards](../../translation/D3.json), [check](check.py). STO read at `27f8d868ed16cc121bd908dd641cb5859611d6a4` (`docs/theory.md`, `docs/bridges.md`, `docs/correspondence.md`; search by words and IDs, not a full read). Textbook formulas are standard results, sources not opened. Nothing here is new.

## Common premises

- Units `ħ = c = 1`. Responses are the powers of `v`, `Λ`, `M`.
- `m_e = y_e v`. The proton mass has `d ln m_p = fp d ln v + (1 − fp) d ln Λ`, `fp = 0.048` as quoted in STO `bridges.md` (N5, from Damour and Donoghue eq. 64). Not rechecked here.
- `a₀ = 1/(α m_e)` with the electron mass, not the reduced mass. Its response is `(−1, 0, 0)`.
- **Premise A: the low-energy `α` is held fixed**, together with Yukawa couplings and pure numbers. This is STO's own restriction (N1, `d_e = 0`). It is not a consequence of anything. See "The premise on α".

## F01 · D3-01 · Coulomb's law

1. Premises: two point charges at rest, `q = Z e`, the inverse-square law in vacuum, distances much longer than the electron Compton length (no vacuum polarisation).
2. `F = q₁q₂/(4πε₀r²)`. With `e² = 4πε₀ α ħc` this is `F = Z₁Z₂ α ħc/r²`.
3. Objective form: `F r²/ħc = Z₁Z₂α`.
4. Response: `F r²` is a pure number, `(0,0,0)`. The force at `r = n a₀` is `Z₁Z₂α³m_e²/n²`, `(2,0,0)`, dimension 2. It is not observable alone.
5. Status **SILENT**. STO lists `α` among three invariants (bridge B2, known) and holds it fixed (N1). Neither states or derives the law. E6b and E6d use a Coulomb potential as input.
6. Held fixed matters: at fixed `r` in another unit, for example `r ∝ 1/Λ`, the force is `(0,2,0)`.
7. Limits: static, point charges, no running, no nuclear size.

## F02 · D3-02 · Speed of electromagnetic waves

1. Premises: classical Maxwell equations in vacuum, massless photon.
2. A plane wave has `∂²E/∂t² = (ε₀μ₀)⁻¹ ∇²E`, so `c_em = (ε₀μ₀)^{-1/2}`.
3. Matter's limiting speed `c_lim` is in `E² = p²c_lim² + m²c_lim⁴`. Objective form: `c_em/c_lim = 1`.
4. Response: `(0,0,0)`. Electronic-clock periods while light crosses a rod `n a₀`: `(α²m_e/2)(n a₀)/2π = nα/4π`, `(0,0,0)`. The crossing time itself is `(−1,0,0)`.
5. Status **IDENTICAL**. O1 assumes one causal structure; STO assumes, and does not derive, that Maxwell waves follow it. It adds nothing to the formula. E8 (null rays read `h`) and E11 (FRW) use Maxwell's equations. T3 shows `T = 0` from Maxwell's equations, so it cannot give masslessness ([FR06](../../reconstruction/FR06.md), section 3).
6. A judgement call: STO never writes `ε₀μ₀` and does not derive the equality of the two cones. IDENTICAL is for the statement `c_em = c_lim`. The missing law is named in `silent_on`.
7. Held fixed matters: a nuclear clock over the same rod gives a count that follows `Λ/v` (times nuclear numbers). That is a clock-and-rod comparison (S2), not a change of the speed of light.

## F03 · D3-03 · Larmor's formula

1. Premises: those of [FR50](../../reconstruction/FR50.md): point-like or small slow source, massless vector light, three space dimensions, no incoming wave, no interfering source. Here also slow motion and prescribed `x = x₀ cos ωt`.
2. `P = q²a²/(6πε₀c³) = (2/3) Z²α a²`.
3. `a = −ω²x₀ cos ωt`, so `<a²> = ω⁴x₀²/2` and `<P> = Z²αω⁴x₀²/3`.
4. Energy per period over `ħω`: `<P>(2π/ω)/ω = (2π/3) Z²α (ωx₀)²`. It is a quotient, not a quantum calculation of emission.
5. Held: `x₀ = n a₀`, `ω = kα²m_e`. Then the quotient is `(2π/3)Z²α³k²n²`: `(0,0,0)`. `a` is `(1,0,0)`, `<P>` is `(2,0,0)`.
6. Status **SILENT**. A word search of `theory.md` and `correspondence.md` found no proposition on radiation by an accelerated charge. P3 and T3 are about the trace of light.
7. Held fixed matters: the mass is not in the formula. If Newton's law is added, a free oscillator has damping over frequency `(2/3)Z²αω/m` (standard). With `ω` atomic, that is `(0,0,0)` for an electron and `(1−fp, fp−1, 0)` for a proton. The response comes from the added equation of motion, so it is not put on the card.
8. Limits: `kZαn ≪ 1` (small slow source). No radiation reaction.

## F04 · D3-04 · Thomson cross-section

1. Premises: free charged body at rest, weak wave, wavelength much longer than the body, photon energy `≪ mc²`, lowest order. [FR69](../../reconstruction/FR69.md): the slow-light value sees only total charge and mass.
2. Newton: `m ẍ = qE`. Larmor: scattered power `q²a²/6πε₀c³`. Divide by the incoming flux `ε₀cE²`: `σ = (8π/3)(q²/4πε₀mc²)² = (8π/3)Z⁴α²/m²`.
3. Electron: `σ_e = (8π/3)α²/m_e²`, `(−2,0,0)`. `σ_e/a₀² = (8π/3)α⁴`, `(0,0,0)`.
4. Proton: `σ_p = (8π/3)α²/m_p²`, `(−2fp, 2fp−2, 0)`. No g-factor enters at this order.
5. Ratio: `σ_p/σ_e = (m_e/m_p)²`, `(2−2fp, 2fp−2, 0)`. With `fp = 0.048`: `±1.904`.
6. Objective form of the formula: `σm² = (8π/3)Z⁴α²`, `(0,0,0)`. Status **SILENT**. No STO premise gives the scattering law. The ratio `σ_p/σ_e` moves (S2, N5), but the second body is brought in from outside the formula, so it is an extra row only.
7. Held fixed matters: in atomic areas the electron value does not move either. A response appears only between bodies whose masses have different origins.
8. Limits: the proton value is the zero-frequency limit. The measured Compton scattering quoted in FR69 is at 86–140 MeV, where structure matters. No measurement of the ratio's drift is claimed here.

## F05 · D3-05 · Refractive index of a dilute gas

1. Premises: atomic hydrogen, nonrelativistic electron and point proton, static field (light far below the first line), dilute gas, no local-field correction, no spin, no thermal excitation.
2. `ε_r = 1 + 4πNα_pol`, `n = ε_r^{1/2}`, so `n − 1 ≃ 2πNα_pol` (`α_pol` a volume; standard).
3. Static polarizability. The relative motion has radius `a_μ = 1/(αμ) = a₀(1 + b)`, `b = m_e/m_p`. The dipole of the neutral atom is `−e × (relative coordinate)`. In units `a_μ = 1`, `ψ₁ = −E(r + r²/2) cos θ ψ₀` solves `(H₀ − E₀)ψ₁ = −E z ψ₀` (checked). The second-order energy gives `α_pol = (9/2)a_μ³` (checked).
4. With `ν = Na₀³`: `n − 1 = 9πν(1 + b)³`.
5. `d ln(n − 1) = 3b/(1+b) d ln b`, `d ln b = (1−fp)(d ln v − d ln Λ)`. Response `(+3b(1−fp)/(1+b), −3b(1−fp)/(1+b), 0)`. Here `b` is defined, not held.
6. Status **RESPONDS**, by the recoil factor only: `b` is inside the formula's own quantities through the reduced mass. With `m_e/m_p ≈ 1/1836` (standard result, source not opened) the power `3b(1−fp)/(1+b)` is about `1.55 × 10⁻³`.
7. Held fixed matters, and decides the status. Density per `a₀³`: responds. Density per `a_μ³`: nothing moves. With the nucleus taken as infinitely heavy: nothing moves. Density per proton Compton volume: a large response, but then it is a statement about the density.
8. Limits: molecular gases add vibration and rotation, which carry their own powers of `m_e/m_p` and temperature. Finite light frequency adds terms in `(ω/ω_atom)²`; with `ω` tied to a nuclear or other non-atomic clock they respond. Nuclear size and relativistic corrections are left out.

## The premise on α (not used in the cards)

In quantum theory with masses, the low-energy `α` and the high-scale electroweak couplings are tied through the charged thresholds. So "α fixed" is a choice of which coupling is fixed.

Premises: one loop; matching constants dropped; couplings `g`, `g′` and `α_s` fixed at `μ₀ ∝ M`; all Standard Model masses follow `v`; hadronic running is treated as a sharp stop at `Λ`.

1. Going down from `μ₀`, each charged threshold ends one term: `1/α(0) = 1/α(μ₀) + (1/2π) Σ_i b_i ln(μ₀/m_i)`. Here `b = (4/3)N_c Q²` for a Dirac fermion and `b = −7` for the W with its Goldstone modes (standard results, source not opened).
2. So `d ln α(0)/d ln v = (α/2π) Σ_i b_i r_i`, with `r_i = d ln m_i/d ln v`.
3. Leptons: `Σ N_c Q² = 3`, `r = 1`. Quarks c, b, t: `4/3 + 1/3 + 4/3 = 3`, `r = 1`.
4. `Λ` with three light quarks: each heavy threshold gives `2/27`, so `r_Λ = 2/9` (standard one-loop matching). Quarks u, d, s have `Σ N_c Q² = 2` and stop at `Λ`: they count as `2 × 2/9`.
5. W: `b = −7`, `r = 1`.

$$\frac{d\ln\alpha(0)}{d\ln v}=\frac{\alpha}{2\pi}\left[\frac43\left(3+3+\frac49\right)-7\right]=\frac{43\,\alpha}{54\pi}\approx 1.85\times10^{-3}.$$

The `M` power is the opposite, by the sum rule. `Λ` is not independent here: it is fixed by `v`, `M` and `α_s(μ₀)`.

Check: with every threshold at `r = 1` the sum is `(4/3)·8 − 7 = 11/3`. The high-energy Standard Model gives `(5/3)(41/10) − 19/6 = 11/3`.

The parts are: leptons, c, b, t and W together `α/2π ≈ 1.16 × 10⁻³`; u, d, s through `Λ` `8α/(27π) ≈ 0.69 × 10⁻³`. The hadronic part is the weakest: there is no sharp threshold, and light quark masses inside hadrons are ignored.

If this premise replaced premise A, `α` would enter D3-01 (`F r²`), D3-03 (`α³`) and D3-04 (`σm²`, as `α²`). Its size is comparable to the recoil power of D3-05.

## Observations

- D3-05 is the only card that responds, and it stops responding if the unit volume is `a_μ³` instead of `a₀³`. The roadmap's "Bohr radius" should say which.
- D3-04 ratio `(m_e/m_p)²` is the square of the N5 combination. It is an identity of mass dependence, not an independent test.
- The electron quantities in atomic units give zero response in all five cards at leading order. Electromagnetism with electrons alone cannot see `v/Λ`; a nucleus mass or a nuclear clock is needed. This is S2 again.
- D3-03 and D3-04 share one equation. Larmor has no mass; adding the equation of motion brings one in. Both stay SILENT, since a second species is needed to see a response.
- No contradiction found inside STO in what was read. One point to watch: P3 and E8 use `T = 0` for light, while A3 says running breaks scale. In QED with charges the trace has a term proportional to `F²` (standard result, source not opened). It vanishes for a single free plane wave and not for a static Coulomb field. So "light has `T = 0`" holds for free waves, not for every electromagnetic field.
- N1 holds `α` fixed while taking all fermion masses to follow `v`. With thresholds this needs a high-scale `α` that moves to compensate, if the high-scale value is what a theory fixes. STO's `bridges.md` caveat (i) says the like for the QCD coupling and `Λ`; no such caveat for `α` was found in the lines read.

## Corrections

After [review.md](review.md), 2026-12-24. The review was not blind.

- D3-04: RESPONDS changed to SILENT. This departs from the review's verdict. The strict reference rule counts only quantities in the formula's objective form; `σm²` does not move and `σ_p/σ_e` needs a second body.
- D3-05: stays RESPONDS; `b` removed from the held list (finding 1).
- The premise on α: the first version gave leptons only, `(2α/π, 0, −2α/π)`, and said it was larger than the recoil power. That comparison was wrong. The review (finding 2) proposed `α/2π` without the light quarks. This departs from it: the light quarks are now included with a sharp stop at `Λ`, giving `43α/54π`.
- D3-02 wording on O1 (finding 3); recoil power `1.55 × 10⁻³` (finding 4); two trivial controls removed (finding 5); `silent_on` added to all five cards.
