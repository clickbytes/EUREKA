# R470: review of R468

2026-12-25. Independent reviewer. [Plan](PLAN.md), [check](check.py). Audited text read only by `git show`/`grep` at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93`. Reviewed files not edited.

**Verdict.** The physics holds: with a linear, unscreened coupling, fixed alpha and Yukawas, and range of at least 1 AU, N4's scenario (2 % over one reduced Planck mass) is excluded by about 1e5 in eta. Confidence: high. Two presentation points must be fixed.

## What the text claims

- theory.md:153: "... needs its universal coupling (Damour and Donoghue's d_g*) below 8.7 x 10^-11, a cancellation to 3.3 x 10^-8. | numerical, conditional". This is a necessary condition, priced and not called implausible.
- theory.md:169 (linear field): "a larger shift in the early universe is allowed only if ... universal coupling tuned to about 3 x 10^-8 (N4)".
- theory.md:181: "allowed for lifetimes 0.37 Myr to 0.8 Gyr, coupling d > 0.026 ..., universal coupling cancelled to about 2 x 10^-8".
- theory.md:159 (N10): "That is the full price of a percent-level shift since recombination."
- No passage found (keyword search of md and py outside docs/material-time) that applies a solar-source free-fall test or calls this tuning impossible. LLR appears for G-dot; N3 uses the Sun's potential with the Earth-source rate.

So the result is new relative to the text. It is not new physics: DD footnote 16 (near eq. 95) says Earth and Sun source charges differ and that setting both to d_g* is an approximation.

## MUST

1. **Reading A is not a fair lead, and the note omits that the text states the full charge.** theory.md:128 (L15) and proofs/trace_coupling.py (TC2, TC4) give alpha_E = d_g + (d_h - d_g) Q_E, with Q_E 0.079 to 0.084, and call d_g* an approximation to it ("alpha_E ~ d_g*", DD eq. 86). So reading B is the text's own definition, not only a charitable one. Fix: cite these; drop "MICROSCOPE itself is violated" as a reading of the text. Keep only that N4's d_g* drops Q'_E, so that the target "-0.093 (d_h - d_g) to 3.3e-8" should be "-Q_E (d_h - d_g)", Q_E = 0.081. The 3.9e6 is arithmetically right for d_g = -0.093 d_q.
2. **The proposed replacement wording omits "linear".** N12 treats a quadratic coupling, for which the average Delta u/Delta phi is not today's local coupling. The bound does not apply there.

## SHOULD

1. Name the statements actually contradicted: theory.md:181 ("allowed") and :159 ("full price"). N4 and :169 are "needs / only if" statements and remain logically true. Say "the price cannot be paid", not "the row is false".
2. N10 has its own floor, d > 0.026 per reduced Planck mass, independent of Delta phi. It is excluded by 2.2e5 (Be-Ti). N9 is a statement about drift only.
3. The range escape is closed for the text's own linear realisations: N9 and N10 take m = H_rec (about 3e-29 eV, range 4e10 AU). N4's row gives no mass, but the condition stays in the wording.
4. Q'_E is -0.0120, not -0.011.
5. State the robustness to the binding model: with no binding-energy dependence at all (rest masses only) Be-Ti is still over by 31, LLR by 77 to 150.

## Holds

- DD eqs. 64, 73-75, 85-87, 89, 111, 112 as quoted.
- Charges: H 0.0469, He 0.0706 (0.0483 unbound), Be 0.0758, Al 0.0810, Ti 0.0830, Fe 0.0834, Pt 0.0858, Earth 0.0810, Moon 0.0799, Sun 0.0533.
- A = 1 from eq. 64 (not eq. 73) is right. Eq. 73 at A = 4 is doubtful; unbound helium changes Be-Ti from 1.27e5 to 1.53e5. No validity range for light nuclei was found in the passages searched.
- A factor 3 in Q_Sun - Q_Earth does not rescue it: eta is linear in it and the margin is 1.3e5.
- Limits: Wagner table 3, eta_sun Be-Ti (-3.1 +- 4.7)e-13, Be-Al (-5.2 +- 4.0)e-13; Williams (-0.8 +- 1.3)e-13; Viswanathan (-3.8 +- 7.1)e-14.
- Factors in eta: Be-Ti 1.27e5, Be-Al 8.8e4, LLR 7.4e4 and 1.4e5; beta_max 5.3e-5 to 7.3e-5. Delta phi = 0.1: 1.3e7.

## Wording I would accept

"**N4 (conditional; the condition is necessary, not sufficient).** For a coupling linear in the field, a 2 % shift of v/Lambda with Delta phi = 1 needs, from MICROSCOPE, the Earth's source charge alpha_E = d_g + Q_E (d_h - d_g), Q_E = 0.081, below 8.7 x 10^-11. This leaves the Sun's charge at about -0.03 (d_h - d_g), and free fall toward the Sun (torsion balance, lunar laser ranging) would then exceed its limits by about 10^5 in eta. With fixed alpha and Yukawa couplings, range of at least 1 AU and no screening, this scenario is therefore excluded: Delta u/Delta phi must be below about 6 x 10^-5 per reduced Planck mass."

The same note belongs at N10 and theory.md:181.

## Residual doubt

A field given an environment-dependent effective mass, for instance by the unspecified hidden sector of N9 to N11, is not covered. DD's nuclear-binding coefficients are a model, though the verdict survives without them. Composition fractions were assumed, not checked against a source.

## Sources

DD arXiv:1007.2792, in part (sections 5 to 7.4, 8.4, parts of 4). Wagner arXiv:1207.2442, in part (tables 1, 3). Williams arXiv:1203.2150, passage (abstract, section on EP solutions). Viswanathan arXiv:1710.09167, passage (section 3 results). Audited text: passages.
