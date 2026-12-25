# One question for a particle cosmologist (draft, not sent)

About 10 minutes. Second version, after the [review](../experiments/R432/review.md) of the [first](../experiments/R431/package-draft1.md). Units ħ = c = 1.

## Question

**Can the potential left over by a Z_N symmetry between copies of the Standard Model, by itself, drive a slow change of the Higgs value today? Is this known, or do you see why it fails?** A reference or the reason is enough.

## Model

N copies of the Standard Model, related by an exact Z_N symmetry (Hook, [arXiv:1802.10093](https://arxiv.org/abs/1802.10093)), share one scalar φ. In copy k the Higgs mass term is

    m²_{H,k} = −m_H² + ε² cos(θ + 2πk/N),   θ = φ/f,   f = reduced Planck mass,   m_H = 88 GeV.

We live in copy 0. With one copy, the vacuum energy of φ would need tuning to about 1 part in 10⁴⁹. With N copies all harmonics below N cancel, and what is left is V = A cos Nθ, with A ∝ (ε²/m_H²)^N.

## What we find

For N = 10 and ε² ≈ 9 × 10⁻⁶ m_H², N·A equals the dark energy density. Starting at rest with Nθ between 0.1 and 1.5 from the maximum, θ moves today at 0.08 to 0.5 H₀. The bound from the height of V is 0.92 H₀. A constant dark energy is still needed. Then

- v/Λ_QCD drifts by at most about 7 × 10⁻¹⁷ per year, a little below the present clock limit (1.04 × 10⁻¹⁶, our conversion);
- this value is set by the free-fall limit on the same coupling, which needs sin θ below about 0.55 today;
- the tuning left is in ε²: because A grows as its tenth power, it must be right to some tens of per cent.

## Weak points we know

1. Only our copy may be hot: the others need T′ below about 0.27 T. One inflaton per copy has been proposed (Dvali et al., [arXiv:1911.13281](https://arxiv.org/abs/1911.13281); Brzeminski et al., [arXiv:2012.02787](https://arxiv.org/abs/2012.02787), footnote 2).
2. Any lasting difference between our copy's Higgs mass term and the others must stay below about 2 × 10⁻⁵⁰ of m_H². We do not know a mechanism that guarantees this.
3. Portals between copies and gravity effects that break Z_N were not calculated.
4. The estimates are rough. Two AI workers and a small [program](../experiments/R432/check.py) agree on them; no physicist has checked them.

**Why it matters.** If it works, no second potential that breaks Z_N has to be added by hand. If it fails, a drift of this kind stays put in by hand.

## Background

The question came from work on an unpublished proposal, the Special Theory of Objectivity, whose one new observable is a change of v/Λ_QCD that differs between materials. The model above is not part of it, and an answer would not decide whether the proposal is right. AI workers did the calculation and wrote this page under one person's direction. In a short search we did not find this case in print; the closest is Z_N suppression for fifth forces, [arXiv:1807.11508](https://arxiv.org/abs/1807.11508) (seen as a search summary only).

**Who could answer:** someone who works on naturally light scalars, axion-like fields or quintessence.
