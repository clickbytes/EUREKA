# R425 · Swings per unit of trace

E-380 · conditional · [plan](PLAN.md) · [check](check.py). STO text read from a local copy (`docs/theory.md`), not changed. Not blind. Reviewed once ([review](review.md)); corrected; the corrected text was not read again.

**Result.** No STO principle fixes ω/N. Quantum mechanics gives only an upper limit, and only on successive changes to an orthogonal state, of an isolated **and confined** device. The F04 inequality as worded in the plan ("isolated") is false: a light pulse is a counterexample. The limit itself is known.

Notation: E total energy in the rest frame, E0 lowest energy available to the same system, τ elapsed time, L = ∫(e − ΣT^ii)d³x the negative trace, Φ = ∫L dt/ħ the accumulated trace in radians.

## F01 · The freedom

**Verdict: only ω and N move the count per trace.**

In the R421 device (ħ = c = 1) the energy depends on N = J + ΣW, C and σ only:

    E ∝ N^(8/9) C^(−2/9) σ^(1/3),     E = (9/8) N A,     Δθ / Φ = 8ω / (9N).

- ω at fixed weight W (amplitude q² = 2(W − f)/ω²): E, A, N, trace unchanged; count ∝ ω.
- N, with σ ∝ N^(−8/3) to hold E: count per trace ∝ 1/N.
- C, with σ ∝ C^(2/3): E and A unchanged, count unchanged.
- f against amplitude at fixed W: count unchanged. At q = 0 there are no swings at all.

The dimensionless radians are Δθ; the number of swings is Δθ/2π.

## F02 · STO principles

**Verdict: none fixes ω/N.** This is a reading of the present text, not a proof about every extension.

| Principle | Why it does not fix ω/N |
|---|---|
| coordinates | Δθ and Φ are scalars; every value of the ratio is invariant |
| units | ω and N are pure numbers (action in units of ħ); σ rescales, the ratio does not |
| reference clock | keeps ratios of rates, does not set them |
| labelling of a history | keeps the order and number of records |
| renormalisation scale | the R417 action is classical and has no stated flow |
| selection rule | STO applies it to two mass ratios only, and leaves open whether pure numbers must be fields. A field ω would still need a value from initial data or dynamics |
| O3 | says what breaks scale, not how fast an internal variable turns |
| O4 | concerns the Higgs coupling; no link to this model |
| O5 | uses only the trace, which does not depend on ω at fixed W |

## F03 · Real clocks

**Verdict: swings per Compton phase = hν/(Mc²), a pure number set by couplings, mass ratios and integers. No STO principle supplies it.** Leading-order textbook formulas, recalled and not re-opened; no numbers are quoted.

| Clock | hν/(Mc²), M the whole device |
|---|---|
| hydrogen 1S–2S | (3/8) α² m_e/(m_p + m_e) |
| nuclear transition | E_γ/(M c²); set by QCD, quark masses and α; no closed formula |
| light clock, mode n, spacer of k Bohr radii | π n α m_e/(k M) |

In all three hν is no more than the rest energy. Unlike the classical ω, these are not continuous dials: the state and the particle number are integers, and the couplings are inputs that STO leaves free.

## F04 · General limit

**Verdict: true with the premises below, false without confinement, false for plain "swings", already known.**

Premises.

1. Flat space, no gravity, rest frame (zero mean momentum). Quantum theory with a time-independent Hamiltonian.
2. Energy zero: E0 ≥ 0 in the device's sector (vacuum = 0).
3. Isolated: conserved symmetric stress tensor including walls, supports, drive and reader.
4. Confined: the rate of change of ∫x² e d³x stays bounded for the internal motion. A free body's centre of mass also spreads; this adds a term of relative size ⟨P²⟩/(Mc)², negligible for a slow body but not zero.
5. A tick: the state becomes orthogonal to the state at the previous tick (fidelity 0). For a readout that tolerates fidelity ε < 1, divide the bound by the factor α(ε) of Giovannetti, Lloyd and Maccone.

Margolus–Levitin: each tick takes at least πħ/(2(E − E0)). Conservation (von Laue, STO E6, c = 1): L = E − ½ d²/dt² ∫r² e. Together, for K ticks in time τ:

    K ≤ 2(E − E0) τ/(πħ) ≤ 2Eτ/(πħ) = (2/π)(Φ + B/ħ),

B = ½ |change of d/dt ∫r² e|, bounded by premise 4 and zero over a full period of the internal motion. K counts steps; states may repeat. If all K states of an exact cycle are mutually orthogonal, at equally spaced times: K ≤ (K/(K−1))·(E − E0)τ/(πħ). The first inequality is much the sharper one: for an atom E − E0 is electron volts while E is the rest energy. An energy eigenstate has large Φ and K = 0, so this is not an equality in general.

Mandelstam–Tamm, t ≥ πħ/(2ΔE), gives no trace bound by itself, since ΔE can exceed E without limit.

Saturation: levels 0 and ħΩ, equal weights, E = ħΩ/2, one tick every π/Ω. An equally spaced ladder of K states reaches the cycle bound exactly.

Many clocks in one device: for clocks that do not interact the energies above ground add, so the summed ticks of the separate clocks obey the same limit. Staggered clocks do not give finer orthogonal ticks of the joint state.

### Counterexamples

1. **Light pulse (strongest; defeats "isolated" without "confined").** Superpose the vacuum with two long back-to-back photon wave packets of frequency ω each. It is isolated, at rest on average, E = ħω, and the free Maxwell trace is zero. While the packets keep their overlap the state becomes (nearly) orthogonal every π/(2ω), so K ≈ 2ωτ/π. K can be made as large as wished by taking longer packets, with Φ = 0. Here d²/dt² ∫r²e = 2E, so premise 4 fails. In a periodic box the same superposition is exactly orthogonal (STO E6c). Mirrors imposed as boundary conditions do the same; real mirrors carry trace and restore the bound.
2. **Plain swings (quantum).** Levels 0 and ħΩ with upper weight p = E/(ħΩ). At fixed E the number of periods Ωτ/2π grows without limit with Ω. The smallest fidelity is 1 − 4p(1 − p), so the swings become indistinguishable. No bound on phase cycles; a bound only at a fixed readout threshold, which grows as the threshold weakens.
3. **Classical oscillator.** In R421, ω → ∞ at fixed W, so fixed E, N and trace. The count is unbounded. It has (W − f)/ω quanta in units of ħ, so below one quantum at large ω. Classical theory sets no floor; here ħ is only a unit. The quantised R417/R421 model has not been built (its zero-point weight ω/2 would enter the energy).
4. **External drive.** A prescribed field is not in the trace, and the Margolus–Levitin bound is not established for time-dependent Hamiltonians (Okuyama and others). Put the drive inside the device and premise 3 is restored.

Not a counterexample: Jordan's construction runs arbitrarily many computing steps at low energy, but passes through only a bounded number of orthogonal states.

### What it means for O2

For an isolated confined quantum device, "successive changes to an orthogonal state ≤ (2/π) × accumulated trace/ħ" holds, up to end terms. It is one-sided, about the whole device and not about places (R421's interior), and about distinguishable states, not phase. It does not make trace and duration the same thing.

### Who said it before

- Cao, Chen, Li, [arXiv:0805.4250](https://arxiv.org/abs/0805.4250) (2008), section V, after eq. (36): Lloyd's trace form gives zero operations for radiation with p = ρ/3, so it says radiation never reaches an orthogonal state; they reject it as the covariant form. So the failure for traceless matter was in print before. Introduction and section V read.

- Margolus and Levitin (1998), section 3: in the rest frame a system of total relativistic energy E_r passes through no more than 2E_r t_r/h orthogonal states (the long-run rate, half of the two-state rate).
- Lloyd, quant-ph/0505064v1 (2005), eq. (2): number of ticks = 2Et/πħ = −(2/πħ)∫T^a_a dV for an inertial clock, then stated for any spacetime volume. The paper was withdrawn in 2012 as superseded by arXiv:1206.6559, "in corrected form". 1206.6559v4 has no trace formula, and it counts average phase π/2 whether or not the state becomes orthogonal. The volume statement fails for counterexample 1.

So the trace form is not new. Adding von Laue as the justification, and the confinement premise, was not seen in what was searched.

## Sources and reading level

- Margolus, Levitin, [quant-ph/9710043v2](https://arxiv.org/abs/quant-ph/9710043): read in full.
- Lloyd, [quant-ph/0505064v1](https://arxiv.org/pdf/quant-ph/0505064v1): read in full; withdrawal notice read on the abstract page.
- Lloyd, [arXiv:1206.6559v4](https://arxiv.org/abs/1206.6559): read in part (limit and derivation).
- Giovannetti, Lloyd, Maccone, [quant-ph/0210197](https://arxiv.org/abs/quant-ph/0210197): introduction and start of section I.
- Okuyama, Takahashi, Ohzeki, [arXiv:1802.00995v1](https://arxiv.org/abs/1802.00995): read in full.
- Jordan, [arXiv:1701.01175v2](https://arxiv.org/abs/1701.01175): abstract, introduction, start of the construction.
- [arXiv:2303.09423](https://arxiv.org/abs/2303.09423) (driven counterexamples): search summary only; not used.
- Mandelstam and Tamm (1945): not read; taken as stated by Margolus and Levitin.

Searches (standard mode, 2026-12-25): tick counts under quantum speed limits; Margolus–Levitin; clock mass limits; time-dependent failures; trace and Compton tick bounds; criticism of Lloyd's limit. This is not a full literature search.

## Limits

No gravity. Free Maxwell in counterexample 1 (the QED trace anomaly and packet preparation are left out). The quantum virial identity assumes a conserved renormalised stress tensor whose surface terms vanish between the states used; local quantum energy density may be negative, so premise 4 is assumed, not derived from a size. Weakest step: that last passage from energy to accumulated trace. Also open: whether O2 means distinguishable states at all.
