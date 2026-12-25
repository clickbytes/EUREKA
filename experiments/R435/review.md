# R435 review: what breaks the equality of the copies

2026-12-25. One separate reviewer. Numbers: [review_check.py](../R433/review_check.py).

**Verdict: the central claim holds, but the gravity part names the wrong worst operator.**

## Holds

- With an exact Z_N all Lagrangian parameters of the copies are equal to all orders. A hot, populated copy 0 changes the state only. It adds terms that dilute.
- No loophole found through history. In the Standard Model the electroweak and QCD transitions are crossovers with one vacuum, so a copy that was never hot ends in the same vacuum as ours (from memory). θ_QCD is a parameter. Baryons are occupation. A different inflaton minimum, modulus or vacuum is correctly listed as a condition.
- Baryons 2.8 × 10⁻¹⁸ eV⁴, neutrinos, dark matter, S > 276.5, S > 190, e^(−9.6) giving about 10¹¹⁶ ρ_DE, (H†H)³/M² about 10⁸ eV⁴, c < 2 × 10⁻¹⁹ and portals about 10⁻⁸ reproduce.
- A potential generated per copy, W(θ + 2πk/N), cancels in the sum below harmonic N, whatever its size.
- "Naive S ≈ N = 10" is a sensible estimate (from memory: Giddings–Strominger, S ≈ 0.96 n M_Pl/f at charge n, only marginally under control at f = M_Pl). A dynamical radial mode makes S smaller still, about logarithmic (search summary of [Alvey and Escudero, 2009.03917](https://arxiv.org/abs/2009.03917); see also [Alonso and Urbano, 1706.07415](https://arxiv.org/abs/1706.07415); neither read). String instantons with S ≈ 2π/α ≈ 150–200 fall short too unless α ≲ 1/44.

## MUST

1. **The charge-1 Higgs operator is missing, and it is far worse than cos Nθ.** A gauged Z_N allows c M² Σ_k cos(θ + 2πk/N + α) |H_k|². This is the premise's own operator with a Planck-size coefficient. It needs c M² ≲ ε², so c ≲ 10⁻³⁸, or S ≳ 87 for one unit of charge. With the same wormhole estimate (S ≈ 0.96) it is about 3 × 10³⁷ times too large, and the premise fails before any cos Nθ term matters. Conversely, if the shift is broken by one charge-1 spurion of size ε²/M², charge-N terms come with its N-th power, S_N ≈ N S_1 ≳ 870 > 277. The real condition is "why is ε² so small, gravity included". An independent low-action charge-N source would still need S > 277.
2. **The row "c cos(θ + 2πk/N) O_k, needs c ≲ 10⁻⁵" is wrong as a general statement.** check.py takes c = (ρ_DE/V_N(δ=1))^(1/N), so it assumes a vacuum energy of electroweak size, C m_H⁴. For operators that feel a high scale Λ (Higgs mass, gauge or Yukawa couplings through loops), the Higgs mass splitting needs c ≲ ε²/Λ², about 10⁻³⁸ for Λ = M, and Λ⁴ c^N < ρ_DE needs c ≲ 10⁻¹². The value 10⁻⁵ holds only for couplings with no sensitivity above m_H.

## SHOULD

- **ε is inconsistent.** The premises give δ = 8.9 × 10⁻⁶, so ε = 264 MeV. check.py uses 156 MeV (the δ of R426) for η, σ and the thermal term. With the factor 1/2 and the force criterion, η ≲ 1.3 × 10⁻⁵⁰, not 2 × 10⁻⁵⁰. σ scales with √η. No conclusion changes. R432 and the question page quote the old number.
- **"Kills if Z_N not gauged" is too strong.** Order-one c at dimension 6 is the usual effective-theory expectation, not a theorem, and independent c_k in all copies give the same size as copy 0 alone, so it is not a strawman. But S ≳ 43 would already save it, less than MUST 1 asks.
- **Origin of ε².** No model is given. If it comes from a confining sector with light fermions, the per-copy potential has harmonics falling only like z^N (z a mass ratio, about 0.5 in QCD; from memory, Di Luzio et al.). Λ⁴ z^N must then be below ρ_DE, which looks impossible for a sector strong enough to give ε² = (264 MeV)². A perturbative spurion (N-th harmonic about Λ⁴(ε²/Λ²)^N) is safe.
- The same bound applies to every parameter, for example Δλ/λ ≲ 10⁻⁵⁰. A light inflaton coupled to H₀ alone also shifts λ at tree level; the loop bound is the stronger one only above a few TeV.
- f ≲ M_Pl/29 would give S ≳ 277 at charge 10, but then the drift does not follow automatically. State it as open.

## Not checked

Discrete anomalies; any construction of the gauged Z_N; the primary papers on gravity and wormholes.
