# R294 · Independent review (FR69)

2026-12-24. Checks: [review_independent.py](review_independent.py) (PASS). The author's `check.py` also passes.

## Derived before reading the notes (from PLAN.md only)

- F01: $-(q^2/M)\,\epsilon'^*\!\cdot\epsilon$ from $M\ddot X=qE$ and dipole radiation. Needs long wavelength, a radiation law, $P=M\dot X$, no soft internal mode. A support removes the result.
- F02: the order-$\omega$ term is a spin and moment term, $\propto(\mu-qS/M)^2$ (Low, Gell-Mann–Goldberger, from memory). Radiation damping is also linear in $\omega$, at order $q^4$.
- F03: the limits do not force minimal coupling; field-squared terms keep both.
- Not derived beforehand: the Maxwell-stress force step, the tree amplitude, the magnetic soft mode, the missing momentum premise, anything on F04.

## Findings

1. **ERROR. A premise is missing: momentum balance between field and body.** Maxwell's equations fix the field and its stress. They do not say that the momentum flux through the sphere goes into the body. NWT says "force" but not which force. Model: Maxwell, $M\ddot X=\lambda qE$, nothing else present, bounded inside. All four listed premises hold and $f(0)$ is $\lambda$ times the boxed value. So "PROVEN from the list" is false as listed. Add CON (registered) or CBF, with the Maxwell stress as the field's momentum flux, to F01, F04 and the page.
2. **ERROR (follows from 1). The NWT countermodel breaks the missing premise.** $\dot X=bF$ does not conserve momentum; F01 says so. Once CON is listed, a new model is needed. One that works: isolated body with $P=\tau\ddot X$ (no constant inertia), $\dot P=qE$. Momentum balance, ISB and IGP hold and $f\sim1/\omega$. Check 3.
3. **ERROR. IGP as worded does not give the result.** It bounds the response to a uniform (electric) field. A free magnetic needle (moment $m$, inertia $I$, no charge) is turned by the wave's magnetic field and radiates $4\pi\epsilon_0 f=-m^2/Ic^4$ (perpendicular orientation) at every small frequency. Maxwell, NWT, ISB and IGP hold. F01 says "read as: all internal answers bounded", but the key text in F04 and the page row do not. Reword IGP to cover the electric and magnetic answers. Check 2. The sentence that higher multipoles carry further powers of $\omega$ then needs the stronger wording.
4. **GAP. MXW.** A model exists if "light" may be another field: scalar waves, force $-g\nabla\phi$, source $g\,\delta(x-X)$. It gives $f(0)\propto g^2\cos\theta/M$: finite, but not $\epsilon'^*\!\cdot\epsilon$ (check 4). NWT, ISB and the bounded inside carry over in scalar form. So the formula needs the vector radiation law, while "only charge squared over mass survives" also holds for the scalar. A massive carrier is no model: it has no zero-frequency wave. UNRESOLVED is acceptable if "light" is read as a vector field; say which reading is used. The note should not say only that no model was built.
5. **GAP. IGP is close to the conclusion.** With $d=qX+d_{\rm int}$, the claim $f(0)$ equals the free value exactly when $\omega^2 d_{\rm int}\to0$. IGP asks slightly more. It is a physical condition on the inside, not a circle, but the note should say this. The two-free-charges model is weak: Coulomb forces between the charges are Maxwell fields and are dropped. A free rotor with a permanent dipole is clean (check 5); make it the main model.
6. **GAP. The near-zone step is an estimate.** The dropped field momentum is argued by order, as F01 says. The stress check covers the monopole only; "higher multipoles give no flux" is stated, not checked. I believe both.
7. **WORDING. The row "MCP from the two limits, NEEDED".** It is not a premise removal, and it sits beside "MCP REDUNDANT". Suggested: keep one MCP row for the zero-frequency value (REDUNDANT as input). Below the table state: "Claim that the two limits imply MCP: COUNTEREXAMPLE. MCP stays a ledger premise." For spin 0 the field-squared terms keep both limits. A Pauli term keeps the zeroth order and the form of the linear term, but changes its value: forward it is $\propto\kappa^2$. So for spin 1/2 a measured Dirac value of the linear term would force $\kappa=0$; field-squared terms still break MCP. F03 says this about Pauli; its opening "all keep ... the zero-frequency limit" is correct.
8. **WORDING. "Magnetic moment as input, NEEDED"** is a dependence, not a premise. Say "the linear term depends on it". The "lowest order in the coupling" condition matters: radiation damping is linear in $\omega$ at order $q^4$. Angle dependence and the general theorem are imported; only the forward tree value is checked.
9. **WORDING. Charge conservation REDUNDANT.** Correct, but ISB's second clause ("no charge enters or leaves") does most of the work. Say so.
10. **GAP. New keys.** IGP and ANR have no registered duplicate that I see (not TPO, not CLS; GRB, RAX and DEC are different). ISB overlaps CLS ("every participant listed") and NOF ("no other force acts"). Justify it or reuse them. NIW and SLW are registered and used in the domain; NIW is not in the table. CON is missing (finding 1).
11. **GAP. The page omits that the proton is composite.** F05 says it. Without it "structure beyond the simplest coupling" reads as evidence against MCP. The proton's structure arises from constituents that are taken to couple minimally. The experiment decides no verdict row of this case: it tests neither $f(0)$ nor MCP for elementary charges. Say that plainly.
12. **WORDING. Short answer.** "Very slow light sees only a body's total charge and total mass" is unconditional; it needs a free body without soft internal motion. "These three are shown to be needed" must change after findings 1 to 3. Also name the weak wave, the body at rest and no other incoming wave. "STO" is not explained for an outside reader.

## Verdict per premise row

| row | author | reviewer |
|---|---|---|
| NWT | NEEDED | NEEDED, with the replacement model of finding 2 |
| ISB | NEEDED | NEEDED (support model keeps the rest; it tests only the first clause) |
| IGP | NEEDED | NEEDED after rewording; insufficient as worded |
| MXW | UNRESOLVED | UNRESOLVED for vector light; NEEDED if a scalar carrier is admitted |
| momentum balance (CON) | not listed | must be added; NEEDED ($\lambda$ model) |
| charge conservation | REDUNDANT | REDUNDANT |
| MCP, zero-frequency value | REDUNDANT | REDUNDANT |
| quantum theory, classical value | REDUNDANT | REDUNDANT |
| moment, linear term | NEEDED | dependence shown (forward, spin 1/2, tree level) |
| REL, GAU, ANR, IGP, linear term | UNRESOLVED | UNRESOLVED |
| MCP from the two limits | NEEDED | replace: the implication is a COUNTEREXAMPLE |

## Other points

- Signs and factors of $f(0)$ and $\sigma$ agree with mine. The forward tree value $-i\alpha\kappa^2\omega\,\sigma\cdot(\epsilon'^*\times\epsilon)/2m^2$ agrees in a second representation (check 6).
- The proton number $1.97\times10^{-35}$ m² is right. The polarizabilities and errors match the arXiv abstract. The NIST $\sigma_T$ value matches the opened page.
- No claim of novelty or confirmation found. The page says the results are known.
- Price: "no entry removed, MCP stays" is right. The five cases and their verdicts are confirmed by F04.py at a276b31.

## Not checked

The paper's data and Born-term passages (abstract only). Low and Gell-Mann–Goldberger sources. The angle dependence of the linear term. The case-by-case statements on FR33, FR60, FR32 and on FR48, FR56, FR64 beyond the registry verdicts. STO.

## Weakest step

The force step of F01: it assumes that field momentum flux becomes body momentum without listing it. Everything marked PROVEN rests on it.

## Second round

2026-12-24. Read: the revised notes, `check.py` scripts F01 and F04, FR69, P183 (`paper.tex`, registry, final equations, README). The PDF was not inspected. The first round above is unchanged. `review_independent.py` has one added check and passes.

### The new list

- CON, NWT, NOF, IGP needed: the four countermodels keep the other rows as the author states them. The $P=\tau\ddot X$ body, the support, the rotor and the needle are sound. ISB, NIW and vector Maxwell unresolved: agreed.
- The registered text of CON at a276b31 is "Energy and momentum are conserved in every frame". It does **not** carry the Maxwell-stress clause. The $\lambda$ model satisfies the registered text: take $\lambda$ times Maxwell's momentum and energy as the field's. So the added clause is what the model breaks, and it is a premise of its own (R1).
- IGP now covers both answers. Rotor and needle are correct. "Close to the conclusion" is in F01, RUN-001 and the paper, not on the case page (R4).
- The converse is now a statement. Good.
- Price: no entry removed and MCP stays in five cases: agreed. The count of new premises is short by one (R1).
- Experiment: values and the "decides no row" statement are right. One old sentence in F05 says otherwise (R3).

### Remaining items

- **R1. ERROR.** The momentum-flux clause is an uncounted new premise presented as the registered key CON. `experiments/R294/F04.md:17`, `papers/P183/paper.tex:102` (and :18), `reconstruction/FR69.md:25` and :40. Register it as a new key (field momentum flux is the Maxwell stress), list it beside CON, and count it in the price. The NEEDED verdict belongs to that clause.
- **R2. ERROR.** A body that is polarisable, or "stretches in the field", does not break MCP: a composite of minimally coupled parts does this, as the experiment section itself says. `reconstruction/FR69.md:7` (short answer); `experiments/R294/F03.md:9` with :13 ("Each breaks MCP"); `papers/P183/paper.tex:65` with :75-79. Drop it as an MCP countermodel, or call it only a structure the limits do not fix. On the page say "an added coupling to the square of the field". The conclusion stands on the Pauli and field-squared terms.
- **R3. WORDING.** `experiments/R294/F05.md:15`, last sentence: "it tests MCP for composite bodies" contradicts "not evidence against MCP" and "decides no verdict row". Delete the clause. `experiments/R294/F03.md:21`: a proton's polarisabilities are not a violation of MCP.
- **R4. GAP.** `reconstruction/FR69.md`, after the table (line 34): add that IGP is close to the conclusion.
- **R5. WORDING.** `reconstruction/FR69.md:5`: "Momentum is conserved between light and the body" should add "with the momentum that Maxwell's theory gives to light". "does not respond strongly" should be "its response stays bounded".
- **R6. WORDING.** The premise lists for the linear term differ: `reconstruction/FR69.md:36` omits parity and time reversal; `paper.tex:61` omits quantum theory and parity from the unresolved list; so does `F02.md` under Verdicts.
- **R7. WORDING.** `experiments/R294/F01.md:30`: "carry positive powers of $\omega$ or are bounded times $\omega^2$" is unclear. Say that with bounded answers these waves vanish as $\omega\to0$.
- **R8. WORDING.** `reconstruction/FR69.md:48`: the free-parts sum needs parts with no forces between them.
- **R9. WORDING.** `paper.tex:40-46` gives the countermodels but the body never says "needed: CON, NWT, NOF, IGP"; only the final page does.

### First-round findings

| no. | status |
|---|---|
| 1 momentum premise | added in every file; key and price still wrong (R1) |
| 2 NWT countermodel | resolved |
| 3 IGP electric only | resolved |
| 4 MXW | resolved |
| 5 IGP close to conclusion; rotor | resolved in F01, RUN, paper; missing on the page (R4) |
| 6 near-zone, multipoles | resolved |
| 7 converse row | resolved |
| 8 moment as dependence | resolved; list wording (R6) |
| 9 charge conservation | resolved in F01 and paper; the page row is terse but not wrong |
| 10 keys | resolved for NOF, ISB, NIW |
| 11 composite proton | resolved on page and paper; leftover in F05 (R3) |
| 12 short answer | mostly resolved (R2, R5) |

The short answer is readable without knowing the project and names CON, NWT, NOF and IGP. It is right once R2 and R5 are fixed. No claim of novelty or confirmation found. Weakest step now: the near-zone order argument, and the flux clause that R1 asks to be counted.
