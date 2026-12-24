# R270 review

2026-12-24. Internal review by a separate worker, not peer review. The derivation below was made from [PLAN.md](PLAN.md) before the author's files were read. Replay `.venv/bin/python experiments/R270/review_independent.py`.

## Own derivation

**F01.** Work is tr Hρ − tr HUρU†. The smallest final energy over U pairs the largest eigenvalues of ρ with the lowest energies. So ρ is passive iff it commutes with H and E_a < E_b implies p_a ≥ p_b. Inside one eigenspace the populations are free, and zeros are allowed at the top. With infinitely many levels normalisation forces p → 0; a spectrum unbounded below leaves no weight above its infinite tail.

**F02.** Let some level above the lowest be occupied. An empty level y is excluded, because n copies of an occupied excited level x eventually lie above (y, ground, …). Two states of equal energy a, b need (p_a/p_b)^n ≤ p_u/p_v for levels E_u < E_v, so p_a = p_b. For two gaps a, b and log-ratios α, γ, strings with n of one step against m of the other give α/a = γ/b by density of rationals. So the state is e^{−βH}/Z with β ≥ 0. Otherwise it is any state in the ground space. A system with one level is the trivial case: every state passes. Two nondegenerate levels need one copy only.

**F03.** The pair is one system with H_A + H_B. F02 gives one β, or both factors in their ground spaces. A ground-confined system with two or more levels and a system at finite β with two or more levels are excluded together. Commensurate gaps do not help the two-temperature state: the violating interval of k/l is open and contains rationals. For gaps 1 and 2 with excited/ground ratios 1/3 and 1/8, a violation needs ln8/ln3 < k/l < 2; the first fraction is 19/10.

**F04.** CPS is equivalent to "e^{−βH}/Z, β ≥ 0, or ground-space". It is Kelvin's demand for any number of copies. It must be made on each bath alone in FR19, since two baths at different temperatures are jointly active. No loop arises.

## Comparison

F01–F03 agree with the author: theorem, β = 0, degenerate ground level, one copy, 19 and 10 copies. The classical proof holds. The exchange of equal-measure sets in a standard atomless space is standard, and the argument uses it correctly. The claimed equivalence with the thermal weight is right once NZT is added. The findings are below.

## Findings

1. **ERROR (F05, experiment).** "A state that one molecule's internal levels would not betray as a source of work" is false under this run's own theorem. At 20 K the J = 2 para level has a weight set by the 20 K translation, so J = 0, 1, 2 do not share one β. If J = 2 is exactly empty, F02 step 1 excludes the state too. In a rigid rotor (energies 0, 2, 6), |1111⟩ has energy 8 and lies above |2000⟩ with energy 6, yet is far fuller. So four molecules already give work, and with the measured-order gaps (170.5 K, 510 K) three do. The internal state alone fails CPS (with ALU, which flips nuclear spin). Translation and JNT are not needed. Replace the paragraph. The state is in fact a natural passive, not completely passive, state whose activating operation is not available.

2. **GAP (classical ALU row).** "All maps, not only Hamiltonian flows: UNRESOLVED" can be decided in part. Take a phase space with two disjoint pieces (a fixed label), H the same on both, and ρ = c_j e^{−βH}/Z on piece j with c_1 ≠ c_2. Every Hamiltonian flow of n copies keeps each label word. On that set ρ^⊗n is a constant times e^{−βΣH}. So no flow draws work, for any n, and ρ is not canonical. Hence all maps (or a connected phase space) is NEEDED. For a connected phase space the flows probably suffice (Katok's lemma on approximating exchanges; search result only, [a paper quoting it](https://arxiv.org/pdf/math/0501143), not opened). That part stays unresolved. The FR29 replacement rests on this clause.

3. **ERROR (F04 count, case page §2).** "Three entries give way" does not hold for CSB. FR31 (CSB NEEDED) and FR38 (CSB used to name the forces) use the same ledger entry and were not checked. By the plan's rule CSB is not removed. FR31 should follow under CPS + NZT, since it uses thermal states at T > 0. FR38 needs more care: with a conserved particle number and all unitaries, CPS gives no free chemical potential. So at present CAN (FR19, FR30) and CWT (FR20) can be replaced, at the price of CPS, NZT, ALU, ICP and, for one T, JNT. The list gets longer, not merely "not shorter".

4. **GAP (row "joint demand for every number of copies").** The 19/10 pair shows that one copy each, or any fixed number below it, is not enough. "Every" needs a model for each N. It exists: equal gaps and excited/ground ratios 2^{−N} and 2^{−(N+1)} pass N copies each and fail for more. Add it.

5. **GAP (missing row).** The case table omits MES (and QM), premises of F01. MES is NEEDED for the equivalence: if a reset to the ground state is an allowed motion, a thermal state gives work, so no thermal state passes.

6. **GAP (F03 premises).** The proof writes ρ_C = ρ_A ⊗ ρ_B. Independence of the two systems is not in the premise list. It can be dropped: apply F02 to the actual joint state ρ_AB and, above the ground space, the thermal form factorises. State either the premise or this stronger result.

7. **GAP (FR19 coverage).** CPS gives only β ∈ [0, ∞). FR19 also states results for baths of negative temperature (its section 4, and the row on the hot temperature). CAN with β < 0 is not supplied. Say that the replacement covers the positive and infinite temperature domain only.

8. **GAP (FR42, in the author's favour).** CPS + NZT on the space of compositions with the given atom totals gives every composition weight. So RCH, a NEEDED entry of FR42, also follows. F04 notes the strength but does not count it. The restriction to fixed atom totals should be stated.

9. **GAP (checks).** In F02.py the loop for ADE cannot fail: it sorts the weights, sets energy = −weight and asserts that the list is sorted. It does not build (ΣK)². F04.py tests two-level baths only, not any replacement in the table.

10. **WORDING (F02).** "The plan's hint was not confirmed": PLAN.md contains no hint about bounded densities.

11. **WORDING (F05).** "If N = H, every state diagonal in energy passes": operations that keep H change no mean energy, so every state passes.

12. **WORDING (F01).** ALU is defined on the common eigenbasis of H and ρ, which step 1 has not yet shown to exist. Define it on finitely many eigenvectors of H.

13. **WORDING (case page §1; F04).** The Kelvin sentence is from memory, not from the cited account (sources.md says so; the page does not). The FR20 "atoms of unequal size" case is covered by the classical theorem if each atom is an image of an atomless set; say that this refinement is the missing assumption.

## Verdicts on the premise rows

| row | review |
|---|---|
| CPS | NEEDED: confirmed |
| every number of copies | NEEDED: confirmed (4,3,1 and the family with r(1+ε)) |
| copies independent (ICP) | NEEDED: confirmed; the mixture keeps the others |
| every unitary (ALU) | NEEDED: confirmed |
| energies add (ADE) | NEEDED: confirmed for the formal model; its check is vacuous (9) |
| NZT | NEEDED: confirmed |
| JNT | NEEDED: confirmed |
| joint demand for every number | NEEDED: true, proof of "every" missing (4) |
| [ρ, H] = 0, T not negative | REDUNDANT: confirmed |
| large system, bath, shell, reversal, nondegeneracy, commensurability | REDUNDANT: confirmed |
| bounded classical density | REDUNDANT: confirmed |
| discrete quantum spectrum | UNRESOLVED: agreed |
| all maps, not only Hamiltonian flows | NEEDED for a disconnected phase space; UNRESOLVED for a connected one (2) |
| MES, QM | row missing (5) |

The ADE model for two systems (F03) joins energies in a way that also breaks additivity among copies of one kind. It is acceptable only as a formal model.

## Experiment

Normal hydrogen says nothing about whether CPS forces thermal states. No operation is applied and no work is measured. CPS is a condition on a state, and this state does not meet it. It does show that a state can last for days without meeting it, because the needed operation is slow or absent. One search found no experiment that draws work from several copies of a passive state. So it is best to say that nothing opened separates the premise from its alternatives. The quoted numbers (0.72 ± 0.01, 4 %, 0.27–0.30, ±8 %, 0.0014, calibration on x = 0.75) agree with the source's text.

## Case page

The short answer is readable and names the NEEDED premises of the quantum result. It does not overclaim: it says that no system is shown to reach such a state. Fix findings 2–5 and 7 in the table and count. Update "not yet reviewed".

## Weakest step

The price (F04). The theorem is sound. The replacement in the earlier cases is incomplete for CSB, and its reach depends on ALU, which in the classical and conserved-number cases decides the result.

## Second round (2026-12-24)

The author accepted all thirteen findings and wrote [P159](../../papers/P159/paper.pdf). I read the revised notes, the case page, the paper source, the registry and the final equations. `check.py` passes. The first round above is unchanged. One code comment now names finding 4.

### First-round findings

| finding | status |
|---|---|
| 1 hydrogen | resolved; see R6 for the paper's wording |
| 2 classical maps | resolved; the two-piece model is sound; see R4 |
| 3 price | resolved; see R2 and R3 |
| 4 every number of copies | resolved; the family and its proof are correct for all signs of k and l |
| 5 MES, QM rows | resolved for MES; the QM row is wrong, see R1 |
| 6 independence of two systems | resolved; F02 applies to any joint state |
| 7 FR19 reach | resolved |
| 8 FR42, RCH | resolved |
| 9 checks | resolved; the (ΣK)² check now has a failing control |
| 10, 11, 12, 13 wording | resolved |

### Points asked for

**Classical row.** The two pieces keep every other premise. Flows of n copies keep each label word, and on a word the state is canonical. Maps between pieces draw work. NEEDED (disconnected) and UNRESOLVED (connected) are right.

**Price.** FR31 is covered: its limit uses T > 0 only, and JNT with a bath gives the bath's T. FR38 is rightly left open. CSB stays. CAN and CWT can leave on β ≥ 0. FR19's negative-temperature statements go with that restriction, as the page says.

**Rotor gaps.** A source was opened: the [NIST WebBook constants for H₂](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Units=SI&Mask=1000) (ground state: B_e = 60.853, α_e = 3.0622, D_e = 0.0471 cm⁻¹; footnote value B₀ = 59.3362 cm⁻¹). E = B₀J(J+1) − D_eJ²(J+1)² gives 170.5 K and 509.8 K, using D_e for D₀. So the gaps need not be dropped. Cite this source, write 509.8 (not 509.9), and remove "from memory" in F05, sources.md and the paper. The three-molecule inequality keeps a margin of 1.7 K.

### Remaining items

- **R1. ERROR (case page §2, row QM).** "Quantum density operators: REDUNDANT" is not proved. A classical theorem is a second setting, not a proof without QM. The next row says other state spaces are UNRESOLVED. Merge the two rows: UNRESOLVED; classical states can replace quantum ones.
- **R2. ERROR (paper abstract).** "Four earlier reconstructions assume the weight." The paper's own table has seven (FR19, FR20, FR29, FR30, FR31, FR38, FR42).
- **R3. ERROR (count; F04, case page, paper).** JNT is counted beside CPS. F03's proof says JNT is CPS for the pair. So it is the same entry applied to a composite system. CWT uses that application. The new entries are CPS, NZT, ALU and ICP: four for two. The list still gets longer. "Up to five" should be four.
- **R4. WORDING (case page, short answer).** "A classical system also needs every measure-preserving map" claims too much for a connected phase space. Write "may need ... : on separate pieces of phase space flows are not enough". Also say that the copies are worked on together; the words "taken together" were lost, and without them a reader may think of one copy at a time. "Pass the test only if the allowed motions preserve the count" claims necessity for every such motion; write "pass because ...; a reset would break this".
- **R5. GAP (row "energies of the two systems add").** The squared model also breaks additivity among copies, which is a separate row, so by the plan's rule it does not show NEEDED. A better model does: join with H = ΣH_A + (β_B/β_A)ΣH_B (β_A > 0). Copies of each kind still add, the joint state is canonical for this H, and no number of copies gives work. The verdict then stands. F03, the case page and the paper should use it.
- **R6. WORDING (paper F05; F05).** "J = 2 is filled according to 20 K" is an assumption. The paper's body states it as fact; its limits say only "not measured". Write "assumed". A catalyst does flip nuclear spins, but it releases heat and draws no work, so it is not an instance of ALU; "as a catalyst does" should say this.

No claim of novelty or of measured work was found. The short answer and the paper both say that the list gets longer, and the short answer names CPS, every number of copies, ICP, ALU, ADE, MES, NZT, JNT and the classical clause.
