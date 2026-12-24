# R285 · Independent review of case FR61

2026-12-24. Internal review by a separate worker. Not peer review. Checks: [review_independent.py](review_independent.py) (exact; it imports no author code and reads no register). The author's `check.py` also passes.

## What was derived before reading the notes

Only the brief and [PLAN.md](PLAN.md) had been read. The review task named some points (support projector, three-level cycle, level blocks, degenerate levels, negative temperature), so these were not found blind.

Derived beforehand:

- ⟨e^{−βW}⟩ = tr[e^{−βH₁}Φ(P)]/Z_P for a start that is thermal on a projector P.
- For one H₁ the condition is tr[e^{−βH₁}(Φ(1) − 1)] = 0. Only "for every H₁" gives Φ(1) = 1.
- The classical form by Liouville's theorem.
- The two-way relation with the adjoint map, and with the reversed protocol under an antiunitary symmetry.
- ⟨W⟩ ≥ ΔF for β > 0 by Jensen and by relative entropy.
- Countermodels for the thermal start, a lossy map, free expansion (which premise fails depends on the description) and coherence.
- Equality for all unitaries forces thermal level blocks for β ≠ 0 and non-scalar H₁. At β = 0 it forces nothing.

Not derived beforehand: the two-piece qubit, the bath-contact and strong-coupling routes, the comparisons with earlier cases. Findings 1, 2, 4, 5 and 6 were found after reading.

## Findings

**1. ERROR. The verdicts "closed (WTR)" and "count of states (MES)" do not stand together.** WTR is "the system is closed … two exact energy readings". F01 says that a unital map that is not unitary leaves the closed case. The reset used against MES is therefore not closed. It breaks MES and WTR. For a finite closed quantum system the motion is unitary, so Φ(1) = 1 follows, and MES would be REDUNDANT. For S the reset is the only MES countermodel (the one-sided shift gives W = 1 ≥ ΔF). The NFB and WTR countermodels do not test "closed" at all: the biased reading breaks exactness only.
WTR holds three different things: a definition (W is the difference of the readings), a premise on the instrument (the readings are exact), and closedness. No countermodel shows that closedness is needed for E, T or S; the unital open case obeys all three. Suggested repair: keep "exact readings" as the premise WTR. State closedness only as the condition for calling the difference "work". Then the MES countermodel is valid. The short answer's sentence "It is closed while work is done on it" must change with it.

**2. ERROR. F04, thermal start.** "Weights (1/2, 3/10, 1/5) and a swap: ⟨e^{−βW}⟩ ≠ 1 for every β > 0" is false. The swap of the lower two levels gives exactly 1 at e^{βε} = 5/3. Each of the three swaps gives 1 at some β > 0. F04.py tests one value of β only. F03 has the right statement (one of two swaps fails for each β ≠ 0). The verdict NEEDED survives.

**3. ERROR. "A unital map that is not unitary brings in energy, so W is work plus heat"** (page section 2; F01). Countermodel: dephasing in the energy basis at fixed H is unital, not unitary, and moves no energy for any state. The cited Smith et al. argue exactly this: their main text interprets the difference as work, and their appendix argues that their decoherence carries no heat. The sentence "Smith et al. say the same" is wrong as written. They only report that another framework (their ref. 63) reads the random-measurement version as work plus quantum heat. Suggested: "may contain heat".

**4. ERROR. Page section 4: "Only KTH was tested by a countermodel."** No note and no script has a KTH countermodel. F01.py and F02.py test only models that satisfy KTH. A countermodel exists (check 6: switch, reset, switch). Either add it or delete the sentence. The claim that T with the same kernels uses detailed balance also has no failing model in the notes; check 7 gives one.

**5. ERROR (scope). F02: "With a protocol of one constant piece and two levels this cannot happen."** This is true only if H₁ = H₀. Check 5: H₀ ∝ σ_z, one piece exp(−iπσ_x/4), H₁ ∝ σ_y. The forward transition probabilities are 1 or 0 and the reverse ones are permuted differently, so the relation fails. State H₁ = H₀ there, in the correction, and in the two-piece example (H₁ is not stated).

**6. GAP. F03, "compared with FR11".** "Declare the thermal state at the end … ⟨W⟩ ≤ ΔF for the forward work." This holds for the unread mean energies, or for the reverse records read backwards. It fails for the forward work as defined in this run, with a first reading. Check 8: qubit, gaps 1 and 10 levels, e^{−β} = 1/2, a 45° rotation; the start is U†ρ₁U. With the first reading ⟨W⟩ = 9/2, while ΔF ≈ 0.58. Say which work is meant.

**7. GAP. β = 0.** F01 says any real β is allowed, and then that "for every H₁" gives Φ(1) = 1. At β = 0 every operator e^{−βH₁} is 1. The equality then holds for every map and every start. The statement needs β ≠ 0. (F04's converse is safe, since A is not a multiple of 1.)

**8. GAP. FUL depends on the description, and the page does not say so.** With one space before and after, and H₀ infinite on half of it, the free expansion keeps CSB, MES, readings, NFB and RUN, so NEEDED is justified in F01's set-up. If the start space is the half box, the same defect is a failure of MES; F04 says this. The page lists "leaves none unreached" under the count of states and also lists FUL, with no remark. Under the register text of CSB ("Boltzmann weight for its energy") a confined start is already thermal, so FUL is not a second reading of CSB, but it can be read as part of MES. Add one sentence.

**9. GAP. NFB countermodel and MES.** Each branch is unitary. The unread map of the whole procedure is the reset, with Φ(1) = diag(2, 0) (check 10). So the model keeps MES only if MES is meant branch by branch. State that.

**10. GAP. Bath route.** The listed premises are CSB, KER, KTH. The proof also uses: the schedule does not depend on the state, all runs are counted, H is finite on all states, and the state is known at every switching. The last is not "two readings". The route is classical. Whether W is "the same quantity" is not said: for closed dynamics at fixed H between switchings the sum telescopes to H_N(x_N) − H₀(x₀); with a bath it is the energy change minus the heat. Page section 4 should say this.

**11. GAP. The frame is missing from the premise table.** The plan asks for every premise. Quantum theory with projective readings, or classical phase space, is used and appears only in F05 text. Add it as a row with verdict UNRESOLVED. The F05 row "the read energy generates the motion" has a register key, GEN (its text also includes friction and noise).

**12. WORDING. TPO.** The countermodel for "NEEDED for S" (negative temperature) is only in F03.py. The page links F03.md, which does not contain it.

**13. WORDING. Two page sentences are too wide.**
- "its level populations are forced by E": the forced objects are the level blocks P_nρP_n (uniform inside a level), at a fixed β ≠ 0, for a final H₁ that is not a multiple of 1, in finite dimension, over all unitaries, with exact readings.
- "The bound … is equivalent to a thermal start": only for a full-rank start diagonal in H₀, finite dimension and β > 0. A coherent start with thermal populations also obeys the two-reading bound.

**14. WORDING. Smaller points.**
- The short answer uses W, ΔF and T before they are defined.
- "It must undo the motion": for a unital map that is not unitary the reverse is the adjoint, which undoes nothing.
- "γ ≤ 1" needs a unital map.
- The FR18 trade needs its limits on the page (classical, finite, large bath). By the plan's rule it does not remove CSB from the quantum derivation.
- F02 "everything needed for the equality is needed here" should add "except FUL".
- The An et al. average is assembled from fitted start weights and fitted final distributions; no work value is read in single runs. The temperatures are effective ones.

## Points that hold

- The master formula and the one-H₁ condition. NEEDED for MES under the plan's rule means "cannot be dropped", not "necessary condition"; with finding 1 repaired this is consistent with "unitary and unital are not necessary for one H₁". Only "for every H₁" (β ≠ 0, finite dimension) makes Φ(1) = 1 necessary.
- "For all processes" forces thermal level blocks (rederived, check 9, with a degenerate level).
- Inverse (adjoint) against reversed protocol; the three-level cycle satisfies all other premises; the two-piece qubit is correct for H₁ = H₀.
- FUL REDUNDANT for T at finite work and for S.
- Second law: mean only, one start, one temperature. No hidden loop: the note says that with CSB taken from CPS the cyclic second law is an input. The non-cyclic bound is then derived, not assumed.
- No new key repeats a register key at 1394edc. TPO repeats FR54's key with the same meaning. BWT is a different, wider statement than CSB.
- No claim of novelty or new confirmation.
- Numbers: An et al. Table I matches (−0.032(37), −0.033(35), −0.034(34); 2.573(313), 2.033(245), 1.598(190)), read here from the PDF. Smith et al. ramp times, rates and "within the error" match the text. Collin et al. match the abstract.

## Verdict per premise row

| row | author | review |
|---|---|---|
| thermal start (CSB) | NEEDED E, T, S | agree; repair the F04 example (2) |
| exact readings (WTR, first half) | NEEDED | agree |
| closed system (WTR, second half) | NEEDED | not shown; a condition on the name "work" (1) |
| independence of the first reading (NFB) | NEEDED | agree, with MES read per branch (9) |
| count of states (MES) | NEEDED | agree only after closedness is taken out of WTR; as written it follows from WTR (1) |
| start weight on every state (FUL) | NEEDED E; REDUNDANT T, S | agree, conditional on the one-space description (8) |
| all runs counted (RUN) | NEEDED | agree |
| positive temperature (TPO) | REDUNDANT E, T; NEEDED S | agree (12) |
| TRS, reversed protocol | NEEDED T | agree |
| TRS, inverse motion | REDUNDANT | agree |
| unitary motion | REDUNDANT | agree as a statement on the formula (1) |
| slow process, end equilibrium | REDUNDANT | agree |
| weak coupling | REDUNDANT | agree; CSB is then on the whole and ΔF is ΔF* |
| read energy generates the motion | REDUNDANT | agree |
| coherence between energies | REDUNDANT for two readings | agree |
| frame (quantum or classical) | not in the page table | add, UNRESOLVED (11) |

## Not checked

Other cases FR13 to FR15. Sources Jarzynski 2004, Perarnau-Llobet et al. and Murashita et al. beyond at most an abstract. Figures and supplements of An et al. and Smith et al. Infinite-dimensional domain questions (Φ(1) need not be bounded for a trace-preserving normal map, so the formula may read +∞ = +∞). No paper exists yet.

## Weakest step

The premise matrix at MES and WTR (finding 1). The derivation of the equality itself is sound.

## Second round

2026-12-24. Read: the revised notes F01 to F05, RUN-001, the case page, `papers/P174` (paper.tex, registry, README, render log) and the new assertions in F01.py and F02.py. The author's `check.py` passes. [review_independent.py](review_independent.py) gains check 12 and passes. The first round above is unchanged.

### The points asked

1. **WTR and MES.** WTR is now the exact readings only. Closedness is stated as the condition for the word "work". The reset keeps every listed premise, so MES is NEEDED under the plan's rule. "Each motion that is run keeps the count" is a sufficient premise that cannot be dropped. The weaker condition for one H₁ is stated next to it, so the two do not clash. The page does not say that "each motion" means each branch of a feedback process; the notes and the paper do.
2. **Examples.** Swap: correct for β ≠ 0 (roots e^{βε} = 5/3 and 3/2). Heat: correct, and Smith et al. are now reported as they argue. Two levels: correct with H₁ = H₀ or the same energy states. Two pieces: H₁ = H₀ is stated. One sentence of the short answer has not followed (new item A).
3. **Bath route.** The reset between two switchings keeps CSB, KER, WSW, the fixed schedule, FUL and RUN, and breaks KTH. The biased cycle breaks the same-kernel relation and keeps KTH. The premise list is complete for the derivation. KER and WSW are marked not tested. WSW is, like WTR, an exactness demand joined to a definition of W; that is acceptable while it stays UNRESOLVED.
4. **Forward bound and β ≠ 0.** Correct in F01, F03, the page and the paper. The bound with a thermal end now names the unread energy change or the reverse records. The values 9/2 and 0.58 agree with check 8.
5. **FUL.** The page says that the verdict is for one space, and that the half-box start turns the defect into a failure of MES.
6. **Claims and numbers.** No claim of novelty or confirmation; one phrase can be misread (item C). The An et al. numbers in the page and paper match Table I. Smith and Collin are reported at their stated depth. Perarnau-Llobet rests on a search summary, which the reference list says. The short answer names every NEEDED premise for E, T and S, defines its symbols and can be read without the project, apart from item A.

### First-round findings

| finding | status |
|---|---|
| 1 closedness against MES | resolved |
| 2 one swap for every β | resolved (F04.py still tests one swap at one q; F03.py tests the roots) |
| 3 heat and Smith et al. | resolved |
| 4 KTH countermodel | resolved (F01.py; detailed balance in F02.py) |
| 5 one piece and two levels | resolved in the notes and paper; see A for the page |
| 6 thermal end and forward work | resolved |
| 7 β = 0 | resolved |
| 8 FUL and description | resolved |
| 9 NFB and MES per branch | resolved in the notes and paper; see D |
| 10 bath-route premises | resolved; see E |
| 11 frame row | resolved |
| 12 TPO countermodel | resolved |
| 13 two wide sentences | resolved |
| 14 smaller points | resolved |

### Remaining items

**A. ERROR (case page, short answer).** "The second choice needs a motion that is unchanged when time is reversed." This is not enough: both end energies must be unchanged too. Check 12: the piece exp(−iπσ_x/4) is unchanged under complex conjugation, H₀ ∝ σ_z also, H₁ ∝ σ_y is not, and the two-way relation fails. F02 and the paper state the premise correctly. Suggested: "needs a motion and first and final energies that are unchanged when time is reversed (a magnetic field is reversed with it)".

**B. GAP (paper, strong coupling).** "ΔF* is not the free energy of the bare system [1]." The cited abstract was used for independence of weak coupling. The support for this sentence is the two-unit example in F01.py, which the paper does not mention. Cite the check, not [1].

**C. WORDING (paper, F03).** "New here are processes that change the energy …" can be read as a claim of novelty. Write "Added to that case are …".

**D. WORDING (case page).** Say that MES is read branch by branch: the unread map of the feedback model is a reset.

**E. WORDING (case page, section 4).** "E needs a thermal start, Markov steps (KER), …" reads as NEEDED, while only KTH was tested. Write "E uses". The price paragraph also omits KTH and WSW, which F05 and the paper list.

**F. WORDING (paper, limits).** "At zero temperature … the limit statement is only the bound on energies" does not say which bound. Say it or delete it.

**G. WORDING (F04 note).** "see WTR below" should point to the section "Coherence".

### Not checked in this round

Page layout of the PDF and the last-page graphics (the render log states that the author inspected them). The atlas, FINDINGS and the ledger. Sources not listed in the first round.

### Weakest step

The short answer's sentence on time reversal (A). In the derivations, the weakest point is that the bath route tests only two of its premises, and says so.
