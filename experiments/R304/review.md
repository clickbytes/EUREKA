# R304 · independent review (D7, astrophysics)

2026-12-24. Reviewer worker. The five response sets were derived before `translation/D7.json`, NOTES.md and check.py were opened; only the brief and the plans had been read. The expected scalings are textbook ones, so this is not a blind derivation. Status is judged by the strict reference rule. STO was opened at theory.md (O2, S2, E5 to E6, E9 to E10) and `proofs/correspondence.py` (e5, e5b, e5c). `check.py` gives `PASS R304`; `tools/translation.py` passes. No astrophysics source was opened.

## Findings

### 1. ERROR · D7-02 objective text has an extra factor

The card says `m_e t ∝ α² f (Q/m_e) (m_e/m_p)² N⁻² (M/m_p)⁸`. From `t = fNQ/L` and `L ∝ α⁻² N³ m_p⁸ m_e²/M⁸` one gets `m_e t ∝ α² f (Q/m_e) N⁻² (M/m_p)⁸`. The factor `(m_e/m_p)²` must go. The response row `(kn−1−8fp, −7−kn+8fp, 8)` is correct and agrees with the corrected formula, not with the written one. check.py does not test the objective string.

Fix: in D7.json D7-02 `objective`, delete `(m_e/m_p)^2`.

### 2. ERROR · D7-03 status under the strict rule

The Hawking formulas contain `T`, `M_h`, `M` and `t`. They contain no nucleon and no electron. `T/m_e` and "lifetime in electronic ticks" bring in a second species, so they are extra rows. The only dimensionless variable of the formulas themselves is `M_h/M`: `S (T/M)² = 1/16π` is blind, and `S` and the own-tick lifetime move only after the outside premise `M_h = N m_p` says how the hole was made. NOTES.md says the same: with `M_h/M` held, only `T/m_e` moves.

So RESPONDS is not earned. STO E5, E5b, E5c restate the lifetime. They do not state the temperature.

Fix: status `REWRITTEN`. `why`: "STO E5, E5b, E5c restate the lifetime as a pure number of M_h/M in the hole's own ticks. The temperature and entropy are not stated by STO. The rows that move need an outside premise on how the hole was made (M_h = N m_p) or an outside electronic unit." `silent_on`: "Hawking emission, the Hawking temperature and the horizon entropy (imported; E5 to E5c restate the lifetime only), and how a hole's mass is set". Keep all rows. Change the status line in NOTES.md F03 and the F03 row of RUN-001.md.

### 3. WORDING · Observation 5 (E5 against O2)

Verdict on the claim: **not an inconsistency. It is a stated choice without a supporting premise.**

- E5 is a well defined pure number, `∫ M_h dt`, invariant under change of units. Nothing in it asserts `∫(−T)d⁴x`.
- The choice is stated. The docstring of `e5_black_hole_lifetime_in_ticks` says: "The radiation has T = 0 and carries no duration (O2); the hole's own clock is its Compton phase." correspondence.md says the radiation carries no duration (O2).
- It is not covered by a proposition. O2 ties matter-carried duration to `T`. E6 gives "clock reads total mass" only with negligible gravitational binding, and E10 says a self-gravitating body's trace reading is `Mc² − 6∫PN dV`, not `Mc²`. A vacuum hole has `T = 0` outside the singularity, and STO leaves the singularity and interior open.

Fix: replace the first sentence of observation 5 by "A point to put to the author of STO: a choice stated in the e5 docstring but not derived from O2, E6 or E10; not an arithmetic error and not a contradiction." Add the docstring quote and "T = 0 is meant outside the singularity".

### 4. WORDING · D7-02 held list

The last row holds `M_s/M_star`, but `held` names only fixed `N`. Fix: add "; the last row holds M_s/M_star instead of N" to `held`.

### 5. WORDING · D7-05 general formula

The card writes `F(m_p/Λ)`. NOTES.md correctly lists `m_p/Λ, m_π/Λ, ...`. Fix: write `F(v/\Lambda)` in the card formula (α and Yukawas fixed).

### OK

- **Luminosity, line by line.** `P ∝ GM_s²/R⁴`. `n ∝ N/R³`, so `T = P/n = GM_s m_p/R`. `L ∝ R²·(1/nσ_T)·T⁴/R = R⁴T⁴/(Nσ_T)`. `R⁴T⁴ = G⁴M_s⁴m_p⁴`, so `L ∝ G⁴M_s³m_p⁵/σ_T = N³m_p⁸/(M⁸σ_T)`. `σ_T ∝ α²/m_e²` and `a = π²/15` carries no α, so `L ∝ α⁻² N³ m_p⁸ m_e²/M⁸`. Mass dimension 10 − 8 = 2. Response `(2+8fp, 8−8fp, −8)`.
- **Lifetime row.** `(kn,1−kn,0) − (2+8fp, 8−8fp, −8) + (1,0,0)` gives the card's vector. The last row at fixed `M_s/M_star` gives `(kn−fp, −kn+fp, 0)`.
- **Eddington.** `L_E = (3/2α²) N m_p² m_e²/M²` and `t_E = (2α²/3) M²/(m_e² m_p)` are correct. All four rows agree.
- **Chandrasekhar.** All four rows agree. `M_star`, `μ_e` and `m_p` are in the formula, so RESPONDS stands.
- **Hawking rows.** All five vectors and the sum rule are correct.
- **Neutron star.** `M_max/m_p` has M response 3 for any `kh`, so RESPONDS stands. `kh = −2fp`, `kc = 0` follow under premise A.
- The limits on homology, regime and held `N` are stated.

## Final status and silent_on

| Card | Status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D7-01 | RESPONDS | degenerate electron gas, gravitational support and the existence of a limit | accept | accept |
| D7-02 | RESPONDS | stellar structure: hydrostatic support of this star, radiative diffusion, opacity and nuclear burning | accept after fix 1 | accept after fix 4 |
| D7-03 | REWRITTEN | Hawking emission, the Hawking temperature and the horizon entropy (imported; E5 to E5c restate the lifetime only), and how a hole's mass is set | accept after fix 2 | accept |
| D7-04 | RESPONDS | Thomson scattering, radiation force and Newtonian attraction | accept | accept |
| D7-05 | RESPONDS | the equation of state of dense matter and the existence of a maximum mass | accept | accept after fix 5 |
