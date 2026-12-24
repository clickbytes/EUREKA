# R282 · Independent review

2026-12-24. Separate worker, not peer review. [Own checks](review_independent.py) (no import of the author's code, no live register).

**Order of work.** Read first: [PLAN](PLAN.md), R272/F03, F04, models.py, the 22 rows of `premises.json` at 1394edc, and the case pages FR11, 14, 15, 18, 25, 31, 36, 38, 47, 49. Noted before opening the author's notes (in the review session, not in a file):

- BND and LFE cannot fail in a finite system.
- MES, NRM follow from EGN with a positive norm. REV follows from a date-free unitary motion. TRV is nearly empty in finite dimension.
- MES ⇒ REV needs date independence. REV does not give MES for maps on rays (a flow to one pole, reversed by a swap). It does for finitely many states.
- ACT from EGN, GRP, PSN. NOS from PIN and OUT needs a hidden description whose weights ignore settings. PIN is automatic if λ is the state.
- SVO is circular inside CND. A generating set of about 13 or 14 among 20.

Not derived beforehand: the variants (W for EGN, the cycle for RVS, the recording rule for OUT) and the clash in E1.

## Findings

**E1 · ERROR. The OUT variant also breaks PIN.** F01 words PIN as: $\sum_aP(a,b|x,y,\lambda)$ does not depend on $x$. The OUT variant records every outcome of nonzero Born weight with weight 1. For $(|00\rangle+|11\rangle)/\sqrt2$, $\sum_aP(a,b)=1$ when Alice measures $\{0,1\}$ and $2$ when she measures $\{+,-\}$. No description with setting-independent weights can then satisfy PIN, because its average is the table. The code returns PIN true because `PIN` returns `NOS(m)` for a plain description, and `NOS` tests the support of Bob's reduced state, not the sum. Consequences:

- The table entry (OUT, PIN) is wrong. OUT has no variant that keeps the other 21 as worded.
- F04's "12 NEEDED", "13 are independent" and the lower bound 13 are not proved as worded. Proved: 11 plus one of ACT or GRP, so **12**. The upper bound 13 stands.
- Repair: word PIN, like NOS, on "is $b$ recorded", not on a sum over $a$. The variant then keeps PIN, D7 still works (OUT turns the record weight into the sum), and 13 returns. F01, F03, the code and the page need the change, and `PIN` must compute it.

**G1 · GAP. D6 needs a convention that is not stated.** A motion on rays fixes $G$ only up to a real function of the date times 1. Take $G(t)=E(t)=E_0+t$. EGN holds ($\lambda=1$, $c=0$), the motion on states is date-free, PSN holds, and $E$ depends on the date. "Take $G$ with its phase fixed" assumes that this phase is date-free, or that $E$ is. State it in EGN or in class item 3. The code disagrees with F01 here: `GRP` differentiates the matrix $G$ and returns false for this model, although $\Phi_{t+u,s+u}=\Phi_{t,s}$ on states. The bounds do not use D6 (ACT stays in the generating set). The verdict "ACT redundant" does.

**G2 · GAP. NRM cannot fail in the stated class.** Class item 1 makes states unit vectors and motion a map on states. So the norm is kept by construction. NRM is true in all 18 models, and its test for the normalised flow is $n/n-1=0$. By the plan's rule it belongs with BND and LFE: three cannot fail, seven are derived. In FR14 the sentence has content because evolution is linear on vectors. Under that reading the FLOW variant does not keep NRM: its linear map shrinks norms and is renormalised by hand. TRV is close: a linear norm-keeping map in finite dimension is onto, and only the dephasing channel breaks TRV.

**G3 · GAP. NOS is redundant only through a widened PIN and an uncounted premise.** The list's PIN speaks of the distant *setting*. NOS speaks of anything done to other systems. D7 covers that because class item 4 lets a setting be any operation or "part absent". It also uses that weights ignore settings, which FR25 counts as a premise (SET, NEEDED), and that a description exists at all. F05 names the second; the page does not. With PIN read on measurement settings only, NOS is not derived.

**G4 · GAP. The program checks a table more than it checks statements.** Many truths are literals: SVO for every rule but one, CRT and CND for the recording rule, OUT for the uniform rule, BND, LFE, TRV. `support_patterns_ok` compares a pattern with a product built from that pattern and cannot fail. F04.py checks 1 and 2 are true by construction. E1 passed for this reason. A probe (scratch) that makes SVO, CRT, POS, PSN or EQW always true is caught, because a variant expects it to fail. A statement that is too lenient on a variant built to fail something else is not caught: the expected sets were written with the codings.

**The planted claim** is rejected for the right reason: the date variant fails GRP and ACT, and the message lists both. It tests the comparison, not the codings.

**W1 · WORDING. REV as worded is stronger than a reversal.** It asks $\Theta\Phi_{t,s}\Theta^{-1}=\Phi_{t,s}^{-1}$ for every $t,s$. With $\Phi_{t,r}=\Phi_{t,s}\Phi_{s,r}$ this forces adjacent propagators to commute on states. The usual rule for a date-dependent motion reflects the dates too.

**W2 · WORDING. Three "redundant" verdicts are containment of sentences.** REV is inside RVS. GRP is inside ACT ("date-free action"). The rule of the state is inside CND, which gives SVO. F04 says so for SVO only. These say that sentences overlap, not that physics implies something.

**W3 · WORDING. MES and REV.** The correction to R272/F04 is right for a quantum system. I checked the flow: $SAS\propto A^{-1}$, and $\{p_0>\tfrac12\}$ is mapped strictly inside itself. "Count" here means volume on states (rays). The same ray map is a determinant-1 linear map on $\mathbb C^4$, which keeps volume on vectors, so say which. R272's sentence is right for finitely many states with a date-free motion. The other direction, MES ⇒ REV, also fails for a quantum system without date independence; F04 does not say this.

**W4 · WORDING. Smaller points.** The DATE variant leaves $H(X)$ date-free, so class item 3, $H(X_0)=E$, fails for it at $t\ne0$. The CRT variant gives weight to outcomes whose conditional vector is zero, where $\chi_a$ is undefined. The plan asks for one bath; the class has a "resting state" and no bath, so EQW is a property of that state and not the equal weight of part-plus-bath states used in FR18 (F01 lists this as left out).

**W5 · WORDING. The page** ([INDEPENDENCE.md](../../reconstruction/INDEPENDENCE.md)).

- "13 … are enough to give all of them" holds only with the uncounted class: complex vector space, tensor product, finite size, at most two measured parts, a description whose weights ignore settings, work as a mean. None of this is in the two-sentence answer, and section 1 omits most of it.
- "A program checked … which sentences hold and which fail" is too strong (E1, G4).
- A reader from outside cannot parse "premise list of these reconstruction cases", "STO", "CONDITIONAL", "third synthesis".
- "REDUNDANT with the next but one, not both" depends on row order. Name the partner.
- "(only for a resting state at the lowest energy)" is unclear.
- Section 5 needs "settings independent of hidden causes, all runs counted" (F05 has the first).
- It does say that the number is not a number of laws, and it claims no novelty. Good.

## Is "13 and 13" physics or wording?

Wording. The two numbers are equal because every sentence was either derived or given a variant inside one chosen class.

| reading | generating set | status |
|---|---|---|
| F01 as worded | 12 to 13 | E1 |
| PIN restated on records | 13 | checked in part |
| drop PSN, PIN, POS (nothing observable) | 11 | author's check; unaffected by E1 |
| then one action constant ($W=1$), EGN follows | 10 | argument |
| then "not confined to the lowest level" assumed, EQW follows | 9 | argument |
| then NOS, CND as sums over single outcomes, OUT cannot fail | 8 | argument |
| PIN on measurement settings only, NOS not derived | +1 | argument |
| a class with infinitely many states, BND and LFE can fail | up to +2, proofs to redo | argument |

A fair range is **about 8 to 16**. The subset is also not a measure of content: joining sentences changes the count.

## Lower bound and cheap variants

The logic is sound. A sentence whose variant keeps all others must be in every generating subset. The date variant breaks exactly GRP and ACT, so one of them must be in it. Only the variant for OUT fails the hypothesis (E1).

Six of the 13 have a variant that changes a part which no other sentence reads, or reads in a way the change cannot touch: RVS (chosen variables), GDC (the family $H(X)$), ALU (allowed operations), POS and PIN (the hidden description), PSN (the sign of the norm form). RVS, GDC and ALU still state something a system could violate. POS and PIN change only unobserved causes. PSN is weakest: $\eta\to-\eta$ is a sign convention with no physics. In FR21 and FR40 a negative norm matters because it sits beside positive ones. An indefinite $\eta$ would be an equally cheap variant here, since the outcome rules never read $\eta$. EQW is independent only for a resting state in a degenerate lowest level.

## BND and LFE

Fair as a statement about the class, and F01 says both removals rest on finiteness. The LFE argument is right for positive temperature. It is a result of the class chosen: the cases that use them (bounded energy for fields; FR36's smooth mean-field function) are not about a finite system. The count "20 that can fail" says nothing about their independence in general.

## Verdict per statement

| statement | verdict |
|---|---|
| RVS, CRT, CND, CPS, ALU, EQW, GDC | NEEDED: holds (EQW, GDC, ALU cheap) |
| EGN | NEEDED: holds; rests on allowing $W$ not a multiple of 1 |
| POS, PIN, PSN | NEEDED: holds formally; no observable content |
| OUT | **not shown** as worded (E1); NEEDED after the repair |
| MES | REDUNDANT: holds (D2) |
| REV | REDUNDANT: holds (D3), by containment |
| TRV | REDUNDANT: holds (D4); nearly cannot fail |
| NRM | holds, but cannot fail in the class (G2) |
| SVO | REDUNDANT: holds by the wording of CND |
| NOS | REDUNDANT: holds with the wide PIN and class item 4 (G3) |
| GRP | REDUNDANT: holds, by containment in ACT |
| ACT | REDUNDANT with a phase or zero-of-energy convention (G1) |
| BND, LFE | cannot fail: holds in the class |
| upper bound 13 | holds |
| lower bound 13 | 12 as worded; 13 after the repair |
| R272 MES/REV correction | holds (W3) |

## Not checked

Positivity of the transfer rule and its no-signalling in general (R235/F04). The passivity theorem of R270/F02. The extension of F02 to parts of other size. Every cell of the 22 by 18 table by hand: I read the code and attacked the single variants. The PIN repair across all variants. The alternative readings marked "argument". No external source was opened.

## Weakest step

The match between the sentences in F01 and their codings. E1 is a case where they differ and the program passes.

## Second round

2026-12-24. Read: the corrected F01 to F05, models.py, F01.py to F05.py, check.py, RUN-001.md, [INDEPENDENCE.md](../../reconstruction/INDEPENDENCE.md) and the source of [P171](../../papers/P171/paper.tex). The first round above is unchanged. `review_independent.py` is extended (parts 7 to 11).

### Checks asked for

**1. PIN and the variants.** The new wording, "the weight that $b$ is recorded", is computed from the model's description. The OUT variant keeps it (part 7, my own recoding on a few states and bases). Every single variant breaks only its own statement in the author's table, and `check.py` passes. So **13** holds with this wording and **12** is what the sum wording proves. That the new wording keeps the meaning of the list entry is a fair reading, and it is called one. R240/F01 writes $P(b|x,y,\lambda)$ but assumes one outcome, where both wordings agree, so the source does not decide.

**2. NRM, ACT, GRP.** NRM among the statements that cannot fail is right for rays. With the date-free lowest level, D6 is complete: $E_1+c(t)$ has a date-free lowest level only if $c$ is constant. The control $G=E+t$ keeps all 22. One slip remains (G7).

**3. Computed values and literals.** The outcome statements and PIN are now computed. The literals are listed. The planted wrong codings behave as stated. The three "not noticed" are only those the author planted. In a scratch probe three more lenient codings also pass: EQW asked of the lowest level only, POS asked of the weights but not the responses, RVS without the condition on $\omega$. F03 already says why. F04.py's D7 check is still true by construction and says so.

**4. Range.** 11, 12 to 13 and 13 are program results (11 with G6). 8, 9, 10 and 14 are arguments. Leaving out 16 is fair, and F05, RUN-001 and the paper say so; the page does not. See G5.

**5. The class.** Items 1 to 8 name what the first round asked for, including SET and the zero of energy. Item 1 does not require $\eta$ to be positive. That matters (E2). The dephasing variant sends pure states to mixed ones, so it is not a model of items 1 and 2; no bound uses it, but it is the only variant that breaks TRV.

**6. Page and paper.** The first sentence of the short answer is right for the stated wording and class. Its second sentence needs "partly argued". See E3, G5, W6.

### First-round findings

| finding | state |
|---|---|
| E1 PIN and its code | **resolved** |
| G1 phase and zero of energy | **resolved**; see G7 for a new slip in D6 |
| G2 NRM | **resolved** |
| G3 wide PIN, SET | **resolved**: class items 5 to 7 |
| G4 literals | **resolved in the main**; the limit is stated |
| W1 REV | **resolved** (dates mirrored) |
| W2 containment | **resolved** |
| W3 MES and REV | **resolved**; an example for the last step is given below |
| W4 small points | **resolved** |
| W5 page | **partly**: see E3, W6 |

### Remaining and new items

**E2 · ERROR. BND and LFE can fail in the stated class.** F01 says three statements cannot be violated by any model of the class. The proofs for BND and LFE take $E$ to be a Hermitian matrix. Item 3 only asks $E$ to be $\eta$-self-adjoint, and $\eta$ is positive only if PSN holds. Take $\eta={\rm diag}(1,-1)$, $E=\begin{pmatrix}0&2\\-2&0\end{pmatrix}$. Then $E$ is $\eta$-self-adjoint with eigenvalues $\pm2i$: there is no lowest value. With $M={\rm diag}(1,-1)$ and $kT=1$, $Z(h)=2\cosh\sqrt{h^2-4}$ vanishes at $h^2=4-\pi^2/4$, so $F$ is singular there. The first round accepted "cannot fail" and missed this.

- Right verdict: BND and LFE are **REDUNDANT, from PSN**. Only NRM cannot fail. So 12 needed, 9 derived, 1 cannot fail, and 21 statements can fail.
- **13 does not change**, because PSN is already in the generating set.
- Adding "$\eta$ positive" to the class is not a repair: PSN would then be unable to fail and the count would be 12.
- To change: F01, F04, F05, F03's text on literals and "always true", `BND`, `LFE` and `AUTOMATIC` in the code, RUN-001, the page's table, the paper (abstract, section on three statements, F04, bounds box), the final equations and registry F01.
- "PSN changes nothing observable" is true of the variant $\eta=-1$ only. An indefinite $\eta$ can break MES, BND and LFE.

**E3 · ERROR. "Finitely many states".** The page's class sentence, F05, the final equations and registry F01 say the systems have finitely many states. They have finite **dimension** and infinitely many states. The page's own section 4 and the MES/REV correction rest on that difference.

**G5 · GAP. The range is a list of chosen readings, not a bound.** It is printed as a boxed inequality. The lower end applies four changes one after another; the upper end takes one change at a time. SET counted together with the narrow PIN gives up to 15 by the same method. Each downward step moves a sentence into the assumptions, and more such steps could be chosen. The step to 8 says OUT "cannot fail"; what the first round showed is only that the sum reading presupposes it (that row of my table was too strong). The page says "reasonable readings give from 8 to 14" without saying that 8, 9, 10 and 14 are arguments. Say "the readings we looked at gave", and which are checked.

**G6 · GAP. The reading with 11 assumes PSN, it does not drop it.** MES is derived from EGN and PSN, and F04.py adds PSN, PIN and POS back before taking the closure. Word it "assume", not "leave out". The page says "Without those three the number is 11".

**G7 · WORDING. D6 writes $W=\lambda$ times 1.** With $h=\eta(\psi,E\psi)$ this needs $W=\lambda\eta$, or a basis with $\eta=1$ (part 9). The paper has the same line.

**G8 · GAP (small). MES without date independence.** The paper states that MES then supplies no reversal; F04 says no example is built. One exists (part 10): $G(t)=e^t\,{\rm diag}(0,1,3)$. The motion is unitary. An antiunitary $\Theta$ needs $G(2c-t)\simeq G(t)$, false since $e^{2c-t}\ne e^t$. A unitary one needs $G(2c-t)\simeq-G(t)$, false since the level gaps $(1,2)$ and $(2,1)$ differ by no positive factor that matches them.

**W6 · WORDING.**

- Page: "22 sentences" is never explained in plain words at the top (say: basic assumptions about motion, energy, measurement and heat). "Run R282", "P171" and "STO" remain.
- Page: "A program built variant systems." The author wrote them; the program evaluated them.
- Page, section 4: the "quantum motion" that does not keep the count is a renormalised non-unitary map, not a quantum evolution in the usual sense. Say so.
- Page, section 4: the corrected remark is in R272/F04, not in the linked summary.
- Paper: the table's REV omits "$\Theta$ unitary or antiunitary, $\Theta^2\sim1$". Its NOS omits "parts added or removed", which the proof of SVO uses.
- No claim of novelty was found on the page or in the paper.

### Verdicts after the second round

| statement | verdict |
|---|---|
| RVS, EGN, CRT, CND, OUT, CPS, ALU, EQW, GDC | NEEDED: holds |
| PSN, POS, PIN | NEEDED: holds; the variants change nothing observable |
| MES, REV, TRV, SVO, NOS, GRP, ACT | REDUNDANT: holds |
| NRM | cannot fail: holds |
| BND, LFE | **not** "cannot fail"; REDUNDANT from PSN (E2) |
| 13 (12 with the sum wording) | holds |
| 8 to 14 | readings, partly argued (G5) |

Not checked: the built PDF and figures of P171, the whole table by hand, the transfer rule in general, R270's theorem. The weakest step is still the match between short entry, exact statement and code, and now also the class: E2 came from a proof that assumed more than the class states.
