# R308 · review of D4 (heat and statistics)

2026-12-24. Independent review of [D4.json](../../translation/D4.json), [NOTES.md](NOTES.md) and [check.py](check.py) by the [strict reference rule](../../docs/STO-TRANSLATION-ROADMAP.md). I wrote down the five relations and ⟨1/γ⟩ from the plan before opening these files. It was not blind: the task already named the expected issues (ideal gas, P2 against E6, the isolated gas).

`check.py` prints `PASS R308`. `tools/translation.py` reports only a stale `D1.md`. STO rows S2, T1, T3, E6, E6c, E8, P1 to P3, E5c and N5 were opened in `docs/theory.md`, and A3 in `bridges.md`.

## Own derivation

- Juttner gas, z = mc²/kT, p = m sinh t: ∫p² e^(−E/T) dp = m² T K₂(z), and ∫p² (m/E) e^(−E/T) dp = m² T K₁(z). So ⟨1/γ⟩ = K₁/K₂. It agrees with the note.
- Each formula written only with its own quantities is p/(nkT) = 1; (P_i g_j/(P_j g_i)) e^x = 1; u/T⁴ = π²/15; η ≤ 1 − T_c/T_h; S/(Nk) + ln(nλ³) = 5/2. None moves with v, Λ or M.
- The vectors (1−fp, fp−1, 0) for m_e/m, half of it for the vibrational x, and 3/2 of the opposite for e^(S/Nk) are correct under the stated held lists.

## Findings

**1. ERROR · D4-01 status.** The ratio p/(nmc²) needs the atom mass m, which is not in p = nkT. With the law's own quantities, p/(nkT) = 1 has no response. The status is not RESPONDS.
The second formula, −T = ρ − 3p, is T1 itself. The plan's card is the ideal gas law, and T1 and P2 do not state p = nkT.
Fix:
- `formula`: `p=nkT`.
- `objective`: `$p/(nkT)=1$.` Keep the trace and K₁/K₂ text after it as a companion statement and name T1 and P2 there.
- `status`: `SILENT`.
- `why`: `p/(nkT)=1 does not move. STO has no premise for the gas law; T1 and P2 state what the trace of the gas counts. p/(n m c^2) is an extra row.`
- Add the row `p/(n k T)` with 0, 0, 0, dim 0. Keep the other rows.

**2. ERROR · D4-02 status.** x = ΔE/kT moves only because kT is tied to the Rydberg, and the Rydberg is not in the Boltzmann weight. It is an outside reference. F04 treats the same situation the other way ("then the inputs move, not the law"), so the two cards disagree.
Fix:
- `status`: `SILENT`.
- `why`: `The weight relates its own quantities and does not move. Rotational and vibrational populations move against a temperature tied to an atomic line, which is brought in from outside. STO S2 gives the mass ratio, not the weight.`
- Add the row `P_i g_j exp(x)/(P_j g_i)` with 0, 0, 0, dim 0. Keep the other rows.

**3. ERROR · D4-05 status.** nλ³ is built only from n, m and T. Its value moves only when n and T are held against the Bohr radius and the Rydberg, which belong to the electron and are not in the formula.
Fix:
- `status`: `SILENT`.
- `why`: `S/(Nk)+ln(n lambda^3)=5/2 does not move. The shift of (3/2) d ln(m/m_e) per atom is measured against the electron's length and energy, brought in from outside.`
- Add the row `exp(S/(Nk)) n lambda^3 e^(-5/2)` with 0, 0, 0, dim 0. Keep the other rows.

**4. GAP · the isolated gas (F05, D4-05 `why`).** The statement is correct, with conditions that are missing. The gas is monatomic. The walls let no heat through. The change is slow against collision and wall-crossing times. No internal state is excited. Then TV^(2/3)m is fixed, so S is fixed for any slow V. The result θ ∝ m_e/m needs one more condition: the walls are matter, so V ∝ a_B³.
Fix for F05: "For an isolated monatomic gas, changed slowly and with no heat through the walls, S stays fixed whatever V does. If the box is matter (V ∝ a_B³), then θ ∝ m_e/m. S does not move; θ does, and so does kT/(mc²)." Replace "then nothing in this card moves" with this.

**5. GAP · missing conditions.**
- D4-01: classical and dilute gas (nλ³ ≪ 1), no interaction, fixed particle number (no pairs, ionisation or dissociation). Add to F01.
- D4-03: kT ≪ m_e c² (no pairs) and a cavity large against the wavelength. Add to F03 "Limits".

**6. WORDING · 3pV (F01 and Observations).** The claim is right for a stationary isolated box in flat space without self-gravity. P2 counts the particles: ∫(−T_gas)d³x = E_gas − 3pV. E6 counts gas and walls: E_total. The walls give E_walls + 3pV, because their stresses integrate to −3pV.
Fix: replace "the walls carry +3pV" with "the walls' own −T integrates to their energy plus 3pV". State the three conditions once. P2 and E6 do not contradict each other.

**7. WORDING · F03.** "The box holds no ticks by −T, but its walls do (E6c: isolation)" mixes two cases. E6c is a periodic box, which has no walls and reads no mass. A real cavity with walls is E6: its total energy is read, and the walls supply 3pV = E_radiation.
Fix: use these two sentences.

**8. WORDING · entropy and STO.** "A3 is the one STO statement about a thermal state" is too strong for a word search. E5c also imports an entropy (Bekenstein–Hawking).
Fix: "A3 is the statement about a thermal state that this search found. E5c imports an entropy. Neither supplies a measure on states."

**9. WORDING · follow-up.** After fixes 1 to 3, update RUN-001 and the NOTES status lines and first observation. Keep the earlier RESPONDS verdicts as a dated correction.

**OK.** Sum rules; D4-03 and D4-04 status and vectors; u a_B³/Ry = no response; K₁/K₂ limits and the 3/8 against 15/8 control; the statement that STO gives no measure on states, temperature or second law.

## Final status and verdicts

| card | final status | silent_on (final text) | pass 1 | pass 2 |
|---|---|---|---|---|
| D4-01 | SILENT | the gas law itself: no measure on states and no temperature; a velocity distribution (Juttner) is imported | accept after fixes 1, 5, 6 | accept after fix 1 (added row) |
| D4-02 | SILENT | the weight itself: STO states no measure on states, no temperature and no second law | accept after fix 2 | accept after fix 2 (added row) |
| D4-03 | SILENT | the spectrum, the T^4 law, temperature and the state counting of light | accept after fixes 5, 7 | accept |
| D4-04 | SILENT | the second law, temperature and heat; a premise such as no work from one equilibrium state (FR49) would be needed | accept | accept |
| D4-05 | SILENT | entropy of a gas, the state counting in cells of size h^3, the second law and any measure on states | accept after fixes 3, 4, 8 | accept after fixes 3, 4 |

Not checked: textbook formulas and Born–Oppenheimer scalings against a source (none opened); the K_ν asymptotic series against quadrature; FR18, FR19, FR20 and FR49; a full reading of theory.md for thermal premises.
