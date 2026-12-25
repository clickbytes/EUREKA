# R465: what STO says about the common mass scale

2026-12-25. One reader. STO read only, through git, at `1e99ddb4889c7d97223ec4f6ae617697d73b9d93` (the clone's origin/main). No new physics claim. Quotes verified by a second reader ([R466](../R466/review.md)).

## Verdict

**The plan's fail condition is met: STO does not fix c.** It never names d ln(Λ_QCD/M_Pl)/du. It treats v/M_Pl and Λ_QCD/M_Pl as two separate ratios, keeps the universal coupling d_g free in N4, and uses "Λ fixed" (c = 0) in single rows without saying this is a premise of the whole model. N2 needs no value of c. N12 assumes a free field. The sign of C follows the chosen sign of the shift; C ≥ 0.25 bounds its size. Dark matter's mass: silent.

In DD notation, which STO imports, c = d_g/(d_h − d_g). This translation is ours, not STO's.

## Quotes

`th` = docs/theory.md, `br` = docs/bridges.md, `cn` = proofs/core_numbers.py, `qf` = proofs/quadratic_field.py, `tc` = proofs/trace_coupling.py.

| Where | Quote | Bears on |
|---|---|---|
| th:30 | "The two theories agree wherever the ratios v/M_Pl and Λ_QCD/M_Pl are constant and Λ is taken as measured." | two ratios |
| th:143 (F3) | "exactly two dimensionless ratios, v/M_Pl and Λ_QCD/M_Pl, are fixed constants of the Standard Model with gravity." | two independent ratios |
| th:87 (G3) | "sequestering makes the overall one (m/M_Pl) historical and leaves v/Λ_QCD untouched" | common scale is separate |
| th:59 | "A change common to all masses, measured against the Planck mass, is not a change of units: comparisons between matter clocks cannot see it, but an orbit timed by atomic clocks can." | common scale observable |
| th:59 | "that is d ln(m_N/M_Pl)/dt = (−2.5 ± 4.8) × 10⁻¹⁵ per year (EUREKA R342, outside this repository). It is the known limit on G in other words" | treated as a measured quantity, not derived from u |
| th:24 | "a change of units with the regulator held fixed alters v/Λ_QCD (B7)." | units |
| br:52 | "In DD's framework a change of v with a fixed high-scale QCD coupling also changes Λ through the heavy-quark thresholds; the model here treats v and Λ as independent and so bounds the combination that moves relative to Λ." | thresholds named, no 2/9 adopted |
| br:36 (N4); cn:137 | "the universal coupling must satisfy \|d_g*\| < 8.7 × 10⁻¹¹: d_g must cancel −0.093 (d_h − d_g) to 3.3 × 10⁻⁸." | d_g free; this is c ≈ −0.093 |
| br:47 | "with α, the Yukawa couplings, G_N Λ², the baryon-to-photon ratio and three neutrino species held fixed" (helium row, imported from EUREKA R315) | c = 0 |
| qf:17 | "ln(v/Lambda_QCD) shifts by dv (Lambda_QCD fixed)." | Λ fixed, unit not said |
| qf:15 | "phi couples to the Higgs vev through F = 1 + C phi^2 / M_Pl^2" | only v couples |
| tc:13 | "k_a(varphi) = (1 + d_a varphi) k_a, in particular Lambda_3 -> (1 + d_g varphi), m_i -> (1 + d_mi varphi)" | general coupling |
| docs/plan.md:345 | "Which coupling the theory means is the author's reading (open)." (said of L15: trace, Higgs-only) | **coupling left open explicitly** |
| th:128 (L15) | "A consistent Higgs-only coupling gives d·Q_E with Q_E ≈ 0.08 for the Earth ... Which reading is meant is the author's question." | same; Higgs-only there means d_g = 0 |
| cn:32 | "bound on D_q = d_g* d_q, which by eq. 112 is the rate d ln(v/Lambda) / dU" | N2 |
| th:151 (N2) | "the ratio v/Λ_QCD follows the Newtonian potential at a rate below 2.5 × 10⁻¹² per unit potential." | N2 |
| th:161 (N12) | "If the field's coupling to v is quadratic, δv = Cφ²/(2M_Pl²)" | N12 |
| th:161 | "ξ is not free for a free field: φ̈ + 3Hφ̇ + m²φ = 0 gives ξ = 3/2" | no matter term |
| th:161 | "The field's share of the matter, x = ξ²δv/(3C), must stay below 3 % ... so C ≥ 0.25" | size of C |
| qf:48 | "universal charge 0.083, N2's bound, quasi-static" (equivalence principle "NOT computed") | N12 source charge: v only |
| th:127 (L16) | "φ'' + 3Hφ' + V' = −f n m₀" | matter source, linear, not used in N7 or N12 |
| cn:295 | "no back-reaction of the field on the expansion" | N9 only; expansion, not matter on field |
| docs/theory-space.md:41 | "Z2-odd scalar, no vacuum value (dark matter through the Higgs portal)" | only DM mention of this kind; excluded candidate, not about u |

## Conclusions

**(a) c is not fixed.**
- *Stated in text:* v/M_Pl and Λ_QCD/M_Pl are two ratios (th:143); a common change is observable through gravity (th:59); which coupling is meant is open (plan.md:345, th:128).
- *Implied by formulas, and not uniform:* c = 0 in qf:17 and br:47; d_g free in DD eq. 112 (cn, tc:39-47); c ≈ −0.093 required by N4. The pure trace case of tc:27 gives du = 0, so c is not defined there. The portal value 2/7 is not adopted: th's Piazza-Pospelov example is "not part of this theory", and br:52 names the thresholds and sets them aside.
- *Silent:* c as a quantity; whether "Lambda_QCD fixed" means fixed in Planck units.

**(b) N2 assumes nothing about c.** *Implied by formula* (cn:114-116: D = η_bound/Δq; DD eqs. 89, 112). η = α_E(α_B − α_C), α_E ≈ d_g* = d_g + 0.093 d_q, α_B − α_C = d_q ΔQ. So the number bounds the product d_q α_E = |du/dU|. The Earth's charge never enters the code as a number; the common coupling d_g sits inside α_E and is carried along. R448's reading du/dΦ = 2βα_E agrees. What N2 does not give is a bound on the field's coupling itself; that needs c. It does assume α fixed (d_e = 0, *stated*, br:33) and a massless, unscreened, linearly coupled field (DD's framework; range and screening *silent* in the row). N3 inherits this.

**(c) N12 assumes a free field.** *Stated* (th:161, qf:19). No matter-induced mass, screening or environment term appears (*silent*). C > 0 is not argued: it goes with the chosen δv_rec = +1 % (*implied by* δv = Cφ²/2M², x = ξ²δv/3C). C ≥ 0.25 is a lower bound on the size from the field's energy share (*stated*), with a bound imported from another model. N12 passes clocks and quasars whatever c is, but its equivalence-principle status is "not computed" (*stated*).

Reader's estimate, not checked: with α_X = (c + f_X)Cφ/M the matter era adds m_eff² − m² ≈ 3C⟨c + f⟩H². At C = 0.25, c = 2/7 this is about 0.25 H² if dark matter follows like nucleons, about 0.04 H² if only baryons feel it, against m² = 2.25 H² at onset. So the window edges depend on c and on dark matter at the percent to ten percent level, more for larger C.

**(d) Sentences STO would need** (proposed wording, ours).
1. "A field that changes u = ln(v/Λ_QCD) is taken to move Λ_QCD against the reduced Planck mass as d ln(Λ_QCD/M_Pl) = c du, with c = [0: only v moves | 2/7: fixed high-scale coupling, heavy-quark thresholds | free]; rows N4, N12 and every bound that uses gravity or the expansion are stated for this c."
2. "Dark matter's mass is taken to follow d ln(m_DM/M_Pl) = (c + f_DM) du, with f_DM = [value or free]."
3. "N7 and N12 treat the field as free: the mass induced by surrounding matter, C Σ(c + f_X)ρ_X/M_Pl² in the quadratic case, is neglected [or included], and the sign of C is that of the shift assumed."

Dark matter: *silent*. The two-origin formula is written for "a kind of matter X" (proofs/scale.py) and no passage read says whether dark matter is one. G1's "every mass of every kind scales by the same λ" concerns sequestering's λ, not this field.

## Not read

- related/ submodules, docs/material-time* and archive/, analysis/, tests/, the root FINDINGS.md beyond keyword hits.
- docs/review.md, summary.md, correspondence.md, theory-space.md, plan.md: keyword hits and short ranges only; decision-o5.md not opened. theory.md was read whole. README.md by search.
- Proofs other than core_numbers.py and quadratic_field.py (parts), trace_coupling.py and scale.py (heads), bridges.py (part).
- No paper opened; DD equations are as STO's code quotes them. No web.

## After review (coordinator, 2026-12-25)

The [review](../R466/review.md) found all seven quotes at the cited lines. It adds one consequence this note should state:

**STO's N4 sits at the loophole of the ceiling.** N4 needs the common-scale coupling to cancel the Earth's charge (c = −0.093 to within 3 × 10⁻⁹). The Earth then does not source the field, and the free-fall ceiling of [R448](../R448/NOTES.md) with the Earth as source gives no limit there, by construction. The Sun's charge does not vanish. The reviewer estimates that N4's coupling is several hundred times above a limit with the Sun as source, for a light unscreened field with a range of at least the Earth–Sun distance. **This estimate rests on solar free-fall limits quoted from memory that nobody here has opened. It is an open question, not a finding.**

Conclusion (c) above understates the case with dark matter coupled; see [R463](../R463/NOTES.md).

*Note from the second ledger (2026-12-25, [LEDGER-2](../R453/LEDGER-2.md)):* the open question on N4 is answered by [R468](../R468/NOTES.md) and [R470](../R470/review.md): the linear scenario is excluded by solar-source free fall. The cancellation target for the Earth is −0.081, not −0.093; with −0.093 the Earth's charge is not zero.
