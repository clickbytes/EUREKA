# One question for a particle cosmologist (draft, not sent)

About 10 minutes. Fourth version (2026-12-25, after [R437](../experiments/R437/NOTES.md) and its hostile reading [R442](../experiments/R442/review.md)); the second came after the [review](../experiments/R432/review.md) of the [first](../experiments/R431/package-draft1.md). Units ħ = c = 1.

## Question

**Can the potential left over by a Z_N symmetry between copies of the Standard Model, by itself, drive a slow change of the Higgs value today? Is this known, or do you see why it fails?** A reference or the reason is enough.

## Model

N copies of the Standard Model, related by an exact Z_N symmetry (Hook, [arXiv:1802.10093](https://arxiv.org/abs/1802.10093)), share one scalar φ. In copy k the Higgs mass term is

    m²_{H,k} = −m_H² + ε² cos(θ + 2πk/N),   θ = φ/f,   f = reduced Planck mass,   m_H = 88 GeV.

We live in copy 0. With one copy, the vacuum energy of φ would need tuning to about 1 part in 10⁴⁹. With N copies all harmonics below N cancel, and what is left is V = A cos Nθ, with A ∝ (ε²/m_H²)^N.

## What we find

For N = 10 and ε² ≈ 9 × 10⁻⁶ m_H², N·A equals the dark energy density. Starting at rest with Nθ between 0.1 and 1.5 from the maximum, θ moves today at 0.08 to 0.5 H₀. The bound from the height of V is 0.92 H₀. A constant dark energy is still needed. Then

- without a turn of the field, v/Λ_QCD drifts by at most about 2 to 4 × 10⁻¹⁸ per year. The limit comes from the Oklo reactor (|Δ ln(v/Λ_QCD)| < 4 × 10⁻⁹ over 1.8 billion years, u and d quarks only), which our first version left out. The present clock limit is 1.04 × 10⁻¹⁶;
- with this ε² nothing turns. A larger ε² (N·A up to ten times the dark energy) with a starting Nθ tuned inside a window about 0.002 to 0.014 wide lets the field turn; then about 1 to 8 × 10⁻¹⁷ is possible (1 at twice the dark energy, 3 to 8 at five to ten times). The largest case has w₀ near −0.75 and was not compared with data;
- the coupling is at the free-fall limit; the drift is at most 1.9 × 10⁻¹⁶ √(1 + w₀) per year (the known relation of free fall with the field's velocity, as in Dent, Stern and Wetterich 2008; Earth's charge with nuclear binding). Without a turn Oklo stops it well before any value of 1 + w₀ that data could see;
- the tuning left is in ε²: because A grows as its tenth power, it must be right to about 10 per cent;
- it would not explain the size of dark energy: the constant part and ε² are still chosen by hand. It would only supply the slow motion.

## Weak points we know

1. Gravity. Even a gauged Z_N allows the model's own coupling with a Planck-size coefficient; the model needs 10⁻³⁸ of that (e^(−S), S ≈ 87). A direct cos Nθ term must stay below e^(−277). We know no argument that secures either, and the usual estimates of gravity effects point against it.
2. Only our copy may be hot: the others need T′ below about 0.27 T. One inflaton per copy has been proposed (Dvali et al., [arXiv:1911.13281](https://arxiv.org/abs/1911.13281); Brzeminski et al., [arXiv:2012.02787](https://arxiv.org/abs/2012.02787), footnote 2). With an exact Z_N the copies' parameters are equal by symmetry, so this is a choice of state, not a tuning.
3. The strange quark's effect on the Oklo resonance is unknown in sign and size; with it the limit lies somewhere between 10⁻¹⁰ and 10⁻⁸ ([R438](../experiments/R438/NOTES.md)).
4. Delaunay and Greljo ([arXiv:2607.06774](https://arxiv.org/abs/2607.06774), section I, dark QCD copies) remark that in their setting (field first held by dark matter) a bare cos Nθ looks like a constant. Our case differs: here it looks almost constant because Oklo forbids faster motion.
5. The estimates were made and cross-checked by AI workers ([joint note](../experiments/R437/NOTES.md)); no physicist has checked them.

**Why it matters.** If it works, no second potential that breaks Z_N has to be added by hand. If it fails, a drift of this kind stays put in by hand.

## Background

The question came from work on an unpublished proposal, the Special Theory of Objectivity, whose one new observable is a change of v/Λ_QCD that differs between materials. The model above is not part of it, and an answer would not decide whether the proposal is right. AI workers did the calculation and wrote this page under one person's direction. In a short search we did not find this case in print. Closest: Z_N suppression for fifth forces with Standard Model copies, [arXiv:1807.11508](https://arxiv.org/abs/1807.11508) eqs. (3.13) to (3.15), and quintessence coupled to the Higgs, [arXiv:1810.02095](https://arxiv.org/abs/1810.02095). Both read in part.

**Who could answer:** someone who works on naturally light scalars, axion-like fields or quintessence.
