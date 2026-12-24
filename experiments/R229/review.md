# R229 · Independent review

2026-12-24. The targets were derived from [PLAN.md](PLAN.md) before the author's notes were opened. Checks: [review_independent.py](review_independent.py). STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1, both read only.

## Verdict

The main results stand. The F01 map, its two gradient terms, the F02 distance relations, the F03 departures and the F04 identities agree with the independent derivation. There are two errors, neither of which changes a headline result, and several gaps.

## Target by target

**F01.** With g=Ω²ĝ and signature (−+++), the terms +3(∂μ̂_P)² and +(6ξ−1)Ŵ|Ĥ|² in the action are correct, as are the weights of gauge fields, spinors, Yukawas and masses. Λ̂=Ω²Λ follows: √−g μ_P²Λ=√−ĝ μ̂_P²Ω²Λ. "Necessary" is claimed under this map only, which is right in scope. The argument given for it is wrong (ERROR 1). The quantum condition is conditional on imported one-loop running.

**Is the equivalence tautological?** Yes. S is E written in other variables, so the agreement holds by construction and cannot count for either description. F01 says so under Limits. The case page does not say it plainly (WORDING 1). The content is the list of parameters that the rewriting forces to vary, and the invariants.

**F02.** D_A=a_eS_k, D_L=S_k/a_e, brightness (1+z)⁻⁴ and Θ∝1+z agree. The redshift, clock and temperature checks in F02.py compare two algebraic forms of one expression. The proof is the general argument in the note.

**F03.** Stretch 1, D_L=(1+z)^{1/2}D_A, brightness (1+z)⁻¹ and the amplitude (1+z)³ agree; the last also follows from I_ν/ν³. Local clock ratios are constant in model T and in any common-factor description, so they do not separate. The claim is correct for local ratios only. The radiation temperature of the F02 list is not tested (GAP 1).

**F04.** 𝒮 and β−s=(A*/ΔA)(s*−s) are correct. Domain: A, A*>0, ΔA>0, functions of N only, ∇N≠0. The sign of β−s is that of s*−s. It agrees with FR07: s=m_p/m_i−1 for each state, and s*=s is constancy of A*/A. d ln(m_e/m_p)=(1−f_p)d ln y at fixed Yukawas is correct.

**F05.** Each listed countermodel breaks its target. E7 was not computed. It holds: vacuum Kasner solves Einstein's equations, keeps the other listed premises and has different redshift laws on two axes (check 4). It breaks only 1+z=a_o/a_e; reciprocity and the brightness law survive.

**D3-006.** The comment in F01 is not a fair reading as it stands. D3-006 says that for a homogeneous universe "nothing is left in the geometry", and then that "the equivalence stops at inhomogeneities", because those have a Weyl tensor that stays in the geometry. "The equivalence" means that strong form. D3-006 is not wrong; its short sentence is loose. F01's second sentence, that the removal of all curvature is what stops, is the same statement (WORDING 2). The case page does not repeat the comment.

**Numbers checked at source.** DES b=1.003±0.005±0.010: agrees. Kanekar ≲4×10⁻⁷ at 2σ, z=0.886: agrees (the same abstract also gives 1.1×10⁻⁷ from two lines). Lubin–Sandage 2.59±0.17, 3.37±0.13, above 10σ: agrees. Lange et al. both couplings: agrees. Luzzi 0.022±0.018, 104 clusters: agrees. Biskupek (−5.0±9.6)×10⁻¹⁵ yr⁻¹: agrees. Li et al. −0.052±0.066 (DESI+DESY5): agrees. Delva (0.19±2.48)×10⁻⁵ and Herrmann (4.5±3.1)×10⁻⁵: agree. FIRAS: the confidence level does not (ERROR 2).

## Findings

**ERROR 1 (F01, Result).** "The terms are independent functionals of the fields" is false. (6ξ−1)Ŵ|Ĥ|² and λv̂²|Ĥ|² are the same functional, and μ̂_P²Λ̂ and λv̂⁴/4 both multiply √−ĝ alone. Equality of actions fixes only λv̂²+(6ξ−1)Ŵ-type and μ̂_P²Λ̂+λv̂⁴/4-type combinations (check 2). Conditions 1 and 3 are necessary separately only once the split is fixed by definition, for example v̂=Ωv. Say that.

**ERROR 2 (F05, bounds table).** "rms deviation from blackbody < 50 ppm of peak, 95%". The abstract of astro-ph/9605054 attaches no confidence level to the 50 ppm. Its 95% belongs to |y| and |μ|. Delete "95%".

**GAP 1 (F03).** Radiation temperature at a distant absorber or cluster, Θ(z)/Θ(0), is in the F02 list and missing from the F03 table, although F05 quotes a T(z) bound. State what model T predicts and which extra premise about the bath it needs, or mark it unresolved.

**GAP 2 (F05, F02).** T-obs does not follow from E1–E10. F02 also uses H (curvature coupling neglected), C (comoving, adiabatic atoms) and I (same source physics), which are not in the list. For H there is a direct countermodel: with ξ≠0 in description E, the vacuum value is v²/2−ξR/(2λ_H), and R(t) varies, so atomic scales are not constant (check 3). All of E1–E10 hold and the exact formulas fail. Add H, C and I to the list or to the definition of T-obs. The E4h entry for T-obs then reads: redundant under H by assumption; without H the formulas fail for ξ≠0 whether or not the term is kept.

**GAP 3 (F05, E3).** The verdict covers "Planck mass and Λ". The countermodel varies μ_P only. Add one for Λ: Λ̂ constant with the masses scaled changes Λ/μ_P² in particle units.

**GAP 4 (F05, E7).** Not computed by the author. Closed by check 4. Say in the note that only the first T-obs formula fails.

**GAP 5 (F02, F05, E9).** F02 states that for H of order the atomic frequency "ω∝m fails for both". F05 calls E9 unresolved for T-obs. Either give the countermodel or soften the F02 sentence.

**WORDING 1 (FR10).** Add one plain sentence: S is the same theory as E in other variables, so their agreement is true by construction and no experiment can separate them. "Follow exactly" should name the domain (geometric optics, comoving slow atoms, curvature coupling neglected).

**WORDING 2 (F01).** Replace the D3-006 comment with: "D3-006's remark that the equivalence stops at inhomogeneities refers to its strong form, with nothing left in the geometry. The action identity itself holds for any metric."

**WORDING 3 (F04).** "A free-fall null result bounds β" needs the free fall of the excited state, or a model relating s* to s. It bounds β−s, and β only if s is bounded too. Ground-state composition tests alone do not give it.

**WORDING 4 (FR10, table).** The T-obs REDUNDANT verdicts for the Planck mass and gravity gradient hold on a prescribed a(η); say so in the table. The E1 row should cite F05 E1, where the countermodel is, not only F04.

**WORDING 5 (FR10, section 4).** ln[(1+z_X)/(1+z_Y)]=ΔK·Δln q needs constant sensitivities (A4).

**WORDING 6 (FR10, section 3).** STO G1 (sequestering: one factor on all masses, ratios unchanged) is a common-factor mechanism with a global factor. It does not give a(η) and does not scale the Planck mass. Say that instead of leaving it out.

**WORDING 7.** β denotes the redshift anomaly and, in the F05 T(z) row, the temperature exponent. Rename one. The grey-opacity model of E10 also spoils the Planck spectrum, not only D_L and brightness. The F03 spectrum result assumes one common path length for the whole bath. "The sign of the gradient term is that of a pure gauge field" is better said as: the sign is opposite to that of a physical scalar, harmless because Ω is not a degree of freedom.

## Premises of the case page

| premise | T-eq | T-obs | review |
|---|---|---|---|
| expanding space itself | REDUNDANT | REDUNDANT | agree (by construction) |
| one factor on all classical masses | NEEDED | NEEDED | agree |
| fixed dimensionless couplings | NEEDED | NEEDED | agree |
| Planck mass and Λ scale | NEEDED | REDUNDANT | agree on a prescribed a(η); Λ countermodel missing |
| gravity gradient term | NEEDED | REDUNDANT | agree on a prescribed a(η) |
| Higgs gradient term | NEEDED if ξ≠1/6 and Ŵ≠0 | UNRESOLVED | agree for T-eq with v̂=Ωv; restate T-obs (GAP 2) |
| regulator scales | NEEDED | NEEDED | agree, conditional on imported one-loop running |
| massless photon | REDUNDANT | NEEDED | agree |
| homogeneity and isotropy | REDUNDANT | NEEDED | agree (Kasner); only 1+z=a_o/a_e fails |
| Einstein's equations | REDUNDANT | REDUNDANT | agree |
| geometric optics, slow expansion | REDUNDANT | UNRESOLVED | agree; align F02 (GAP 5) |
| photon number conservation | REDUNDANT | NEEDED for D_L and brightness | agree |

Outcomes: F01 PROVEN classically (fix the necessity argument), CONDITIONAL quantum; F02 PROVEN under its premises; F03 COUNTEREXAMPLE; F04 PROVEN under A1–A3, exponent form CONDITIONAL; F05 CONDITIONAL.
