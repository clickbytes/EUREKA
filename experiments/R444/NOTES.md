# R444: STO's N2, N5 and N6 against the published numbers

2026-12-25. One worker (auditor). STO `origin/main` = 1e99ddb4889c7d97223ec4f6ae617697d73b9d93, read with `git show` and `git grep` only. Recomputation in [check.py](check.py) (passes). Nothing written to STO. Reviewed once ([R451](../R451/review.md)); corrections at the end.

## Verdict

The primary bounds in `docs/theory.md` and `proofs/core_numbers.py` recompute correctly. The N6 row of `theory.md` is up to date. `docs/plan.md` still carries numbers computed with the old clock bound 8.4 × 10⁻¹⁷ (lines 262, 275, 346): these are wrong today. There is one caveat omission in `theory.md` (strange quark). No sentence says clocks give the strictest limit on a steady drift.

**Correction to R439 (EUREKA).** STO does contain Oklo, methanol and helium bounds: `docs/bridges.md` lines 45–47, in its N5 table. They are missing only from the `theory.md` N5 row and O6 table and from `core_numbers.py`. R439's verdict ("Two published points between them are missing") is wrong for the repository as a whole. Its proposal should become "carry the two rows of bridges.md into theory.md".

## Table

T = `docs/theory.md`, P = `docs/plan.md`, B = `docs/bridges.md`, C = `proofs/core_numbers.py`. Status: (a) wrong number, (b) overstated or incomplete sentence, (c) fine.

| Item | STO file:line | STO value | Recomputed | Status |
|---|---|---|---|---|
| Clock drift N5 | T:154, T:169, T:176; B table; summary.md:13; C:148–163 | 1.04e-16 /yr | (3.1 + 2×3.4)e-17/(0.952 + 0.002) = 1.038e-16 | (c) |
| Same, strange quark | T:154, T:176 (no caveat); B N5 intro states it | 1.04e-16, f_p = 0.048 | 1.09–1.11e-16 with f_p 0.093–0.109 | (b) N1 (T:150) says every fermion mass follows v, so f_p = 0.048 is not the model's value; theory.md omits the caveat that bridges.md gives |
| Quasar | T:154, T:178; C:151 | 5.3e-6 (3σ) | μ limit 5e-6 / 0.952 = 5.25e-6 | (c). It is the converted v/Λ value; R436's "5.3e-6 was not found" compared it with the μ limit |
| CMB + BAO | T:154, T:179; C:152 | 1.9e-2 | 0.0039 + 2×0.0074 = 0.0187 | (c); source values not traced beyond STO |
| Free fall N2 | T:151, T:169, T:175; P:11, P:325 | 2.5e-12 | (1.5 + 2√(2.3² + 1.5²))e-15 / 2.83e-3 = 2.47e-12 | (c) |
| N3, L9 potential | B N3; T:134; README:106 | 1.7e-21, 2.4e-20, 1.0e-6, 4·10⁵ | 1.72e-21, 2.44e-20, 1.02e-6, 4.1e5 | (c); the potential coefficient 7(45)e-8 is not in R436 |
| N4 tuning in plan | P:11 | "~10⁻⁷" | 3.3e-8 (as T:169 has 3 × 10⁻⁸) | (a), minor: stale by a factor 3 |
| Th/Sr precision | T:155; C:188 | 1.06e-12 | 5e-12/4.707072615078 = 1.062e-12 | (c) |
| K_q, K_α | T:155, T:169; C:184, C:187 | −1.19e4, −0.82e4, marked superseded | 1.45(K_α − 1) = −1.19e4 | (c) |
| Repeat reaching N5 | T:155 | about 2.4 years | 2√2σ/(N5·K_q) = 2.43 yr | (c) |
| Repeat reaching N5 | P:275 | "about 3 years" | 2.4 yr (3.0 only with 8.4e-17) | **(a)** |
| α floor margin | P:275 | "by a factor of 38 at 10⁻¹⁵" | 47 (38 only with 8.4e-17); test_proofs.py:202 ff. asserts 45–49 | **(a)**; both P:275 numbers also rest on the superseded K_q, K_α, noted at P:264 |
| α floor | T:155 | 2.2e-18 /yr, superseded pair | 2.20e-18 | (c) |
| Trend bounds | T:155 | 2.4e-16 (1.1e-16), 2.3 and about 1.1 times N5 | 2.42e-16 (1.09e-16); 2.33, 1.05 | (c) |
| Trend bounds | P:262 | "2.9 and 1.3 times weaker than N5" | 2.3 and 1.06 (2.9, 1.3 only with 8.4e-17) | **(a)** |
| Fit by eye | T:155 | 3.3e-16, 3.2 times N5 | 3.18 | (c) arithmetic; the fit itself not traced |
| Trend span | T:155 | 7 to 13 months | 7.0 months from 2.4e-16 at 4 months | 7 reproduced; 13 cannot be traced (SIRA) |
| α newer limit | T:155 | 6.8e-19 vs 3.2e-18, "about 5 times" | 4.7 | (c) |
| Window ratio drift | P:346 | 1.4e-13 to 1e-12 /yr | 2.2e-13 to 1.24e-12 (T:161: drift from 0.18 to 1 × N5; × 1.19e4) | **(a)**: top equals 8.4e-17 × 1.19e4 |
| Below Ooi trend bound | P:346 | 3.9 to 27 times | 3.2 to about 17–18 (same 3.9e-12 trend bound) | **(a)**, follows from the line above |
| Months to reach window top | P:346 | 12 to 17 months; 2602.16804 "1.4 to 2.3 times above" | top moved up by 1.24, so these move too | cannot be traced (SIRA); stale basis |
| Sharpest test | T:169 | "The sharpest coming test is the ²²⁹Th nuclear clock" | R440: conditional on K_q, strange term, long-term stability | (b), mild: the sentence gives the K caveat, not the other two |
| Switch-off redshift | T:169 | "only if it switches off by z ≈ 4" | with STO's own B:45–46 rows: z ≈ 0.9 (methanol), 0.14 (Oklo) | (b): true as a necessary condition, weaker than STO's own table allows |

## The two questions on drift and the gap to z = 2

- **"Clocks are strictest on a steady drift":** no such sentence found in theory.md, README.md, plan.md, bridges.md, summary.md. README:106 ("tighter than the best clock comparison") is about the coupling to potential, not the drift.
- **"Nothing bounds between today and z = 2":** not said. T:154 says "Bounds on ln(v/Λ) epoch by epoch" and lists clocks, quasars, CMB, an incomplete list (b), while B:45–46 has the two intermediate points.

## R439's sentences against the text

| R439 quotes | Actual text | Match |
|---|---|---|
| N5 row | "Bounds on ln(v/Λ) epoch by epoch: clocks today < 1.04 × 10⁻¹⁶ per year (from the Yb⁺/Cs frequency ratio at fixed α and Yukawa couplings), quasars (z 2 to 4) < 5.3 × 10⁻⁶, CMB + BAO (z 1100) < 1.9 × 10⁻²." (T:154) | yes, abridged |
| O6 bound | "Non-universal scale breaking today is below 2.5 × 10⁻¹² per unit potential (free fall), 1.04 × 10⁻¹⁶ per year (clocks)." (T:169) | yes |
| Sharpest test | "The sharpest coming test is the ²²⁹Th nuclear clock: its frequency is expected to respond to v/Λ_QCD far more strongly than an atomic clock's, mixed with α; the sign and size of both coefficients are not established (K_q = −1.19 × 10⁴ of Fadeev, Berengut and Flambaum 2021 rests on a K_α since revised)." (T:169) | yes |
| Table row | "²²⁹Th against ⁸⁷Sr (coming) \| the same drift \| time to reach N5 not established: it scales as 1/abs(K_q), and the sign and size of K_q are not established (see N6)" (T:177) | yes |
| README | "which current experiments bound and a ²²⁹Th nuclear clock is expected to test" (README:35) | yes |
| Switch-off | "For a field coupled linearly, a larger shift in the early universe is allowed only if it switches off by z ≈ 4 and its field has a universal coupling tuned to about 3 × 10⁻⁸ (N4)." (T:169) | yes, abridged |

R439's comment on the sharpest-test row ("passes the clocks in about 2 years ... at the stability reported so far") disagrees with R440's table: at 1.1e-13 it is 0.25 years; 2.3 years is at 1e-12. This is an EUREKA error, not an STO one.

## What STO computes (quoted from C)

```python
P_HIGGS_FRACTION = 0.048
CLOCK_E3_CS_DRIFT = (-3.1e-17, 3.4e-17)
KAPPA_Q_CS = 0.002
QUASAR_MU = 5e-6
CMB_ME = (0.0039, 0.0074)

def to_delta(dln_mu):
    return dln_mu / (1 - P_HIGGS_FRACTION)

def drift_bound(n_sigma=2.0):
    value, sigma = CLOCK_E3_CS_DRIFT
    return (abs(value) + n_sigma * sigma) / (1 - P_HIGGS_FRACTION + KAPPA_Q_CS)

def n6_drift_bound(eps, years, n_sigma=2.0, alpha_drift=0.0):
    drift = n_sigma * math.sqrt(2) * eps / years
    return (drift + abs(TH_KALPHA) * alpha_drift) / abs(TH_KQ)

def n6_alpha_floor(n_sigma=2.0):
    a = abs(CLOCK_ALPHA_DRIFT[0]) + n_sigma * CLOCK_ALPHA_DRIFT[1]
    return abs(TH_KALPHA) * a / abs(TH_KQ)
```

Conventions: 2σ is |central| + 2 × error. The two-point thorium formula equals R440's, with K_eff = |K_q| instead of |K_q| + 1 (10⁻⁴ effect).

## Not checked

SIRA notes behind the 13 months, the fit by eye and arXiv:2602.16804. The CMB values, the mass-ratio potential coefficient and the source cited for κ_q(Cs) (C:149 cites Dinh et al.; R436 found the value in Guena et al.). The Nature version of Ooi et al. `docs/material-time`, `theory-space.md` beyond grep hits, figures and built documents. STO's test suite was not run. N7–N12 were not recomputed except as used above. No web search.

## Corrections after review (coordinator, 2026-12-25)

The [review](../R451/review.md) recomputed the table. It holds, with two changes:

1. **`docs/plan.md` line 346, lower end.** 1.4 × 10⁻¹³ does not come from the old clock bound. It is the sudden-switch value (ξ = 1); the free field (ξ = 3/2) gives 2.2 × 10⁻¹³ with either bound. The same holds for 27 against 18. Only the upper end and the 3.9 were stale from the clock bound. Line 11 is stale from a unit correction of N4, not from the clock bound.
2. **The switch-off row is withdrawn.** "Small by z ≈ 4" is the stronger condition; the later methanol and Oklo points do not strengthen it.

The STO branch built from this note was corrected in the same way (commit `302334223a22f8c9f9096bb441add2af68c0b226`).
