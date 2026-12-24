# R240 · Internal review

2026-12-24. Separate worker. The five targets were derived from [PLAN](PLAN.md), [FR15](../../reconstruction/FR15.md) and [R235/F04](../R235/F04.md) before the author's notes were read. [Exact checks](review_independent.py): `.venv/bin/python experiments/R240/review_independent.py`. The author's `check.py` also passes.

**Result.** The bounds 2, $2\sqrt2$ and 4 stand. All NEEDED countermodels break the named premise and keep the others of their list. No verdict in the case page table changes. Two sentences are false as written (E1, E2).

## Findings

### ERROR

- **E1. Commutation is not implied by JPR for one state.** FR25 table ("implied by JPR") and [RUN-001](RUN-001.md) ("it follows from the product rule"). JPR and PSD speak of one state $\omega$. For the tracial state, ${\rm tr}(EF)/d$ is real and nonnegative for all projectors, with $EF\ne FE$ ($E,F$ built from $Z,X$). [F02](F02.md) has the needed condition, "probabilities on all states". The verdict REDUNDANT stands, by the sum of squares alone. Delete "implied by JPR" or add the condition.
- **E2. F02: "Sequential measurements on one system therefore obey the same $2\sqrt2$."** True only if the first measurement is the projective Lüders one with $A^2=1$. Counterexample: Alice draws $a=\pm1$ with probability $\frac12$ and prepares two qubits in $|a,\,a(-1)^x\rangle$; Bob measures $Z\otimes1$ or $1\otimes Z$. This is a valid instrument and gives $S=4$, because Alice's setting reaches Bob forward in time. Restrict the sentence.

### GAP

- **G1. The F05 model: correct, with a reading that must be said.** Checked against each premise. ENT, CRT (all four Born cells are nonzero, also with extra parts), positivity: kept. No signalling to single parts and to groups: kept, checked with an entangled extra pair; $\Phi$ pure forces the rest to factorize. CND: broken. $S=4$. But the same four product projectors get the table of F03 when two parts record them, and Born's when they are one joint measurement on one system. STA therefore holds only if "measurement" includes which parts record. No contextuality premise is in route D, so this is allowed. Say it.
- **G2. FR15's open item is not closed.** The model satisfies the conclusion of FR15's theorem, $P(b|\chi)=|\langle b|\chi\rangle|^2$ for a single system. It shows only that the other premises do not give the Born **joint** rule for local records. F05 says nearly this. State "the open item stays open", since FR15's NEEDED refers to the single-system rule.
- **G3. An open item of FR25 can be answered in the same reading.** "A countermodel to CND that is continuous in the state." For two measured qubit parts with rank-one bases and Born table $p_{ab}$, put $C=\langle ab\rangle-\langle a\rangle\langle b\rangle$ and
  $$P_{ab}=p_{ab}+ab\,h(C)\min_{cd}p_{cd},\qquad h(t)={\rm clip}(\sqrt2\,t,-1,1).$$
  Use Born for all other measurements. Both marginals are unchanged; $P\ge0$; if any cell is zero nothing changes, so certainty holds; the expression does not depend on outcome labels; it is continuous in state and basis. At $\Phi$ with the witness settings $C=\pm1/\sqrt2$ and $P$ is the F03 box, $S=4$. Checked at the witness and on rational tables. No signalling holds towards single parts, which is FR15's NSG. Towards groups of three or more parts with mixed pairs it is not shown. No local covariance is lost. This is a suggestion, not reviewed by a second worker.
- **G4. What a value above 2 does not exclude** is in [F05](F05.md) but not on the case page. The plan asks for it. Add: it does not imply signalling, does not establish quantum theory, and does not exclude definite values.
- **G5. FR05 relation.** FR25 states as fact that a two-particle restricted Gaussian model stays at 2. F05 says that this model is not written out and is an inference. Carry that qualifier to the page.
- **G6. Selection principles have no premise tag and no matrix row.** IC, ML, excluded trivial communication and LO should be marked "imported" (brief and plan).

### WORDING

- **W1.** F05: "which is enough for the value 4 and no less" is garbled. "(or another principle of F04)": only IC and ML are shown to restore $2\sqrt2$; the quoted LO and communication results give 2.88 (isotropic) and 3.27.
- **W2.** "The only table with 4" holds under no signalling and for this sign placement. $|S|=4$ has two such tables.
- **W3.** F04: "They prove it is not quantum and satisfies IC" should be "They state", as the proofs were not checked.
- **W4.** F04 on 2609.10508: the report matches its introduction ("correlators"). Its Theorem 1 is worded as "the set of quantum correlations", and 2610.06604 describes it as assuming uniform marginals. The compatibility rests on the narrower reading. Say so.
- **W5.** The two-sentence answer omits single outcomes with probabilities.
- **W6.** `reconstruction/premises.json` uses NSG for negligible self-gravity and STA for static sources. No signalling is NOS and state-only is SVO there. FR25 follows FR15's local names; the plan asks for registry keys where they fit (coordinator).

## Attacks that failed

- **F01.** Each of the six models keeps the other six premises. PIN and OIN split correctly: the signalling-inside-$\lambda$ model is deterministic, so OIN holds; the box with trivial $\lambda$ has PIN. POS is separate: observed probabilities stay nonnegative while hidden weights do not. Determinism is redundant: the proof never uses it, and the Fine construction is right. The run-by-run claim is right for the expected score.
- **F02.** The identity holds with noncommuting symbols. It uses PSD and $A^2,B^2\le1$ only.
- **F03.** Uniqueness holds: $E$ is forced, then NSG forces all marginals to vanish.
- **F04.** The IC and ML proofs are complete from the stated premises. $4\sqrt6/3\approx3.27$ is right. The ten LO events match the paper's list, are pairwise exclusive, and give $\frac58+\frac q4+\frac{3q^2}8$; $S>2.883$. The paper says $q\approx0.72$.

## Sources opened by the reviewer

arXiv PDFs as text, named passages: 2609.10508v1 (abstract, introduction, Theorems 1 and 2), 2610.06604v2 (abstract, introduction, passages on $P^*$), 1210.3018 (PR results and Methods), 1403.4621 (abstract, IC section), quant-ph/0508042 (Theorem 1), 1508.05949, 1611.04604, 1506.01865, 2109.14600, 2101.10873, 2603.19208 (abstract or passages). Storz et al.: Crossref abstract. All quoted numbers agree: $2.42\pm0.20$ (245 trials, $p=0.039$); $2.221\pm0.033$ ($P<2.57\times10^{-9}$, 398 m); $2.0747\pm0.0033$ ($P<10^{-108}$, 30 m); $2.82759\pm0.00051$ (fair sampling); $2.677\pm0.006$ (no post-selection, not spacelike). The proofs in the two 2026 preprints were not checked.

## Verdict per premise (FR25 table)

| Bound | Premise | Review |
|---|---|---|
| all | STO premises | agree: none found (the word search was not repeated) |
| 2 | OUT | agree: UNRESOLVED |
| 2 | BIN, POS, PIN, OIN, SET, RUN | agree: NEEDED, each |
| 2 | deterministic values; no signalling | agree: REDUNDANT |
| 2 | independent identical runs | agree: REDUNDANT for the expected score, as qualified |
| $2\sqrt2$ | PSD, JPR, norm $\le1$, SET, RUN | agree: NEEDED |
| $2\sqrt2$ | commutation | agree: REDUNDANT; reason "implied by JPR" is wrong (E1) |
| $2\sqrt2$ | tensor product, finite dimension, complex numbers, projective measurements, dynamics | agree: REDUNDANT for the bound (not for the sequential reading, E2) |
| $2\sqrt2$ | operators and state at all; OUT | agree: UNRESOLVED |
| FR15 | CND, for $2\sqrt2$ | agree: needed for the joint rule on local records (G1, G2) |

## Second round (2026-12-24)

Read: [F02](F02.md), [F04](F04.md), [F05](F05.md) with its check, [RUN-001](RUN-001.md), [FR25](../../reconstruction/FR25.md), the P129 source, registry and README. `check.py` passes, including the extended review script. Page layout of the PDF was not re-inspected.

### The five checks

1. **Continuous model.** Positivity, both marginals, certainty, continuity (also at product states), label and local-unitary covariance are right. It keeps no signalling towards single parts only. Towards groups it does not merely remain unshown: it **fails** (R2 below).
2. **Instrument and commutation.** Right. The Kraus operators are complete and give $S=4$. CMT now follows from JPR only for every state; the bound rests on the sum of squares.
3. **Preprints.** The description is right, and so is the author's conclusion. The direct reason is stronger than the one given in RUN-001: 2610.06604 says its results cover the formulations [13–17, 23, 24], and [17] is 2609.10508. So it states that $P^*$ satisfies that principle and is not quantum. A reading of 2609.10508 that covers all behaviours contradicts this. Passing the renormalised criterion alone does not show that $P^*$ satisfies the generalized principle. The same passage says the criterion does not detect $P^*$. Opened this round: these passages.
4. **New rows.** ICA, MLO, NTC and LOO are sound as NEEDED "in this route": the F03 box keeps NOS and POS and breaks the added premise. The two undecided bounds are marked. Keys are only proposed.
5. **FR25 and P129.** No result goes beyond the evidence except as listed below. What a value above 2 does not exclude is now stated and is right.

### First-round findings

| Finding | State |
|---|---|
| E1 | resolved |
| E2 | resolved |
| G1 | resolved |
| G2 | resolved |
| G3 | resolved: written up correctly; see R2 for one sentence |
| G4 | resolved |
| G5 | resolved |
| G6 | resolved |
| W1, W2, W3 | resolved |
| W4 | resolved; a better reason is in check 3 |
| W5 | single outcomes added; the new sentence has another fault (R1) |
| W6 | resolved in FR25, F05 and P129. F01 and the FR15 pages were not checked for old keys |

### Remaining items

**ERROR.** None.

**GAP**

- **R1. The short answer of FR25 drops outcome independence.** "Each result is fixed, at most by chance, by their own choice and by what the two systems share". The F03 box can be read as meeting this: each side's result is pure chance. The premise needed is that the two chances are independent. "Fixed, at most by chance" is also hard to read. Suggested: "each result depends only on that experimenter's own choice and on what the two systems share, apart from chance that is independent on the two sides".
- **R2. F05 and P129: "No signalling towards groups is not shown."** For the model as defined it is false. With a third measured part the pair follows Born; without it the table is bent. This happens also for $\Phi$ with an uncorrelated third part, so "when the pair is in a mixed state" is wrong too. Say: "The model as defined signals towards groups." Whether another continuous model avoids this is open, as FR25 lists.

**WORDING**

- **R3.** FR25 does not define SVO, ENT, CRT, and does not say what the Born rule, $Q^1$ or "almost quantum" are. A reader from outside cannot follow "Relation to FR15". Add one line of definitions.
- **R4.** P129 subtitle "with one countermodel per premise". Single outcomes and the operator structure have none. The body says so. Use "with countermodels".
- **R5.** "Theories with definite values ... drop independence of the other setting, or of the settings." Counting all runs can also be what fails: the RUN model of F01 has definite values. Add "or select runs".
- **R6.** FR25 row "SVO, ENT, NOS, CRT": origin "as in FR15" is not one of STO, imported, new. FR15 gives new, imported, new, new.
