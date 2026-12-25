# R433: the leftover harmonic, derived again

[Plan](PLAN.md), [check](check.py). Natural units. No simulation. Not blind: R426 and R432 were read first; the derivation does not use R426's formula. Reviewed once ([review](review.md)); no change required. No novelty claim.

## Verdict

R426's V_N is **confirmed** in sign, power of δ, coefficient and normalisation, for N = 3 to 12. The plan's fail condition is not met.

    V_N(θ) = −C m_H⁴ δ^N 2^(2−N) cos Nθ / ((N−1)(N−2)),   summed over all N copies,
    C m_H⁴ = Σ n m⁴/(64π²) = −1.58 × 10⁴³ eV⁴ (negative: the top dominates).

So V_N = **+**1.58 × 10⁴³ eV⁴ × δ^N 2^(2−N) cos Nθ/((N−1)(N−2)). The minima are at Nθ = π (mod 2π).

One wording point. R432 writes "C m_H⁴ = 1.6×10⁴³" next to the formula with a leading minus. That is the absolute value. Read literally, the sign would be wrong.

## Premises

- N exact copies, one scalar, m²_{H,k} = −μ_k², μ_k² = m_H²(1 − δ cos θ_k), θ_k = θ + 2πk/N.
- φ couples only through this term. No portals. All copies in the same vacuum state, empty, zero temperature.
- m_h = 125, m_t = 172.7, m_W = 80.4, m_Z = 91.2 GeV.

## Derivation

1. Tree: V = −μ²v²/2 + λv⁴/4 gives v² = μ²/λ, V = −μ⁴/4λ and m_h² = 2μ².
2. One loop at this minimum: V₁ = Σ n m⁴ (ln m²/Q² − c)/(64π²). Every m² = a μ². So V₁ = C μ⁴ ln(μ²/Q²) + constant × μ⁴.
3. With y = δ cos x, tree term, Q, c and counterterms up to μ⁴ are polynomials of degree 2 in y. They have no harmonic above 2. What is left is C m_H⁴ (1−y)² ln(1−y).
4. (1−y)² ln(1−y) = (terms up to y²) − Σ_{n≥3} 2 yⁿ/(n(n−1)(n−2)).
5. The first power that contains cos Nx is y^N, with coefficient 2^(1−N) δ^N.
6. The sum over k of cos m(x + 2πk/N) is N cos mx if N divides m, and zero otherwise.
7. Multiply: N × (−2/(N(N−1)(N−2))) × 2^(1−N) = −2^(2−N)/((N−1)(N−2)).

Independent check. With r = (1−√(1−δ²))/δ one has 1 − δ cos x = (1 − 2r cos x + r²)/(1+r²). This gives the coefficient to all orders in δ (in check.py). It agrees with direct quadrature at δ = 0.3 and with the leading term at small δ.

So the harmonic does not depend on Q or on polynomial counterterms for N ≥ 3. The next correction to the same harmonic is of relative order δ².

**Higgs and Goldstones.** Away from the minimum m_h² = 3λv² − μ² and m_G² = λv² − μ² are not proportional to v². At the tree minimum they are 2μ² and 0, so the structure is unchanged. The one-loop Goldstone term is zero there. The difference from minimising tree plus one loop together is of two-loop order.

## Numbers

C by particle, n m⁴ in GeV⁴:

| Particle | n | n m⁴ |
|---|---|---|
| top | −12 | −1.07 × 10¹⁰ |
| W | +6 | +2.5 × 10⁸ |
| Z | +3 | +2.1 × 10⁸ |
| Higgs | +1 | +2.4 × 10⁸ |
| Goldstones | 3 | 0 |
| b, c, τ and lighter | | below 10⁻⁶ of the total |

C = −0.259, C m_H⁴ = −1.58 × 10⁴³ eV⁴.

Uncertainty of C (estimates, not a bound):

| Effect | Factor on |C| |
|---|---|
| running top mass 162.5 GeV instead of 172.7 | 0.77 |
| leading-log two-loop term at Q = m_t, N = 9 to 12 | 0.80 to 0.76 |

Take |C| as uncertain by about a factor 1.5, and probably lower than the value used. This matters little for δ (about 4 % at N = 10). It matters linearly for V_N at fixed δ. δ matters much more: a 7 % change of δ changes V₁₀ by a factor 2.

δ for N·|V_N| = ρ_DE = 2.8 × 10⁻¹¹ eV⁴:

| N | δ | if |C| doubles | if |C| halves |
|---|---|---|---|
| 9 | 2.24 × 10⁻⁶ | × 0.926 | × 1.080 |
| 10 | 8.94 × 10⁻⁶ | × 0.933 | × 1.072 |
| 11 | 2.77 × 10⁻⁵ | × 0.939 | × 1.065 |
| 12 | 7.11 × 10⁻⁵ | × 0.944 | × 1.059 |

At R426's δ = 3.12 × 10⁻⁶: 9V₉/ρ_DE = 19.6 and 10V₁₀/ρ_DE = 2.6 × 10⁻⁵. This agrees with R426 ("20", "3 × 10⁻⁵").

## Limits

**Next harmonic.** V_2N/V_N = δ^N 2^(−N) (N−1)(N−2) / (2 (2N−1)(2N−2)). At the δ values above this is about 3 × 10⁻⁵⁵.

**Higher loops.** V has the form μ⁴ × (polynomial in ln μ²/Q²) times couplings. The δ^N power and 2^(2−N) stay. The coefficient gets relative corrections of order coupling/16π² × (logarithm + ln N). The leading-log term, with a₂ = (1/4) d a₁/d ln Q, top-dominated one-loop running and rounded couplings, is −20 to −24 %. Non-logarithmic two-loop terms were not computed.

**Regime.** δ < 1 (all copies broken; the series converges). Perturbative couplings. N ≥ 3. Vacuum only: an occupied or hot copy breaks the cancellation (R426 F02, F03).

**No lower harmonic.** If Z_N is exact, V(θ + 2π/N) = V(θ) for the full potential. So only multiples of N can appear, from any order and also non-perturbatively. This covers QCD, symmetric dimension-six operators and symmetric portals. They can only change the coefficient of cos Nθ.

- QCD: Λ⁴ ∝ (μ²)^(4/9) through the heavy thresholds. With Λ = 0.3 GeV its N-th harmonic is about 2 × 10⁻⁹ of the electroweak one. Quark-mass times condensate terms are smaller still (estimate, not computed).
- (H†H)³/Λ² inside a copy: it adds powers of μ² to the tree energy. A term μ^{2k} reaches cos Nθ only for k ≥ N, or through δ^N from products; either way extra powers of m_H²/Λ² come in (estimate).
- A lower harmonic needs broken Z_N: unequal couplings or θ_QCD, different vacua or populations in the copies, or an operator in φ that does not respect the shift.

## Failed attempts

The first run of check.py stopped on the V_2N/V_N assertion: the series was cut at order 14, below 2N. The order was raised to 24. No result changed.

## Not checked

- Full two-loop potential, and running of couplings other than in the leading-log estimate.
- Size of the coefficient shift from portals or higher-dimension operators.
- Whether the premises can be realised; cosmology and the R432 integration.
- Literature. No web search.

## After review (coordinator, 2026-12-25)

The [review](review.md) confirmed coefficient, sign and C with [its own computation](review_check.py). No change was required. To be read once: V_N is the total over all copies, and N·V_N is its largest slope in θ.
