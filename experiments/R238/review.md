# R238 independent review

2026-12-24. Reviewer of [R238](RUN-001.md) (FR18). The targets were derived from the [plan](PLAN.md) before the notes were opened. Checks: [review_independent.py](review_independent.py), replay `.venv/bin/python experiments/R238/review_independent.py`. The author's `check.py` was rerun and ends with PASS R238.

Verdict: the bath formula, the Pexider route, the finite lattice theorem, the driven ring and the Rényi/Tsallis witnesses hold. Three statements are false as written (E1, E2, E3) and one premise verdict is wrong (E4). One UNRESOLVED verdict can be closed (N1).

## ERROR

**E1. F04 theorem: probes near zero do not fix r.** PRB gives three-state probes with gaps x, y near zero. Cauchy's equation then holds only locally, so r = e^{−βx} only for small |x|. Countermodel: r(x) = e^{−x} for |x| < 1 and e^{−2x} for |x| ≥ 1 (units with β = 1). Every probe with |x|, |y| < 1/2 balances. A coupled two-level system with gap 5 balances trivially and has π₁/π₀ = e^{−10}, not e^{−5}. KER, DBL, RDE, UNI, PRB and MSR all hold. So "π_a ∝ e^{−βE_a} on every coupled system" does not follow. Fix: state PRB for all real x, y (then the proof is complete), or restrict the result to systems joined by small-gap transitions. The sentence "a probe with the same gaps fixes r(2) = x²" needs the same fix.

**E2. "Incommensurate levels: any weights pass."** (FR18 §4; also the F02 outcome line.) Levels 0, 1, 2, √2 are incommensurate, yet 0 + 2 = 1 + 1 forces f₁² = f₀f₂. The same holds for 0, 1, √2, 1+√2. Any weights pass only when no integer relation exists, that is r = d − 1. Correct text: "if the level differences are not all commensurate, not every weight set that passes is exponential".

**E3. "Forced iff one lattice" needs finitely many levels.** (RUN-001, F02 line; F05 and FR18 should not inherit it.) F02.md states the theorem for d levels and is correct there. RUN-001 drops "finitely many". Levels −1/n² (or 1 − 1/n) have rank r = 1 and no common lattice. Each finite subset lies on a lattice, so the exponential is still forced. For a general discrete spectrum the condition is r = 1: all differences are rational multiples of one another.

**E4. ONC is not an independent NEEDED premise of the bath route.** (F05, FR18 table.) F05 says that the charge countermodel keeps all other premises of F01. It does not keep PRD. PRD says that the bath count depends on E_b only and not on s. In the lattice gas the states (0,0) and (0,1) leave the same E_b and have different bath counts. PRD therefore implies ONC: ONC is REDUNDANT under PRD. The countermodel shows that PRD is needed. Fix: say that ONC is the content of PRD for conserved charges, or split PRD so that the charge case is not already excluded.

**E5. Key collision.** `ONC` already means "The wave has one component" in `reconstruction/premises.json`. Use another key.

## GAP

**N1. Continuity in the entropy route is NEEDED, not UNRESOLVED** (with the axiom of choice, as for the MSR countermodels). Let d be a nonzero real derivation (additive, d(xy) = x dy + y dx, zero on rationals), c > 0, and

H(p) = −Σ p ln p − c Σ d(p_i)²/p_i (term zero at p_i = 0).

- K4: with Σ_j q_j = 1 and Σ_j d(q_j) = 0 the cross term cancels, so the identity is exact.
- K3 holds. K2 holds: H(p) ≤ Shannon ≤ ln n, and d(1/n) = 0. K1 fails only in continuity.
- Levels 0, 1, 2, mean U transcendental, t = p₁, V = 2U − t − U². The smallest Σd_i²/p_i allowed by Σd_i = 0, Σ i d_i = d(U) = a is a²/V. So H ≤ F(t) = S(t) − c a²/V. F is strictly concave.
- Take t* algebraically independent of U with p₁² < p₀p₂, set c = −V² ln(p₁²/(p₀p₂))/(2a²) > 0, and set d(t*) = a t*(1−U)/V. Then H(p*) = F(t*).

So p* is the unique maximizer under MXE and CNS, and p₁²/(p₀p₂) = e^{−2ca²/V²} ≠ 1. It is not exponential. K2, K3, K4, MXE and CNS all hold.

**N2. F02: the discrete countermodels do not keep POS as written.** POS asks for positive Lebesgue measure in energy. A finite spectrum has none. State POS with respect to the reference measure of the spectrum.

**N3. F02 CTM: what "fill an interval" must mean.** The a.e. step moves "almost every state" to "almost every energy". This needs the energy image of the state measure to be equivalent to Lebesgue measure on I_i: no atoms, no singular part, positive density a.e. State it. Also worth one line: connectedness is essential. For two bands [0,1] ∪ [10,11] and two copies the sum bands [0,2], [10,12], [20,22] are disjoint. Then w = c₁e^{−βE} on one band and c₂e^{−βE} on the other passes with any c₂/c₁.

**N4. F04 "RDE holds exactly when the bath count is exponential"** is false for one system. With distinct gaps (levels 0, 1, √2) any Ω_B gives a ratio that depends on the gap only, as F04 itself says two paragraphs earlier. It is true for RDE with one ratio function across all systems, at all energies.

**N5. F01 limit of P.** Pointwise convergence of ratios gives P → e^{−βε}/Z for finitely many part states. For an infinite or continuous part add a domination condition on the normalizing sum.

## WORDING

- W1. F01, RUN-001, FR18: "ln Ω_B locally straight" is stronger than LNR. Only the sampled values Ω_B(E−ε_s) matter. Example: ln Ω_B = βE + cos(2πE/δ) is not straight and gives an exact exponential for a part whose gaps are multiples of δ. Say "straight on the energies the part samples". The page is otherwise honest that LNR is the result restated: F01 says "It does not explain anything by itself", and the table says "equivalent to the result".
- W2. FR18 opening sentence omits the premise that the bath states do not depend on the part's state (PRD) and the closed-system premise.
- W3. FR18 §5 and F05 omit that one temperature fitted to the second state gives k_BT = (0.38 ± 0.01)μ with reduced χ² ≈ 25 (opened source). Without it, χ² ≈ 6 reads like a good fit. It is not: the two-temperature model also fails, less badly. The authors need about 10 multipliers (lowest 9 modes plus one) for χ² near 1. The other quoted numbers, the 150 runs, the bootstrapping and the tenth-order statement match the source.
- W4. F05 lattice gas: E and Q are totals of part plus bath, not "the bath has … Q particles and energy E". The ratios are right with totals.
- W5. F02 MSR: under "weights are densities", measurability is part of the definition. "NEEDED for the functional equation" should not read as a physical premise in the FR18 table.
- W6. F03: for q < 1 the exponent 1/(q−1) is negative and the maximizer is interior, so write the bracket as positive, without [·]_+.
- W7. F01.py says that the SUM countermodel's second difference "cannot cancel". βE − β(E−1) + ... vanishes at one value of E (β(E−1) = −2 ln 2). It is non-zero for E ≥ 1 and β > 0. Harmless.

## Points attacked that held

- Pexider covering argument: Steinhaus gives an interval; a maximal interval J with W > 0 a.e. forces positivity on (max(0,a−L), min(L,b)) on each side; the sum of these strictly extends J unless J is everything. Complete, given N3.
- Levels 0, 1, √2: free at every n. Levels 0, 1, 3 with two copies: six distinct totals, free; forced at three copies. Levels 0, 1, N need N copies, so no single n works for all lattice spectra. "Large n" means large enough for the spectrum.
- Finite-bath results (power law n/2 − 1, binomial ratio, fixed-M failure).
- Driven ring (56,22,5)/83, current 6/83, factorization (F−1)(F−x²−x+1), uniform state with a current at F = 5/16, x = 3/4. It is exponential with β = 0, not with the bath's β.
- r(x) = 2^{−x³}, and the UNI, PRB and RDE countermodels.
- Rényi/Tsallis: same maximizer, (11,8,5)/24, strong-additivity and two-bit witnesses. K2 and K3 countermodels.
- Shore–Johnson: F03 assumes nothing from it and calls it imported and disputed. The two abstracts were opened and match. The 1980 paper was not opened by anyone.
- PRD (independence of bath states): the countermodel a = (1,3,1) keeps CLS, SHL, EQW, SUM and LNR. NEEDED stands. As F01 says, a_s can be renamed a degeneracy or a free energy.

## Verdicts on the FR18 table

| route · premise | author | review |
|---|---|---|
| bath · equal weight | NEEDED | agree |
| bath · sharp energy | NEEDED | agree |
| bath · additive energy | NEEDED | agree |
| bath · bath states independent of the part | NEEDED | agree |
| bath · ln Ω_B locally straight | NEEDED (equivalent) | agree, reword (W1) |
| bath · complete closed system | UNRESOLVED | agree |
| composition · joint weight in total energy | NEEDED | agree |
| composition · each weight in own energy | REDUNDANT | agree, proof complete |
| composition · factorization | NEEDED | agree |
| composition · additive energy | NEEDED | agree |
| composition · continuum | NEEDED | agree (N2, N3) |
| composition · measurable, nonzero | NEEDED | agree (N2, W5) |
| entropy · strong additivity | NEEDED | agree |
| entropy · expansibility; max at uniform | NEEDED | agree |
| entropy · continuity | UNRESOLVED | change to NEEDED (N1), or keep UNRESOLVED until the author checks N1 |
| entropy · state maximizes entropy | NEEDED | agree |
| entropy · mean energy only constraint | NEEDED | agree |
| dynamics · five premises | NEEDED | countermodels agree; the theorem they test needs PRB for all gaps (E1) |
| dynamics · Markov motion | UNRESOLVED | agree |
| all · no other exchanged charge | NEEDED | disagree: REDUNDANT under PRD in the bath route (E4). "all routes" was not tested |

The last row says "all". F05 treats the bath route only.

## Second round

2026-12-24. Read: the revised F01–F05, RUN-001, the [case page](../../reconstruction/FR18.md) and [P127](../../papers/P127/paper.tex) with its registry, README and final equations. The first round above is unchanged. [review_independent.py](review_independent.py) now also checks R1, R2 and R3.

Verdict: the first-round findings are repaired in substance, and the continuity argument is correct as written. The repair of E1 broke one countermodel (R1). One statement that follows my own first-round E3 is wrong (R2). Fix R1–R3 before publication.

### The five questions

1. **Continuity (N1).** Correct. K1 and K3: d(0) = 0. K2: H ≤ Shannon ≤ ln n, attained at uniform. K4: the cross term is 2 dp_i Σ_j dq_{j|i} = 2 dp_i d(1) = 0, also with zero entries. Existence and uniqueness: H ≤ F(t) on the whole closed segment (a vanishing p_i only restricts the minimum), F is strictly concave, H(p*) = F(t*). Choice is used once, to extend d from a transcendence basis containing U and t*; the order U, t*, a, c, d is consistent. Missing: 0 < U < 2 (G1). The countermodel takes negative values of H; positivity is not a listed premise, so this is allowed, but say it (V1).
2. **Measurable, nonzero weights REDUNDANT.** Correct on the continuum: a density is measurable and positive on a set of positive measure, which is all the proof uses. Normalization itself is not used. Two limits. It does not hold for a finite spectrum (R3). And the content has moved into "the distribution has a density with respect to the state measure", which is a physical premise: a point mass on the ground state (T → 0) factorizes, depends on total energy only and is not e^{−βE} with finite β. The FR18 table has no row for it (G2).
3. **Dynamics for all real gaps.** The theorem is now correct: r(0) = 1, r(−x) = 1/r(x), Cauchy on all of R, measurable, so r = e^{−βx}. The level condition is correct for finitely many levels with positive weights. For infinitely many it is only sufficient (R2). The RDE countermodel no longer satisfies PRB (R1).
4. **No other exchanged charge.** PRD is the right parent. If a conserved Q with fixed total is exchanged and q_s differs between states, a bath state with Q_B goes only with q_s = Q − Q_B, so not every part state goes with every bath state. PRD therefore excludes it. REDUNDANT, bath route only, is correct.
5. **Case page and paper.** The short answer is right for a large bath and readable without the project. One addition would help (V2). The experiment numbers match the source. The paper does not claim more than the notes, except where R1–R3 repeat there.

### ERROR

- **R1. The countermodel for "ratio depends on ΔE only" breaks PRB as now stated.** (F04 table, paper F04 table, FR18 row "each NEEDED".) It is a finite two-level bath. Such a bath exchanges only multiples of its quantum and has finitely many energies, so it cannot be probed by three-state systems with all real gaps and all three transitions. The verdict NEEDED survives with another model: k_ab/k_ba = φ(E_b)/φ(E_a) with φ(E) = 1/(1+E²). One measurable function of (E_a, E_b) serves all systems, balance holds with π ∝ φ(E_a), probes exist at all gaps, the ratio is not a function of the gap and π is not exponential.
- **R2. "For infinitely many levels the condition is again r = 1."** (F02, paper, RUN-001 E3 row; I proposed this wording in E3 and it is wrong under the density premise.) r = 1 is sufficient for any discrete spectrum. It is necessary for finitely many levels. For infinitely many it is necessary only if normalization is dropped. Counterexample: levels 0, 1 and E = k + frac(±k!√2), k ≥ 2. Here r = 2. Write E = n + b√2 with b = ±k!. A passing weight has ln w = −βn − γb = −βE + b(β√2 − γ). If γ ≠ β√2, one sign gives terms e^{+k!|β√2−γ| − βE} and the sum diverges. So every normalizable passing weight is exponential. Fix: "for infinitely many levels r = 1 still suffices; a common spacing is not needed".
- **R3. "Measurability and nonzero weights come with the definition of a density."** (Paper F02; F02 premise list.) For a finite spectrum a density may vanish on levels. Levels 0, 1, 2 with w = (1,0,0) pass the two-copy test. The discrete theorem assumes every w_i > 0. State that assumption for the discrete case; the REDUNDANT verdict is for the continuum.
- **R4. The registry and the paper number the assumptions differently.** In `registry.json`, A04 is the declared maximization, A05 the rates and A06 the charges. In the paper, A03 includes the maximization and A04 is the rates, with no A05 or A06. Align them.

### GAP

- **G1.** F03 and the paper need 0 < U < 2 for the transcendental mean, so that t = p₁ has a range.
- **G2.** Add to F02 and FR18 the premise "a density with respect to the state measure", verdict NEEDED (point mass at the ground state), or say in the redundant row that it rests on that premise. The paper's A02 does not list densities at all, while the registry's A02 does.

### WORDING

- V1. F03: say that positivity of H is not assumed and that the countermodel is negative at some points.
- V2. FR18 short answer: add that the total energy is fixed, and say "each state of the part has a weight".
- V3. F04: "It has content where gaps repeat or add up, which is the lattice condition of F02" is not right. Gaps of any three-state system add up, and with distinct gaps the rule is empty. F02's condition concerns many copies. Say: "where the same gaps occur again, in this system or in another".
- V4. FR18 §4: "Discrete levels whose differences are not all commensurate" needs "finitely many" (see R2).
- V5. README of P127: "has a weight equal to the count" should be "proportional to", with additive energy and independent bath states named.
- V6. Paper: "STO", "P119/F01", "R230" are not explained for an outside reader. "See the review [4]" can be read as the internal review. "Two states of equal energy differ in weight" holds off the line 2ν − e = 1 in the limit.
- V7. Paper, continuity paragraph: say that terms with p_i = 0 are zero and that d is prescribed on a transcendence basis containing U and t*.
- V8. The paper and RUN-001 say the redundancy change is unreviewed. It is now reviewed (question 2).

For the coordinator: NXC is not yet in `reconstruction/premises.json`.

### State of the first-round findings

| finding | state |
|---|---|
| E1 probes near zero | resolved; new defect R1 |
| E2 incommensurate levels | resolved; add "finitely many" in FR18 §4 (V4) |
| E3 one lattice | resolved for finite spectra; the infinite case is wrong (R2, my wording) |
| E4 charge premise | resolved |
| E5 key | resolved in the run; premises.json pending |
| N1 continuity | resolved (G1, V1, V7) |
| N2 POS | resolved by replacing it with densities (R3, G2) |
| N3 connected continuum | resolved |
| N4 RDE and exponential bath | resolved |
| N5 limit of P | resolved |
| W1–W4, W6, W7 | resolved |
| W5 measurability | resolved on the continuum (R3) |

### Verdicts that change

No NEEDED or REDUNDANT verdict is overturned. "Measurable, nonzero" stays REDUNDANT on the continuum (G2). "Ratio depends on ΔE only" stays NEEDED, with the model of R1.
