# R291 · independent review (case FR66)

2026-12-24. Separate worker. Not peer review. Checks: [review_independent.py](review_independent.py).

## Order of work

I read [PLAN](PLAN.md) first and noted the following before opening the author's notes.

- Route 1: linearity alone gives the ban by a superposition mismatch. "Distinguishability does not grow" alone gives it by $\lvert z\rvert\le\lvert z\rvert^2$.
- A nonlinear reversible flow can move $(\lvert0\rangle,\lvert+\rangle)$ to their copies, because pairs of points on the state sphere can be moved freely.
- Route 2 needs steering, averaging over conditional states and no signalling. $\rho\mapsto\rho\otimes\rho$ on the reduced state escapes it if a remote result defines no state.
- Copiable pure sets are the orthogonal ones. $5/6$ needs affinity, positive outputs and universality.

I did **not** derive beforehand: the probabilistic (linearly independent) sets, the explicit flow, the CRT and ENT countermodels, the three-input counterexample of E2, or the price.

Then I read F01 to F05, RUN-001, sources, check.py, FR66, parts of FR14, FR15, FR25, INDEPENDENCE, R235/F04 and the premise register. I fetched the text of arXiv quant-ph/0205149v1. `check.py` passes.

## Findings

### ERROR

1. **"Both routes imply DST" is false for route 1 as listed.** Route 1a is TNS and LIN. The linear map that copies $\lvert0\rangle$ and $\lvert+\rangle$ (F03's own construction) lowers their overlap from $1/\sqrt2$ to $1/2$. The implication needs NRM, which F05 and FR66 mark REDUNDANT for route 1. Affected: F02 header ("Both imply DST"), F05 "Answer", FR66 "Independence". The formula $\text{LIN}+\text{NRM}\Rightarrow\text{DST}$ in F02 is correct. Say "LIN with NRM implies DST; route 2 implies DST". Route 2's implication holds for deterministic devices with pure outputs only.

2. **The experiment paragraph draws a false inference.** FR66 section 5 says a value above $5/6$, with input-independent selection, would break affinity or the outcome rule. One input can be copied with fidelity 1 (copy in its own basis). F05 says "universal value", but three inputs do not give one. The three measured inputs (Bloch $z$, $x$, $y$) all lie at the same angle from the axis $(1,1,1)/\sqrt3$. The linear isometry $\lvert u_0\rangle\mapsto\lvert u_0u_0\rangle$, $\lvert u_1\rangle\mapsto(\lvert u_0u_1\rangle+\lvert u_1u_0\rangle)/\sqrt2$, with $u_0$ along that axis, gives on each of them, without selection,
$$F=\frac7{12}+\frac{\sqrt3}{12}+\frac{\sqrt2}{6}\approx0.963>\frac56$$
(checked exactly). So even $F>5/6$ on all three measured inputs would break nothing. The bound is on the average over all inputs, or over a 2-design such as the six states $\pm x,\pm y,\pm z$. The test of the bound rests on the source's symmetry argument for universality, which is a further assumption. Name it.

3. **"No premise of either route is needed for the ban" is false for TNS.** F05 says this, and FR66 says "no single assumption is needed for the ban". TNS is in both lists (F04 price: "ENT (with TNS)"; F05 matrix: "inside ENT"). Entanglement cannot be stated without it. The direct-sum model removes it from both. Quantum state vectors and single results are also common ground. The correct claim is: no premise that belongs to only one list is needed for the ban.

### GAP

4. **LIN is not the registered premise.** The register reads "The wave equation is linear" (class domain). It does not cover devices. A device is covered only if it is a closed system that evolves by that equation, with no measurement or collapse inside. That is a further premise. F01 admits the wider use in one clause, yet FR66 counts it as the old imported LIN, and F04 writes "The same LIN forbids copying". Either add a key (linear devices) and count it, or state the bridge as a premise. Attaching a NEEDED verdict to the key LIN as it stands would be wrong.

5. **DST contains the result.** On the pair $a,b$ DST says $c_{\rm out}\ge c$; a copier has $c_{\rm out}\le c^2<c$. Route 1b is one line, and DST is a strictly stronger form of the ban ("no device raises distinguishability"). It does not use the ban as a premise literally, but it should not be presented as an independent explanation. F04 "No loop" and FR66 should say so. Also, DST as a formula means "easier to tell apart" only under the usual outcome rule.

6. **Route 2's premise list is incomplete.** The Born rule is taken from FR15 route D. Its proof uses reversible operations and added parts on the far side (R235/F04, "all purifications are related by unitaries"; Step 2). The register has this as ALU, "Every reversible operation is allowed" (new). FR15 also imports Hilbert space with orthonormal sets as measurements, and nonnegative chances. None of these is in the list or in the count of six. It is not a loop: the existence of some linear devices does not say that all devices are linear. But it should be listed.

7. **Model B ($\rho\mapsto\rho\otimes\rho$) is not fully specified.** F02 gives Bob's marginal only. NOS and CDV are statements about joint chances. Give the joint rule, for example the product of Alice's marginal and $\rho_B\otimes\rho_B$. With that rule the model passes (checked here: NOS holds both ways, CDV fails). Model B also needs the opposite reading of a mixture from the one used in the ENT row: a remote result defines no state for Bob. Say so.

8. **The ENT verdict depends on a premise that is not listed.** The author flags this. The claim "shared classical randomness would already give a signal" is right, but only with CDV applied to a classical register: "register not read" gives $F(\rho_B)$, "register read" gives $\sum q_aF(\chi_a)$. NOS then forces affinity **without any entanglement** (given the outcome rule). So under the own-state reading ENT is REDUNDANT for affinity, not merely "the model fails". The verdict should read: NEEDED if a mixture is ignorance; REDUNDANT (with the outcome rule given) if a mixture is a state. List the reading as a premise or mark the row CONDITIONAL.

9. **TNS countermodel changes the task.** The ban is defined with $\otimes$. In the direct sum, "copy" means one system in two places, and the two copies cannot both be tested. The model is correct as a linear beam splitter. But TNS is part of the statement of the ban, not only a premise of a proof. FR66 should say what "copy" means in that row.

10. **Route 1b and probabilistic copiers.** FR66 defines the ban to include devices that succeed only sometimes. Route 1b does not cover them. Route 2 does, but F01 argues with density operators of trace one. One line closes it: $p_0\tau_{00}+p_1\tau_{11}=p_+\tau_{++}+p_-\tau_{--}$ forces $p_\pm=0$, from the $(00,11)$ entry (checked here).

11. **F03, first box.** "iff (TNS, LIN, NRM; or TNS, DST)". TNS and DST give necessity only. Sufficiency needs that the isometry can be built.

### WORDING

12. FR66 table, LIN row: the cited "nonlinear norm-keeping copier" must be the all-states map $T$, not the two-state flow. The flow copies two states, and linearity plus TNS does not forbid two states (route 1a needs three). F04 has it right.
13. F03, probabilistic proof: the device states $\mu_i$ are dropped from $L(\psi)$. The argument still works with them (apply $\psi_j^*\otimes\psi_k^*$, $j\ne k$).
14. F03 says the norm $d+1$ for general $d$ is not proved. It is: the Gram matrix of the $2d$ spanning vectors is $\begin{pmatrix}d&1\\1&d\end{pmatrix}\otimes 1_d$, with largest eigenvalue $d+1$.
15. F03, classical information: "cannot be copied" assumes that a classical device acts affinely on probabilities. That premise is not listed.
16. FR66, FR25 sentence: "theories where the score reaches 4 also forbid copying" holds for general convex theories that already assume affinity of mixtures (abstract only). Say that.
17. F04.py's CRT assertion is $u[0]=u[1]$ and sum one on a constant list. It cannot fail. The CRT countermodel itself is fine on paper.
18. FR66 short answer omits that route 2 also uses single results and chances fixed by state and measurement (both UNRESOLVED), and the condition on mixtures. The named NEEDED premises are all there in plain words. INDEPENDENCE.md counts "chances depend only on state and measurement" as redundant inside the joint-chance sentence; SVO UNRESOLVED here is compatible, but a pointer would help.
19. Optional. F01 leaves open a continuous all-state model. The degree obstruction applies only with no device state. With a device state $\bar\psi$, the map $\psi\mapsto\psi\otimes\psi\otimes\bar\psi$ has degree one, so a continuous reversible flow on rays should exist (isotopy of a sphere in high codimension, standard, not checked here).

## The pressed points

| Point | Result |
|---|---|
| Two-state flow | Correct. It is a norm-keeping, reversible, continuous group on all of $\mathbb C^4$ (rebuilt and checked). It copies $\lvert0\rangle$ and $\lvert+\rangle$ only. |
| LIN alone against DST alone | Separated. The fold keeps DST and is not linear; the linear two-state copier breaks DST. Each alone forbids a universal copier (DST: deterministic only). |
| Which premises of route 2 hold linearity | NOS with CDV together give affinity on $\rho$. Neither alone does (models B and C). CDV is not the result in disguise. |
| "Neither list contains the other" | Holds (models A and E; a reset device would also serve for E). |
| "Both imply DST" | False for route 1a (finding 1). |
| Copiable sets, $5/6$ | Proofs correct. The covariant form, its eigenvalues and attainment hold. |
| New key TNS | No duplicate found in the register. |
| Novelty or confirmation claims | None found. FR14's LIN is correctly not removed. |
| Experiment values | $0.81\pm0.01$, $0.80\pm0.01$, $0.81\pm0.01$, trigger and $0.003$ agree with the source. The fidelity is inferred from a count ratio under the source's model, not measured directly. |

## Verdict per premise row (FR66)

| Row | Author | Review |
|---|---|---|
| STO premises | none looked up | Accept as stated; section 3 is empty. |
| TNS | NEEDED | Accept with finding 9. It is needed for both lists (finding 3). |
| LIN | NEEDED | Accept for the extended "linear device" premise, by the all-states $T$. Not for the registered key (finding 4). |
| DST | NEEDED | Accept. Close to the result itself (finding 5). |
| NRM | REDUNDANT | Accept for the ban. Not redundant for "route 1 implies DST". |
| reversal, continuity, complex numbers | REDUNDANT | Accept for route 1a. |
| ENT | NEEDED (ignorance) | CONDITIONAL (finding 8). The countermodel is sound under that reading. |
| NOS | NEEDED | Accept. |
| CDV | NEEDED | Accept once the joint rule of model B is written (finding 7). |
| CRT | NEEDED | Accept. The model copies vectors that no test can see. |
| SVO, OUT | UNRESOLVED | Accept. |
| LIN on density operators | REDUNDANT (a result) | Accept, for devices with state outputs. |
| ALU, Hilbert space, nonnegative chances | not listed | Add (finding 6). |

## Not checked

- Barnum et al., Duan and Guo, Gisin, Simon et al.: not opened by me.
- HJW, Kadison, the form of positive maps that keep pure states pure: standard, not checked.
- FR15 route D proof: only its premises were read, not re-proved.
- Broadcasting of non-commuting states (imported).
- The general-$d$ matrix $R$ in F03 (checked $d=2$ through the six Pauli states).
- The historical attributions. STO sources.

## Weakest step

The step from the two proofs to the summary claims: independence, "no premise needed for the ban" and "both imply DST" (findings 1, 3). Within the proofs, the weakest is the ENT row, which turns on an unlisted reading of mixtures. The inference in section 5 (finding 2) is wrong and must be replaced before release.

## Second round

2026-12-24. Read: the corrected F01 to F05, RUN-001, check.py, FR66, papers/P180 (paper.tex, final-equations.tex, registry.json), the premise register at a276b31, R235/F04, and the ALU entries of R270 and R277. New checks 9 and 10 are in [review_independent.py](review_independent.py). `check.py` passes. I did not inspect the rendered PDF or images.

### ENT from ALU

**Sound.** With ALU as registered, "every reversible operation is allowed", a unitary on the composite takes a product state to any unit vector. R277/F02 uses ALU in this sense: the whole state space of the system. R270 applies it to joined copies. ALU is new in R291's route 2 list, and it implies ENT. So ENT is not needed in that list. The one extra assumption is that some product state can be prepared. F04 says so. FR66, the registry expression and the F04 final box do not.

**My finding 6 was imprecise.** FR15's list does speak of the operations. Its premise NSG says the probability does not depend "on any joint unitary on all the other parts together" (R235/F04, premise table; FR15.md, Route D line, "NSG also covers any joint unitary on all the other parts"). The proof uses this in two places: R235/F04, "All purifications of one $\rho$ are related by unitaries and added parts on the remote side", and Step 2, "all these $\Phi$ are related by unitaries on $BRC$". The unitary of Step 2 includes Bob's part $B$.

**FR15's ENT verdict depends on how NSG is read.**

- If NSG only says that probabilities are unchanged where such a unitary happens to be available, FR15's verdict stands.
- If it says that nothing is changed by operations that can be **done**, then with a spare part the remote operations alone make $A$ and $B$ entangled from a product state: act on $B,R$, then swap $R$ with $A$ (check 10). ENT then follows. The R235/F04 countermodel "only product states" cannot allow these operations, and its sentence "NSG and CND hold because the rule factorizes" does not cover them.

So R291 may not say flatly that FR15's "list does not include ALU, which its proof uses". The list contains the remote operations inside NSG and does not list them as a separate premise. FR15 should not be changed from here. Record it as an open point for R235.

The same swap argument shows that route 2 does not need all of ALU, only the remote operations that NOS refers to. ALU stays UNRESOLVED: with ENT and no operations at all, I know neither a proof of the outcome rule nor a model.

**Own-state reading.** The statement "ENT is redundant under both readings" needs "the outcome rule being given" in the second reading. Without ENT, FR15 does not derive the rule there. That reading also contradicts SVO as R291 words it.

### TNS

Consistent. The verdicts belong to different lists. Route 1 has a countermodel. Route 2 has neither a countermodel nor a proof, because ENT and CDV are worded with the tensor product. **The register row should read NEEDED**, with the direct-sum evidence and the note "shown for route 1; part of the statement of the ban". One verdict of UNRESOLVED would lose a proven result. FR66's table has two TNS rows and HSP "all"; whoever fills the register should take one row per key.

### New keys

No duplicate. LDV differs from LIN and CLN, which speak of the wave equation. HSP is not registered; QM ("states and measured quantities follow quantum theory") contains it and much more. CDV extends CND.

**"Real or complex" is wrong for the $5/6$ bound.** On a real qubit a linear isometry with real entries copies every state with fidelity $\tfrac12+\tfrac{\sqrt2}4\approx0.854>\tfrac56$ (check 9). The proof of $5/6$ uses rotations of the whole Bloch sphere. F03, the paper, the final box and FR66 section 4 must say **complex** qubit, and $(d+3)/(2d+2)$ likewise. The two routes to the ban do work over real numbers.

### DST, independence, experiment

- DST is now described correctly as a stronger form of the ban.
- Independence: correct. "Route 2, and LDV with NRM, imply DST; LDV alone does not."
- Experiment: correct. The bound is on the average, and the comparison rests on rotation symmetry. The source reports the invariance of its source as verified independently.

### Price 3, 3, 8

The counts are right: HSP, TNS, LDV; HSP, TNS, DST; HSP, TNS, ALU, NOS, CDV, CRT, SVO, OUT. "If FR15's premises are already paid, route 2 adds only CDV beyond CND" holds when the remote operations are counted as part of NSG. It conflicts with the sentence that FR15's list lacks ALU. Fix that sentence and the two agree.

### Case page and paper

The short answer is correct, readable without the project, and names every NEEDED premise of each route in plain words: multiplying states, adding sums, not becoming easier to tell apart, no change at a distance, the matching state after a device, certainty. I found no claim of novelty or confirmation. One claim goes beyond the evidence: the paper says the nonlinear norm-keeping evolution "is the kind" that P123 uses against linearity. F04 says it is not shown whether that logarithmic equation gives a copier.

### First-round findings

| Finding | State |
|---|---|
| 1 DST implication | resolved |
| 2 experiment inference | resolved |
| 3 TNS shared | resolved; see W-A |
| 4 LIN against LDV | resolved |
| 5 DST restates | resolved |
| 6 premise list | resolved; my wording on FR15 was imprecise, see E-A |
| 7 joint rule of model B | resolved |
| 8 reading of a mixture | resolved by the change to REDUNDANT; see G-A |
| 9 meaning of "copy" | resolved in F04 and the paper; FR66's row does not say it (W-B) |
| 10 sometimes-successful copiers | resolved |
| 11 sufficiency | resolved |
| 12 to 19 | resolved |

### Remaining items

**ERROR**

- E-A. "FR15 marks ENT needed, but its list does not name ALU, which its proof uses" (F04, FR66 section 4, paper "Earlier results"). Proposed: "FR15's no-signalling premise speaks of every joint unitary on the other parts. If these are operations that can be done, ENT follows there too, and FR15's product-state countermodel does not allow them. This run does not change FR15."

**GAP**

- G-B. The $5/6$ and $(d+3)/(2d+2)$ bounds need a complex space; HSP allows a real one.
- G-A. "Redundant under both readings" (F04, paper F04): add "with the outcome rule given" for the own-state reading.

**WORDING**

- W-A. FR66: "Neither list contains the other. So ..." The conclusion follows from "each list gives the ban by itself", not from non-containment.
- W-B. FR66, TNS row: say that "copy" there means one system in two places.
- W-C. Add "one product state can be prepared" where ENT is derived (FR66, registry, final box).
- W-D. F02, model D: "DST implies neither LIN nor NOS" should read LDV.
- W-E. Paper, "Earlier results": drop or qualify "is the kind that [7] uses".
- W-F. Final box F03, "surely: orthogonal states": norms must be kept.
- W-G. Paper F01 cites P124 for the outcome rule with ALU in its list; P124 names these operations inside its no-signalling premise. Say so.

### Weakest step now

The verdict "ENT REDUNDANT". It is correct for the list as written, but it rests on a strong added premise, and what it means for FR15 turns on the reading of NSG. The proofs of the ban themselves are unaffected.
