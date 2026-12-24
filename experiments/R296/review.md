# R296 · Review of F03

2026-12-24. Written by a separate worker. This is an internal review, not peer review. Reviewed: [F03](F03.md), [F03.py](F03.py) (replayed, PASS).

## Derived before reading

From the plan alone: a two-level part coupled to many two-level systems through $Z\otimes\sum_k g_kX_k$ (pure dephasing). $Z$ of the part is conserved, so its populations keep their starting values while the coherence decays. The end state remembers the start and is not fixed by the energy. The excluding premise: no conserved quantity other than a constant acts on the part alone. I did not expect this premise to be sufficient.

## Findings

1. **OK.** Conservation of $Z$, the coherence factor $\cos2g_kt-ix_k\sin2g_kt$ and the phase $e^{-i\omega t}$ are correct.
2. **OK.** The average of $|\rho_{01}|^2$ is correct. Rational independence of the $g_k$ is what equidistribution on the torus needs, and it is needed: with all $g_k$ equal and $x_k=0$ the average falls only as $n^{-1/2}$.
3. **WORDING.** "So $A$ settles" holds for large $n$, not for every finite $n$. Fix: "So for large $n$ (independent $g_k$, $|x_k|\le x<1$) $A$ is, for most times, close to $\mathrm{diag}(p,1-p)$ with the $p$ of the start."
4. **GAP.** The equal-energy starts give no $\rho_{01}(0)$. With $\omega=2$, $g_1=1$ one frequency $\omega-2g_1$ is zero, so for small $n$ a coherence can survive the time average. The energies are correct. Fix: add "take $\rho_{01}(0)=0$".
5. **GAP.** "Thermal" is not defined. Fix: add to the premises "Here a thermal end state means one that depends on the start only through its mean energy; a state that fails this is not thermal."
6. **OK.** The step to $Q=aH+b$ is correct for Hermitian $Q_A$: $\mathrm{tr}(\rho Q)$ is conserved, so the time-averaged state of $A$ (the right object for "settles") determines it, and $1/d\pm\epsilon\delta$ are states for small $\epsilon$. Fix for completeness: write "$Q=Q_A\otimes1$ with $Q_A$ Hermitian". Zero interaction with $H=H_A\otimes1+1\otimes H_B$, $H_B$ not a number, is covered correctly.
7. **ERROR.** The boxed statement omits the condition $H\neq H_A\otimes1$ and is false without it. Witness: $H=Z\otimes1$. $Z$ of the part is conserved, and the time-averaged state of $A$ is $\mathrm{diag}((1+E)/2,(1-E)/2)$, fixed by the mean energy $E$ for every start. Also, the identity is always conserved, so "no conserved quantity" must say "other than a number". Fix the box to: "$H\neq H_A\otimes1$ and end state fixed by the energy for every start $\Rightarrow$ every conserved quantity on the part alone is a number". Fix the next sentence to: "So, when $H$ is not of the form $H_A\otimes1$, the premise 'no conserved quantity other than a number lives on the part alone' is necessary under this strong reading."
8. **GAP.** Sufficiency need not stay open for the strong reading: it is false. Take two two-level systems, eigenvectors $|00\rangle$, $|11\rangle$, $(|01\rangle\pm|10\rangle)/\sqrt2$ with energies $0,1,2,3$. A $Q_A\otimes1$ commuting with this nondegenerate $H$ has $(|01\rangle+|10\rangle)/\sqrt2$ as an eigenvector, so $Q_A$ is a number. The eigenstate of energy 2 leaves $A$ in $1/2$. The equal mixture of the eigenstates of energies 1 and 3 has the same mean energy and leaves $A$ in $\mathrm{diag}(1/4,3/4)$. Fix: in section 3 replace "We have no proof that it is enough" by this witness, and change "Whether the premise is enough: UNRESOLVED" to "The premise is not enough under the every-start reading (COUNTEREXAMPLE); inside a narrow energy window: UNRESOLVED". Update the F03 row and the text of [RUN-001](RUN-001.md) to match.
9. **GAP.** The strong hypothesis is very demanding (every eigenstate must give a reduced state affine in its energy), so "necessary" says little about ordinary many-body systems. It can be met: a nondegenerate $H$ diagonal in the Bell basis leaves $A$ in $1/2$ from every start. Fix, add to Limits: "The every-start hypothesis requires the reduced state of each energy eigenstate to be an affine function of its energy. Necessity is shown only for this hypothesis, not for thermal behaviour in a narrow window."
10. **WORDING.** The plan asks to tag each premise as STO, imported or new. Fix: add the tags, and count "no conserved quantity on the part alone" as new unless a key in `reconstruction/premises.json` covers it (not checked).
11. **OK.** The other limits (no energy exchange, no time scale, recurrences, conserved sums not covered) are honest. The script states what it does not check.

## Verdict

**Accept after corrections.** Section 1 is correct (items 3 and 4 are small). Section 2's derivation is correct but its boxed conclusion and the "necessary" sentence need the condition in item 7. "Necessary" is justified only with that condition and only for the every-start reading. Item 8 strengthens the result.

## Second review, F01 and F02 · 2026-12-24

Written by a separate worker. This is an internal review, not peer review. Reviewed: [F01](F01.md), [F02](F02.md), [F01.py](F01.py), [F02.py](F02.py) and section 1 of [F03](F03.md). `check.py` replayed, PASS.

**Order of work.** The plan asks for a derivation before reading the notes. The plan and the notes were opened in successive commands without a written derivation in between, so this review is **not blind**. The identities below were rederived during the check.

Rederived: (F01) the swap-operator second moment gives $\frac{d_R\,\mathrm{tr}\,\Omega_B^2-\mathrm{tr}\,\Omega_A^2}{d_R+1}$; $\Omega_B\le d_A/d_R$ because $P_R\le1$. (F02) matching frequencies give $\sum_{m\ne n}|\rho_{mn}|^2\,\mathrm{tr}(M_{mn}^\dagger M_{mn})$ with $M_{mn}=\mathrm{tr}_B|m\rangle\langle n|$, which equals the trace in the note; $\mathrm{tr}\,\rho_B^2\le d_A\,\mathrm{tr}\,\rho^2$ follows from Cauchy-Schwarz.

### Findings

1. **OK.** The F01 second moment, mean, boxed equality and both inequalities are correct. The F02 formula, both inequalities and the trace-norm statement are correct.
2. **GAP (F01).** $A$, $B$, $d_A$ and the product structure are not declared. Add to the premises: "the whole is split as $\mathcal H_A\otimes\mathcal H_B$ (imported), $d_A=\dim\mathcal H_A$ and $R\subset\mathcal H_A\otimes\mathcal H_B$".
3. **GAP (F01, F02).** Two inequalities are stated without their reasons. F01, after the box, add: "$\Omega_B\le(d_A/d_R)1$ since $P_R\le1$". F02, after the box, add: "the last step is $\mathrm{tr}\,\rho_B^2\le d_A\,\mathrm{tr}\,\rho^2$ for any state $\rho$".
4. **WORDING (F01).** "Most states" needs the averaging step. Replace the sentence after the box by: "Hence $\langle\|\rho_A-\Omega_A\|_1^2\rangle\le d_A^2/d_R$, and the fraction of states with $\|\rho_A-\Omega_A\|_1\ge\epsilon$ is at most $d_A^2/(d_R\epsilon^2)$. So $d_R\gg d_A^2$ is sufficient." It is not shown to be necessary.
5. **GAP (F01).** The countermodel for the measure fails if $\Omega_A=aa^\dagger$ (for example $R=a\otimes\mathcal H_B$). Replace by: "Take $R$ the whole space with $d_A\ge2$. A measure concentrated on $a\otimes b$ gives $\rho_A=aa^\dagger$ always, while $\Omega_A=1/d_A$."
6. **WORDING (F01).** EQW speaks of states of equal total energy. A general $R$, or a window of finite width, is not that, and a measure on pure states says more than equal weights. Replace "It returns as the choice of measure" by "It returns, extended to a subspace or window, inside the choice of measure". The measure premise has no key in `premises.json` under EQW's text; count it, or state that it is counted as EQW's replacement in F04.
7. **GAP (F02).** The first countermodel does not state what isolates the gap condition. Replace its first two sentences by: "Take $H=H_A\otimes1+1\otimes H_B$ with two distinct levels of $A$ and with $H_B$ chosen so that no level of $H$ is degenerate. Start from the product of an equal superposition of the two levels of $A$ and a state of $B$ spread over many of its levels." A correlated start need not rotate.
8. **GAP (F02).** The second countermodel does not say that the two states are eigenstates. Replace its first sentence by: "Let $a\otimes b$ and $a'\otimes b$, with $a\perp a'$, be eigenstates of different energy of a Hamiltonian that meets both conditions on the levels, and start from their equal superposition. Then $\sum_np_n^2=\tfrac12$." Such a Hamiltonian exists: a product eigenbasis with energies $0,1,3,7$.
9. **WORDING (F02).** The F03 claim is correct: flipping one outer spin changes the energy by an amount that does not depend on the other spins, so gaps repeat for $n\ge2$. It settles only under F03's conditions. Write "the model of F03 settles (for large $n$, independent $g_k$, $|x_k|\le x<1$) although its gaps repeat".
10. **WORDING (F02).** Define the bar: "$\overline{f}=\lim_{T\to\infty}T^{-1}\int_0^Tf\,dt$". The plan asks how long as well as how far. Under "No time scale" write "This bound gives no time scale" and "So it contains no time"; finite-time bounds with further premises on the spectrum are not excluded and were not examined.
11. **WORDING (scripts).** F02.py checks the matching-pair identity and the two bounds on one example; it does not compute a time average. Its rotating matrix is typed in, not derived from either countermodel. Say so in the run record. F01.py checks the exact second moment on three real subspaces.
12. **WORDING (run record).** RUN-001 still says F01 and F02 were not executed, while `check.py` now runs them. Record their execution in a new dated entry (RUN-002) and keep RUN-001.
13. **OK.** "Not yet Boltzmann's rule", "nothing here is about time", "settling is not becoming thermal", "no arrow of time" and the statement that the two conditions are not shown to be weakest do not overclaim.

### Verdict

**Accept after corrections.** No formula or inequality is wrong. Both outcomes CONDITIONAL stand. Items 5, 7 and 8 are needed for the countermodels to do what the notes say.
