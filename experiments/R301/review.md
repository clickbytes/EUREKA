# R301 · review (D3, electromagnetism and optics)

2026-12-24. Separate reviewer. **Not blind:** I opened the cards and notes before writing my own derivations, so the vectors are a re-derivation with the answers in view. `check.py` passes on replay. STO rows opened: O1, T3, E2, E3, E8, E11, P1, P3, S2, A3, N1, N5 and `bridges.md` caveat (i). The FR notes cited were not opened.

## Re-derivation

All vectors and sum rules agree at fixed alpha. Larmor quotient `(2 pi/3) Z^2 alpha^3 k^2 n^2`; `sigma_p/sigma_e = (m_e/m_p)^2`; hydrogen `n-1 = 9 pi nu (1+b)^3`.

- **Thomson at fixed alpha:** right. It is the zero-frequency limit, fixed by total charge and mass. In `a_0^2` the electron value does not move; the response needs the second body. OK.
- **Recoil in the index:** right within the stated model. The neutral atom's centre of mass does not couple to a uniform static field. The relative radius is `a_0(1+b)`, so `d ln(n-1) = 3b/(1+b) d ln b`. Nuclear size and nuclear polarizability are far smaller (order 1e-9 relative, memory). OK.
- **Leptonic running:** `d ln alpha(0)/d ln m = 2 alpha/(3 pi)` per lepton, `2 alpha/pi` for three, `alpha_h` fixed. The formula and number (4.6e-3) are right. The comparison drawn from it is not (finding 2).

## Findings

1. **ERROR** (D3-05 `held`). The held list ends with `b=m_e/m_p`. That reads as holding the very quantity that moves. Fix: replace by "(b = m_e/m_p is defined here and is not held)".
2. **ERROR** (NOTES, "The premise on alpha", overclaim). "The leptonic power is larger than the recoil power" suggests the running would dominate. In lepton units, the thresholds that follow v are: leptons +3, c, b, t +3 (4/3 + 1/3 + 4/3), W boson -21/4 (standard one-loop result, memory, source not opened). The sum is +3/4, a power `alpha/(2 pi)` = 1.2e-3, **smaller** than the recoil 1.55e-3. The light-quark part is not computed, so size and sign of the total are open. Fix: replace the last sentence by these lines and write "The W boson enters with the opposite sign and is larger than all three leptons together". Also write "leptons only" again beside `(2 alpha/pi, 0, -2 alpha/pi)`.
3. **WORDING** (D3-02 `why`, F02 item 5). O1 says light cones are an invariant structure that matter does not carry. It does not state that Maxwell waves travel at matter's limiting speed. "The same statement as a premise" is too strong. Fix: "O1 assumes one causal structure; STO assumes, and does not derive, that Maxwell waves follow it." IDENTICAL can stay.
4. **WORDING** (F05 item 5). The power `3b(1-fp)/(1+b)` is 1.55e-3. The 1.6e-3 given is `3b/(1+b)`.
5. **WORDING** (`check.py`). The two controls after `per_proton` (`sum(-1,0,0) != -2`, `resp(.../me) != -2`) are trivial. The hydrogen wrong-wave-function control and the density controls are good.
6. **OK.** E8 is about null rays and the optical metric; E11 uses Maxwell in FRW; T3 gives zero trace from Maxwell; none supplies the field equations. P3 is about massless particles. E2 and E3 bear on none of the five formulas. N1 does hold alpha fixed. The D3-01, D3-03 and D3-04 statuses follow the precedence rule.
7. **GAP** (run). E-256 is not yet in FINDINGS, as RUN-001 says. The coordinator must append it.

## Final status and silent_on

| Card | Status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D3-01 | SILENT | "The inverse-square law (Maxwell's equations). Fixed alpha is a restriction taken in N1, not a result." | accept | accept |
| D3-02 | IDENTICAL | "Maxwell's equations, the massless photon, and why light follows the same cones as matter's limit." | accept after fix 3 | accept |
| D3-03 | SILENT | "Radiation by an accelerated charge, and the motion that accelerates it." | accept | accept |
| D3-04 | RESPONDS | "The scattering law: Maxwell's equations and the equation of motion of the charge." | accept | accept |
| D3-05 | RESPONDS | "The index and polarizability laws: Maxwell in a medium, the Coulomb interaction and the Schroedinger equation." | accept after fix 1 | accept after fix 1 (vector correct) |
