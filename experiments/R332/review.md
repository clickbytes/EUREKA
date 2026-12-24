# R332 review: F02 to F04

2026-12-24. Independent reviewer. I derived from PLAN.md before opening NOTES.md and check.py. I did not open review-K1.md or review-2.md. I did not reopen Uzan or any other source, so source claims are not checked. `check.py` prints `PASS R332`.

## Derived first, then compared

- Relative motion, total momentum zero: d(m_r dr/dt)/dt = -G m1 m2 r/|r|^3. The force is central, so L is exactly conserved. It is not only adiabatic. Circular orbit: r = L^2/(G m1 m2 m_r). For one common factor, P goes as m^-5 and N as m^-4. This agrees with P'/P = -2 G_J'/G_J in the Jordan frame. **Agrees.**
- Hole: horizon area held fixed, mass fixed in Planck units, N goes as the clock mass. **Agrees.**
- Neutron star: R in nuclear units is F(N m^3)/m. With a flat mass-radius curve N goes as m^-2; a free degenerate gas gives m^-4; a self-bound ball gives 0. **Agrees.**
- A pair with a_c = 5a: allowed as a formal model. It needs m_e/m_N to move as (m_N/M)^4, that is, separate couplings. It then holds for that clock and that composition only. **Agrees**, with the fixes below.

## F02 · Weak field: accept with fixes

**OK.** P = 2 pi J^3 M_t/(G^2 m1^3 m2^3), the general exponent, m^-5, m^-4, n'/n = +4, the Jordan form and the radius.

**GAP (momentum frame).** `H = P^2/2M_t + p^2/2m_r + V` holds for unequal a_i only if P = 0. The centre-of-mass change of variables depends on time when w1 moves. It adds the term (dw1/dt) P.r to H, a uniform force on the relative motion, and L is then not conserved. P is measured in the frame where the scalar is uniform.
Replace "P is conserved and does not enter the relative motion." with:
"P is conserved. Take P = 0 in the frame where the field is uniform, or a1 = a2. Otherwise the mass share w1 moves and adds a force -P dw1/dt to the relative motion. L is then exactly conserved, because the force is central."

**ERROR (premise clash).** The premises say "α and other pure numbers fixed". The cancelling pair moves m_e/m_body, which is a pure number.
Replace that premise with: "α fixed. Ratios between the masses are fixed, except where a_c, a1, a2 are written as different."
Add after the cancelling pair: "It needs m_e/m_body to move as (m_body/M)^4. With all mass ratios fixed there is one exponent and no cancelling pair."

**ERROR (S2 example is only instantaneous).** For a body mass c v + c' Λ with p ≠ q, the share f = c v/m moves. So q = p(1 − 5f)/(5(1 − f)) with constant p and f cancels the drift at one epoch only.
Replace "Then q = p (1 − 5f)/(5(1 − f)) cancels the drift." with:
"Then q = p (1 − 5f)/(5(1 − f)) cancels the drift at one epoch. The share f then moves. A law over a range needs a chosen function Λ(v) with body mass proportional to v^(1/5), for example Λ = (K v^(1/5) − c v)/c' where this is positive."

**GAP (not every pair).** The species premise is strong: it needs bodies made of the clock's species alone. Without it, all atom clocks of one mass could agree with all orbits of another. A hole removes the need for it.
Replace the "Not every pair" paragraph with:
"**Not every pair** (uses F03). Take one atom clock, one vacuum hole and one orbit of two bodies with exponent a. Atom and hole agree only if a_c = 0. Atom and orbit agree only if a_c = 5a. So a = 0. All three agree only if both the clock mass and the body mass are constant. The plan's second refutation condition is not met."

**WORDING.** Under Premises, replace "No scalar force, no radiation loss." with "The scalar force is absent or gives a constant factor in G_eff (same α1 α2 at all times), which drops out of d ln N/dx. No radiation loss." A scalar that moves masses does carry a force.

## F03 · Strong field: accept with one added premise

**OK.** Flux 4 G M^2 φ'^2, k = 16.8 (2π/0.3737), d ln N/dx = a_c, the hole binary, and the hole-star exponent w_s − 2.

**GAP.** "Second order" compares Ṁ/M with φ'. F03 needs it small compared with the mass drift dx/dt = α φ', where α = dx/dφ. The ratio is 4 G M φ'/α = 4 G M (dx/dt)/α^2. A weak coupling α can make it large.
Add after "So to first order M is constant in Planck units": "This needs 4 G M |dx/dt| / α² ≪ 1, with α = dx/dφ the coupling of the matter mass. A very weak coupling with a fast field would break it."

**GAP (minor).** In the hole-star binary a_hole = 0 and a_star = a, so the shares move. Add: "Total momentum zero is assumed (see F02)."

## F04 · Neutron star spin: accept

**OK.** The dimensions, I = M^5 m^-6 i(z), the exponent a_c − 6a + 3aη, the three rows and the Goldman form. "Neither kind" follows. "One epoch only unless η = 5/3 on a range" is right.

**WORDING.** Replace "weakly relativistic degenerate star" with "Newtonian star of nonrelativistic degenerate neutrons". The three rows are limiting examples, not bounds on η. Add: "η need not lie between 1/3 and 5/3 for every equation of state."

**WORDING.** Replace "For a_c = a, the star agrees with atoms if the masses are constant." with "For a_c = a and fixed couplings and mass ratios, the star agrees with atoms if the masses are constant."

## F05 (outside my targets, but it rests on F02 to F04)

**ERROR (verdict overstated).** Z compares matter clocks with gravity clocks. With fixed α and fixed mass ratios, every pair in the notes obeys Z in both directions: atom against orbit (−4), hole (+1), hole-star (w_s − 2). Each is zero only for constant m/M. The star at η = 5/3 is itself a matter clock. Both counterexamples need a second moving number (α, or a mass ratio). Holes drifting against orbits refutes "gravity is one time". It does not refute the matter-against-gravity biconditional.

Replace the Summary's first three sentences with:
"Claim Z does not say which pure numbers are held fixed, and without that premise it is false in both directions. With α and mass ratios fixed it holds for the pairs derived here. Gravity clocks are not one kind: with masses varying, a black hole and a material orbit drift against each other."
Replace "**Z fails as written.**" with "**Z fails without a premise on pure numbers; with it, the 'exactly when' survives for the cases here.**"
Replace point 3 with: "'Gravity is another carrier' must not be read as one gravity time: material orbits, holes and mixed binaries differ once masses move (F03)."
In the corrected wording, replace "constant couplings such as α" with "constant α and other couplings", and replace "although a chosen single pair may still agree" with "although, if mass ratios also move, a chosen single pair may still agree". Also add "and mass ratios" in the premise of the first conditional ("If every mass of matter is constant ...").

The coordinator should decide whether "the mass of matter" in the plan already implies one mass scale.

## check.py

- The comment "Cancelling pair: test body, a_c = 2 a1 + 3 a2" does not match the assertion, which sets a1 = a2. Replace it with "# Cancelling pair: equal body exponents, a_c = 5a."
- The negative control repeats line 18. The assertions at lines 30 and 34 are nearly tautological. None of this is wrong.
- Suggested addition: `assert sp.solve([ac, ac - 5*a], [ac, a], dict=True) == [{ac: 0, a: 0}]`.

## Verdicts

| Target | Verdict |
|---|---|
| F02 | formulas right; fix the momentum premise, the premise clash, the S2 epoch and the "every pair" proof |
| F03 | right to first order; add the weak-coupling condition |
| F04 | right; wording only |

**Weakest step:** the cancelling pair used against "only when". It breaks the stated premise on pure numbers, and its S2 form cancels at one epoch only.
