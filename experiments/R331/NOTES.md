# R331 · Duration before masses: notes

**Summary.** With exactly traceless matter the matter equations do not see the scale factor, but Einstein's equations do: ratios of durations are fixed although T = 0. So reading D fails in this box. For the real plasma above the electroweak transition, once the vacuum term is set apart, the matter trace is small and its sign near the crossover is not established; its integral does not count proper time, and no Standard Model process was found whose rate is constant in proper time. Gravity written in Weyl-invariant compensator form is still Einstein gravity and keeps the duration ratios; they are lost only if the field equations do not fix the conformal factor. One author's results, corrected after one review; no novelty is claimed.

Units ħ = c = 1, signature (-+++), M = reduced Planck mass, T = temperature, 𝒯 = trace of the stress tensor. Flat FRW: ds² = a(η)²(-dη² + dx²), dt = a dη. STO read at 27f8d86 (A3, E11, F3, T5).

Premises: **P-met** (duration is the metric's proper time), Einstein's equations, Λ = 0 (vacuum term set apart), homogeneous flat FRW, expanding branch.

## F01 · Exact scale symmetry

**Model.** A conformally coupled scalar φ = χ/a with potential λφ⁴/4 (Maxwell, massless Dirac and Yang-Mills fields share the property classically). Its equation is χ'' + λχ³ = 0; a drops out (check 1). E11 says the same for light.

**Gravity.** 𝒯 = 0 gives R = 0 (T4, T5), so a'' = 0 and a = bη. Then t = bη²/2, H = 1/(2t), and 3M²a'² = χ'²/2 + λχ⁴/4. **Proved** (check 3):

t2/t1 = (a2/a1)².

The matter equations are Weyl invariant. Einstein's are not: they contain M. The ratio is a fact of the coupled solution, with 𝒯 = 0 everywhere.

**What can be seen from inside.**

| Quantity | Behaviour | Needs |
|---|---|---|
| oscillations of χ, or collisions, N | N ∝ η, so t ∝ N² from the origin | matter only; it counts η, **not** t |
| any instantaneous matter-only ratio in an equilibrium conformal plasma | constant | stationary in the η description; only a cumulative count N records expansion |
| H/T (equivalently T/M) | ∝ a⁻¹ | a process that involves gravity |
| (M/T)² | ∝ t, exactly linear (check 4) | the same, and constant particle content |
| collisions per expansion time, Γ/H ~ α²M/T | falls | Γ ~ α²T is a parametric standard result, source not opened |

Matter alone cannot tell a. The scale factor shows only through couplings to M. Proper time in Planck units is a weighted count: M dt ∝ (M/T) dN.

**If gravity were Weyl invariant too.** Two cases must be kept apart.
- *Compensator form*, L = √-g [φ_c²R/12 + (∂φ_c)²/2] + matter. In FRW it equals -((aφ_c)')²/2 up to a total derivative (check 2). Only aφ_c enters. With the gauge φ_c = √6 M this is Einstein gravity. The invariant duration ∫aφ_c dη/(√6 M) is the old t. **No fact is lost.** (The work order expected the opposite; that expectation is wrong.)
- *No equation for the conformal factor*, for example gravity absent or a pure Weyl-squared action, for which every conformally flat metric solves the gravity part (standard result, source not opened). Then a(η) is arbitrary and t2/t1 has no meaning. This is not the accepted theory.

## F02 · Trace of the hot Standard Model plasma

A3 (STO): ε - 3p = T⁴β F′. Laine and Meyer 2015 compute Δ = (ε - 3p)/T⁴ for the Standard Model. Read **by eye** from their Fig. 3, order g⁴:

| T / GeV | 160 | 200 | 300 |
|---|---|---|---|
| Δ | about 0.7 | about 0.3 | about 0.1 |

The total Δ is positive in the figure, but it is not the matter trace. Δ3 is the zero-temperature vacuum term (paper sec. 6, eqs. 6.6, 6.7). Its leading piece ν⁴/(λT⁴) is 4ρ_v/T⁴ for the symmetric-phase vacuum energy. With m_H = 125 GeV and v = 246 GeV (from memory) it is 0.72, 0.30, 0.06, which follows the Δ3 curve. R327 F01 sets the vacuum term apart from matter.

| T / GeV | 160 | 200 | 300 |
|---|---|---|---|
| Δ, by eye | 0.70 | 0.32 | 0.11 |
| Δ - ν⁴/(λT⁴) | about -0.02 | about 0.02 | about 0.05 |

- The matter trace Δ1 + Δ2 is of order 0.1 or less in size. Δ1 (running couplings) is about 0.08. Δ2 (mass parameter and condensate) is negative. By eye the matter trace may change sign between 160 and 200 GeV; this is **not established**. The split between Δ2 and Δ3 depends a little on the renormalization scale.
- Size against energy: ε/T⁴ is near π²·106.75/30 ≈ 35. So the total, **vacuum energy included**, is about 2 % of ε at 160 GeV and 0.3 % at 300 GeV (our estimate). This is not the size of the matter trace.

**Does its integral count proper time?** Per comoving volume, W = ∫(ε - 3p) a³ dt. With aT constant and a ∝ √t (leading order):

| Source of the trace | W grows like | check 5 |
|---|---|---|
| running, Δ ≈ constant | a ∝ η ∝ √t (slow logarithms on top) | yes |
| mass parameter, ε - 3p ∝ ν²T² | a³ ∝ t^{3/2} | yes |
| vacuum term, ε - 3p constant (not matter) | a³-weighted time, ∝ t^{5/2} | yes |
| conserved massive particles (for comparison) | t | yes |

**Proved** under these scalings: the trace integral does not count proper time. Where the integrand keeps one sign, W is monotonic and can label instants once the whole history is known (that needs the Friedmann law). One sign is not established for the matter trace. A guess that W grows logarithmically was rejected: the integrand is t^{-1/2}.

## F03 · Physical clocks then

A clock in R327 F01 needs N(b) - N(a) = kτ with one constant k.

| Process | Rate set by | Constant in t? |
|---|---|---|
| expansion, H = 1/(2t) | M and ρ | no |
| scattering, ~α²T (standard result, not opened) | T, running couplings | no, ∝ t^{-1/2} |
| sphalerons, Γ/T⁴ = (18 ± 3) α_W⁵ above 159 GeV (D'Onofrio et al. 2014) | T, α_W | no |
| Higgs excitations | thermal mass² ≈ -ν² + cT² | no while cT² dominates |
| decays of a heavy particle with a bare mass | its own width | yes at rest with small thermal corrections, **if such a particle exists**; none in the minimal Standard Model above the transition |
| primordial black hole (if present; not a Standard Model process), ringing and radiation | GM | nearly, while accretion is negligible; vacuum object with 𝒯 = 0, see box B1 |
| graviton emission | of order T³/M² (memory) | no |

No Standard Model process with a constant rate was **found**. This is not a proof that none exists. A primordial black hole, if present, bears on reading M more than a heavy relic does. Readings linear in t include (M/T)², (ν/T)² and N². Each is a monotonic variable re-labelled using the Friedmann law, which comes from gravity.

## F04 · The scale that remains

- **M** breaks Weyl invariance in the gravity equations. It does not appear in the matter trace. It is not matter under R327's decision, and calling it matter now is excluded by R327 F04.
- **ν²** (Higgs mass parameter) is in the matter sector and contributes to 𝒯. It also sets the vacuum term of F02, which is not matter. It gives a unit of energy inside the plasma, but no constant-rate process while T ≫ ν.
- **β-functions** also break scale in 𝒯, weakly.
- F01 shows that switching off ν and β leaves the ratios t2/t1 = (a2/a1)² unchanged at leading order. So the matter trace is not what gives them meaning. M does.
- STO F3 keeps v/M_Pl fixed. O2 says "no duration **carried by matter**" where 𝒯 = 0. That wording is not contradicted here. "No duration where 𝒯 = 0" would be.

## F05 · Verdict against the frozen conditions

| Reading | Result | Ground |
|---|---|---|
| **D** | **fails** | F01: an exact solution with 𝒯 = 0 fixes ratios of durations. B4 column "failed": duration has a fact while the trace vanishes. It is an idealised solution, which the D condition allows. |
| **M** | **fails as the definition is written; weak** | (M/T)² in a traceless radiation universe satisfies N(b) - N(a) = kτ. It survives if a clock must be a repeating local process, a condition that was not frozen. The oscillation count alone gives η, not t. |
| **U** | **fails in the idealised model; weak** | An interval between two values of T/M is a definite duration made by radiation and gravity, with which others can be compared. It assumes the whole radiation universe counts as one system. |

B4 does not survive: the trace integral does not count proper time. Whether the box is "narrowed" or "failed" is not fully decided by the frozen table: its columns are not tied to D, M or U, the two are not exclusive, and it did not say whether an idealised traceless universe is admitted. With exactly traceless matter it is "failed" (this rests on admitting the idealisation). For the real plasma the matter trace is nonzero apart from possible isolated temperatures, and the row reads "narrowed". The failure of D was already reached in R327 W4.

**Candidate narrowed sentence: rejected.** It was: *Ratios of durations need something that is not invariant under a local change of scale; the matter trace is one such thing, the Planck mass in Einstein's equations is another.* Reason: if all sectors are locally scale invariant and there is no compensator, g and Ω²g are the same physical state, so a definite duration ratio cannot exist. The named refuter is impossible by logic. The sentence follows from the meaning of the words and does not pass K1. No narrowed sentence is proposed here.

**Weakest step.** Reading M, which turns on what counts as a clock: under the R327 definition any monotonic variable with a known law can be re-labelled into a "clock". In F02, the sign of the matter trace near the crossover, a small difference of curves read by eye. Also P-met and the homogeneous idealisation. Not treated: inhomogeneities, the curvature part of the quantum trace anomaly (nonzero in general; it would change R = 0), inflation and reheating.
