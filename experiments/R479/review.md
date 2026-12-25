# R479: review of R474

2026-12-25. One reviewer, not the author. [Plan](PLAN.md), [check](check.py). No new physics claim, no novelty claim.

## Verdict

Source and numbers are right. **The translation to β is not sound. R474 does not show that a published fit excludes β = 0.02.**

## MUST

1. **Withdraw "β ≤ 1.5×10⁻³ (1.8×10⁻³)" and "excludes N4 by 11 to 13"** (R474 NOTES verdict, table row, section (a), item (c)2; RUN-001; the same claim in [R476 NOTES](../R476/NOTES.md) line 10 and [session 66](../../FINDINGS/session-66.md) line 10; FINDINGS/EVIDENCE.md E-429). Append corrections; keep the earlier records. The result is not derivable, not merely indicative.
   - Eq. 28 contains (1+δ_A)(1+δ_T+δ_AT), with δ_T = α₀α_T/(1+α₀²) and δ_AT = α_Aα_T/(1+α₀²). The composition-dependent pull of the Sun on a planet is α_T(α₀+α_A), a product.
   - Sun and giants are one class (α_G). With α₀ + α_G = 0 the Sun's pull is the same on rocky and gaseous bodies for any α_T.
   - At β = 0.02: x = d_h − d_g = 0.0283, d_g = −1.16×10⁻³ gives α₀ = 1.47×10⁻³, α_T = −3.31×10⁻⁴, α_G = −1.47×10⁻³. The Sun's equivalence-principle terms vanish; γ − 1 = −4.3×10⁻⁶ is inside Cassini; the rocky-rocky remainder is about 4×10⁻¹² relative to the Sun's pull.
   - That point lies 6, 13 and 11 times outside the Table V intervals in α₀, α_T, α_G, although the paper's own equations give it almost no signal. So the marginals are not limits set by the data. They depend on the sampled volume.
   - With γ alone, β up to about 0.048 is allowed on this line.
2. **Reverse the plan outcome.** For this source, "no combined limit for this case is in print" stands. The other rows do not provide one either, as R474 says. So the R474 "fails if" is triggered, within a search that was not exhaustive.

## SHOULD

- Say why the marginals are weak evidence: uniform starting ranges chosen empirically and adjusted to the output (ranges not printed); about 163 survivors, so the 99.5 % edges rest on about one sample; α_T goes from ±1.6×10⁻⁶ (90 %) to ±24.5×10⁻⁶ (99.5 %). The paper gives both 28 800 (sec. III) and 288 000 (sec. V) tested sets.
- α₀ ± 5×10⁻⁵ (90 %) would mean |γ − 1| below about 10⁻⁸, far finer than ephemerides measure directly. The paper attributes its strong γ bound to the relations among parameters. Our inference: prior volume of a degenerate fit.
- Wagner: "one d_g* for Earth and Sun" is an inference from the Damour-Donoghue definition D = d_g*(d − d_g), not a sentence of Wagner et al.
- Hydrogen: eq. 73 applied to A = 1 is poor, as R474 notes. It changes α_G by some tens of percent and does not affect MUST 1 (the cancellation only needs d_g retuned).

## Holds

- arXiv:2301.01186 is the right paper (v1 posted 3 January 2023, after publication): Bernus, Minazzoli, Fienga, Hees, Gastineau, Laskar, Deram, Di Ruscio, "Constraining massless dilaton theory at Solar system scales with the planetary ephemeris INPOP", Phys. Rev. D 105, 044057 (2022).
- Table V: 99.5 %: α₀ (1.01 ± 23.7)×10⁻⁵, α_T (0.00 ± 24.5)×10⁻⁶, α_G (−1.46 ± 12.0)×10⁻⁵. Correct.
- Definitions: a body's total coupling is α₀ + α_A, A = T or G. α₀ is eq. 27a (equal to d_g* for constant f, with d_g* from eq. 15). α_T, α_G are eqs. 33a, 33b. Massless, linear fit; the quadratic one was not constrained. Charges from Damour-Donoghue eq. 73 form with the constant removed, averaged per class.
- Coefficients −0.0117 and −0.0520 and the arithmetic are correct.
- √2: the paper's φ (action, eq. 4) and d's (eq. 31) are Damour-Donoghue's, φ = √(4πG) φ_canonical. β = (d_h − d_g)/√2 per reduced Planck mass is correct.
- Wagner sec. 4.1, fig. 7: D_m̂ = (−0.3 ± 3.2)×10⁻¹⁰, D_e = (1.7 ± 10.3)×10⁻¹⁰ at 95 %. Confirmed.

## Accepted citation wording

> Bernus et al. (Phys. Rev. D 105, 044057, 2022; arXiv:2301.01186) fitted a massless, linearly coupled dilaton to the INPOP19a planetary ephemeris, treating rocky and gaseous bodies (the Sun included) separately and leaving the universal coupling free. They report marginal intervals for those three parameters. They state no limit for the two-parameter case considered here, and their marginals should not be converted into one: the planetary signal depends on products of the couplings and the Sun's composition-dependent pull vanishes when its total coupling is zero.

Do not cite it as excluding β = 0.02. The two-source bound stays our own combination (R468). Our test point is excluded by neither this argument nor the ephemeris; laboratory tests with the Earth as source still act on it (α_E ≠ 0).

## Sources

| Source | Read |
|---|---|
| Bernus et al. 2301.01186 | in part (secs. I to III, V, VI, tables II, III, V, eqs. 13 to 33, appendix A to eq. A9; sec. IV text; figures not seen) |
| Damour-Donoghue 1007.2792 | in part (sec. 2, eqs. 2 to 8) |
| Wagner et al. 1207.2442 | in part (sec. 4, captions of figs. 6, 7) |

Cassini γ − 1 = (2.1 ± 2.3)×10⁻⁵ is quoted from memory, not reopened. Downloads deleted.
