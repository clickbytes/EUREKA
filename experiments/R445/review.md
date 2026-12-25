# R445: review of R441 and R439

2026-12-25. One separate reader. [Plan](PLAN.md), [check](check.py). Sibling text read at `main` 1e99ddb; nothing written there. No web search; papers cited by R441 were not reopened.

## A. R441 (origin of the 10⁻³⁸ coupling)

**Verdict: the arithmetic holds and there is no MUST; the wording should say that only construction C explains any smallness, and that the B numbers are very uncertain.**

### Holds

- μ = 2.0 × 10⁻¹¹ eV; the Φ^N/M^(N−4) term at c = 1 is 4 × 10¹¹⁸ ρ_DE (7 × 10¹¹⁸ with the conjugate).
- Charge: Φ → e^(2πi/N)Φ with the copies permuted, θ = arg Φ. Then Φ Σ_k ω^k|H_k|² is invariant and Φ^N + h.c. is the lowest charged term in Φ alone. f = M means |Φ| = M/√2.
- B: the suppression is F(N) = N·2^(1−N)·24/[N(N−1)(N−2)(N−3)(N−4)] = 1.55 × 10⁻⁵, times ε_y^N/8π². 1.5 × 10⁻⁷ ρ_DE at 1 TeV, 35 at 300 GeV; ρ_DE is reached at 375 GeV.
- C: larger Λ is safer because ε² = κΛ³ is held fixed. Then m/Λ = ε²(v²/2)/Λ⁴ + ε²/(16π²Λ²) falls with Λ. N V_N/ρ_DE = 1.3, 4 × 10⁻²⁷, 10⁻⁵⁰ at 174 GeV, 1 TeV, 10 TeV.
- D: z^10 = 5 × 10⁻⁴, Λ < 0.015 eV.
- Higgs loop: UV/IR = (88/1000)¹⁶ = 1.3 × 10⁻¹⁷. The direction is right: the cutoff-sensitive piece is the smaller one.
- The correction to the R435 review is fair. The z^N bound needs two or more light flavours of comparable mass. At Λ = 175 GeV two flavours would need z < 3 × 10⁻⁶.

### SHOULD

1. **"They explain, or allow, a small ε²."** A and B put the small number in by hand (μ; Yukawa y = 6 × 10⁻²²). A is the premise's own term, not an origin. Wording: "A and B only allow a small ε²; C explains part of it through a low confinement scale, with yỹ and the θ coupling put in by hand."
2. **B's coefficient.** ε² ≈ Y²M_F²ε_y/2π² is an estimate, and the leftover goes as its tenth power. A factor 6 either way moves the threshold from 375 GeV to 120 GeV or 1.15 TeV. Also, Φ|H|² is allowed and renormalised by this loop (logarithm), so ε² is not predicted. Add: "The threshold M_F is uncertain by a factor of about 3."
3. **Column "Direct potential per copy".** The B formula with F(N) is already summed over the N copies. Say so.
4. **C's set-up.** m_L = Λ puts the integrated-out doublet at the confinement scale. Say "m_L ≳ Λ assumed; m_L = Λ used for numbers".
5. **z^N sentence.** Add "of comparable mass" after "right for two light flavours".

## B. R439 and its proposal (should STO name Oklo?)

**Verdict: the headline "Oklo and methanol are missing from STO" is false, and the proposal would add rows STO already has.** R444 reports the same; this reading found it separately.

### MUST

1. **STO already has both numbers.** `docs/bridges.md` lines 45 and 46, in the N5 table, give methanol < 4.2 × 10⁻⁷ and Oklo < 4 × 10⁻⁹ with its conditions (line 47 adds helium). Only the summaries leave them out: `docs/theory.md` line 154 (N5) and the O6 table (lines 171–181). `proofs/core_numbers.py` shows no such number. Corrected verdict: "No sentence of STO found here is false because of Oklo. STO lists methanol and Oklo in bridges.md; theory.md's N5 summary and O6 table omit them." The proposal should shrink to copying them, with bridges.md's conditions, into theory.md. R437 ("STO's text does not mention Oklo") and the DECISIONS outcome of 15 need the same correction.
2. **"A field that turned or started to move later is not bound by it"** (proposal; NOTES says "escapes it"). A later start does not escape: the net change since 1.8 billion years ago includes all of it. Wording: "The limit is on the net change since then. A field that moved and came back, or that happens to move faster today than its average, can have a larger rate today." (A field starting later may have a larger average rate; clocks are the stronger limit only for a start within about 40 million years.)
3. **Thorium times.** "At the stability reported so far ... passes the clocks in about 2 years" is wrong. R440: at 1.1 × 10⁻¹³ it is about 3 months (2.3 years is for 10⁻¹²), and the Oklo rate takes about 12 years, if K_q ≈ 1.2 × 10⁴ and the stability holds that long.
4. **Range.** The proposal's "it lies between about 10⁻¹⁰ and 10⁻⁸" drops R438's main caveat. Wording: "estimates run from about 10⁻¹⁰ to 10⁻⁸; there is no rigorous upper limit, because the terms can cancel."

### SHOULD

1. **"Switches off by z ≈ 4" (NOTES table, last row).** Methanol and Oklo do not make this stronger: a shift gone by z = 4 is already gone at z = 0.89 and 0.14. They add limits on smaller shifts (above 4 × 10⁻⁷ and 4 × 10⁻⁹) that last to those times.
2. **"Less than 2.2 × 10⁻¹⁸ per year"** can be read as today's rate. Wording: "an average rate since then below 2.2 × 10⁻¹⁸ per year; this is not a measurement of today's rate." Add 2σ, "if the shift does not oscillate", and the second solution near 1 × 10⁻⁸ (bridges.md has all three).
3. **N7, N9, N12.** N7 is an upper limit and stays true. N9 and N12 allow windows, which pass Oklo at the nominal value: N9's upper edge gives about 2 × 10⁻¹⁰; N12's lower edge 4 × 10⁻¹⁰ at Oklo and 2 × 10⁻⁹ at z = 0.89 (envelope estimate). N12 would fail only near the strict end, 10⁻¹⁰. This check was not in R439.
4. "As STO does for every bound" (proof line and test): the Oklo row in bridges.md has none found. Drop the phrase.

### Holds

- The quoted STO sentences exist: theory.md lines 154 (N5), 169 (O6, thorium, z ≈ 4), 177 (table row); README.md line 35.
- 4 × 10⁻⁹ / 1.8 Gyr = 2.2 × 10⁻¹⁸ per year; 47 times below 1.04 × 10⁻¹⁶; methanol 4.2 × 10⁻⁷; z = 0.142 for 1.8 Gyr (H₀ = 70, Ω_m = 0.3).

## Not checked

Loop coefficient of B; anomalies or any full model; the cited papers; `docs/material-time` and STO's tests.
