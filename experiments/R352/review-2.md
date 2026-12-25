# R352 · review 2 (model and logic)

2026-12-25. I derived the three drifts before opening NOTES.md (the plan and STO rows E7, N5, N6, S1-S4 were read first). I did not read review.md. No external source was opened, so the quoted sensitivities and measurements are not verified here. `check.py` runs and ends PASS R352.

## Own derivation (Yukawas and alpha fixed, Lambda = low-energy strong scale, u = d ln(v/Lambda)/dt)

- Optical: f ~ m_e alpha^(2.06).
- Nuclear: f = Lambda g(m_q/Lambda, m_s/Lambda, alpha). Against optical: (K_q + K_s - 1) u. The strange term enters once, with the same u. The -1 is m_e/Lambda of the optical clock and is right.
- Cs hyperfine: (1 - s + kappa) u = 0.954 u, with s the light plus strange quark part of m_p and kappa the g-factor and radius part.
- Vibration, f ~ m_e alpha^2 (m_e/M)^(1/2): (1 - s) u / 2 = 0.476 u.

All four agree with the notes. Heavy quarks are covered only by the choice Lambda = low-energy scale (P4).

## Numbers

9.9e-17, 5.0e-17, 8.9e-13 to 1.6e-11, 5.2e-17 and 2.004 are reproduced. The Th range is a range of ceilings over published point values with K_s = 0. It is not a lower limit. The notes say so.

## Findings

**F03-1 · GAP (like with like).** The confidence rule is the same (2 sigma), but the inputs are not. 1.04e-16 contains a central value of 3.2e-17 and a 1 sigma of 3.5e-17 in u. The break-even assumes a thorium central value of exactly zero and allows 1 sigma = 5.2e-17 in u. That is 1.5 times less precise than the clock result it "beats". Add after the first sentence of F03:
> This compares upper bounds, not precision. The present bound includes a central value; its 1 sigma in u is 3.5 x 10^-17. To match that precision the thorium 1 sigma must be below |K| x 3.5 x 10^-17 per year, and the two-point times become 1.5 times longer.

**F03-2 · GAP (time column).** The row "1.19 x 10^4, 4 months" conflicts with N6: Ooi et al. already span four months, and N6 estimates a trend bound of 2.4e-16, 2.3 times short of 1.04e-16. A two-point difference of two mean values is about 3.5 times better than a trend fit over the same span. Replace the first bullet under the table by:
> The times are an optimistic illustration, not a forecast: two separate points, each with the full quoted error. A trend fitted over one span is weaker. STO's N6 gives 2.4 x 10^-16 for the existing four months at |K| = 1.19 x 10^4, which does not reach the bound.

**F04-1 · ERROR (formula, code and "never 3 sigma" do not say the same thing).** In the formula |D_Th - K u| > n sqrt(...), u is the value from the other ratio. `need()` instead puts f times the NEW value D/K into the error. With the formula as written and n = 3, f = 0.39, a large thorium drift does contradict (window about -8e-17 to +1.44e-16 in D/K), while the code asserts that no window exists. 1/f limits one direction only: a null thorium drift against a nonzero u. Replace the bullet "Required knowledge of K" by:
> With f = sigma_K/|K|, a null thorium drift can contradict a u found elsewhere at n sigma only if n f < 1. K_alpha = 5900 +- 2300 alone has f = 0.39, so it can never do so at 3 sigma. For large thorium drifts the answer depends on how the error of K is treated; the rows with f > 0 below use the conservative choice (error taken at the new value D/K), not the formula above.

**F04-2 · GAP (simplest test missing).** An optical/optical ratio has s = 0. With alpha fixed, any detected drift in it contradicts P1-P2 with no unknown and no second ratio. With alpha moving as c u, it must match c u. F04 should open with this. Add:
> The simplest test needs one ratio: two optical clocks. With alpha fixed their ratio cannot drift; in the portal or gluon examples it must drift as c u.

Also worth one line: a single drift above the F02 ceiling conflicts with the earlier caesium data, not with the model. Only disagreement between ratios, or an optical/optical drift, tests the model.

**F04-3 · ERROR (molecular shortfall).** "About a thousand times short" mixes mu with the vibration ratio. d ln(vib) is half of d ln mu. In u: the limit gives 1 sigma of about 1.05e-14; five sigma at the bound needs 2.1e-17. The factor is about 500 (about 200 against the 2 sigma break-even of 5.2e-17). Replace "about a thousand times short" by "about 500 times short", and in summary point 4 "about a thousand times too imprecise" by "about 500 times too imprecise".

**F04 · OK.** The n - 1 conditions, the determinant with alpha free, "one thorium drift and unknown K is no test", the ratio 2 (1 + kappa/(1 - s)) and 2.89 a are correct. The 2.004 goes up to about 2.02 for kappa = 0.009, not only down to 1.97.

**F05 · WORDING (C10).** Four sentences, and it says the assumption is known, which is right. Two problems. Sentence 1: E7, S2 and S3 alone do not give the response of a hyperfine or nuclear clock; calculated sensitivities are needed. Sentence 2: "the model's field-theory examples" are our R348 work, not part of STO, whose N1 holds alpha fixed; a reader cannot tell what is meant. Replacement:
> What would count against the two-origin mass model is a set of detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains, using E7, S2 and S3 and each clock's calculated nuclear sensitivities. A detected drift of α would count against the premise that α is fixed. One thorium-229 drift by itself tests nothing while the sign and size of its nuclear sensitivity are not established. This tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory.

Tell the author outside the C10 text: a variant with a Higgs portal or gluon coupling would allow a very small alpha drift (about 0.002 to 0.003 of u), so sentence 2 is about STO's premise, not about every field theory behind it.

**Fail conditions of the plan.** "Test of STO's own content": not presented as such (OK). Opened sources: sources.md lists them; not re-checked by me. The proposed N6/O6 change rests on source readings that this review did not verify, so it should not count me as a second review of those readings.

## Verdict

| Target | Verdict |
|---|---|
| F01 | not reviewed (no source opened) |
| F02 | OK |
| F03 | arithmetic OK; two GAPs in the comparison and the times |
| F04 | condition OK; fix F04-1 and F04-3, add F04-2 |
| F05 | C10 needs the wording fix; question to the physicist OK |

Weakest step: the time column of F03, then the treatment of the error of K in F04.
