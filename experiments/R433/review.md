# R433 review: the leftover harmonic

2026-12-25. One separate reviewer. Own computation: [review_check.py](review_check.py).

**Verdict: confirmed.** No MUST.

## Holds

- Discrete Fourier projection of the sum over copies of −(1 − δ cos θ_k)² ln(1 − δ cos θ_k), N = 3 to 12, δ = 0.01, 60 digits: the cos Nθ coefficient is +2^(2−N) δ^N/((N−1)(N−2)), with a relative excess of 1.6 × 10⁻⁴ at N = 10 (order δ², as stated).
- The factor N from the copy sum is already inside. V_N = |C m_H⁴| × that coefficient is the total for all copies. N V_N is the largest slope dV/dθ of V_N cos Nθ, so "N V_N = ρ_DE" does not count the copies twice. It is a slope criterion; the height V_N is then ρ_DE/N.
- C = −0.2587, C m_H⁴ = −1.579 × 10⁴³ eV⁴ (top −12, W 6, Z 3, Higgs 1). V = +V_N cos Nθ, minima at Nθ = π.
- δ = 8.94 × 10⁻⁶ at N = 10.
- check.py reruns and passes.

## SHOULD

- Say once that V_N is the amplitude of the whole potential (all copies) and that N V_N is its maximal slope.
- The −20 to −24 % two-loop estimate and the running-top factor were not rechecked. Keep them labelled as estimates.

## Not checked

The two-loop potential; the QCD harmonic beyond its scaling Λ⁴ ∝ (μ²)^(4/9), which is right; literature.
