# R242 review · FR19 (Carnot bound)

Internal review by a separate worker. It is not peer review. Targets were derived from the plan before F01–F05, RUN-001 and the case page were opened. FR11, FR18 and premises.json were read as inputs. Checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## Result

The main results stand. The F02 identity agrees with the independent derivation, including signs. The F03 balance and the 2ε/15 example are correct. The three-bath countermodel is correct. Two statements are false (E1, E2). One verdict is too strong (E3). One comparison with the experiment is worded wrongly (E4).

## ERROR

**E1. The erasure cost in F03.** "To return the bit to blank one must lower S_S by H(a), which by the same identity sends at least H(a) in units of kT into the baths."

- After the swap the bit is correlated with the used bath bits. The identity cannot be applied to the erasure leg alone. F02 says this itself under "Repeated cycles".
- An eraser that may condition on the used bits needs only H(S|h,c) = (2/5)H(1/3) = 0.255, in units of kT, not H(a) = 0.500. The reversed heat stays in place. H(S|h,c) is reached as a limit: only (h,c) = (1,0) leaves the bit uncertain.
- H(a) is the minimum only for an eraser that couples to the bit alone and a fresh uncorrelated bath.
- The conclusion "over the whole closed cycle the bound holds" is right. Apply the identity to the whole motion from the blank product start with ΔS_S = 0. It gives Σ β_i Q_i = −D ≤ 0.

**E2. "IND is not in either list" (F05, RUN-001, case page first paragraph).** FR18's composition route lists independence (factorization, FAC) as an imported premise, NEEDED. F05 argues only from the shell route ("FR18 treats one closed system with one total energy"). [R238 F02](../R238/F02.md) even notes that two systems never composed under one joint weight may factorize with β_A ≠ β_B. That is IND between the baths. What FR18 does not supply is FAC as a conclusion for two baths at different β, or for the engine and a bath. Suggested verdict: IND has the form of FR18's FAC, without the common-energy premise. It is imported and declared, not derived. It is not "new".

**E3. "Positive temperatures (BPS) NEEDED".** The derivation divides only by β_c. With β_h < 0 < β_c every other premise gives W ≤ (1 − β_h/β_c) Q_h, which is the displayed bound with the same formula. F04's own table says so.

- β_h > 0 is REDUNDANT for the inequality. It is needed only for the bound to be below 1.
- β_c > 0 is NEEDED.
- The F02 countermodel ("one bath, flip it") does not name the second bath. With the inverted bath as source and a positive sink, η = 1 does not exceed 1 − β_h/β_c > 1. State β_h < β_c < 0 (for example β_h = −2, β_c = −1, flip the hot bath). Then W = Q_h > 0 while the bound is negative.
- The ordering β_c > β_h is not used in the inequality either.

**E4. The experiment (F05, case page section 5).**

- "Heat moves from the cold spin to the hot one for 0 < τ < 2.1 ms, while the mutual information falls." The mutual information reaches its minimum near 1.05 ms and then rises (paper, read). In the two-level model the current also changes sign near 1.10 ms. What holds on the whole interval is the net transfer since τ = 0.
- F05 gives 2.15–2.24 ms for the model and then calls 2.1 ms "consistent". 2.1 lies outside that range.
- The corners with |α| = 0.20 are not states: positivity allows about 0.192.
- A fair comparison: the Table SI populations (0.28 ± 0.01, 0.24 ± 0.01) give a model interval that contains 2.1 ms. The paper also samples τ in 22 points from 0 to 2.32 ms, a step of about 0.11 ms. The nominal 2.20 ms is within one step of 2.1 ms.

## GAP

**G1. Cone in the "some linear bound" proof (F01).** CMP gives integer repetition, not a convex cone. The proof silently assumes any positive multiple. It can be filled without a new premise. Let u = Σμ_i g_i + c_0 be a pure upward transfer in the conic hull, with c_0 from conduction and dissipation. Choose N with all Nμ_i close to integers n_i (Dirichlet). Then Σn_i g_i + N c_0 + (N−1)(−u) = u − Σ(Nμ_i − n_i) g_i → u. The left side uses only integer repetition and allowed amounts of conduction. So CLA "also for limits" excludes u. Add these lines, and say that CND allows any amount.

**G2. Exact reversibility and the F02 limit.** F01 proves the temperature function from exactly reversible cycles. F02 supplies them only as a limit, then applies F01. Add the step: if cycles (1, −r_N) and (−1, r'_N) exist with r_N, r'_N → r, the bound argument gives Q_c + r'_N Q_h ≤ 0 (the case that uses reversed copies) and passes to the limit. So exact reversibility is not needed; reversibility in the limit is.

**G3. Negative controls that test nothing.**

- F05.py: `R(1,len(shell)) != R(1,len(shell))**2` compares 1/3 with 1/9 and is not a factorization test. The correct test is P(0,0) = 0 against P_h(0)P_c(0) = 1/9.
- F02.py: the MES, BPS checks (`b - 0 > 0`, `3/4 - 1/4 == 1/2`) are tautologies. No bound is evaluated.
- F04.py: the second squeeze assertion is the first one times β. It does not test D = βΔE.

## WORDING

- W1. F01 CMP countermodel: "(1,∓½)" should read ±(1, −½).
- W2. "A linear bound exists" without reversible engines: if a_h = 0 (possible only for the hottest bath with a_n = 0) the efficiency bound is η ≤ 1. Say "a linear inequality". "REDUNDANT given CND" is a replacement by another premise; label it so.
- W3. F02: "the coarse graining keep the three marginals" is not a partition into cells, so it is not an instance of FR11's T0. Say "the same kind of statement". "Heat capacity enters only through CAN" is unclear.
- W4. F02: the bath Hamiltonians are the same at both ends and are not driven. This is in the formula for H(t) but nowhere in words. "A return to the initial state is enough" also needs H_S to return.
- W5. F02, F04 ADE countermodels have Q_h < 0 or Q_h = 0. They break W ≤ η_C Q_h but not the ratio W/Q_h ≤ η_C, which is stated for Q_h > 0. Run an ordinary swap cycle first and then switch J on: W/Q_h is then as large as wished.
- W6. F04: "part of which is available without any cold bath". All of ΔE is returned by U†. A sharp energy shell is not passive unless it is the lowest one.
- W7. F04 "long-range forces": say that long-range forces inside one bath change nothing in F02. Only a coupling between parts that remains at the ends breaks ADE.
- W8. Case page section 4: negative temperatures with both β negative and source h give no upper bound at all. The list omits this.
- W9. F03: two-qubit classical no-go assumes equal gaps.
- W10. premises.json has no keys yet for FLA, CLA, CMP, DIS, RVE, CND, CAN, IND, RET, BPS (coordinator task).

## Is the short answer right and readable?

Right as a sufficient statement, with means and Q_h > 0 understood. It is mostly readable. Fix these points:

- "both temperatures are positive": only the sink needs it (E3).
- "neither the arrow result (FR11) nor the Boltzmann result (FR18) contains as listed": false for FR18 (E2), and "as listed" means nothing to an outside reader.
- Define T_c and T_h, and say "on average".
- "does not use up its own free energy" should say "free energy at the cold temperature".

Suggested last sentence: "None of this needs a large system or a reversible engine. That the baths and engine start uncorrelated is assumed, not derived."

## Verdict per premise (case page table)

| route | premise | author | review |
|---|---|---|---|
| classical | FLA | NEEDED | Agree. The countermodel breaks η = 1 − r, not the heat inequality |
| classical | CLA | NEEDED | Agree |
| classical | CMP | NEEDED | Agree; all other premises hold (W1) |
| classical | DIS | NEEDED | Agree; model checked, DIS fails for both baths |
| classical | RVE, for one Θ | NEEDED | Agree; three-bath model checked. Reversibility in the limit suffices (G2) |
| classical | RVE, for a linear bound | REDUNDANT given CND etc. | Agree after G1; it is a replacement (W2) |
| classical | regularity, engine size | REDUNDANT | Agree |
| statistical | MES | NEEDED | Agree as tested. Weaker form suffices: preserve the uniform state |
| statistical | CAN | NEEDED | Agree |
| statistical | IND | NEEDED, new | NEEDED agrees. Origin: form of FAC, imported (E2) |
| statistical | RET | NEEDED | Agree |
| statistical | ADE | NEEDED | Agree (W5) |
| statistical | BPS | NEEDED | Split: β_c > 0 NEEDED; β_h > 0 REDUNDANT for the inequality (E3) |
| statistical | CLA, RVE, large baths, weak coupling, time reversal | REDUNDANT | Agree |

## Other points asked

- A reversible engine: needed for one temperature function in the classical route (in the limit), not for some linear inequality given conduction, not at all in the statistical route.
- "Dissipation of work" countermodel: a consistent negative-temperature world with a = (−2, −1). Correct.
- Strictness: correct. D = 0 leaves both bath marginals unchanged. It holds for one cycle and for any chain treated as one motion. The swap sequence is correct; D → 0 with Q_h bounded away from zero (x_b > 0).
- RET direction: correct. ΔF_S ≥ 0 at the cold temperature is what the algebra needs.
- One-state cells: correct that CEL then restricts nothing. E-185 is not affected: the bound T0 is then an equality, and the rise condition C2 fails.

## Second round (2026-12-24)

Read: the revised F01–F05, the Python checks, RUN-001, sources.md, the case page, P131 (all pages, registry, README). `check.py` passes. It now includes the reviewer script, extended with checks 8–10.

### Outcome

No false result remains in the run notes or the case page. E1–E4 are resolved. A few smaller items remain, most of them in P131.

### The five points

1. **G1.** The Dirichlet step is correct. The cycle Σn_i g_i + N c_0 + (N−1)(−u) uses whole copies and equals u minus an error that goes to zero. For infinitely many basic cycles the closed-cone assumption is a stated sufficient premise. One order point remains (S2-W1).
2. **G2.** Correct for the bound. With n/m strictly inside the interval, y > 0 and W^tot > 0 are strict, and both signs of n use a cycle whose heats converge. The range is not fully carried over (S2-G1).
3. **Erasure and independence.** Correct. The paper sums over all baths. H(S|h,c) is the right lower value for a fresh bath with h and c unchanged. IND is now "imported, assumed", with the form of FAC.
4. **BPS.** β_c > 0 NEEDED: agree. The countermodel with β_h = −2, β_c = −1 keeps every other premise. β_h > 0 REDUNDANT for the inequality: agree. The derivation never divides by β_h.
5. **Experiment and case page.** The claims on the experiment match the paper that was read: net transfer, mutual information minimum near 1.05 ms, 2.09–2.25 ms from the supplement populations. The short answer is right. It is readable without knowing the project.

### First-round findings

| finding | status |
|---|---|
| E1 erasure cost | Resolved (see S2-W2) |
| E2 origin of IND | Resolved |
| E3 BPS | Resolved |
| E4 experiment | Resolved |
| G1 cone | Resolved |
| G2 limit | Resolved for the bound; S2-G1 |
| G3 empty checks | Resolved. In F02.py the inverted population 3/4 does not correspond to β_h = −2; review check 10 uses the matching value |
| W1 | Resolved |
| W2 | Resolved |
| W3 | Resolved |
| W4 | Resolved |
| W5 | Resolved; the model W/Q_h = 1/2 + \|J\|/(15 Q_h) was rechecked |
| W6 | Resolved |
| W7 | Resolved |
| W8 | Resolved |
| W9 | Resolved |
| W10 premise keys | Open, coordinator |

### Remaining items

**ERROR**

- S2-E1. P131, table "Comparison by model": "1 − a_h/a_c, not tight". This is false as a general statement. The note says the a_i *need not* be attained. In the three-bath model (9, 12, 24) attains r_32 = 3/4 and (8, 12, 16) attains r_31 = 1/2. Write "not necessarily tight".

**GAP**

- S2-G1. F01, P131 page 2 and A01: with reversibility only in the limit, "0 ≤ r < 1" does not follow from the exact Clausius statement. Model: conduction (1, −1) and cycles (−1, 1 − 1/N) that consume work 1/N. Exact CLA holds, and r = 1 for two different baths, so Θ is not strictly increasing. The bound Q_c + r Q_h ≤ 0 still holds. Fix: assume CLA also for limits here, or assume r < 1. F02 is not affected, since there r = β_h/β_c < 1.
- S2-G2. P131 page 3, "One scale does not": only the certificate (8, 12, 16) is given. It proves r_32 ≥ 2/3, not 3/4, and it does not show that E_21 and E_31 cannot be reversed. Add (9, 12, 24) for baths (3, 2, 1), as F01 does.
- S2-G3. P131 abstract and README: the bound is said to follow from preserved count of states, additive energies, canonical baths and an uncorrelated start. It also needs A05 (free energy does not fall, β_c > 0). The identity needs neither. Add A05 to both sentences.

**WORDING**

- S2-W1. F01 and P131 page 3: Dirichlet is applied to a general u, which the two-bath Clausius statement does not yet exclude. Say that the same approximating cycles, plus conduction, tend to λ_j u_j. Or reduce to λ_j u_j first.
- S2-W2. F03, "The cost": the displayed β_h Q_h + β_c Q_c = −D holds for an eraser that touches only S, h, c. The next paragraph uses a fresh bath. Write Σ β_i Q_i over all baths, as P131 does.
- S2-W3. F02 and P131, "The bound is approached": after the change of BPS, state that the construction takes 0 < β_h < β_c and x_b > 0.
- S2-W4. P131 page 5: "[3]" follows the two-qubit rotation numbers. They are this run's arithmetic, not Micadei's. Move the citation or say "compare [3]".
- S2-W5. Case page section 5: "the correlation is used up to about 1.05 ms" can read as "exhausted". Say "the mutual information falls until about 1.05 ms and then grows".
- S2-W6. Case page: the answer has four sentences. The worker brief asks for a two-sentence answer first. The content is right.

### Verdict table

The revised case page table agrees with the review in every row.
