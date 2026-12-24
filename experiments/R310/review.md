# R310 independent review

2026-12-24. [Plan](PLAN.md) · [notes](NOTES.md). Before opening the notes, check or sources, I derived the orbit drift, d ln α/d ln v and the form of the α ceiling. The orbit coefficients, 43α/(54π) and −43α/(42π(1−fp)) agree with the notes. `check.py -v` passes.

Opened: Filzinger et al., arXiv:2301.03433 (PDF text, drift value); Biskupek et al., arXiv:2012.12032 (PDF text, eq. 8, TDB, Ġ values). Not reopened: Lange, Zhu, R298, R303, D-card contents, the (1 − γ)/η figure in F05.

## Findings

**E1. ERROR (F03, F05): the α comparison uses a superseded limit.** Filzinger et al. 2023 (PRL 130, 253001) give d ln α/dt = 1.8(2.5)·10⁻¹⁹ per year from Yb⁺ E3/E2. STO N6, which the notes cite, already quotes it at search level. |central| + 2 errors = 6.8·10⁻¹⁹. The ceiling 2.6·10⁻¹⁹ is then about 2.6 times below, not 12. The one-error size already equals the ceiling.
Fix:
- F03: replace the "Measured" sentence with "Measured: 1.8(2.5)·10⁻¹⁹ per year (Filzinger et al. 2023, read). |central| + 2 errors = 6.8·10⁻¹⁹, about 2.6 times the ceiling. No conflict."
- F05: replace the last sentence of the second paragraph with "The measured value is 1.8(2.5)·10⁻¹⁹, so this needs a few times better α data."
- In check.py set `adot = (1.8+2*2.5)*1e-19` and assert the factor. Add the paper to sources.md and correct RUN-001 if it repeats the factor.
- Drop "Both numbers are already published together (Lange et al.)" as the current best. Say: "Lange et al. publish both; the tighter α limit is Filzinger et al."

**E2. ERROR (F02, small): h is given for the wrong clock.** "h = r²/P changes by (7/9)(1 − fp) d ln v" holds for the optical tick. With the caesium tick, which the LLR row uses, it is (14/9)(1 − fp) (kg = 0).
Fix: "changes by (7/9)(1 − fp) d ln v with an optical tick and (14/9)(1 − fp) with the caesium tick".

**G1. GAP (F02): one definition is missing, and it is the one for the range.** LLR times light in atomic seconds, so its range is r in c × caesium ticks, not in Bohr radii. The notes compute this correctly: d ln r = (10 − 28fp)/9. A constant-mass r ∝ 1/G read from it gives Ġ/G = −(10 − 28fp)/9 = −0.82 per d ln v (ceiling 1.2·10⁻¹⁶ per year). That is 7 times the period row. The table does not list it.
Fix:
- Add the row "radius (range) fit, SI time | −(10 − 28fp)/9 | −0.82".
- Say why the period row is still preferred: "Over many orbits the phase term is larger than the linear range term by about the number of radians covered, and a range trend is hidden by tides. This is an estimate, not a refit."
- Say: "In caesium units, c × tick is the LLR metre, not the Bohr radius."

**G2. GAP (F02): kg is dropped without its formula.** Fix: "SI period row: −(1 − 7fp)/3 − kg/2. R302 quotes kg ≈ 0.002 for Cs from Dinh et al. (second hand), which is negligible here." Then "sensitive to fp and kg" becomes "sensitive to fp".

**G3. GAP (F02): a premise is missing.** "No torque" and "G fixed" need that exchange of the field behind v adds no force between the bodies, or a constant one too small to matter. A light drifting field coupled to mass can mediate such a force. Fix: add "No extra force from exchange of the v field is included." Also say that the field is uniform in the cosmic rest frame. There momentum mV is conserved, a body at rest stays at rest, and the relative orbit separates exactly when both masses scale together. So the dropped −(ṁ/m)V term is correct.

**G4. GAP (F04): "fixed deuteron binding" has no unit.** Fix: "with the binding fixed either in Planck units or relative to Λ (kd = 0); the direction is the same in both". Also add "the margin u > 10/7 is about one standard error of the BMW split, errors taken as independent".

**G5. GAP (check.py).** The ceilings, the ratios to LLR and the pulsar, and the α factor are computed but not asserted. E1 passed for that reason. Fix: add asserts for 1.6·10⁻¹⁷, 1.8·10⁻¹⁶, 2.6·10⁻¹⁹ and the α factor.

**W1.** "is 0.22 at fp = 0.048" → "is −0.22 at fp = 0.048".

**W2.** "nearly vanishes near fp = 1/7" → "vanishes at fp = 1/7".

**W3.** The plan names fp = 0.048; the notes compute at 0.093. Say "This departs from the plan's value; 0.093 is the later R303 figure."

**W4 (F03).** Define b_i: "b = (4/3) N_c Q² for a Dirac fermion, −7 for the W with its Goldstone modes".

**W5 (F05).** The prediction is a ratio, so it also fails if α drifts far less than 0.0026 times a detected μ drift. Fix: "Falsifier: a detected drift whose α/μ ratio differs from −0.0026 by much more than the F03 uncertainty."

**W6 (prior work).** F04 names no earlier work on nucleosynthesis with a varying Higgs value or masses. Fix: add "Early-universe effects of a varying v have been studied before, for example by Yoo and Scherrer 2003 (memory, not opened)". The labels for Campbell–Olive, Calmet–Fritzsch and Uzan are honest.

**OK.**
- J and force balance give d ln r = −3a and d ln P = −5a.
- The three listed coefficients and their values are right, with the signs of r ∝ 1/G and P ∝ 1/G².
- Biskupek eq. 8, TDB and both Ġ values match the paper.
- One-loop sum 8 − 7 + 16/27 = 43/27, so 43α/(54π).
- α/μ ratio −43α/(42π(1 − fp)).
- Recombination: T_rec rises with m_e, σ_T ∝ v⁻².
- Helium: T_f ∝ v^(4/3), d ln(Q/T_f) = (7u − 10)/9, the neutron decays faster, both effects lower helium.
- Thorium fractions.
- The LLR factors 1500 and 130, and the pulsar factor 10⁵.

## Verdict

| Target | Verdict |
|---|---|
| F01 | accept (class values checked by hand; row counts from the run) |
| F02 | accept after E2, G1, G2, G3, W1, W2 |
| F03 | accept after E1, W4 |
| F04 | accept after G4, W6 |
| F05 | accept after E1, W5 |

**Weakest step.** Mapping the LLR limit onto one definition of Ġ/G. No ephemeris with drifting masses was fitted, and the candidates differ by a factor of about 7 in the SI clock alone. The large margin to the present LLR limit holds for every listed definition, so "orbits do not test the tie today" stands.
