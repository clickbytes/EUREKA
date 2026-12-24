# R264 / FR43 · independent review

2026-12-24. Derivations below were written from the frozen [plan](PLAN.md) before the author's notes were read. Exact checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## Own derivation

- **F01.** For $\psi,\psi'\,,x\psi\in L^2$ and zero means, $0\le\|x\psi+c\psi'\|^2=\langle x^2\rangle-c+c^2\langle k^2\rangle$ for all real $c$. The discriminant gives $\Delta x\,\Delta k\ge1/2$. The cross term needs $x|\psi|^2\to0$. The quantum input is $p=\lambda k$ and a probability rule.
- **F02.** Cauchy-Schwarz on $f=(A-a)\psi$, $g=(B-b)\psi$: $\Delta_A^2\Delta_B^2\ge|\langle f,g\rangle|^2$. Empty iff $f\perp g$. Angle on $[0,2\pi)$: ${\rm Im}\langle f,g\rangle=\frac\lambda2(1-2\pi|\psi(0)|^2)$ by parts. The pair $\cos\theta,\sin\theta$ needs no boundary term.
- **F03.** Commuting meter and output observables give $[A,B]+[N,D]+[N,B]+[A,D]=0$, hence the three-term bound. The product follows if $\langle\xi|N|\xi\rangle$ and $\langle\xi|D|\xi\rangle$ are multiples of 1. A meter that does nothing, or an ideal measurement of $A$, breaks the simple product. For qubits with $\pm1$ outputs, joint measurability $|c+d|+|c-d|\le2$ and convexity give $\delta_X+\delta_Z\ge2-\sqrt2$.
- **F04.** $|d\langle A\rangle/dt|\le2\Delta_A\Delta E/\lambda$. A strong impulsive coupling to a known $H$ measures energy in any time.

The author's results agree with these. F02-F04 algebra, the entropy series, the angle relations, the symmetry step, the attaining POVM, the Ozawa witnesses, the Gaussian realisation and the neutron formulas are correct.

## Points pressed

1. **Qubit bound.** Correct for $\pm1$ outputs. $C-X=c_0+(\mathbf c-\hat x)\cdot\sigma$ gives the stated $\delta_X$. $T(\mathbf c,\mathbf d)=(R\mathbf d,R\mathbf c)$ preserves objective and constraint; convexity lets one average; $c_0,d_0$ only increase the error. Any joint POVM, including a sequential set-up, is covered. The POVM attains it. See finding 4.
2. **Ozawa and the product.** Proof complete in finite dimension. Both countermodels keep the other unbiasedness half. UED is sufficient, and each half is needed within the list.
3. **Robertson-Schrödinger.** Domain $D(A)\cap D(B)$ is right. Empty condition right. Both angle relations right.
4. **Entropy.** Complete, mixed states included: the argument uses only $|r|\le1$. The series converges at $t=\pm1$.
5. **Mandelstam-Tamm.** Right. The orthogonalization argument closes (restart from the last time with $P=1$). See findings 11 and 14.
6. **Countermodels.** See the table.
7. **Experiment.** arXiv 1201.1833v1 (formulas, 1.6 degrees, about 96 %, scan $0$ to $\pi/2$), 1208.0034v2 ($0.80\pm0.02$, all settings) and 1311.0837 (eqs. 1, 2; critique) were opened as text. They match, except for finding 1. The restricted Gaussian model is right for second moments of one degree of freedom. It shows that this bound does not force non-commuting observables. It does not show agreement on anything beyond those moments.

## Findings

1. **ERROR** (FR43 section 5). "The product stays below 0.77" has no range. It holds for $0\le\varphi\le\pi/2$, the scanned range. At $\varphi=\pi$ the product is $2\sqrt2>1$. State the range and write $\eta=\sqrt2|\cos\varphi|$ if the range is widened.
2. **ERROR** (F05). "Both $\bar N$ and $\bar D$ depend on the system operator for $\varphi\ne0$" is false at $\varphi=\pi/2$. There $\bar D=0$: a $\sigma_y$ measurement does not disturb $\sigma_y$. UED still fails through $\bar N$.
3. **ERROR** (F01 premise table, FR43 row BOR). BOR is written with $\hat\psi$, the transform of the same $\psi$. So it contains SHW, and countermodel 4 then breaks BOR too. Use the wording of `premises.json` (position $|\psi|^2$, momentum $|\hat\chi|^2$). Then the SHW verdict holds.
4. **GAP** (F03, FR43). The sum bound needs a premise that the page does not list: the outputs take the values $\pm1$. Countermodel: the same joint POVM $\frac14[1+(aX+bZ)/\sqrt2]$ with outcomes relabelled $\pm\sqrt2$. Then $C=X$, $D'=Z$ and $\delta_X=\delta_Z=0$. It is one joint measurement, so it keeps the listed premise. Add the premise to the table and the short answer.
5. **GAP** (FR43 evidence link). "Two separate sharp measurements" is cited to F03. F03 does not contain it. The countermodel itself is valid ($\delta=0$ for both). Add it to F03.
6. **GAP** (F01, FR43). "One constant $\lambda$" is stronger than needed. A floor $|\lambda_\psi|\ge\lambda_0>0$ gives $\Delta x\,\Delta p\ge\lambda_0/2$, and this is what [FR05](../../reconstruction/FR05.md) M1 states. A model with $\lambda_\psi\in[1,2]$ breaks "one constant" and keeps a floor. What is needed is the floor. The countermodel $\lambda_\psi\to0$ shows exactly that. As written, FR43 is weaker than FR05.
7. **GAP** (F02, F04 inner-product countermodels). The witness state is valid. But the operators are nilpotent, hence not diagonalisable, and other unit states have negative "variance". Example for F02: $\psi=(1,\frac12,-\frac12)$ with $A=A[(0,1,1)]$ gives $-3$. So the outcome rule is kept only as a formula at the witness state, not as a rule for outcomes. Say this, and limit the verdict to "positivity is needed for the inequality from the rule read state by state".
8. **GAP** (F05). "Quantum states give $VW-K^2\ge\lambda^2/4$ (F02)". F02 proves it for pure states only. The set equality includes mixtures. One line closes it: the covariance matrix of a mixture is $\sum p_i\Sigma_i$ plus the covariance of the means, and $\sqrt{\det}$ is concave on positive matrices.
9. **GAP** (FR43 table). The error-disturbance and worst-case blocks have premises with no row: finite dimension, positive inner product, Born rule, the meter model (state, unitary, meter observable), Ozawa's definition. Mark them UNRESOLVED or name them as fixed assumptions. The page does not say that these proofs are for finite dimension.
10. **ERROR** (F03, last table). "'Heisenberg's disturbance relation is violated' is a statement about one definition" conflicts with the table above it, where the product $\ge c/2$ fails for qubits under all three definitions. What depends on the definition is the replacement bound, and the $x,p$ case.
11. **WORDING** (F04, FR43). $\Delta E\,\tau_A\ge\lambda/2$ reads $0\cdot\infty$ for a stationary state. State $|d\langle A\rangle/dt|\le2\Delta_A\Delta E/\lambda$ as the theorem. The row "time-independent $H$: REDUNDANT" holds for this form only; the orthogonalization time uses constant $H$.
12. **WORDING** (FR43 readability). The bound $\delta_X+\delta_Z\ge2-\sqrt2$ appears only inside a table cell. $\delta$, $X$, $Z$, $\epsilon$, $\eta$, $c$ are not defined on the page. The short answer uses $\lambda$ before defining it and does not state the error bound. The general bound never mentions that $I=\langle[A,B]\rangle/2i$ on the commutator domain.
13. **WORDING** (FR43 section 1). "This page adds general pairs, the angle, disturbance and time." FR05 section 4 already states the angle bound, the unbiased product and $\Delta E\,\tau_A$. New here are the general proofs, the periodic form, the three-term proof, the qubit bound and the time countermodels. No contradiction with FR05 was found apart from the strength in finding 6.
14. **WORDING** (F04). The Aharonov-Bohm model also assumes no free pointer Hamiltonian (or a negligible one), sharp switching, unbounded coupling strength, a prepared narrow pointer and a coupling built from the known $H_s$. FR43 section 4 should name at least "known $H$ and unlimited coupling".
15. **WORDING** (FR43 section 4). "$\Gamma\tau=\lambda$ is exact for a Lorentzian ... and approximate otherwise." A Gaussian line gives 2.355, which is no approximation to 1. Say: approximate over intermediate times for nearly Lorentzian lines.
16. **WORDING.** UED is tagged "new". Unbiasedness conditions of this kind are known (Ozawa 2003; FR05 F04). "A minimum has $\mathbf d=R\mathbf c$" should read "some minimiser has". "No bound of any form holds" should read "no positive lower bound holds at this state". Heisenberg 1927 is used from memory but missing from that list in [sources](sources.md).

## Verdicts on the premise rows

| Row | Author | Review |
|---|---|---|
| LNE | NEEDED | Confirmed. Circle keeps WAV, one λ, SHW, BOR (with Fourier series). |
| WAV | NEEDED | Confirmed. $\tanh$ law gives $\Delta p\le\lambda\kappa$. |
| one nonzero λ | NEEDED | Needed only as a positive floor (finding 6). |
| SHW | NEEDED | Confirmed after BOR is reworded (finding 3). |
| BOR | NEEDED | Confirmed. $|\psi|^4$ gives $\lambda/(2\sqrt2)$. |
| wave equation, dynamics, steps, disturbance | REDUNDANT | Confirmed. |
| positive inner product (pairs) | NEEDED | Confirmed at the witness state, with the limit of finding 7. |
| outcome rule (pairs) | NEEDED | Confirmed. |
| complex numbers, $p=\lambda k$, dynamics | REDUNDANT | Confirmed. |
| mean error state-independent | NEEDED | Confirmed (no-interaction model). |
| mean disturbance state-independent | NEEDED | Confirmed (CNOT model). |
| either, for the three-term inequality | REDUNDANT | Confirmed. |
| joint measurement | NEEDED | Confirmed; evidence missing from F03 (finding 5); premise list incomplete (finding 4). |
| energy generates evolution | NEEDED | Confirmed. |
| positive inner product (time) | NEEDED | Confirmed with the limit of finding 7. |
| outcome rule (time) | NEEDED | Confirmed. |
| no explicit time | NEEDED | Confirmed. |
| constant $H$; bounded energy | REDUNDANT | Confirmed for the rate inequality only (finding 11). |

## Weakest step

The premise list of the worst-case qubit bound. The proof is right, but the listed premise does not suffice: the value set of the outputs is missing (finding 4).

## Second round (2026-12-24)

Read: the revised notes, case page, [paper P153](../../papers/P153/paper.tex), its final equations, registry and README, and the run record. The first round above is unchanged. `check.py` passes.

### 1. Positivity rows: recommendation

**Mark them REDUNDANT given a complete outcome rule, and give the proof.** NEEDED holds only for a rule cut down to two formulas at one state. That is formally a countermodel to the listed words, but it is not an outcome rule: the operators have no outcomes and other unit states have negative variance. The notes use a full rule everywhere else (BOR, the Born rule).

The reason now written in F02 and in the paper is incomplete. States are unit vectors, so for a state $\sum_a\langle\psi,P_a\psi\rangle=\langle\psi,\psi\rangle=1$ says nothing about vectors of negative norm. The conclusion needs this argument (finite dimension, $\eta$ nondegenerate and indefinite). Suppose $\sum_aE_a=1$ and $\langle x,E_ax\rangle\ge0$ whenever $\langle x,x\rangle>0$. By continuity this covers null vectors. The S-lemma gives $\mu_a\ge0$ with $\eta E_a-\mu_a\eta\succeq0$. Summing, $(1-\sum\mu_a)\,\eta\succeq0$. Since $\eta$ is indefinite, $\sum\mu_a=1$. Then positive matrices add to zero, so $E_a=\mu_a1$. So either the inner product is positive, or every probability is the same in all states. In the second case $A$ is a multiple of 1, $(A-a)\psi=0$, and the inequality holds as $0\ge0$. Hence a rule that gives all unit states probabilities makes positivity redundant for the pair bound and, by the same argument, for the rate bound.

If the author does not adopt the proof, the honest verdict is UNRESOLVED, not NEEDED. The open question on the case page ("whether positivity is needed ... (there it follows from the rule)") asks and answers itself; so does the matching sentence of the paper.

### 2. Floor

Correct: for each preparation $\Delta p=|\lambda_\psi|\Delta k\ge\lambda_0\Delta k$. It agrees with FR05 M1. The five countermodels keep the other four premises.

### 3. Worst-case bound

Correct and complete. Outputs $\pm1$ are listed on the case page, in F03, in the paper and on the equation page. The two-ensemble model keeps the values and breaks only the joint measurement; it is now written in F03.

### 4. Time

The rate inequality is right, and constant $H$ is now limited correctly. The assumptions of the duration counterexample are complete for its purpose.

### 5. Experiment

The formulas, the range, 0.77, $\sqrt2$, $0.80\pm0.02$ and the limits are right. The case page does not give the state $+z$, on which $c/2=1$ depends.

### 6. Case page and paper

The short answer names all five NEEDED premises of the position and momentum bound. Its second sentence claims too much (finding 17).

### First-round findings

| Findings | Status |
|---|---|
| 1-5, 8-11, 13-16 | Resolved. |
| 6 | Resolved. F05 still says "one λ" (finding 21). |
| 7 | The limits are now stated. The verdict remains open (finding 18). |
| 12 | Resolved on the case page. Leftovers in findings 21 and 23. |

### Remaining items

17. **ERROR** (FR43 second sentence; paper abstract; P153 README). "These premises" or "the same premises give no simple product of measurement error and disturbance, or a shortest time." The premises just named are those of position and momentum. The countermodels do not use them: they are qubit and meter models in full quantum theory. For position and momentum the page itself cites a product bound that holds (worst-case errors). Suggested: "Quantum theory gives no product of error and disturbance that holds for every definition of error: for a qubit, with Ozawa's noise measure, it fails. Nor does it give a shortest time for measuring a known energy if the coupling may be arbitrarily strong."
18. **GAP** (positivity rows, F02, paper, case page, Open). See section 1.
19. **WORDING** (FR43 short answer). "Outcome probabilities are given by the squared size of a wave" omits that wave-number outcomes follow the squared size of its Fourier transform. That is where the bound comes from. "Has a smallest size above zero" is better as "is never smaller in size than some positive number".
20. **WORDING** (FR43 section 5). Add the state $+z$.
21. **WORDING.** In the time, angle and second-moment results, λ is one positive constant. The case page defines λ only through $p=\lambda k$ with a floor, and never writes $i\lambda\,\partial_t\psi=H\psi$. The paper does not say $\lambda>0$ for the rate bound. The F05 premise table still says "one λ".
22. **WORDING** (paper F04, GNR model). Say that the state is an eigenstate of $X$; for other states the mean of $X$ need not move as described.
23. **WORDING** (equation page). $X,Z$, $L$, $\theta$ and $\Delta_U$ are not defined there, $H$ means both entropy and energy, and the entropy bound does not say "one qubit".

No other claim in FR43 or P153 was found to exceed the notes. The second-round checks were added to `review_independent.py`.
