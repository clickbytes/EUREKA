# R441: where could a coupling of 10⁻³⁸ come from?

[Plan](PLAN.md), [check](check.py). 2026-12-25. Natural units. Order-of-magnitude estimates. No simulation, no novelty claim, reviewed once ([R445](../R445/review.md)); see the end. M = f = 2.4 × 10¹⁸ GeV, N = 10, ε = 264 MeV, ρ_DE = 2.8 × 10⁻¹¹ eV⁴.

## Verdict

**The plan's test does not fail, but only on our own estimates.** The direct potential can be far below ρ_DE: with a small perturbative spurion, or with a per-copy confining sector with **one** light flavour. **No construction read here does this in print** for N copies, a Higgs coupling and f = M.

**Gravity is not solved by any of them.** They explain, or allow, a small ε². None explains why gravity does not add c M² cos(θ_k + α)|H_k|² with c above 1.2 × 10⁻³⁸. Z_N allows that term.

Here θ_k = θ + 2πk/N.

## Constructions

| Construction | Higgs coupling ε² | Direct potential per copy | After Z_N | Verdict |
|---|---|---|---|---|
| Hook's Higgs example (print) | ε² put in by hand | UV term ε²ᴺ/Λ²ᴺ⁻⁴ | N-th harmonic only | Small. No origin given. |
| A. Trilinear μΦ_k\|H_k\|², Φ_k = e^(2πik/N)Φ (estimate) | √2 μf, μ = 2 × 10⁻¹¹ eV | none beyond the Higgs loops | only loops, as R433 | Passes if Φ^N ∝ (μ/M)^N. With Φ^N/M^(N−4) at c = 1: 4 × 10¹¹⁸ ρ_DE. |
| B. Vector-like fermions, mass M_F(1 − ε_y cos θ_k), Higgs Yukawa Y (estimate on the Brzeminski et al. model) | ≈ Y² M_F² ε_y/2π² | M_F⁴ F(N) ε_y^N/8π² | 10⁻⁷ ρ_DE at M_F = 1 TeV; 35 ρ_DE at 300 GeV | Passes for M_F ≳ 0.5 TeV. Needs Φ Yukawa 6 × 10⁻²² at 1 TeV. |
| C. Dark confining group per copy, one light flavour, Higgs gives it mass (Graham et al. non-QCD model, with Z_N added by us) | Λ³ yỹ/m_L | harmonics Λ⁴(m/Λ)ⁿ | below ρ_DE for Λ ≳ 175 GeV; 4 × 10⁻²⁷ ρ_DE at 1 TeV | Passes on estimate. |
| D. Same with two light flavours of comparable mass, z ≈ 0.47 (Z_N axion, print) | as C | Λ⁴ z^N harmonic | needs Λ < 0.015 eV | **Fails.** |
| Z_N QCD relaxion (Banerjee et al., print, in part) | (Λ² − gΛφ)\|H\|², not periodic in this form | QCD per copy | they need gauged Z_N and f far below M | Different setting. |
| Relaxion gM²φ\|H\|² (Graham et al., print) | g, linear in φ | gM²φ + g²φ² | no Z_N | Not periodic. Not a completion. |
| Quintessence coupled to Higgs (Hamaguchi et al., print) | Planck-size, e^(−cQ/M) | Higgs vacuum energy and loops | no Z_N | They find it excluded. Coupling of order 1, not 10⁻³⁸. |

## What the papers say about the origin

- **Hook, [1802.10093](https://arxiv.org/abs/1802.10093).** For the single spurion: "This structure can result from a perturbative UV completion where φ is the pseudo-goldstone of a complex scalar Φ." No completion of the Higgs coupling is built. The conclusions say "UV completions of these theories would also be interesting, since moduli frequently appear in String Theory". The UV potential is ∝ ε²ᴺ/Λ²ᴺ⁻⁴; "the IR potential for φ can be relatively unsuppressed".
- **Hook, [1902.06758](https://arxiv.org/abs/1902.06758).** Completion of cos Nφ/f: vector-like fermions with mass m_f + y e^(2πij/N)Φ. No Higgs. Φ^N/Λ^(N−4) is listed with order-one coefficient as allowed.
- **Brzeminski et al., [2012.02787](https://arxiv.org/abs/2012.02787).** The completion is for the photon coupling: vector-like fermions, mass M(1 − ε cos(φ/f + 2πk/N)). Leading potential M⁴F(N) cos(Nφ/f)/8π² (their eq. 11, 12). No gravity discussion found by text search. "It remains an intriguing open question whether a model that exhibits these features can be constructed within a string theory framework."
- **Di Luzio et al., [2102.00012](https://arxiv.org/abs/2102.00012).** KSVZ and composite completions of the axion, not of a Higgs coupling. "promoting the in built ZN symmetry to a gauge symmetry leads to an accidental U(1)PQ invariance", with breaking S^N/M^(N−4). That protects only for f well below the Planck mass.
- **Blinov, Ellis and Hook, [1807.11508](https://arxiv.org/abs/1807.11508).** Section 3.3 repeats the mechanism with SM copies, fermion couplings only. Section 5: "It is plausible that standard field theory rules break down and quantum gravity generates corrections with Λ ∼ MPl". No completion.
- **Delaunay and Greljo, [2607.06774](https://arxiv.org/abs/2607.06774).** KSVZ completion per dark copy; no φ–Higgs coupling in the parts read. Vacuum potential "appears first at order z_ud^N".
- **Hook and Huang, [1904.00020](https://arxiv.org/abs/1904.00020)** (id verified). Appendix A has N copies with an electron coupling and a soft breaking by hand. No Higgs completion in the part read.

## Estimates

**(i) Higgs loop with a hard cutoff.** Per copy V = F(m²_k), m²_k = −m_H² + ε² cos θ_k. The cutoff terms are analytic in m²: m^(2p)/Λ^(2p−4). Harmonic N needs p ≥ N, so the largest is Λ⁴(ε²/Λ²)^N. The IR term m⁴ ln m² gives m_H⁴(ε²/m_H²)^N. The ratio UV/IR is (m_H/Λ)^(2N−4), 10⁻¹⁷ at 1 TeV. **The IR log dominates**, as R433 had it. Harmonics below N cancel exactly, provided all copies have the same cutoff (exact Z_N).

**(ii) Generic confining or heavy source.** If the source has scale Λ and its θ-dependent part has relative size r = ε²/(gΛ²), the direct term is about Λ⁴r^N. For g = 1 it is below ρ_DE for Λ ≳ 150 GeV. For g = 1/16π² the limit is 3.6 TeV. It falls as Λ^(4−2N), so higher scales are safer.

**Construction C.** Per copy, a new group confines at Λ. A light fermion n and a heavy electroweak doublet L of mass m_L couple as y H L n^c, ỹ H† L^c n. Integrating out L gives mass m = κ H†H to n, κ = yỹ/m_L. The condensate Λ³ then gives ε² = κΛ³ with θ as the dark theta angle, so ε² cos θ_k|H_k|². Harmonics come from higher orders in m/Λ. With m = κ(v²/2 + m_L²/16π²) and m_L = Λ:

| Λ | yỹ | m | N·V_N/ρ_DE |
|---|---|---|---|
| 174 GeV | 2 × 10⁻⁶ | 400 keV | 1.3 |
| 1 TeV | 7 × 10⁻⁸ | 2.5 keV | 4 × 10⁻²⁷ |
| 10 TeV | 7 × 10⁻¹⁰ | 46 eV | 10⁻⁵⁰ |

A dimension-5 version, ε² = Λ³/M, gives Λ ≈ 5 × 10⁵ GeV and 10⁻⁷⁸.

This rests on: V(θ) of a one-flavour theory being analytic in m, with harmonic n of order (m/Λ)ⁿ (from memory). Factors of 4π in Λ are not fixed; they move the 175 GeV limit, not the 1 TeV result.

**The z^N remark of the R435 review is right for two light flavours, not in general.** Di Luzio et al. eq. 2.30 gives V_N ∝ m_π² f_π² N^(−1/2)(−z)^N, and z = 0.47 gives z^10 = 5 × 10⁻⁴. That needs Λ < 0.015 eV, which cannot give ε². With one light flavour the small ratio is m/Λ, not z.

**(iii) Gravity.** ln(M²/ε²) = 87.3. As a gauge instanton, 2π/α = 87 means α ≈ 1/14 at the scale of the instanton. α = 1/25 gives 157, far smaller than needed, so such instantons are harmless but cannot be the source. An α = 1/14 instanton per copy could be a source: its own N-th harmonic is about M⁴e^(−NS), negligible (estimate, not built). The danger is the opposite case: gravitational effects with S of order 1.

- Terms in θ alone with charge 1 cancel in the Z_N sum. Only charge-N terms survive.
- A charge-1 term times |H_k|² survives. It is the premise's own operator and needs c ≲ 10⁻³⁸.
- An independent charge-N term needs S > 277 (R435).

## Conditions

1. All breaking of the shift symmetry is proportional to one small spurion of size about 10⁻³⁸, gravity included (or S ≳ 87 per unit charge).
2. No independent low-action charge-N source.
3. Z_N exact, so the gauge groups, cutoffs and parameters of all copies agree.
4. The source scale is high enough: M_F ≳ 0.5 TeV (B), Λ ≳ 175 GeV (C), with one light flavour only.
5. In B and C the light or new states of ten copies must not spoil cosmology. Not checked.

Condition 1 is assumed, not derived. So R437 condition 2 has a candidate field-theory realisation of the potential part, and still none for gravity.

## Sources

| Source | How far |
|---|---|
| Hook 1802.10093; Hook 1902.06758 | in full (text extraction) |
| Brzeminski et al. 2012.02787 | in part (introduction, completion, text search) |
| 1807.11508 | in part (sections 3.3, 5) |
| Di Luzio et al. 2102.00012 | in part (introduction, 2.3, 3.1, 3.2) |
| Di Luzio et al. 2102.01082 | text search only |
| Delaunay, Greljo 2607.06774 | in part (introduction, model) |
| Hook, Huang 1904.00020 | in part (abstract, appendix A) |
| Graham, Kaplan, Rajendran 1504.07551 | in part (model, non-QCD section) |
| Hamaguchi, Ibe, Moroi 1810.02095 | in part (introduction, section II, start of III) |
| Banerjee, Eby, Perez 2210.05690 | in part (introduction, section II.A) |
| 1510.00710, 1711.00858, 2103.08598, 1907.10624 | search summary only |
| One-flavour θ dependence, instanton action, wormhole action | from memory |

## Not checked

- No construction was built as a full model; anomalies, vacuum stability and the sign of each term were not checked.
- Colliders, Higgs decays, relics and ΔN_eff for the new states of B and C.
- Whether a symmetry can enforce the spurion rule against gravity (for example a second gauged discrete symmetry).
- Supersymmetric or extra-dimensional origins; string instantons with fermion zero modes.
- f below M.

## After review (coordinator, 2026-12-25)

The [review](../R445/review.md) recomputed every row; the arithmetic holds and no change was required. To be read with it: constructions A and B put the small number in by hand, and only C explains part of it; the threshold in B (about 375 GeV) is uncertain by a factor of about 3; the suppression in B is already summed over the copies, so the label "per copy" is wrong.
