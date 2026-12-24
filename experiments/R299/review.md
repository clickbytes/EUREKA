# R299 · review (D1, mechanics and special relativity)

2026-12-24. Separate reviewer. **Not blind:** I opened the cards and notes before writing my own derivations, so the response vectors are a re-derivation with the answers in view. `check.py` passes on replay. STO rows opened in `theory.md`: S1 to S3, E2, E3, E8, E11, L1, P1 to P3, O1, change 1 (line 18); `bridges.md` N5. The FR notes cited were not opened.

## Re-derivation

All vectors and sum rules on the five cards agree with `m_e ~ (1,0,0)`, `m_p ~ (fp, 1-fp, 0)`, cell energy and electronic lines `~ m_e`, rotation lines `~ m_e^2/m_p`, at fixed alpha.

Three-vector force law with varying mass (own sympy solve, c kept):

- along u: `a = F/(gamma^3 m) - (c^2/gamma^2)(d_par ln m + u d_t ln m / c^2)`
- across u: `a = F/(gamma m) - (c^2/gamma^2) d_perp ln m`

This agrees with F01 steps 4 to 6. OK.

## Status rule used

RESPONDS comes first. It applies when a dimensionless row under the card's **own** held list is not zero. A second preparation with a different held list (second row of D1-03 and D1-05) does not decide the status. With another body as the reference, D1-01, D1-02 and D1-04 are RESPONDS. D1-02 is the one judgement call: with the body's own `mc^2` as the only reference it would be IDENTICAL. The rule should say who picks the reference; as read here, almost every formula with a mass responds.

## Findings

1. **ERROR** (D1-01 status). The card says REWRITTEN. Under precedence `a_e/a_p` moves, so it is RESPONDS. Fix: set status; in `why` keep "S3 rewrites the mass-gradient term at rest; E2"; in NOTES replace "that response is plain mass-ratio dependence, so it is not used as the label" by "RESPONDS wins by precedence; S3 rewrites the gradient term".
2. **ERROR** (D1-04 status). Proton phase per electronic tick is `(fp-1, 1-fp, 0)`. Status RESPONDS. Keep P1 and E3 in `why`.
3. **ERROR** (D1-02 status, by the same rule). The second row is under the same held list (speed) and is not zero. Status RESPONDS. In `why` add: "the response is S2 about masses, not a property of the relation".
4. **ERROR** (D1-05, direction of the row). `D* = nu_rot/nu_el` is `f_obs/f_src` for an electronic source seen at the rotation frequency. "Tune a molecular rotation line onto an electronic line" reads as the reverse, with vector `(fp-1, 1-fp, 0)`. Fix the label to: "factor f_obs/f_src that shifts an electronic line (source) down onto a molecular rotation line (absorber)". Same sentence in F05. The label is not read by `check.py`.
5. **GAP** (D1-01). `F^mu` in step 5 is the four-force, `F` in step 4 the three-force (`F^i = gamma F`). The form `a^mu = F^mu/m - ...` needs `F^mu u_mu = 0` (true for the Lorentz force). Add both sentences. Also "same charge" should be "same size of charge" for electron and proton.
6. **WORDING** (D1-02 objective). `(E/mc^2)^2 - (p/mc)^2 = 1` needs `m > 0`, but the reader is "both". Add "for m > 0; for light pc/E = 1".
7. **WORDING** (D1-03). The voltage row holds the proton starting at rest; cell temperature and concentrations are neglected. Say in `held` that the status refers to fixed beta and the second row is another preparation.
8. **WORDING** (`check.py`). The last negative control, `(1-fp)+(1-fp) != 0`, cannot fail. Drop it or feed a wrong vector to the card loop.
9. **OK.** Chemical-voltage example: `gamma - 1 = eV/m_p c^2`, `eV ~ m_e alpha^2`, so `(1-fp, fp-1, 0)` at leading order. Marked as memory.
10. **OK.** S3, E2, P1, E3, P3, E11 say what the notes say. S3 is narrower than the card, and the note says so. L1 is only a limit, rightly not counted.
11. **GAP** (run). RUN-001 does not say that E-254 is not yet in FINDINGS. Add the line or append the entry.

## Final status and silent_on

| Card | Status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D1-01 | RESPONDS | "The ordinary force and the equation of motion with it. S3 covers only the mass-gradient term for a body released at rest." | accept after fix 1, 5 | accept |
| D1-02 | RESPONDS | "The dynamics behind the relation: STO states no mass-shell relation and takes the point action as input." | accept after fix 3, 6 | accept |
| D1-03 | IDENTICAL | none (STO keeps intervals, change 1). It does not derive that all processes share the factor; `why` may say so. | accept | accept after fix 7 |
| D1-04 | RESPONDS | "The variational law. P1 states the value identity, not that the action is stationary." | accept after fix 2 | accept |
| D1-05 | IDENTICAL | "The light wave itself: STO keeps intervals and light cones and supplies no Maxwell equations." | accept | accept after fix 4 |
