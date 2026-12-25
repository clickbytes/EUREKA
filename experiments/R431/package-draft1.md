# Package for an outside physicist (draft, not sent)

About 10 minutes: one page of background, two questions.

## (a) The theory on one page

**Status.** The Special Theory of Objectivity (STO) is an unpublished proposal, not peer reviewed. It arranges known physics.

**What it assumes.**

1. A statement is objective when it is unchanged under five redescriptions: coordinates, units, reference clock, labelling of a history, renormalisation scale. That the list is complete is not proved.
2. A selection rule: the only fixed, non-dynamical structure allowed is the causal one (light cones). STO applies this to two ratios: the Higgs value v and the strong-interaction scale Λ, each over the Planck mass, should be able to vary.
3. Its testable model takes each particle or body mass as m = pΛ + qv, with p and q constant and the other couplings fixed. Then only v/Λ can make different kinds of matter keep different time or fall differently.
4. An optional hypothesis fixes the cosmological constant by an average over the whole history. For a uniform universe that expands and later recollapses, this needs closed space.

**Known already.** Objectivity as invariance: Weyl, Nozick. Ban on fixed structures: Anderson, Friedman. Mass scales as fields: Wetterich. The two-origin mass model is a case of Damour and Donoghue's framework. The average over history is Kaloper and Padilla's "vacuum energy sequestering"; closed solutions were studied by Avelino. The trace relation STO uses for time is textbook physics. Our literature search was limited.

**What it does not do.** We found no prediction that Damour–Donoghue plus sequestering does not already allow. STO gives no size for any drift (zero is allowed) and no law for it. No novelty is claimed.

**How AI was used.** AI workers checked STO, wrote corrections to it, and drafted this package and the questions, under one person's direction. Some AI results were reviewed by other AI workers. No outside physicist has checked them. Expect errors.

## (b) Two questions

STO's one new observable is a drift of v/Λ. The questions ask whether a simple model can give one naturally. The model is **not part of STO**.

**Model (units ħ = c = 1).** N ≈ 10 copies of the Standard Model, related by an exact Z_N symmetry (Hook, arXiv:1802.10093), share one scalar φ. In copy k the Higgs mass term is

  m²_{H,k} = −m_H² + ε² cos(φ/f + 2πk/N), k = 0 … N−1,

with f the reduced Planck mass, m_H = m_h/√2 ≈ 88 GeV and ε² ≈ 3×10⁻⁶ m_H². We are copy 0. The sum over copies cancels the φ-dependence of the vacuum energy except for terms of order (ε²/m_H²)^N. If θ = φ/f changes today at a rate of order the expansion rate H₀, then v/Λ drifts by a few times 10⁻¹⁷ to 10⁻¹⁶ per year, near the atomic-clock limit. We make two assumptions by hand.

### Question 1. Only our copy is hot

The nine other copies must have T′ < about 0.27 T, or they add too much dark radiation (ΔN_eff > 0.3). Their Higgs masses differ from ours by only parts in 10⁶, so reheating that prefers the lightest Higgs does not obviously work. We know the proposed answer: one inflaton per copy, with the copy whose inflaton finishes last being ours (Dvali et al., arXiv:1911.13281; Di Luzio et al., arXiv:2102.01082, which does not commit to a mechanism). For two copies there is a worked model checked against Planck data (Cline and Roux, arXiv:2107.04045).

**Do you know an obstacle to doing this with about 10 copies and T′ < 0.27 T? (yes/no, and a reference if there is one)**

*Why it matters:* if yes, this route to the model fails or needs a new ingredient; if no, the first assumption is ordinary inflation model building and not a special weakness.

### Question 2. Where does the slow slope come from?

The Z_N-symmetric potential left over has period 2πf/N. Our estimate: if we tune it to the size needed, its curvature is about 20 H₀², so φ rolls too fast unless placed very precisely. So we add by hand a second potential U(φ/f), of the size of the dark-energy density, that breaks Z_N. In effective field theory this small breaking seems stable under loops. We do not know whether it has an acceptable high-energy origin, especially if gravity allows only gauged discrete symmetries.

**Do you know a construction that keeps the Z_N cancellation in the Higgs sectors and also gives such a slow slope with f near the Planck scale? (yes and a reference, or no)**

*Why it matters:* if yes, the second assumption can be replaced by a known mechanism; if no, the drift stays something put in by hand, and we will say so.

## (c) Who could answer

- **Question 1:** early-universe cosmology: reheating, mirror or N-sector models, dark radiation bounds.
- **Question 2:** particle model building for light scalars: axion-like fields, discrete symmetries, dark energy; ideally with a view on quantum-gravity limits on them.
