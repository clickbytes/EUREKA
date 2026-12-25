# R350 · review 1 (C5 only)

2026-12-25. STO at `27f8d868`, read only. Scope: C5, that is `NOTES.md` F01 and `c5.patch`. I derived the values before opening `NOTES.md`, `c5.patch`, R298 and R316. I was not fully blind: the task brief states the suspected factor, and the grep over STO showed `trace_coupling.py`, which states the conversion.

## Derivation

Premises: canonical field chi with L = (d chi)^2/2; M^2 = 1/(8 pi G); DD's field phi = kappa chi with kappa^2 = 4 pi G (DD eqs. 3 to 6, opened: arXiv:1007.2792, SHA256 `4159cd5c...`, the file named in `trace_coupling.py`). So phi = chi/(sqrt2 M), and a coupling per DD unit is sqrt2 times a coupling per M: d_q = sqrt2 d.

N2 gives D = d_g* d_q = |d ln(v/Lambda)/dU| < 2.47e-12, with DD's d's (eq. 112). D is a physical rate and does not depend on the unit. In per-M couplings D = 2 g d.

**N10.** STO's energy formula has ln(v/Lambda) = d chi/M, rho = m^2 chi^2/2 and rho_tot = 3 H^2 M^2. So f = (m/H)^2 Delta^2/(6 d^2 0.64) and d > 0.0262. In DD's field the same physics reads chi^2 = 2 M^2 Delta^2/d_q^2, f = (m/H)^2 Delta^2/(3 d_q^2 0.64) and d_q > 0.0370 = sqrt2 x 0.0262. The two agree.

The cancellation |d_g*/(0.093 d_q)| is a ratio of two couplings, so it does not depend on the unit. It equals D/(0.093 d_q^2) with DD's d_q, so **1.94e-8**. In per-M couplings it equals D/(2 x 0.093 d^2), the same. STO puts the per-M d into D/(0.093 d^2) and gets 3.9e-8.

**N10 is internally inconsistent by a factor 2 (the coupling squared), whatever was meant by "one unit" in N4.** It has one consistent cancellation, about 2e-8. d > 0.026 is right per reduced Planck mass (0.037 in DD's unit).

**N4** (Delta = 0.02). Two consistent readings:

| Excursion meant | d_q (DD) | \|d_g*\| (DD) | \|d_g*\| per M | cancellation |
|---|---|---|---|---|
| chi = M (the words in STO) | 0.0283 | 8.7e-11 | 6.2e-11 | 3.3e-8 |
| phi = 1, chi = sqrt2 M (the printed numbers) | 0.02 | 1.23e-10 | 8.7e-11 | 6.6e-8 |

For an excursion of 0.1 M: 8.7e-12 and 3.3e-10.

## Findings on F01 and `c5.patch`

**OK.** The F01 verdict: N10's number is wrong, and N4 alone is not settled by the record. The values 8.7e-11, 3.3e-8, 3.3e-10 and 2e-8 are right. d > 0.026 stays. The code line `d_q = math.sqrt(2) * delta / delta_phi` is right, and `n10_min_coupling` needs no change. The test bound 1.7e-8 to 2.2e-8 contains 1.94e-8. The history is confirmed: N4's words and number entered in `10a3c135f6` (the file was then `BRIDGES.md`). R316 F03 agrees with every value here.

**ERROR 1. One user of N4 is not changed.** `docs/bridges.md`, "What bridge 2 decides" (line 50 after all patches), still says 10^-7, while `theory.md` now says 3 x 10^-8.
- Old: "a universal coupling tuned to zero to about one part in 10⁷ or better (N4)"
- New: "a universal coupling tuned to zero to about 3 parts in 10⁸ or better (N4)"

**ERROR 2. The patched docstring keeps the old formula.** `proofs/core_numbers.py`, N4. With d_q = sqrt2 Delta/Delta_phi the next line is false by sqrt2. `chi` is also not defined.
- Old: "moved by Delta_phi (in units of the reduced Planck mass M), then, DD's field being\n    phi_DD = chi / (sqrt2 M), d_q = sqrt2 Delta/Delta_phi\n    and N2 requires |d_g*| < bound * Delta_phi / Delta."
- New: "moved by Delta_phi (in units of the reduced Planck mass M), then, DD's field being\n    phi_DD = chi / (sqrt2 M) with chi the canonical field, d_q = sqrt2 Delta/Delta_phi\n    and N2 requires |d_g*| < bound * Delta_phi / (sqrt2 Delta)."

**GAP 3. The theory's table does not say which unit d and d_g* are in.** The number 8.7e-11 is for DD's d_g*; per reduced Planck mass it would be 6.2e-11.
- `theory.md` N4, old: "needs its universal coupling below 8.7 × 10⁻¹¹"; new: "needs its universal coupling (Damour and Donoghue's d_g*) below 8.7 × 10⁻¹¹".
- `theory.md` N10, old: "the field's coupling d > 0.026 (m/H_rec)."; new: "the field's coupling per reduced Planck mass d > 0.026 (m/H_rec) (0.037 in Damour and Donoghue's unit)."

**WORDING 4.** `NOTES.md` F01, "Every script that names a unit says reduced Planck mass" contradicts its own table, where `trace_coupling.py` says "NOT the reduced Planck mass". New: "The N4, N10, N11 and N12 scripts that name a unit say reduced Planck mass; only `trace_coupling.py` uses DD's unit, and it says so."

**WORDING 5 (optional).** `docs/plan.md:11` still says "tuned to ~10⁻⁷". It is a row of the work log, so keeping it is defensible. F01 should say it was left on purpose.

The "not chosen" alternative (keep 1.2e-10 and 7e-8, change the words) is consistent for N4. It still needs N10 at 2e-8, as F01 says.

## R298 and R316

R298 F01 (heavy-quark thresholds, d ln Lambda_3 = (2/9) d ln v) does not enter this factor. N4 and N10 take d_q as the coupling of the ratio v/Lambda itself. It would matter for what "universal coupling" means in a model with fixed high-scale couplings, which C5 does not decide. I read only R298 F01 and did not check it. R316 F03 matches. R316 also notes that N10 does not depend on the choice for N4.

## Checks run

Scratch copy of the pin; `common`, `local`, `c5`, `choices` applied cleanly in that order. `n4_tuning` returns 8.72e-11 and 3.32e-8, and 1.94e-8 at the N10 edge. `test_tuning_price`, `test_decay_products_set_a_minimum_coupling` and `test_prose_numbers_match_the_proofs`: 3 passed. I did not run the full test set or `check.py`, and did not search `docs/material-time`, `archive` or figures' image files for N4 numbers.

## Verdict

- F01: **holds** (one wording fix).
- `c5.patch`: **changed numbers right, patch incomplete.** Apply fixes 1 and 2; 3 is recommended.
- N10 inconsistent by a factor 2: **yes**, on STO's own energy formula and DD's definition.
