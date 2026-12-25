# R434: motion of θ with its own energy counted

[Plan](PLAN.md), [check](check.py). Units ħ = c = 1. Reviewed once ([review](review.md), [its check](review_check.py)); corrections are listed at the end and were not read again. No novelty claim. **Some sentences in the body are superseded: see the reader's note at the end.**

## Verdict

- The plan's two fail conditions do not trigger. Ω_DE = 0.7 can be met. Published limits on w do not exclude a drift above 10⁻¹⁷ per year, because 1 + w₀ ≥ 0.0025 is enough.
- **A different limit does.** The Oklo row already in [R309](../R309/NOTES.md)/[R317](../R317/NOTES.md) is |ln(v/Λ) at z = 0.14| < 4×10⁻⁹ (α fixed, u and d quarks only). For a field that has not turned around since, the drift today is then at most about 2.4×10⁻¹⁸ per year. [R426](../R426/NOTES.md) F04 left this row out. Its own case (6×10⁻¹⁷) breaks it about 25 times.
- Ways out found: a finely tuned turn of the field (below), or a strange-quark term that cancels the u, d term. The second was not computed.
- R432's θ′ values survive the self-consistent H.

## Premises

- φ = fθ, f = M (reduced Planck mass), V = Λ₀ + A cos Nθ, N = 10. Flat, Ω_m = 0.3, Ω_DE = 0.7 today (0.685 not run). H₀ = 70 km/s/Mpc = 7.16×10⁻¹¹ per year.
- r = NA/ρ_DE, with ρ_DE the total dark energy today. ψ = Nθ measured from a maximum. ψ_i is the start, at rest at a = 10⁻³. Λ₀ is solved for each case.
- θ′ is dθ/dt in units of H₀.
- Coupling at the free-fall ceiling: δ sin θ = 4.93×10⁻⁶. Then drift x = 1.37×10⁻¹⁶ × θ′ per year.
- δ follows from r: δ = 8.8×10⁻⁶ r^(1/10). So sin θ ≤ 0.71, 0.63, 0.56, 0.50 for r = 0.1, 0.3, 1, 3. The ten vacua give only discrete values of sin θ (plus an offset ψ/N). That a suitable one exists is assumed.

## Results

### Exact relation

The whole dark energy is the field plus Λ₀. So 1 + w₀ = θ̇²M²/ρ_DE, and

    θ′ = √(3 Ω_DE (1 + w₀)) = 1.45 √(1 + w₀)
    x  = 1.99×10⁻¹⁶ √(1 + w₀) per year   (free-fall ceiling)

| 1 + w₀ | 0.0025 | 0.01 | 0.05 | 0.1 | 0.27 |
|---|---|---|---|---|---|
| x per year | 1.0×10⁻¹⁷ | 2.0×10⁻¹⁷ | 4.4×10⁻¹⁷ | 6.3×10⁻¹⁷ | 1.04×10⁻¹⁶ (clock bound) |

Energy ceiling: θ′ ≤ √(12 Ω_DE r/N) = 0.92 √r.

### Analytic forms

Near a maximum (linear, background ΛCDM; my derivation, of the Dutta–Scherrer type):

    ψ(a) = ψ_i sinh(Kτ)/(K sinh τ),   sinh τ = √(Ω_DE/Ω_m) a^(3/2),   K = √(1 + 4Nr/3)
    θ′ = (ψ₀/N) · 1.255 · (K coth Kτ₀ − 1.195),   τ₀ = 1.21

- Matches the integration to 1 % for ψ_i = 10⁻³.
- K = 1.53, 2.24, 3.79, 6.40 and growth ψ₀/ψ_i = 1.3, 2.2, 8.4, 118 for r = 0.1, 0.3, 1, 3. For r ≳ 1 it holds only for very small ψ_i.

Generic slope (Scherrer–Sen thawing form, from memory, checked numerically): 1 + w₀ = 0.153 (r sin ψ)². Good to 3 % for r ≤ 0.01. At ψ = π/2 it is about right at r = 0.1, 30 % high in 1 + w₀ at r = 0.3, and useless at r ≥ 1.

### Integration with the field in H

| r | ψ_i | θ′ | 1 + w₀ | fit (w₀, w_a), 0 < z < 2 | x per year |
|---|---|---|---|---|---|
| 0.1 | 0.1 | 0.007 | 0.00002 | −1.000, 0.000 | 0.09×10⁻¹⁷ |
| 0.1 | 0.5 | 0.032 | 0.0005 | −1.000, −0.001 | 0.44×10⁻¹⁷ |
| 0.1 | 1.0 | 0.052 | 0.0013 | −0.999, −0.002 | 0.71×10⁻¹⁷ |
| 0.1 | 1.5 | 0.056 | 0.0015 | −0.999, −0.002 | 0.77×10⁻¹⁷ |
| 0.3 | 0.1 | 0.029 | 0.0004 | −1.000, −0.001 | 0.40×10⁻¹⁷ |
| 0.3 | 0.5 | 0.124 | 0.007 | −0.994, −0.010 | 1.7×10⁻¹⁷ |
| 0.3 | 1.0 | 0.166 | 0.013 | −0.987, −0.020 | 2.3×10⁻¹⁷ |
| 0.3 | 1.5 | 0.146 | 0.010 | −0.989, −0.016 | 2.0×10⁻¹⁷ |
| 1 | 0.1 | 0.254 | 0.031 | −0.981, −0.04 | 3.5×10⁻¹⁷ |
| 1 | 0.5 | 0.440 | 0.092 | −0.89, −0.18 | 6.0×10⁻¹⁷ |
| 1 | 1.0 | 0.211 | 0.021 | −0.94, −0.05 | 2.9×10⁻¹⁷ |
| 1 | 1.5 | 0.087 | 0.0036 | −0.98, +0.02 | 1.2×10⁻¹⁷ |
| 3 | 0.1 | 0.47 | 0.105 | −0.63, −0.65 | 6.5×10⁻¹⁷ |
| 3 | 0.5 | −0.40 | 0.075 | −0.94, +0.17 | 5.5×10⁻¹⁷ (sign reversed) |
| 3 | 1.0 | −0.21 | 0.020 | −1.01, +0.26 | 2.8×10⁻¹⁷ (sign reversed) |
| 3 | 1.5 | −0.084 | 0.0033 | −1.02, +0.19 | 1.2×10⁻¹⁷ (sign reversed) |

- The fit is a least-squares line in a through w(a), not a fit to distances. Values below −1 are artefacts of the line; the field itself has w ≥ −1.
- Largest θ′ over all starts: 0.056, 0.073, 0.084, 0.17, 0.48, 1.08 for r = 0.1, 0.13, 0.15, 0.3, 1, 3.
- Λ₀/ρ_DE lies between 0.92 and 1.30 in the table. Λ₀ − A stays positive.

### Compared with R432

| ψ_i at r = 1 | 0.1 | 0.5 | 1.0 | 1.5 |
|---|---|---|---|---|
| R432 (fixed background) | 0.255 | 0.435 | 0.202 | 0.084 |
| here | 0.254 | 0.440 | 0.211 | 0.087 |

Confirmed. The range "0.08 to 0.48" is right, but it is not monotonic in ψ_i: 0.48 sits near ψ_i = 0.3. The cap "near 7×10⁻¹⁷" holds for r = 1 only; r = 3 reaches 1.5×10⁻¹⁶, above the clock bound.

### Published limits on w (all from memory, to be checked by R436)

- Constant or thawing w ≥ −1, CMB + BAO + supernovae (Planck 2018 era): 1 + w₀ below about 0.05 to 0.1. That allows x up to 4 to 6×10⁻¹⁷.
- DESI with CMB and supernovae, line fit: w₀ about −0.75 to −0.85, w_a about −0.6 to −0.9. Read as thawing, 1 + w₀ of order 0.1 to 0.2.
- Comparison: the hint is the same size as this potential gives at r ≈ 1 to 3 (w₀ about −0.9). The potential also gives anything smaller. A canonical field cannot cross w = −1, which the line fit suggests.

### History of θ and of v/Λ

u(z) = ln(v/Λ)(z) − today = −(7/9)(δ/2)[cos θ(z) − cos θ₀]. The worse rolling direction is taken. From z = 999 back the field is frozen, so z = 1100 and BBN equal the last column.

| r, ψ_i | Δθ since z = 1 / 2 / 999 | u(0.14) | u(0.89) | u(2) |
|---|---|---|---|---|
| 0.1, 1.5 | 0.024 / 0.028 / 0.030 | 1.3×10⁻⁸ | 4.4×10⁻⁸ | 5.4×10⁻⁸ |
| 0.3, 1.0 | 0.068 / 0.078 / 0.083 | 3.9×10⁻⁸ | 1.3×10⁻⁷ | 1.6×10⁻⁷ |
| 1, 0.5 | 0.19 / 0.21 / 0.22 | 1.2×10⁻⁷ | 4.0×10⁻⁷ | 4.7×10⁻⁷ |
| 3, 0.1 | 0.35 / 0.37 / 0.38 | 2.0×10⁻⁷ | 8.3×10⁻⁷ | 9.1×10⁻⁷ |
| limit | | 4×10⁻⁹ (Oklo) | 4.2×10⁻⁷ (methanol) | 5.3×10⁻⁶ (quasars) |

- Quasars, CMB (1.9×10⁻²) and helium (about 3×10⁻³): met with room.
- Methanol: marginal at r = 1, broken at r = 3, ψ_i = 0.1.
- Oklo: broken by every table case with x ≥ 10⁻¹⁷.
- sin θ does change. Δθ up to 0.2 (r ≤ 1) or 0.4 (r = 3) against θ₀ of order 0.6 is not negligible.
- R426's "any θ" cap (7/9)δ becomes 6.8×10⁻⁶ at δ = 8.8×10⁻⁶, above the quasar limit. It no longer protects by itself; the actual excursion does.
- Turning points: none before today for r ≤ 1. For r = 3 and ψ_i ≥ 0.5 there is one.

### The one way out of Oklo that was found

At r = 3, ψ_i = 0.244 the field turns between z = 0.14 and now, so θ(0.14) = θ(today). Then θ′ = −0.26, x = 3.6×10⁻¹⁷, w₀ = −0.97.

- ψ_i must lie in a window 0.011 wide (about 0.2 % of the circle).
- At full coupling u(0.89) = 6.6×10⁻⁷ breaks methanol. Coupling × 0.6 repairs it and leaves x about 2×10⁻¹⁷.
- Other r were not scanned.

## Tuning

| Quantity | Needed for x from 10⁻¹⁷ to 10⁻¹⁶ (Oklo row ignored) |
|---|---|
| r | at least about 0.13; near 2 or more for 10⁻¹⁶ |
| δ | 7.2×10⁻⁶ (r = 0.13) to 9.8×10⁻⁶ (r = 3). Since r ∝ δ¹⁰, r to a factor 2 means δ to 7 % |
| δ sin θ | at most 4.9×10⁻⁶ (free fall); x scales with it |
| ψ_i for x ≥ 10⁻¹⁷ | share of starts: 0 % (r = 0.1), 68 % (0.3), 50 % (1), 50 % (3) |
| ψ_i for x near 10⁻¹⁶ | small, about 0.1 or less, at r ≈ 3 |

So without Oklo the start needs no fine tuning; δ must be right to some ten per cent. With Oklo (u, d only) the window 10⁻¹⁷ to 10⁻¹⁶ needs the tuned turn.

## Limits

- The Oklo bound depends on a nuclear model. It has no strange-quark term, although m_s also follows v. It has a second, non-zero solution (0.8 to 1.0×10⁻⁸, drift cap about 6×10⁻¹⁸).
- The free-fall ceiling is R432's conversion, not a new fit. Its margin is thin.
- Λ₀ is put in by hand. Starting at rest at a random ψ_i is assumed. Radiation is left out.
- Failed attempt: the first check assumed θ′ rises with ψ_i from 0.08 to 0.48, as R432's wording suggests. The assertion failed; θ′ is not monotonic. R432's own code agrees with the present numbers.

## Not checked

- No literature search. All published w limits and the Scherrer–Sen form are from memory.
- No fit to distance, supernova or growth data.
- Field perturbations, inflationary spread of ψ_i, mechanisms for the premises.
- Strange-quark cancellation in Oklo. Ω_DE = 0.685. N other than 10.
- The R309/R317 rows were read in the repository notes, not in the papers.

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) reproduced the table, the exact relation and the drift coefficient with its own integration. Accepted changes to the text above:

1. **Methanol and the tuned turn.** "Breaks the methanol limit at full coupling" holds for one sign of sin θ today only. For the other sign the shift at z = 0.89 is 4.0×10⁻⁷, inside 4.2×10⁻⁷, so the coupling need not be reduced. Tuned turns exist at other r as well (r = 2, 3, 4, 6, 10), each in a narrow window of the starting phase; they allow up to about 8×10⁻¹⁷ per year.
2. **Strange quark.** In this model m_s follows v like m_u and m_d. Its effect on the Oklo resonance is a fixed nuclear number that nobody has computed reliably. It can weaken the Oklo limit or strengthen it (one model in [R309](../R309/NOTES.md): about 30 times stronger). Read "way out" as "unknown, either way".
3. **The Oklo cap is a range.** Over the cases without a turn it is 2.4 to 4.0×10⁻¹⁸ per year, and up to about 1.0×10⁻¹⁷ on the second Oklo solution.
4. **The drift column is a ceiling.** The ten vacua allow only discrete sin θ. The best allowed values are about 0.6 of the column (for example 3.7×10⁻¹⁷ instead of 6.0×10⁻¹⁷ at r = 1, ψ_i = 0.5).
5. **Proton strange share.** With fp = 0.09 to 0.11 the methanol limit is 4.5×10⁻⁷ and the clock limit 1.10×10⁻¹⁶.
6. **Dark energy hint.** The cases r ≈ 1 to 3 that give 1 + w₀ near 0.1 break the u, d Oklo limit unless the turn is tuned.

## Reader's note from the ledger (coordinator, 2026-12-25)

Three body values are superseded. (1) The free-fall limit 4.93 × 10⁻⁶ and the coefficient 1.99 × 10⁻¹⁶ use the Earth's charge without nuclear binding (0.048); with 0.081 ([R448](../R448/NOTES.md), correction 1) they are 4.70 × 10⁻⁶ and 1.91 × 10⁻¹⁶. (2) "1 + w₀ ≥ 0.0025 is enough" for a drift above 10⁻¹⁷ per year is wrong: it needs about 0.007, and such a drift is above the cap for a field that has not turned ([R442](../R442/review.md)). (3) δ(r) = 8.8 × 10⁻⁶ r^(1/10) used a rounded slope; [R433](../R433/NOTES.md) gives 8.94 × 10⁻⁶ (2 %). The methanol limit used here, 4.2 × 10⁻⁷, is the paper's robust 2σ result; the 1.1 × 10⁻⁷ quoted in [R436](../R436/NOTES.md) is the same paper's statistical 2σ figure from another line pair, which the paper itself says is likely limited by systematics (abstract of arXiv:1412.7757 read again on 2026-12-25). See [the ledger](../R453/NOTES.md) for the values in force.
