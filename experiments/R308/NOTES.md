# R308 · D4 · Heat and statistics, translated

[Plan](PLAN.md). Cards: [D4.json](../../translation/D4.json). Units ħ = c = 1 for responses. STO is read at the pinned submodule, `docs/theory.md`. Textbook formulas below are "standard result, source not opened" unless a reconstruction note is named.

## Correction, 2026-12-24, after [review](review.md)

Earlier verdicts: D4-01, D4-02 and D4-05 RESPONDS. Final: SILENT for all five cards. By the reference rule each law, written with its own quantities, does not move: p/(nkT) = 1, P_i g_j e^x/(P_j g_i) = 1, u/(kT)⁴ = π²/15, η ≤ 1 − T_c/T_h, S/(Nk) + ln(nλ³) = 5/2. The non-zero vectors below are correct but use an outside reference (atom mass for p, Rydberg or Bohr radius for x and S). They stay as extra rows.

## Common inputs

- Scales: m_e ∝ v; atom mass m ∝ v^fp Λ^(1−fp); Bohr radius a_B = 1/(α m_e); Rydberg Ry = α² m_e/2. Electrons, nuclear binding and other strong-interaction numbers are held fixed or neglected.
- A temperature is an energy kT. Only kT/(mc²) or kT/(another energy) is objective. The list used here is θ = kT/Ry fixed (a thermostat read against an atomic line) and η_B = n a_B³ fixed. This is a choice, not a consequence of STO.
- STO gives no measure on states, no temperature and no second law (FR18 and FR49 found none; a word search of theory.md in this run found no such premise). Translating the laws themselves would need an added premise, for example: equal weight on the states of a closed system with a given total energy (FR18), or no work from copies of a state (FR49). Neither is in STO, and this note does not propose that either follows from it.
- Under θ fixed, every non-zero response below is (1−fp) d ln(v/Λ) times a factor. This is S2 repeated, an identity of the held list, not five findings.

## F01 · D4-01, ideal gas

Premises: free identical particles, classical statistics, gas rest frame, Jüttner momentum distribution f ∝ exp(−γ mc²/kT) d³x d³p (imported), STO P2 and T1.

Objective form: p/(nkT) = 1. Extra row: p/(nmc²) = kT/(mc²) = 1/z.

Conditions: classical dilute gas (nλ³ ≪ 1), no interaction, fixed particle number (no pairs, ionisation or dissociation).

Tick rate (extra target). P2: ∫(−T) d⁴x = Σ m τ_i, so per particle and per unit lab time the mean rate is ⟨1/γ⟩.

1. p_momentum = m sinh t, γ = cosh t, d³p ∝ sinh²t cosh t dt.
2. Norm: ∫e^(−z cosh t) sinh²t cosh t dt = K₂(z)/z.
3. Numerator of ⟨1/γ⟩: ∫e^(−z cosh t) sinh²t dt = K₁(z)/z. Line 2 is minus the z derivative of line 3 (recurrence d(K₁/z)/dz = −K₂/z).
4. ⟨1/γ⟩ = K₁(z)/K₂(z).
5. ρ = n m⟨γ⟩, p = (nm/3)⟨γ − 1/γ⟩, hence ρ − 3p = n m⟨1/γ⟩. This identity holds for any isotropic distribution. P2 and T1 agree.
6. p = nkT for this distribution (checked by quadrature), so ⟨γ⟩ = K₁/K₂ + 3/z.

Limits. Cold, z large: K₁/K₂ = 1 − 3/(2z) + 15/(8z²) + …, so a hot particle clock is slow by 3kT/(2mc²) at first order. Hot, z small: K₁/K₂ → z/2 = mc²/(2kT). Note that 1/⟨γ⟩ agrees with ⟨1/γ⟩ at first order only (second-order coefficient 3/8 against 15/8).

Imported: the distribution, hence the word "thermal" and the function K₁/K₂. STO supplies only that −T counts Σ m τ.

Response. p/(nmc²) = θ α² m_e/(2m): (1−fp, fp−1, 0). The slow-down 1 − ⟨1/γ⟩ follows it at first order. p a_B³/Ry = η_B θ: no response.

Status: SILENT (corrected 2026-12-24; was RESPONDS with the gas's own rest energy density as reference, but the atom mass is not in p = nkT). The gas law is not stated by STO; T1 and P2 state only what the trace counts.

P2 and the closed box: for a stationary isolated box, in flat space, without self-gravity, P2 counts the particles, ∫(−T_gas)d³x = E_gas − 3pV. E6 counts gas and walls, E_total. The walls' own −T integrates to their energy plus 3pV, because their stresses integrate to −3pV. P2 and E6 do not contradict each other.

## F02 · D4-02, Boltzmann weight

Premises: the canonical weight (imported, FR18), named levels, Born–Oppenheimer estimates (standard result, source not opened): electronic ΔE ∝ Ry, vibrational ∝ Ry (m_e/m)^(1/2), rotational ∝ 1/(m a_B²).

1. x = ΔE/kT with kT = θ Ry.
2. Electronic: x = const/θ, response 0.
3. Vibrational: x ∝ (m_e/m)^(1/2)/θ: ((1−fp)/2, (fp−1)/2, 0).
4. Rotational: x ∝ m_e/(mθ): (1−fp, fp−1, 0).
5. P_i/P_j ÷ g_i/g_j = e^(−x), d ln = −x d ln x: rotational (−x(1−fp), x(1−fp), 0).

Status: SILENT (corrected 2026-12-24; was RESPONDS). x moves only because kT is tied to the Rydberg, which is not in the weight; F04 treats the same case as moving inputs. The weight is not in STO. Limits: fine structure, hyperfine and nuclear levels follow other powers; anharmonic terms neglected.

## F03 · D4-03, Stefan–Boltzmann law

Premises: Planck spectrum (imported, FR20), empty large cavity.

1. u = (π²/15)(kT)⁴/(ħc)³; the pure number is the integral ∫x³/(eˣ−1) = π⁴/15 over π².
2. u(ħc)³/(kT)⁴ has no response. p = u/3, so −T = u − 3p = 0 (T1, T3).
3. u itself has mass dimension 4 and under θ fixed goes as v⁴; that is only the unit of kT.
4. u a_B³/Ry ∝ θ⁴ α^k m_e^0: no response. Against matter rest energy, u/(nmc²) moves as (1−fp, fp−1), but n and m are not in the law.

Status: SILENT. T3, P3 and E6c bear on the trace and tick count of light (p = u/3, no ticks), not on T⁴. E6c is a periodic box, which has no walls and reads no mass. A real cavity with walls is E6: its total energy is read, and the walls supply 3pV = E_radiation.

Limits: a free field; kT ≪ m_e c² (no pairs); a cavity large against the wavelength. With running couplings a hot plasma has a trace (A3); photons in an empty cavity are free to the order used here (standard result, source not opened).

u counted against matter needs n and m, which are not in the law, so it does not change the status.

## F04 · D4-04, Carnot bound

Premises: those of FR19 (measure-preserving motion, canonical baths, independent start, additive energies, β_c > 0). None is from STO.

1. η = W/Q_h ≤ 1 − T_c/T_h. All terms are ratios of energies.
2. With both temperatures read against the same kind of atomic energy, T_c/T_h does not move, so η_max does not move.
3. If the two baths were tied to different kinds of level (say vibrational and atomic), T_c/T_h would move. Then the inputs move, not the law.

Status: SILENT. Negative control in check.py covers line 3. Limit: finite time, fluctuations and gravitating baths not treated. Tolman's redshifted temperature is not used.

## F05 · D4-05, Sackur–Tetrode entropy

Premises: monatomic ideal gas, n λ³ ≪ 1, state counting in cells h³ with 1/N! (standard result, source not opened), λ = h/(2π mkT)^(1/2).

1. λ² = 2π/(m kT) (ħ = 1) = 4π a_B² m_e/(θ m).
2. n λ³ = η_B (4π m_e/(θm))^(3/2).
3. S/(Nk) = (3/2) ln(θm/(4π m_e)) − ln η_B + 5/2.
4. d(S/Nk) = (3/2) d ln(m/m_e) = (3/2)(1−fp) d ln(Λ/v). So e^(S/Nk) has response (3(fp−1)/2, 3(1−fp)/2, 0).

Status: SILENT (corrected 2026-12-24; was RESPONDS). S/(Nk) + ln(nλ³) = 5/2 does not move. The shift per atom is measured against the Bohr radius and the Rydberg, which belong to the electron and are not in the formula.

Isolated gas: for an isolated monatomic gas, changed slowly and with no heat through the walls, S stays fixed whatever V does. Slow means against collision and wall-crossing times, and no internal state is excited (TV^(2/3)m is then fixed). If the box is matter (V ∝ a_B³), then θ ∝ m_e/m. S does not move; θ does, and so does kT/(mc²). This is about a process and is not derived from STO. Internal degeneracies are pure numbers. Electronic excitation neglected.

## Observations

- The extra rows depend on an outside reference and on thermostat against isolation, not on STO (F01, F02, F05). The reference rule settles the status: only the law's own quantities count.
- P2 (particles) and E6 (closed box) give different tick counts for the same hot gas, differing by 3pV (conditions in F01). This is not a contradiction: E6 needs isolation. P2 as worded does not warn that a confined gas is only part of a closed system.
- A slowly varying v/Λ acting on an isolated gas in a matter box would give kT ∝ m_e²/m, the same law as rotational levels and box levels. It is dimensional counting, not a new relation.
- A3 is the statement about a thermal state that this search found. E5c imports an entropy. Neither supplies a measure on states.
