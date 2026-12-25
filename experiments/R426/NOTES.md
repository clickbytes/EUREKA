# R426: does populating only our copy spoil the Z_N protection?

[Plan](PLAN.md), [check](check.py). Natural units. No simulation. Reviewed once ([review](review.md)); corrected; the corrected text was not read again. No novelty claim.

**Verdict: no obstacle found in what was checked.** One populated copy does not rule out a drift of v/Λ_QCD near 10⁻¹⁶ per year. It does not show that such a model exists: the drift comes from a slow potential put in by hand, and "only our copy is heated" is assumed. The limits from the past are met if the field range is at most about the Planck scale and the field is not close to a turning point of the cosine today.

## Premises

- N copies of the Standard Model with equal couplings. m_{H,k}²(φ) = −m_H² + ε² cos(θ + 2πk/N), θ = φ/f. m_H² = m_h²/2, m_h = 125 GeV.
- f = reduced Planck mass 2.4 × 10²⁷ eV. A = ε²/f = 10⁻¹¹ eV (at sin θ ≈ 1). So ε ≈ 156 MeV and δ = ε²/m_H² = 3.1 × 10⁻⁶.
- An extra slow potential breaks Z_N and gives θ' = H₀ √(3Ω(1+w)) today, Ω = 0.7, H₀ = 70 km/s/Mpc.
- Only copy 0 holds radiation and matter. φ has no other coupling (none to dark matter).
- Yukawas, gauge couplings at a high scale and M_Pl are fixed.

## F01 · Vacuum potential

- Tree level: −μ_k⁴/4λ is a polynomial with cos and cos² only. The sum over copies is **exactly** independent of θ for N ≥ 3.
- One loop: C μ⁴ ln μ², with C = Σ n m⁴/64π² per m_H⁴, |C m_H⁴| = 1.6 × 10⁴³ eV⁴. Only harmonics that are multiples of N survive. The first is V_N = −C m_H⁴ δ^N 2^(2−N) cos(Nθ) / ((N−1)(N−2)).
- Force compared with the dark energy slope, N V_N/ρ_DE (ρ_DE = 2.8 × 10⁻¹¹ eV⁴): N = 9 gives 20, N = 10 gives 3 × 10⁻⁵. **N ≥ 10.** With δ ten times smaller or larger: 8 or 12.
- QCD vacuum energy cancels in the same way and is far smaller.
- This needs ε² ≪ m_H². Hook's Higgs example uses ε² > m_H² with N = 3 or 4, which is a different regime.

## F02 · Matter today

Force from copy 0: dρ_b/dθ = K (δ/2) sin θ ρ_b. K = d ln m_N / d ln v = 2/9 + (7/9)(0.048) = 0.26 (heavy-quark thresholds included, not only the light-quark share). With the strange quark K is 0.29 to 0.33. Electrons add under 0.3 % of this.

| Effect | Size |
|---|---|
| matter force / dark energy slope ρ_DE/f | 3 × 10⁻⁸ |
| matter force / (f² H₀²) | 6 × 10⁻⁸ |
| matter force / Hubble friction 3Hφ̇ (1+w = 0.25) | 3 × 10⁻⁸ |
| drift x = d ln(v/Λ)/dt = (7/9)(δ/2) sin θ θ', 1+w = 1 / 0.25 / 0.1 | 1.3 × 10⁻¹⁶ / 6 × 10⁻¹⁷ / 4 × 10⁻¹⁷ per year |

- Matter does **not** drive the drift. The slow potential must.
- No screening: the field's range inside Earth, Sun or a neutron star is far larger than the body (mass × radius < 10⁻³).
- Free fall: |d| = √2 A M_Pl/m_h² = 2.2 × 10⁻⁶, below the 3.5 × 10⁻⁶ that [R348](../R348/NOTES.md) converts from STO N2. The margin is only 1.4 to 1.6, smaller than the uncertainty of the nuclear composition effects, so this is marginal and not settled. This is the ordinary fifth force of the portal, present with or without copies.

## F03 · Early universe

For copy 0 the force is (dμ²/dθ)(v²/2 − ⟨H†H⟩₀): the other copies sit in their vacuum, ours does not. In the radiation era θ_NN + θ_N = s (N = ln a, s = force/(f²H²)), so the total shift is at most ∫|s| dN.

| Epoch | s | Shift of θ |
|---|---|---|
| T ≫ 160 GeV, thermal T²/6 | 10⁻⁸ at 160 GeV, falls as T⁻² | with the next row, 4 × 10⁻⁷ |
| electroweak: missing vacuum energy −μ⁴/4λ of copy 0 | 10⁻⁷ at 160 GeV; cancels the thermal term at 430 GeV | (above) |
| QCD: copy 0 lacks its QCD vacuum energy above 170 MeV | 2 × 10⁻⁶ | 5 × 10⁻⁷ |
| matter era, baryons | 2 × 10⁻⁷ per e-fold | 2 × 10⁻⁶ |

All together θ moves by less than 3 × 10⁻⁶, so v/Λ moves by about 3 × 10⁻¹² from these forces. The starting value of θ is free. An initial velocity dies by Hubble friction. Today's drift needs sin θ not small.

**Dark copies must stay cold.** As hot as ours, nine of them would give ΔN_eff ≈ 55 at nucleosynthesis. To keep ΔN_eff below about 0.3 they need T' below about 0.27 T. This is needed for any N-copy model. Hook reheats mainly the sector with the lightest Higgs; here the copies differ by only about 10⁻⁶, so that mechanism does not obviously carry over.

## F04 · Limits on the history of v/Λ

v depends on θ only through cos θ. After the electroweak transition, and for δ = 3.1 × 10⁻⁶ (sin θ₀ ≈ 1, f = M_Pl), v/Λ differs from today by at most (7/9)δ = **2.4 × 10⁻⁶** for any θ. This is not true for every model with the same drift. For a present drift x

    cap = 2x f / (|sin θ₀| φ̇₀) = 3.9 × 10⁻⁶ (f/M_Pl) / |sin θ₀|     for x = 10⁻¹⁶ per year, 1+w = 0.25.

So "a few 10⁻⁶" needs f no larger than about M_Pl and sin θ₀ of order one. With sin θ₀ = 0.01 a past change of θ by 0.5 gives 1.4 × 10⁻⁵, above the quasar limit.

| Limit (STO N5, R315) | Allowed | Model at most |
|---|---|---|
| quasars, z = 2 to 4 | 5.3 × 10⁻⁶ | 2.4 × 10⁻⁶ |
| CMB + BAO | 1.9 × 10⁻² | 2.4 × 10⁻⁶ |
| helium | about 3 × 10⁻³ | 2.4 × 10⁻⁶ |
| clocks, per year | 1.04 × 10⁻¹⁶ | 6 × 10⁻¹⁷ (1+w = 0.25); 1+w = 1 would give 1.3 × 10⁻¹⁶ and is excluded |

At the free-fall limit (A = 1.6 × 10⁻¹¹ eV) the cap is 3.9 × 10⁻⁶, still inside. Under the same two conditions the estimates in F03 cannot change this table. N7 (a free field) does not apply: its bound comes from the motion of a free massive field, this one from the bounded cosine. Both give about drift/H₀, hence the similar size.

## F05 · Literature

Two web searches and five page fetches. Nothing found that states this case (slow dark-energy drift of v with Z_N copies). Short search.

- Hook, [arXiv:1802.10093](https://arxiv.org/abs/1802.10093): read through a page summary of the html, not line by line. Cancellation, Higgs example, reheating.
- Brzeminski et al., [arXiv:2012.02787](https://arxiv.org/abs/2012.02787): page summary of the first 100 000 characters. Their copies differ in heavy fermion masses, not Higgs masses; they heat only our copy and compute the thermal potential.
- Di Luzio et al., [arXiv:2102.00012](https://arxiv.org/abs/2102.00012): abstract only (summary). A finite-density background breaks Z_N and gives bounds, for the axion. **The idea of this check is therefore known.**
- [arXiv:2102.01082](https://arxiv.org/abs/2102.01082) and [arXiv:2302.03056](https://arxiv.org/abs/2302.03056): abstracts only.

## Limits

- Weakest step: the premises, not the arithmetic. "Only copy 0 is reheated" and the slow Z_N-breaking potential are assumed and no mechanism was built or checked.
- F03 uses free-particle and order-of-magnitude expressions near the transitions; T_c, g* and the QCD scale are rounded inputs.
- Not checked: operators from gravity that break Z_N, direct Higgs portals between copies, the cosmological constant, inflationary fluctuations of θ, relics in the dark copies.
- The free-fall bound is a conversion from STO N2, not a new fit.
- Added by R432 (confirmed by the coordinator's [check](../R432/check.py)): the slow Z_N-breaking potential may not be needed. With δ about 9 × 10⁻⁶ and N = 10 the leftover harmonic alone can move θ at up to about 0.5 H₀.
