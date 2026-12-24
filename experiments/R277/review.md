# R277 · Independent review

2026-12-24. Internal review by a separate worker, not peer review. The targets were derived from [PLAN.md](PLAN.md) before the notes were read. Checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## Derivation before reading

F01: a trace-class e^{−βH} is bounded, so a floor follows. It fails classically (narrow dips) and for infinite systems without a density operator. F02: with all unitaries, unbounded H lets a state be moved down, so bounded work is equivalent to a floor; restrictions break it. F03: a floor in all frames is E ≥ c|p|; relativity alone allows the past sheet and tachyons. F04: a thermal premise implies a floor for the sector it covers, so a swap is at most one for one. These agree with the author on the mathematics. The differences are in how premises are split.

## Findings

1. **ERROR · F03 and FR54: CPM is redundant given FUT as written.** FUT reads "All parts have E ≥ 0 rather than E ≤ 0". With REL this holds in every frame. A state with 0 ≤ E < c|p| has a boost with E < 0. So REL, FIN, FVL and FUT imply CPM. The tachyon does not satisfy FUT, so it is not a countermodel that keeps the other premises. The sentence "Making all the energies positive needs two more assumptions ... Both are needed" is false as written. FUT alone does it, and FUT is essentially the floor itself (positive energy of all parts is a forbidden input of the plan). Repair: word FUT as "all parts whose P is causal share one time direction", which presupposes a causal P, and say that CPM with FUT is the conclusion E ≥ c|p| with a chosen sign, assumed. The verdict "CPM ⇒ one sign on a shell" is unaffected. It also uses a connected shell that avoids P = 0, which the FR54 table omits.

2. **ERROR · F01 and FR54: the GEN countermodel also breaks CSB as stated.** CSB is "e^{−βH}/Z exists" with H the energy. For H = ω(n₁−n₂) it does not exist; only e^{−βK}/Z does. The proof in §1 uses only that e^{−βH} has finite trace and never uses GEN. So with the premises as tabulated GEN is not a separate premise. Repair: CSB = "a normalisable Boltzmann weight e^{−βK}/Z exists for some self-adjoint K", GEN = "K is the energy that moves the system". Then the model keeps CSB and breaks GEN only. The same model is used for "CSB NEEDED", which is fine.

3. **ERROR · F01, F02 and FR54: the FSY countermodels break a second premise.** F01 states CSB as "e^{−βH}/Z exists, Z = tr e^{−βH} < ∞". The lattice has no such operator: its box sums Π(1+e^{−βnε}) diverge. It has a KMS state only. In F02, FSY is defined as "finite: every unitary on its space is an operation", which contains ALU, and the lattice model keeps ALU only after rereading it as "unitaries on finitely many sites". The model is correct and useful. It shows that a KMS state, or passivity under local operations, does not give a floor. The premises must say so: either state CSB as a KMS state and FSY as "that state is a density operator e^{−βH}/Z", or merge FSY into CSB (and into the Hilbert-space part of ALU) and report the lattice as "a KMS state is not enough". Note that the lattice is a product state, not translation invariant; F01 says this. The page should say "thermal in the KMS sense".

4. **GAP · The thermal result is close to the definition, and the short answer does not say so.** e^{−βH} with finite trace is bounded, so H ≥ −kT ln Z in one line. The premise already asks for a floor and for more: levels that thin out fast enough. F01 §2 shows this well (free particle, hydrogen). The page lists those two under "Other consistent results" without "on infinite space" (in a box both have finite Z). Add to the short answer: a warm state of this kind already contains a lowest energy; it is a stronger assumption, not an explanation.

5. **GAP · Price: the ledger key CWT does not cover the reading used.** The key says "Every wave mode has Boltzmann weight at one temperature". F04 adds: β > 0; a normalisable KMS state; for the mode's own motion (this is GEN again, which none of FR21, FR24, FR48, FR50 lists); physical modes only; linearised about the empty field; zero-frequency modes excluded. The exchange is "one for one" only if these clauses are part of the key. Either amend the key text or count them. Also the keys CSB and GEN are tagged "new" in F01 while `premises.json` says "imported". The ledger's GEN speaks of friction and noise, which F01 does not use. QM, FSY, FWK, CPM, FUT and FVL are not keys yet; if FR54 enters the ledger, the combined list can grow. "No count changes" holds for the six cases only.

6. **GAP · FR06: "NEEDED" depends on reading CWT about zero field.** The quartic model has two modes at linear order about A = 0 and more degrees of freedom on other backgrounds. Waves on those backgrounds are also "wave modes", and some carry negative energy. So the model satisfies CWT only in the narrow reading. State the condition in the table ("CWT for modes about the empty field"), as F04's table already half does.

7. **ERROR (side claim) · F05 and sources.md: the fast-mode time of the source is reproducible.** Formula (15) of Spohn gives γ₊ for the radius. The energy decays at 2γ₊, so the energy decay time is 1/(2γ₊) = 0.075 s, which is the printed 8×10⁻² s. Replace "we could not reproduce these two numbers" by: the first is the energy decay time; the second, 3×10¹⁴ s, is not reproduced (we get 4×10²⁰ s for the radius, 2×10²⁰ s for the energy). Opened and confirmed: formulas (12)–(15), 164 GHz, 62 MHz, "stable over weeks". Also confirmed in Knoop et al.: negative total magnetron energy, growth of the radius under buffer gas, resistive cooling unsuitable, sideband coupling.

8. **WORDING · Stability over weeks is second hand.** Spohn is a theory paper and writes "Experimentally, one observes" without giving data. Write "Spohn reports that it is observed". "Very weak wells" means the logarithmic potential, which is singular and has finite Z only for βc < 1 (c > 0 is not stated).

9. **WORDING · F05 table, "unstable motion".** H = p²/2 + e^{−q} is a repulsive wall. Every solution leaves at constant speed, like a free particle, so it does not show instability "alone"; it also has no ground state. Use a model with exponentially separating solutions and a floor, or drop the row's example.

10. **WORDING · Short answer "but only for a finite quantum system".** "Only" is not proved. F01 §4 gives a floor per volume for infinite systems with a bound on the free energy, and the translation-invariant KMS case is open. Write: "They do so for a finite quantum system; in general they do not otherwise."

11. **WORDING · "REDUNDANT for BND" in the case table is a restatement for bosons.** For FR24, FR48 and FR50, CWT on boson or classical quadratic modes is the statement that each mode has positive energy. The entry is renamed, not removed. For FR21 it is also BND for every boson mode, and weaker only in admitting the fermion sea. Put "restated" in the verdict cell or in a note under the table. "Discrete spectrum; ground state" are proved consequences, not removed premises. RUN-001 "A passive state needs a ground state" holds for discrete spectrum.

12. **WORDING · FR40.** The countermodel needs the empty state as the vacuum. Its KMS states at low temperature approach the filled sea, where holes are antiparticles of equal mass. So a premise "the vacuum is the cold limit of the thermal state" would be a different replacement. It is a form of the lowest-energy premise and was not asked. One sentence would prevent misreading.

## Points pressed that hold

- Classical dips: the bound Z ≤ 2π/β + √(2π/β) Σ e^{−n⁴+βn³} is right and finite for every β > 0. The supports are disjoint and H is smooth. Between far dips V = q²/2 exceeds any energy, so every motion stays bounded and is complete. The Gibbs density is stationary, so FSY, CSB, β > 0 and GEN hold.
- n₁+n₂ state with n₁−n₂ motion: right after repair 2.
- Work theorem (F02 §1): the swap identity, both cross terms, ρφ_k → 0 from compactness and weak convergence, and the o(k) bound are correct. One state suffices. The domain premise (eigenvectors of ρ in D(H), finite mean) is needed and is stated.
- Classical work bound: β ΔE = D(σ‖ρ) ≥ 0 is right.
- Restricted operations: W ≤ ⟨H⟩ + ω⟨N⟩ is right.
- F03 §1: the equivalence with E ≥ c|p| is right with a uniform C on a boost-invariant set of states. REL, FIN and FVL countermodels are right. The reversed-sign action keeps CPM and REL.
- FR21 mixed case (a boson, c fermion): [X_x, X_y] and the coefficient are right; explicit Dirac spinors give a nonzero value at x ≠ y (choose spins with u†w ≠ 0). The equal-point and equal-momentum controls vanish. The spin-0 one-particle kernel does not depend on statistics.
- No claim of novelty or confirmation was found on the page.
- Readability: the page reads without project knowledge in the short answer, apart from "finite system", which needs a gloss (the energy has one normalisable weight; a free particle in infinite space does not count for the thermal route).

## Verdict per premise row

| FR54 row | Review |
|---|---|
| thermal: QM NEEDED | agree |
| thermal: FSY NEEDED | model right, premise split wrong (finding 3) |
| thermal: CSB NEEDED | agree |
| thermal: β > 0 NEEDED | agree |
| thermal: GEN NEEDED | agree only after restating CSB (finding 2) |
| thermal: discrete spectrum REDUNDANT | agree as a consequence, not a premise |
| work: QM NEEDED | agree |
| work: FSY NEEDED | not independent of ALU (finding 3) |
| work: ALU NEEDED | agree |
| work: FWK NEEDED | agree |
| work: discrete, copies, all states REDUNDANT | agree |
| E ≥ c\|p\|: REL, FIN, FVL NEEDED | agree |
| one sign on a shell: CPM NEEDED | agree (connected shell to be listed) |
| floor from relativity: FUT NEEDED | agree, but FUT is the floor assumed; CPM then redundant (finding 1) |
| FR21 BND REDUNDANT with CWT | agree for free fields, under the CWT reading (finding 5) |
| FR24 | agree as a restatement; not re-derived beyond R239 F03 §§1–2 |
| FR48 classical route | agree as a restatement |
| FR50 | agree as a restatement |
| FR06 NEEDED with CWT | conditional on the reading (finding 6) |
| FR40 NEEDED with CWT | agree, under the CWT reading and the empty vacuum (finding 12) |
| total does not fall | agree |

## Not checked

The Deffayet et al. abstract; the Pais–Uhlenbeck and spectrum-condition history; passivity of KMS states in general (only the product case was considered); the R261, R241, R239, R269 and R226 proofs beyond the passages that use BND; that each FR48 countermodel of R269 F02 with a source has no normalisable weight (only the free actions of R269 F01 were read); FR49's own page; the paper (not written).

## Weakest step

The splitting into premises, not the mathematics. Three countermodels (GEN, FSY, CPM) do not keep all the other premises as these are worded. Among the physics claims, the weakest is the exchange BND → CWT: it rests on a reading of CWT that is narrower than the ledger text.

## Second round · 2026-12-24

Same worker, after the author's corrections and [P166](../../papers/P166/paper.pdf). The first round above is unchanged. [review_independent.py](review_independent.py) has a new last block; `check.py` passes with it. Not peer review.

### New findings

13. **ERROR · The lattice does have a normalised thermal weight. My first round missed this and wrongly supported it.** Count the energy from the filled sea (sites n < 0 occupied, n > 0 empty): H′ = Σ_{n>0} nε x_n + Σ_{n<0} |n|ε (1 − x_n) ≥ 0. In each box H′ differs from H_Λ by a constant, so it moves the system. Because Σ e^{−βε|n|} < ∞, the product state is concentrated on finite changes of the sea. On that state space it is exactly e^{−βH′}/Z′ with Z′ = 2 Π_{n≥1}(1+e^{−βnε})² < ∞. So the lattice satisfies QM, BWT, TPO and WGM, and its H′ has a floor. The following are false as written: "There is no e^{−βK}/Z for the whole lattice" (F01 §3, paper F01), "a thermal state in the KMS sense does not force a lowest energy", "BWT cannot be weakened to KMS" without qualification, and "no single state space on which H acts" (F02 §3, paper F02) unless H means the box sums counted from the empty configuration. F01 §4 also says the generator in a KMS representation is not the energy; here that representation has a positive energy H′. F04 §5 already states this effect for the Dirac sea ("the filled sea has one, the empty c state has none").
    What survives: the box energies H_Λ have no floor per volume although a KMS state exists. That is a true statement about the energy per volume, not about the lowest energy of the state space that the thermal state defines. Repair: state it that way in F01, F02, the page, the paper and its last table. The verdicts "BWT needed" and "ALU needed" stand on the two-oscillator models.

14. **ERROR · The count for FR48 and FR50 is wrong.** Both list LGT, which the ledger derives from FR06. `tools/premises.py` expands it into FR06's premises, which contain BND, and FR06 cannot drop BND. So after the exchange BND is still in both cases and TMW is added: **17 → 18 and 21 → 22**. Replay: `premises.base(data, "FR48")` with the direct BND row replaced by TMW. R274 F04 applied the same rule to HOM. Only FR21 (11) and FR24 (12) exchange one for one. Correct the F04 table and text, the page's short answer and table ("In four cases ... can be exchanged"), the paper's table and the registry domain of F04. The direct BND row of FR48 and FR50 is redundant; the premise does not leave the case. My first round agreed with "one for one" without computing it. "No case gets shorter" and "the combined count rises by one" are right (275 → 276 with the tool on the current register).

15. **GAP · CPM must be said of each part.** A future particle and a past particle each have causal P, but their total can be spacelike (checked). F03 §3 says CPM holds for that pair, and the premise reads "P is never spacelike". Read over all states, the pair breaks CPM as well as FUT. Write "the energy–momentum of each part", on the page too ("All such motions" is unclear). The step from parts to all states also uses that energy and momentum of parts add, with no interaction term; say so.

16. **GAP · The work route is also the floor in other words.** Proposition 2 is an equivalence: given QM and ALU, FWK and BND are the same statement. The page says "almost by definition" for the thermal route only. Add one sentence for work. The Price section says it; the short answer does not.

17. **GAP · FR21 open step.** The paper says the passage to wave packets is "argued, not written out"; F04 §2 ends with ∎ and the page says nothing. The step is short: the kernel is continuous in the momenta and nonzero at the chosen point, so narrow non-negative packets about these momenta give a nonzero matrix element, and it is continuous in x and y, so smearing near them is nonzero. Write it, or flag it in F04 and on the page.

18. **WORDING.** (a) "Finite quantum system" is now not a premise, and need not be: Propositions 1 and 2 use only a trace-class weight or all unitaries on one state space. Say once that "finite" means this. (b) "Atoms in a box" assumes a finite Z for a many-body Coulomb system, which the run does not show; write "a particle in a box". (c) The BWT model without any weight has no β or K, so TPO and WGM are empty there; say so. (d) The paper's Pais–Uhlenbeck sentence needs ω₁ ≠ ω₂.

### The five points

1. **Split.** The TPO and WGM models each break one premise. The classical model breaks QM only. The two-oscillator BWT model is right (18c). The lattice does not break BWT (13). No finite-system premise is needed.
2. **Time direction and one-sided shell.** Correct: CPM and FUT for every part give E ≥ c|p|, and conversely; with REL, FIN, FVL that is the floor. It needs the per-part wording (15).
3. **TMW and counts.** TMW states the clauses that the reading uses and excludes each model that I checked from R269 F01, R271 F01 and R239 F03. Recount: wrong for FR48 and FR50 (14). Combined +1: right.
4. **FR06, FR40, FR21.** FR06 NEEDED about the empty field: agree, condition now stated. FR40 NEEDED with the empty vacuum: agree. FR21 mixed case: the algebra is right; the last step is easy but unwritten (17).
5. **Page and paper.** No claim of novelty or confirmation. The short answer is readable and names the premises of each route. It needs 14 (price), 15 (parts) and 16 (work). The paper needs 13 and 14. The experiment paragraph is now right.

### First-round findings

| # | State |
|---|---|
| 1 FUT/CPM | resolved; new wording gap 15 |
| 2 GEN breaks CSB | resolved |
| 3 FSY breaks a second premise | resolved in form; the lattice claim is false (13) |
| 4 near-definition not said | resolved for the thermal route; open for work (16) |
| 5 CWT key | resolved (TMW) |
| 6 FR06 reading | resolved |
| 7 decay time | resolved |
| 8 second-hand report | resolved |
| 9 unstable example | resolved (pendulum) |
| 10 "only" | resolved |
| 11 restatements | resolved |
| 12 sea vacuum | resolved |

### Remaining

ERROR: 13, 14. GAP: 15, 16, 17. WORDING: 18.

### Verdicts that change

FR48 and FR50: "REDUNDANT" holds for the direct row only; BND stays through LGT. Lattice row: "no floor per volume of the box energies", not "no lowest energy". All other verdicts are as in the first round.

### Not checked

The other five pages of the paper image by image (the TeX source was read; pages 1, 5 and 7 were viewed); the figure files; the cases that inherit from these six beyond the fact that none inherits from FR21, FR24, FR48 or FR50.

### Weakest step

The lattice: it was offered as the proof that infinite systems escape, and it escapes only in the energy per volume.
