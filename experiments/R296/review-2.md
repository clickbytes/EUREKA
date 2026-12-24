# R296 · Review of F04 and F05

2026-12-24. Written by a separate worker. This is an internal review, not peer review. Reviewed: [F04](F04.md), [F05](F05.md), [RUN-003](RUN-003.md), [sources](sources-3.md), [check_f45.py](check_f45.py) (replayed, PASS).

## Derived before reading

The plan and the earlier review (F01 to F03) were read first, with F01 to F03. The F04 and F05 files were opened after this.

- Eigenstates of an energy window within $\delta$ of one state $\sigma$, start inside the window, no degeneracy: the time average and the window average are both within $\delta$ of $\sigma$, so within $2\delta$ of each other. Each eigenstate is a stationary start, so the condition is also necessary for "every start ends within $\delta$ of $\sigma$".
- A start measure with density at most $C$: the probability of any bad set grows by at most $C$, so F01 gives $Cd_A^2/(d_R\varepsilon^2)$. This removes exact equality, not the uniform reference.
- Boltzmann form needs $\ln N_{\rm rest}(E-\varepsilon)$ linear in $\varepsilon$ over the levels of the part only, and the full energy window.
- EQW, CSB, CPS, CAN: no net removal expected.

The main results agree with the notes. The sources 1501.05661, 1603.04409 and 1101.2659 were downloaded again and searched as text.

## Findings on F04

1. **OK.** The bounded-density bound and its constant are correct.
2. **GAP.** The bound $2\delta$ is correct, but its domain is not stated. F01 allows any subspace $R$. Fix, in the statement of W: "Here $R$ is spanned by energy eigenstates (an energy window), and the start is supported in $R$." Non-degenerate levels suffice. The gap condition is not used for the time average.
3. **OK.** "W is close to the result" is fair. For "every start of the window has its time average within $\delta$ of $\sigma$", W is exactly equivalent, with the same $\delta$. It is not equivalent to the looser statement with $\Omega_A$ and $2\delta$.
4. **ERROR.** "For spread starts only, a few exceptional eigenstates are harmless" is false under F02's spread condition. Take a start spread evenly over $L$ exceptional eigenstates, with $d_A^2\ll L\ll d_R$. Then $\sum p_n^2=1/L$ is small, the exceptions are a small fraction, and the end state is wrong. Fix, replace the two sentences by: "With bounded weights the exceptions are harmless. Put $\eta=d_R^{-1}\sum_{n\in R}\|\rho_A(n)-\Omega_A\|_1$. If $p_n\le K/d_R$, then $\|\omega_A-\Omega_A\|_1\le K\eta$. A spread start with no such bound can sit entirely on exceptional eigenstates." This is a third premise pair (W on average, bounded weights) and should be listed in the ledger table and in F05.
5. **WORDING.** W is the known eigenstate thermalization condition. Tag it "imported (new key in this register)", not "new".
6. **WORDING.** FR49 already replaces CSB in FR29, FR31 and FR42 by CPS or JNT, with a longer list. Add after "no" in the CSB row: "by the routes of this run; FR49 has a separate swap". The case list itself matches `premises.json` for EQW, CSB, CAN and CPS.
7. **OK.** The statements on zero coupling, CAN, CPS, FR11 and the loop check do not overclaim.

## Findings on F05

8. **ERROR (matrix, column T).** The gap and spread rows are marked NEEDED from F02. Both F02 models have a product eigenbasis, so they break W and do not keep the other premises of column T. The entries are still right, with these models. Spread: two qubits, eigenstates the four Bell states, energies $0,1,3,7$. Every eigenstate leaves $A$ in $1/2$, so W holds with $\delta=0$. The start $(\Phi^++\Psi^+)/\sqrt2$ gives $\rho_A(t)=1/2+\tfrac12\cos(E_{\Psi^+}-E_{\Phi^+})t\,X$ and never settles. Gap condition: add a label $k=1..N$, levels not degenerate but $E_{\Psi^+,k}-E_{\Phi^+,k}=\Delta$ for every $k$. The equal superposition of all $\Phi^+,k$ and $\Psi^+,k$ has $\sum p_n^2=1/2N$, W holds, and $\rho_A(t)=1/2+\tfrac12\cos\Delta t\,X$.
9. **ERROR (matrix, column B).** A premise is missing: $R$ must be the whole energy window, with every state of the rest for each state of the part and no other exchanged conserved quantity (PRD of R238/F01, and R238/F05). Without it the end state is $\mathrm{tr}_BP_R/d_R$ of a smaller $R$, for example a generalized Gibbs state. Add the row "full energy window, no further exchanged charge | imported, FR18 | - | - | - | NEEDED (PRD, R238/F01)".
10. **ERROR (matrix, column B).** "number of rest levels grows as $e^{\beta E}$" is too strong. R238/F01 requires $\ln N$ straight only on the energies the part samples, in the large-bath limit. A smooth extensive entropy gives this without exponential growth in $E$; the ideal bath with $E^{n/2-1}$ is an example as $n\to\infty$ at fixed $E/n$. Fix the row to: "$\ln N_{\rm rest}(E-\varepsilon)$ linear in $\varepsilon$ over the levels of the part (to the accuracy wanted) | NEEDED (equivalent to the result)". The same answer applies to the question whether an exponential count is needed: no. An exact exponential is needed only for the claim that the window width does not matter.
11. **GAP (matrix, column B).** "weak but nonzero coupling": zero coupling is harmless in route M (F01 holds for $H=0$). Fix: "additive energy (weak coupling); nonzero in route W only".
12. **GAP (matrix, conserved quantity).** REDUNDANT is correct, but the proof is the $2\delta$ bound itself, which never uses the premise. The paragraph below shows something else and only for $\delta=0$. It holds for every $\delta<1$: different eigenvalues of $Q_A$ give orthogonal supports, so $\|\rho_A(n)-\rho_A(m)\|_1=2\le2\delta$. Fix: replace "With $\delta=0$ ... for $\delta=0$ only" by this. It does not show that $Q_A$ is a number, only that it has one value on the window.
13. **WORDING (short answer).** Replace "without that, it holds for most states under a uniform measure" by "without that, the part is near the equal-weight state for most states under a measure of bounded density against the uniform one". Write "equal-weight state" for "thermal one"; it is Boltzmann only with the column B premises.
14. **OK (value).** $I_0=0.96(2)$ is in arXiv:1501.05661, in the supplement, in the modelling section for the non-interacting figure. The main text says $I\gtrsim0.9$.
15. **WORDING (window).** $15\tau$ to $30\tau$ is the window of the modelling and of the shaded region of Fig. 2. The measured stationary points of Fig. 3 average $13.7\tau$, $17.1\tau$ and $20.5\tau$. Add this.
16. **GAP (experiment).** The knob is disorder, $\Delta/J$: below the transition $I$ goes to zero, above it $I$ keeps memory ($\Delta/J=2$ in theory without interaction; larger with moderate interaction). Without interaction the atoms are free and have many conserved quantities also on the side where $I\to0$. So $I\to0$ is loss of one memory, not evidence of T. Fix: replace "That is the difference between S and T" by "The experiment separates memory from loss of memory in one observable and one start. It is consistent with T on the weak-disorder side and does not establish it", and add the free-fermion case to the limits.
17. **OK.** The Kaufman numbers ($J/2\pi=66$ Hz, 462 states, "near quantitative agreement" with a canonical ensemble) and Trotzky's $\alpha=0.86(7)$ at $U/J=5.16(7)$ and $\alpha=0.5$ match the opened texts. Only the matched passages were read.
18. **WORDING (run).** `check.py` runs F01 to F03 only; `check_f45.py` is separate. Its route W test is arithmetic on typed diagonal matrices and has no eigenstates or Hamiltonian; its models do not test the matrix entries of column T. Say so in RUN-003, or add the Bell model of item 8.

## Verdicts

- **F04: accept after corrections.** Outcome CONDITIONAL and "no ledger entry leaves in net" stand. Item 4 must be fixed.
- **F05: accept after corrections.** Outcome CONDITIONAL stands. Items 8, 9 and 10 must be fixed before the matrix is used for the case page. Item 16 narrows the claim of the experiment.

## Which premises leave

EQW: swapped only, for bounded density (the uniform reference stays) or for W. Equal weight can be weakened to unequal weights, but not removed without a premise on the eigenstates. CSB, CAN and CPS: none leaves by these routes.
