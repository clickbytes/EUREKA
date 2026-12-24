# R250 / FR30 · independent review

2026-12-24. The five targets were derived from [PLAN.md](PLAN.md) before the author's notes were opened. Own checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## Reviewer derivation

**F01.** Product start `ρ_S ⊗ g`, unitary or Liouville motion. Entropy is unchanged, so `S_S + S(g) = S_S' + S(ρ_B') − I`. With `S(ρ_B') = S(g) + βQ − D(ρ_B'‖g)` this gives `βQ = −ΔS_S + I + D`, `Q` gained by the bath. It holds for any finite `β`. The sign of the bound on `Q` follows the sign of `β`. With `V = 0` at both ends, `W − ΔF = kT(I + D)`. In finite dimensions `I = D = 0` forces equal spectra of `ρ_S` and `ρ_S'`, so the bound is strict if `ΔS_S ≠ 0`.

**F02.** `S_S = H(p) + Σp_m s_m` bounds the heat. A logical map does not enter. For one device and a common output state, linearity of `Q` plus the Gibbs variational principle gives `Σ_fibre exp(−(βQ_m − s_m + s')) ≤ 1`. For a bare bit, `⟨e^{−βQ} 1_success⟩ = ½` follows from unitarity, a canonical bath and the uniform input.

**F03.** Keep the bath marginal canonical: `βQ = S(S|B)_0 − S_S' + I' + D`. With `S_S' = 0` and discrete classical or separable states, `Q ≥ 0`. A nonthermal bath subtracts `D(ρ_B‖g)`. Other additive quantities enter as `Σλ_kΔA_k` with no use of conservation.

**F04.** A finite bath at finite `β` has full rank, so a mixed `S` cannot become pure. Successive swaps give excess of order `1/N`. The optimum is settled below (finding 3).

**F05.** The bound is the FR19 identity with one bath.

## Findings

### ERROR

1. **UNB as written is broken by both IND countermodels.** F02 defines UNB as "the bit, given whatever the eraser can use, has entropy ln 2". The eraser uses the bath. In the CNOT model the bit given the bath has entropy 0. In the `Φ⁺` model it has `−ln 2`. So neither model keeps the other premises. Read literally, UNB also implies `I(M:B) = 0`, which makes IND redundant for a memory without further states. Repair: define UNB as `S(M|Y) = ln 2`, where `Y` is the part of `S` other than the logical value, and the bath is excluded. The IND countermodels then stand. Affects F02, the F05 matrix and the FR30 answer and table.

2. **`⟨e^{−βQ} 1_success⟩ = ½` is false "for any device with a finite bath" (F02).** The note's own hidden-bit map has `Q = 0` and certain success, so the average is 1. Consequence (i) fails too: `βQ ≤ ln 2 − t` has probability 1 at `t = ln 2`, above `½`. The proof assumes that `S` is a bare two-state memory, so that each pair (memory 0, `b'`) has one origin and the weight `½g_b`. State that premise, with CAN and IND. FR30's line on single runs needs the same restriction.

### GAP

3. **The "unresolved" optimum can be settled (F04, RUN-001, FR30 Open).** The answer depends on what "a bath of `N` bits" means. Put `Δ = S_S − S_S' > 0`.

   **`N` independent bits, any gaps, any joint unitary: order `1/N`.** Excess `= I + D(ρ_B'‖g)`, and `S(ρ_B') − S(g) = Δ + I ≥ Δ`. At fixed entropy gain, `D` is smallest for the Gibbs state at a higher temperature `T'`. Along that path `D = ∫(T'/T − 1) dS_B` and `dS_B = C d ln T'`. Each bit has `C = x²q(1−q) ≤ v < 0.4393`, with `q = 1/(1+eˣ)`, so `C ≤ Nv`. Then `T'/T − 1 ≥ ln(T'/T) ≥ (S_B − S(g))/(Nv)`, and

   $$\text{excess}\ge\frac{\Delta^2}{2vN}.$$

   The successive swaps already reach order `1/N`. They are optimal in order.

   **`2^N` levels with a free Hamiltonian: order `1/N²`.** Put `M = N−1`. Take bands `k = 0…M` of `2^k` levels and one spare level. Give band `k` the weight `w_k ∝ (k+1)²(M+1−k)²`. Map `(m, band k, j) → (0, band k+1, 2j+m)` for `k < M`. Send the top band to memory value 1 and complete the permutation with the spare level (weight `w_M/2^N`). The error is `ε ≤ w_M = O(M⁻³)`. The bath distribution is shifted up one band, so `D = Σw_{k−1} ln(w_{k−1}/w_k) + O(M⁻³ ln M) ≤ Σ(w_{k−1}−w_k)²/w_k + O(M⁻³ ln M) = O(M⁻²)`, and `I = O(M⁻³ ln M)`. Hence the excess is `O(1/N²)`. Reeb and Wolf's lower bound gives `Ω(1/N²)`. The script gives excess `× M² → 20.6` for a uniform bit.

   The cited source already helps: its Appendix B (opened by the reviewer) shows the bound is attained by a swap when the memory also has `d` levels, and leaves open exact tightness at fixed memory size. The construction above gives the order, not the constant, for one bit.

4. **The short answer misses an external register.** "The memory's internal entropy does not grow" allows this device: swap the bit into a blank register. All listed words hold and `Q = 0`. F01 puts registers inside `S`, and INT must cover them. Suggested text: "and nothing else that the eraser changes, apart from the bath, takes up entropy (hidden states of the memory or a blank register)".

### WORDING

5. F03, BPS: with `E` fixed and `b → 1`, `kT → 0`, so the bound goes to 0 as well. Fix `β < 0` and let `E → ∞` instead. Then `ε → 0` at fixed temperature and `Q → −∞`.
6. F03 and RUN-001, correlation: the statement needs a pure final state of all of `S` and discrete states. F02's own two-state-cell example has negative heat with no correlation. Continuous classical states can have negative conditional entropy. Entanglement is necessary under these conditions, not sufficient (Werner state `p = ½`, checked). "Classical correlation at most zero heat" in RUN-001 reads as `Q ≤ 0`. Write "can lower the heat to zero, not below".
7. F05: "uses fewer premises (no ADE, no RET)" compares with the Carnot bound. The R242 identity itself used only MES, CAN, IND. Its `D` there is `I + D(ρ_B'‖g)`, not F01's `D`.
8. F03, CAN: these baths have no `β`, so BPS is undefined. Say that `Q < 0` lies below `kT ln 2` at every `T > 0`. The second model is not a reset and breaks only `Q ≥ −kTΔS_S`.
9. F02: "for equal internal entropies" must include the output, `s_m = s'`.
10. F02: UNB, RST, INT are one sufficient way to get `−ΔS_S ≥ ln 2`. They say no more about heat than `ΔS_S` does. Say so.
11. F03, side information: negative heat is cited, not modelled. The inequality only permits it.
12. F05, experiment: the numbers agree with the opened paper (0.72 ± 0.08, 0.25 ± 0.07, `η = 2`, reset to the larger well). It measures work from paths in a feedback-generated potential, not heat. The same paper's reset to the smaller well lies above `kT ln 2`. That is a useful second control for the same logical map.

## Verdicts on the case table

| premise | author | review |
|---|---|---|
| MES | NEEDED | agreed |
| CAN | NEEDED | agreed (finding 8) |
| IND | NEEDED | agreed after finding 1; not established with UNB as written |
| BPS | NEEDED | agreed (finding 5) |
| UNB | NEEDED | agreed, with the repaired definition |
| RST | NEEDED | agreed |
| INT | NEEDED | agreed; must cover registers (finding 4) |
| ADE | REDUNDANT for heat, NEEDED for `W ≥ ΔF` | agreed |
| NXC | REDUNDANT given CAN | agreed |
| large bath, weak coupling, slow or reversible process, memory energies | REDUNDANT | agreed |

## Overall

F01 is correct. The fibre inequality in F02 is correct. The short answer is readable and right after findings 1 and 4. The weakest step is the definition of UNB, on which the IND verdict for `kT ln 2` rests. The numbers for Gavrilov and Bechhoefer were checked in the text. Jun et al. and Bérut et al. agree in the passages searched.

## Second round (2026-12-24)

Read: the revised notes, [RUN-001.md](RUN-001.md), [FR30](../../reconstruction/FR30.md), [P139](../../papers/P139/paper.tex), its registry, README and final equations. The PDF pages were inspected. `check.py` passes. New checks are items 7–9 of [review_independent.py](review_independent.py). The first round above is unchanged.

### Finite-bath proofs, as written

**Independent two-level systems: holds.** `v = 0.43922 < 0.4393`. Any gaps and any joint unitary are allowed, and the memory need not be a bare uniform bit once `Δ > 0` is its entropy fall. The edge cases are harmless: entropy `N ln 2` is reached only at `T' = ∞`, where the integral is finite, and all gaps zero is incompatible with `Δ > 0`. All `8!` permutations for two unequal bath bits satisfy the bound.

**Free `2^N` levels: holds.** `A`, the canonical energies, the permutation count, `f_k − f_{k−1} = M+1−2k`, `f_{k−1} ≤ 2f_k` and `K ≤ 3M(M²−1)/A ≤ 90/M²` are correct (exact check to `N = 256`). `(excess − K) M³/ln M` rises slowly towards about 90, as `h(ε)` with `ε ≈ 30/M³` predicts. The start is the diagonal uniform bare bit. The reset is approximate, and the error is fixed by `N`, not chosen separately. Excess `× M²` tends to about 20.

**Lower bound.** The import is Reeb and Wolf, Theorem 6: product start, thermal bath of dimension `d`, unitary motion, `ΔS ≥ 0`. The system dimension is free, so it covers a single bit. Only their attainment (Appendix B) does not. F04 and P139 say this correctly.

### Premises and countermodels

With `UNB: S(M|Y) = ln 2` and `INT: R = S_S − S(M|Y)` does not rise, the identity `−ΔS_S = S(M|Y) − S(M'|Y') + R − R'` gives the bound. Each model (MES, CAN, IND classical and quantum, BPS, UNB, RST, INT by hidden bit or blank register) now drops one premise only. For the nonthermal bath BPS has no meaning, and the text says so. Whether a hidden copy is filed under `Y` or under `R` changes which premise the model drops, not the bound.

### Rows for W ≥ ΔF

Correct. MES: `W = 0`. CAN: `W = −1/4`. IND: `W = 0`. BPS: `W − ΔF = (I+D)/β < 0` for the inverted swap. ADE: the attractive coupling left on. NXC redundant given CAN and ADE. UNB, RST, INT are not used.

### First-round findings

| finding | status |
|---|---|
| 1 UNB and the bath | resolved |
| 2 single-run average | resolved |
| 3 finite-bath optimum | resolved; order settled, constants open |
| 4 external register | resolved |
| 5 negative temperature limit | resolved |
| 6 correlation and negative heat | resolved, with one new wording item (15) |
| 7 "fewer premises" | resolved |
| 8 nonthermal baths without `β` | resolved |
| 9 equal internal entropies | resolved |
| 10 three memory premises | resolved |
| 11 side information cited only | resolved |
| 12 experiment controls | resolved |

The first bullets of RUN-001 keep the old wrong statements. The correction list below them covers each one.

### Remaining items

**ERROR**

13. P139 ("Unequal memory states" and the final comparison table) and FR30 §4 give `βQ ≥ H(p) + p ln(g₁/g₀)` without internal equilibrium at the start. Without it the formula is false. Take `g₀ = 1`, `g₁ = 4`, `p = ½`, with cell 1 prepared in one known state: the entropy to remove is `ln 2`, not `2 ln 2`. F02 states the premise. Add "internal equilibrium in the cells".

**GAP**

14. The demon (P139 page 5, F05) lists MES, CAN, IND, ADE and omits `β > 0` (BPS), which every "at least" in the table needs. P139 also omits the internal equilibrium of the cells.
15. P139, F03: "the Werner state with weight ½ on Φ⁺". If the weight is the overlap with `Φ⁺`, that state is separable and the claim is false. What is meant is `½Φ⁺ + ⅛·1`, with overlap 5/8. (The first review wrote only "p = ½".)
16. P139, experiment table: the Bérut row has no uncertainty (±0.15 kT in the source) and does not say that the heat is averaged over successful runs, with success below 100 %. The plan asks for quoted uncertainty.

**WORDING**

17. FR30 §4, single runs: add "successful runs of a 50/50 bit".
18. FR30 §4 and the final equations: the orders `1/N` and `1/N²` are for a 50/50 bare bit at a fixed small final error.
19. FR30 short answer: "(no hidden states of the memory and no blank register)" reads as if they may not exist. Write "(neither hidden states of the memory nor a blank register may take it up)".
20. FR30 §4: "never meets the bound" needs `ΔS_S ≠ 0`. "Entanglement: negative heat" should be "can give negative heat".
21. P139, final page: in the comparison table "inverted bath: heat negative" stands under `βQ ≥`, where `βQ` is positive. Write `Q < 0`. The F02 box should name the F01 premises and `β > 0`.
22. F04 and P139: the expression called the memory-0 branch also subtracts the initial energy of the top band. Say so.

### Short answer and claims

The short answer of FR30 is right: the listed conditions are sufficient, and the second sentence does not overreach. It is readable without knowing the project. P139 claims no novelty or confirmation and marks its imports. Apart from items 13–16 I found no claim beyond the evidence.
