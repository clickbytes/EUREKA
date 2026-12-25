# R435: what breaks the equality of the copies?

[Plan](PLAN.md), [check](check.py). Natural units, eV. No simulation. Reviewed once ([review](review.md)); corrections are listed at the end and were not read again. No novelty claim. **Some sentences in the body are superseded: see the reader's note at the end.**

## Verdict

**The 2 × 10⁻⁵⁰ is not a tuning if Z_N is an exact symmetry of the whole theory.** Equality of all parameters then holds exactly and to all orders. Our hot, populated copy is a choice of state, not of parameters. No source checked here, inside the stated premises, leaves a lasting θ potential near ρ_DE. So the lead of R432 does not fail on this test.

The right statement is a list of conditions (below). Two of them are strong and are assumed, not shown:

- Z_N must hold against gravity (gauged, or breaking suppressed like e^(−277)).
- The shift symmetry of φ must be extremely good. A gauged Z_N **allows** a term M⁴ e^(−S) cos(Nθ). This does not break Z_N. With f = M_Pl it needs S ≳ 277 where a naive wormhole estimate gives about N. This is the most serious problem found.

## Premises

- N = 10, f = M = 2.4 × 10²⁷ eV, m²_{H,k} = −m_H² + ε² cos(θ + 2πk/N), m_H = 88 GeV, v = 246 GeV.
- δ = ε²/m_H² = 8.9 × 10⁻⁶ (N·V_N = ρ_DE). ρ_DE = 2.8 × 10⁻¹¹ eV⁴.
- Every copy sits in the same kind of electroweak vacuum. Only copy 0 is hot.

**The basic statement.** If the theory is exactly Z_N symmetric and each value of θ has one ground state, the vacuum energy obeys E(θ + 2π/N) = E(θ). Then only harmonics that are multiples of N exist. This holds with any Z_N symmetric interaction, portals included.

**The limit.** Give copy 0 the mass term −m_H²(1+η). The leftover is η ε² v² cos θ, up to a factor 2. It stays below ρ_DE for η ≲ 2 × 10⁻⁵⁰.

## Sources

| | Source | θ-dependent size | With time | Verdict |
|---|---|---|---|---|
| a | baryons in copy 0 | 3 × 10⁻¹⁸ eV⁴ (10⁻⁷ ρ_DE) | a⁻³ | safe |
| a | neutrinos (Σm = 0.1 eV) | < 10⁻¹⁷ | dilutes | safe |
| a | dark matter, worst case (mass ∝ v²) | < 10⁻¹⁶ | a⁻³ | safe |
| a | CMB photons, finite T today | about 0 (e^(−m_h/T)) | gone | safe |
| b | thermal potential at 160 GeV | 10³⁸ eV⁴ then | gone; θ moved < 4 × 10⁻⁷ (R426) | safe |
| c | loops in a hot or dense background | no change of parameters | none | safe (argument) |
| d | one shared inflaton, coupled only to H₀ | needs trilinear σ ≲ 2 × 10⁻¹³ eV | constant | kills that option |
| d | one inflaton per copy, same minimum, all decayed | 0 | none | needs a condition |
| d | leftover field value differing between copies | needs Δ⟨m²_H⟩ ≲ 2 × 10⁻²⁸ eV² | constant | needs a condition |
| e | M⁴e^(−S) cos(θ + α), Z_N broken | needs S > 277 | constant | needs gauged Z_N |
| e | c M²e^(−S) H₀†H₀ | needs S > 190 | constant | same |
| e | c (H₀†H₀)³/M², c = 1 | 10⁸ eV⁴; needs c < 2 × 10⁻¹⁹ | constant | kills if Z_N not gauged |
| e | M⁴e^(−S) cos Nθ, **allowed** by gauged Z_N | needs S > 277; e^(−0.96 N) gives 10¹¹⁶ ρ_DE | constant | **needs a strong condition** |
| e | other Z_N symmetric θ couplings, c cos(θ + 2πk/N) O_k | leftover ∝ c^N; needs c ≲ 10⁻⁵ | constant | needs a condition |
| f | symmetric portals, kinetic mixing | 0 for harmonics below N | none | safe for cancellation; cold copies need ≲ 10⁻⁸ |
| - | QCD angle or vacuum choice differing between copies | needs Δ(θ̄²) < 10⁻³⁶ | constant | needs a condition (automatic if a parameter) |
| g | constant vacuum energy | not θ-dependent | constant | outside this question |
| h | higher orders in ε² | see R433 | | not judged here |

## Arguments

**a. Matter.** The θ part is K (δ/2) ρ, K = 0.26 to 0.33 (R426). Its amplitude for baryons is 3 × 10⁻¹⁸ eV⁴ today. The leftover harmonic has amplitude ρ_DE/N. The ratio is about 10⁻⁶. R426 F02 already includes the force; the neutrino and dark-matter rows are added here. Matter was denser before, but Hubble friction was larger too (R426 F03: 2 × 10⁻⁷ per e-fold at most). Dark matter that couples only through the Z_N symmetric sum Σ_k |H_k|² sees no θ at tree level. Local bodies are not screened and do not move θ (R426).

**b. Thermal history.** The finite-temperature term is a function of the present state. When the state cools, the term vanishes. It can only move θ, or give it speed that Hubble friction then removes. R426 finds a total move below 3 × 10⁻⁶. The starting window of R432 is about 0.01 to 0.15 rad in θ, so this does not matter. The exception would be a phase transition that leaves copy 0 in a different vacuum from the others. That is assumed not to happen.

**c. Radiative effects.** Counterterms come from very short distances. A thermal or dense state changes only long distances, so it adds finite terms that vanish with the density. The Lagrangian stays Z_N symmetric, so renormalised parameters of all copies stay equal. A loop in the bath can shift copy 0's effective mass by about λ⟨H₀†H₀⟩ of the bath; that is item b, and it dilutes. What could go wrong:
- a field value or condensate that does not dilute acts like a parameter (item d);
- the Z_N could have a quantum anomaly. A relabelling of complete copies, gauge groups included, should leave the measure alone. Gauging it has further discrete anomaly conditions (Ibanez and Ross, from memory). Not checked.

**d. Reheating.** Heating only copy 0 does not require broken parameters.
- With one inflaton χ_k per copy and a symmetric action, the asymmetry is in initial conditions only: "our" inflaton is the one that rolls last (Brzeminski et al., footnote 2). This is spontaneous.
- Today the condition is: every χ_k is in the same minimum and its condensate has decayed. A coupling σχ_k|H_k|² or λ'χ_k²|H_k|² then gives the same shift in every copy. A second degenerate minimum (χ → −χ) with a trilinear coupling would break the condition.
- The same holds for every other scalar: no modulus may keep a copy-dependent value.
- A single inflaton that couples only to H₀ is explicit breaking. Its loop shifts η by about σ²/(16π² m_H²), so σ ≲ 2 × 10⁻¹³ eV. That cannot reheat the universe in any useful way.
- Hook's own mechanism heats the sector with the lightest Higgs. Here the copies differ by about 10⁻⁵ only, so it does not obviously work (R426).

**e. Gravity.** From memory: quantum gravity is expected to have no exact global symmetries, discrete ones included (Kallosh, Linde, Susskind 1995; Banks and Seiberg 2011). A discrete gauge symmetry is protected (Krauss and Wilczek 1989).
- If Z_N is not gauged, breaking operators are expected. A dimension-6 operator with a coefficient of order one already exceeds the limit by about 5 × 10¹⁸. Then the lead fails.
- If Z_N is gauged, all such operators vanish. Exchange of identical sectors looks gaugeable: it is an orbifold by a permutation, and S_N appears as a gauge symmetry of N identical branes (from memory). Here Z_N acts together with a shift of φ. That is an ordinary discrete gauge symmetry in field theory if it is anomaly free. I found **no** paper that constructs a gauged Z_N of ten Standard Models with such a φ.
- Gauging does not protect the shift symmetry. Terms like M⁴ cos Nθ, or θ couplings that are invariant under Z_N, are allowed. Wormhole estimate (Giddings and Strominger, from memory): S ≈ 0.96 M/f per unit of charge, so about N at charge N. The needed S is 277. The axion weak gravity conjecture (from memory, a conjecture) points the same way. The prefactor can be small (chiral fermion zero modes, supersymmetry), but it would need to be about 10⁻¹¹⁶ to close the gap alone. This is the known quality problem of quintessence axions with f ≈ M_Pl. It is not proven that it must occur, so it is a condition and not a kill.

**f. Portals.** κ|H_i|²|H_j|² and kinetic mixing that respect Z_N keep E(θ + 2π/N) = E(θ). The first harmonic still needs N powers of ε². The check script tests one example. Two limits: the coupling must be far below the quartic, or the symmetric vacuum can break (some copies lose their vevs); and to keep nine copies cold it must be about 10⁻⁸ or less (estimate at 100 GeV; Di Luzio et al. quote κ, ε ≲ 10⁻⁸ for two copies and less for more). Gravity alone does not heat the other copies much if the reheating temperature is far below M (not computed). Nothing forbids portals by a symmetry inside each copy; small values are natural only in the sense that the copies decouple.

**g. Constant term.** The cancellation removes θ dependence only. The constant vacuum energy of ten copies adds up and needs the usual cosmological constant tuning. The mechanism says nothing about it.

## Conditions for the lead

1. Z_N is exact, including gravity: gauged, or with breaking suppressed beyond the numbers above.
2. φ has no other sizeable θ dependence: no Z_N invariant potential or coupling beyond ε²|H_k|² above ρ_DE after summing over copies (S ≳ 277 for a pure potential).
3. All non-diluting choices are the same in every copy: vacuum, inflaton minimum, any flux or modulus. The one hot copy is the only difference, and it dilutes.
4. No field outside the copies couples to copy 0 more than to the others.
5. The other copies stay cold (T′ ≲ 0.27 T), with portals ≲ 10⁻⁸.

## Effect on earlier text

R432 MUST 4 and weak point 2 of the [question page](../../correspondence/2026-12-25-question-zn-drift.md) say that no mechanism guarantees the equality. An exact Z_N does guarantee it. The open point is whether the Z_N is exact and the shift symmetry good enough. A rewording is suggested to the coordinator; no file outside R435 was changed.

## Sources read

| Source | How far |
|---|---|
| Hook, arXiv:1802.10093 | in part (reheating passage, by text search) |
| Brzeminski et al., arXiv:2012.02787 | in part (footnote 2, thermal passage) |
| Di Luzio et al., arXiv:2102.01082 | in part (Neff, portals, section 2.1) |
| Dvali et al., arXiv:1911.13281 | in part (a few lines on inflaton coupling) |
| arXiv:2102.00012, 2210.05690, 2507.02049 | search summary only |
| Kallosh-Linde-Susskind, Krauss-Wilczek, Banks-Seiberg, Ibanez-Ross, Giddings-Strominger, weak gravity conjecture | from memory, not opened |

## Not checked

- Discrete anomalies of a gauged Z_N; any explicit construction of it.
- The real size of gravitational instanton effects; the wormhole action at charge N.
- Whether f below M_Pl helps with condition 2 and still gives the drift.
- Inflation with ten inflatons; relics and vacuum decay in dark copies; cosmic strings and domain walls of a gauged Z_N.
- Portal rates beyond one order-of-magnitude estimate; gravitational production of the dark copies.
- Higher orders in ε² (R433).

## Corrections after review (coordinator, 2026-12-25)

The [review](review.md) agrees with the central claim: with an exact Z_N the parameters of the copies are equal, and a hot copy 0 is a state. Accepted changes:

1. **The worst gravity term was missing.** A gauged Z_N allows c M² Σ_k cos(θ + 2πk/N + α) |H_k|², the premise's own operator with a Planck-size coefficient. The model needs c = ε²/M² ≈ 1.2×10⁻³⁸, that is e^(−S) with S ≈ 87 per unit of charge. With the naive estimate S ≈ 1 the term is about 10³⁷ times too large. So the first open question is why ε² is so small once gravity is counted. If one such charge-1 source is all that breaks the shift, cos Nθ comes with its N-th power and is harmless. An independent charge-N source still needs S > 277.
2. **"c ≲ 10⁻⁵" is not general.** It assumed an operator of electroweak size. For an operator that feels the Planck scale the conditions are c ≲ 10⁻³⁸ (Higgs term) and c ≲ 10⁻¹² (from M⁴c^N < ρ_DE).
3. **ε.** δ = 8.9×10⁻⁶ gives ε = 264 MeV, not 156 MeV (that was δ = 3.1×10⁻⁶). The limit on a constant mismatch is then about 1.3×10⁻⁵⁰, not 2×10⁻⁵⁰.
4. **"Kills if Z_N is not gauged" is too strong.** A suppression e^(−S) with S ≳ 43 would save that row.
5. **Origin of ε².** If ε² came from a confining sector, its higher harmonics would fall too slowly (from memory, not checked). A perturbative source is safe.

## Reader's note from the ledger (coordinator, 2026-12-25)

The body calls the direct cos Nθ gravity term (S above 277) the most serious problem. The charge-1 Higgs term found in review is worse: it needs a coefficient below about 1.2 × 10⁻³⁸ (S about 87). See [the ledger](../R453/NOTES.md) for the values in force.
