# R268 · FR47 · Independent review

2026-12-24. The reviewer read [PLAN.md](PLAN.md), the premise register and FR04, FR14 and FR20 first, derived F01–F04, and only then read the author's files. Checks: [review_independent.py](review_independent.py). This is an internal review by a separate worker, not peer review.

## A. Reviewer's derivation

**F01.** Take states as vectors with positive norm, evolution $U(t)=e^{-iGt}$, shifts of the classical amplitude plane represented up to a phase with a nonzero constant $\lambda'$ (Weyl form, strongly continuous), no other variable (irreducibility), and evolution that carries the shifts along the classical rotation. The rotation closes at $T=2\pi/\omega$. So $U(T)$ commutes with every shift and is a phase (Schur). Hence $\operatorname{spec}G\subset c+\omega\mathbb Z$. Stone–von Neumann (standard result, source not opened) gives $G=(P^2+\omega^2Q^2)/2\lambda'+$const: every level above a lowest one, one state each. Energy levels then need a separate statement, $E=\lambda G$. The constant in $G$ is free, so the lowest energy needs a further choice of zero or of operator form.

Two remarks follow. First, periodicity and $E=\lambda G$ give the discreteness; $E=\lambda G$ is Planck–Einstein read for states and is the content that remains. Second, commuting amplitudes with no other variable leave a one-dimensional space, where $e^{iGt}ae^{-iGt}=a$, so the amplitude equation forces $a=0$. Irreducibility with the amplitude equation therefore excludes commuting amplitudes. The classical wave formalism on phase space (Koopman–von Neumann) has $a$ as a multiplication operator, $G=-i(p\,\partial_x-\omega^2x\,\partial_p)$, the exact amplitude equation, $\operatorname{spec}G=\omega\mathbb Z$, and continuous energy. It fails irreducibility and $E=\lambda G$.

**F02.** For two systems, free before and after, $S$ commutes with $G_1+G_2$ and, by energy conservation, with $\lambda_1G_1+\lambda_2G_2$. For $\lambda_1\ne\lambda_2$ it commutes with each $G_i$. For $N$ systems there are still only these two combinations. A transfer $\delta_i$ of $G_i$ is allowed when $\sum\delta_i=0$ and $\sum\lambda_i\delta_i=0$, which for three distinct constants has the nonzero solution $\delta\propto(\lambda_3-\lambda_2,\ \lambda_1-\lambda_3,\ \lambda_2-\lambda_1)$. So the two-system argument does not extend to events with three participants. Enough independent events (rank $N-1$) are needed.

For a classical partner under reversible evolution: an automorphism of $B(\mathcal H)\otimes C_0(X)$ maps its center $1\otimes C_0(X)$ onto itself. So the classical variables evolve independently of the quantum state. There is no back action at all. A classical partner that reacts needs irreversible (stochastic) dynamics or a nonlinear law.

**F03.** $[G,a^k]=-k\omega a^k$, so $a^k$ changes $n$ by $-k$. A vertex $a^kB^\dagger+{\rm h.c.}$ changes $n$ by multiples of $k$ at all orders, and by $\pm k$ at first order. $x^k$ changes $n$ by $k,k-2,\dots,-k$.

**F04.** The count can only fall if fewer new statements are needed than entries leave. $E=\lambda G$, the amplitude equation and "no other variable" are three new ones before any vertex or state-space premise. At most QNT, SPC, CNT and OSP leave.

**Agreement with the author.** Theorem A, Theorem B (the recursion $c_n+c_{n+1}=2\lambda(n+h)$, the family $h>0$, one state per level), the two-system theorem, the permanent-coupling model (exact: $E_1+E_2$ commutes with $G$ on the whole space, exchange $\tfrac45\sin^2$ in the example) and F03 are reproduced.

## B. Findings

1. **ERROR. One constant: the theorem covers two participants only.** F02 says "any two systems that exchange energy share the constant", F02 and the short answer say linked systems share $\lambda$, and FR47 marks SPC REDUNDANT. Countermodel: three modes with $\omega=(1,1,2)$ and $\lambda=(1,3,2)$, vertex $abc^\dagger+{\rm h.c.}$. Then $G_0=n_a+n_b+2n_c$ and $E_0=n_a+3n_b+4n_c$ both commute with the vertex, at all orders. Each mode has $E_i=\lambda_iG_i$, the joint space is linear, energies add, energy is conserved, the bodies can be free before and after, and all three exchange energy. The constants differ. Repair: add "each linking event has two participating systems" (a new premise, to be counted), or require rank $N-1$ of the events. The registered LNK already says "enough non-collinear events"; F02 uses the key in a weaker sense ("exchange in some event"), which is not the registered premise.
2. **ERROR. OSP removal against FR20's NOO.** Theorem B proves $h>0$ from the energy form and positive norm. FR20's list contains NOO, "the lowest action of a mode is zero", with verdict NEEDED ([R243/F03](../R243/F03.md)). FR20's premises with OSP replaced by F01's set therefore have no model with $a\ne0$. F01 and F05 say only that NOO is "not delivered". Repair: state the energy form up to an additive constant, $E+{\rm const}=(p^2+\omega^2x^2)/2$, so the zero of energy is a choice and NOO is that choice; or restate FR20's target as the thermal part, where the offset row is already REDUNDANT. Either change must be written and checked before OSP counts as removed.
3. **GAP. Short answer.** The two sentences of FR47 omit NEEDED premises. "Steps" of the levels need "no other variable" (F01's own countermodel). One state per step and the endless ladder need the energy form. Sharing needs additive energies, conservation and two participants; only "free", "exchange" are named. $\lambda$ is not introduced. The displayed equation also omits "no other variable" and positive norm.
4. **GAP. Where the quantum premise sits.** The notes say no commutator is assumed. True as a statement of the premises, but irreducibility with the amplitude equation already excludes commuting amplitudes (A, F01). This should be said on the case page, since it is the step that a classical field fails. The Koopman–von Neumann model is the natural "other consistent result" and is missing from section 4 and from F05.
5. **GAP. Users of the removed entries.** F04 and F04.py list SPC used by FR04, FR20 and CNT by FR04. The register's substitution table ([README](../../reconstruction/README.md)) also lists SPC and CNT for FR05 and FR43, and QNT for FR43. They inherit these through FR04's $p=\lambda k$, so coverage of FR04 may carry over, but the note must say so: the replacement has to reproduce what those cases import, including momentum events that F02 (energy only) does not treat. FR43's own verdict already marks action steps REDUNDANT for its bound.
6. **GAP. SPC's content moved into EGN.** SPC reads "the step depends on the species only". EGN assumes "one constant $\lambda$ for this system", which is that statement. The bookkeeping is allowed, since EGN is counted as new, but F02 does not derive state independence, except for one partner of a probe (F02's probe proposition, which F04 does not use). What F02 adds is equality between systems, which FR04 had already marked REDUNDANT. The table row "SPC (one constant for linked systems)" changes the registered meaning.
7. **GAP. Generous count.** F04 does not say which existing rows absorb OEN, SPV, JSS and MON. ACT does not contain an operator form with symmetric ordering. Net 0 is not shown; net $+4$ is the supported figure, before the premise of finding 1. The conclusion "the total does not fall" holds either way.
8. **GAP. Classical partner.** F02's "Proved" paragraph needs the total energy to be sharp before the exchange; otherwise a random quantum outcome does not by itself show that energy changed in a run. The reversible case, left open, can be closed by the center argument in A (algebra $B(\mathcal H)\otimes C_0(X)$, automorphisms): no back action. Stochastic dynamics with conservation in every run stays UNRESOLVED.
9. **WORDING. Scope of SPC and FR20.** "Wall exchanges count as events between free bodies" is an idealisation: an excited atom coupled to a mode is not a free body, and a cavity mode has no scattering states. FR47 should say that bound, stationary and permanently coupled systems are not covered, and that two-photon or Raman-type wall events have three participants (finding 1).
10. **WORDING. "Commutator / momentum wave rule (WAV)".** WAV is $p=\lambda k$ alone. The commutator also needs the position and momentum outcome rules on one wave on the line (SHW, BOR, LNE). F01 writes $p=-i\lambda\,\partial_x$ for it.
11. **WORDING. F01 and F03 technicalities.** IRR should be read with the strong commutant, AEQ as a strong identity for a closed $a$ with adjoint $a^\dagger$; then the projector arguments go through. F03's premises write the amplitude equation for $G$ and then add $V$ to $G$; it holds for the free $G_m$. "BND is not an extra premise" also uses positive norm and self-adjoint $x,p$. The CLN key is registered for a wave equation, not for the state space.
12. **WORDING. QNT row and experiment.** The row "QNT in FR04 and FR20: REDUNDANT" should carry its conditions (EGN, AEQ; IRR for discrete levels; a coupling through $a$ for FR04's transfers). Brune et al. speak of the discreteness of the photodetection current, not of the photoelectric threshold.

No finding on the separating experiment's numbers. Opened by the reviewer: [Brune et al.](https://www.physik.hu-berlin.de/de/nano/lehre/copy_of_quantenoptik09/BrunePRL/@@download/file/Brune%20PRL.pdf) (full text): peaks at $\nu,\nu\sqrt2,\nu\sqrt3,2\nu$, $\nu=47$ kHz, expected 50 kHz, fit frequencies $\nu\sqrt{n+1}$, no uncertainty on the peaks. [Grangier et al.](https://courses.physics.illinois.edu/phys513/sp2019/reading/week1/GrangierSinglePhoton1986.pdf) (searched text): $\alpha=0.18\pm0.06$, more than 13 standard deviations. The ratios $1:h^{-1/2}:\sqrt{(1+h)/h}:\sqrt{2/h}$ are correct for the coupling $a\sigma_++{\rm h.c.}$.

## C. Verdict on each premise row of FR47

| row | author | reviewer |
|---|---|---|
| commutator / wave rule, for equal steps | REDUNDANT | agree, inside the other premises (findings 4, 10) |
| momentum wave rule, for $h=\frac12$ | NEEDED | agree: $h=1/4$ keeps the rest |
| energy $=\lambda G$ | NEEDED | agree: weighted shift checked |
| amplitude equation | NEEDED | agree: spin 2 checked |
| no other variable | NEEDED / REDUNDANT for transfers | agree; transfers must go through $a$ |
| energy form, one state per step | NEEDED | agree: rungs 1, 2, 1 irreducible |
| positive norm, $E_0>0$ | NEEDED | agree |
| bounded below | REDUNDANT | agree, given positive norm |
| complex space, spectrum values, linear unitary | UNRESOLVED | agree |
| QNT in FR04, FR20 | REDUNDANT | conditional; FR20 part blocked by finding 2 |
| QNT, FR05 floor | UNRESOLVED | agree |
| SPC | REDUNDANT | **disagree as stated**; holds for two-participant events only (finding 1), and inside EGN (finding 6) |
| free before and after | NEEDED | agree: permanent-coupling model exact |
| energies add | NEEDED | agree |
| energy conserved | NEEDED | agree |
| actual exchange (LNK) | NEEDED | needed, but not sufficient and not the registered LNK (finding 1) |
| joint space and linear joint motion | UNRESOLVED | agree |
| CNT | REDUNDANT | agree, given the vertex |
| $a^k$ coupling; first order | NEEDED | agree for "exactly $k$"; FR04's linking equations do not need first order, as F03 itself shows |
| OSP, boson modes | REDUNDANT | true for the mode; removal from FR20 not established (finding 2) |

**Price.** CNT can leave. SPC can leave only with the added two-participant or rank premise. OSP can leave only after finding 2 is repaired. QNT stays. "The total does not fall" stands.

**Weakest step.** The step from the two-system theorem to "one constant for all linked systems" (finding 1).

## Second round (2026-12-24)

The reviewer read the corrected notes, [FR47](../../reconstruction/FR47.md) and [paper P157](../../papers/P157/paper.pdf) (all seven pages). The first round above is unchanged. [review_independent.py](review_independent.py) no longer reads the generated register; it holds a dated hand copy (commit 4beab06).

### Checks asked for

1. **Rank theorem.** Correct in both directions. Every transfer has $\sum\delta_i=0$, so $T\subset(1,\dots,1)^\perp$ and $\lambda\perp T$. Rank $N-1$ leaves only $\lambda\propto(1,\dots,1)$. At lower rank a second $\mu\perp T$ exists, and $\lambda(1+\epsilon\mu)$ is positive and conserves energy in every event, while the other premises are untouched. The rank counts independent transfer vectors, not kinds of vertex: one three-wave vertex used at two frequency pairs already has rank 2. The registered LNK ("enough non-collinear events") is this condition with momentum rows added. The energy-only form is a different statement: it needs independent events, and noncollinearity does not help. F02 and P157 say so; FR47's row does not.
2. **Additive constant.** Correct. $c_E=\lambda\omega h$ keeps EGN, AEQ, IRR, PSN and the ladder, and puts the lowest energy at zero. FR20 takes $J=\lambda n$ with $E=J\omega$ (EJO), which this satisfies, with NOO kept as a row. An offset changes only the temperature-independent part of $u$, as R243/F03 says.
3. **Recount.** The users of the four entries match the register: QNT in FR04, FR05, FR20, FR43; SPC the same; CNT in FR04, FR05, FR43; OSP in FR20. Seven in and two out gives $+5$; three out gives $+4$. First order is not counted; this is right for FR04's linking equations. One attribution is wrong (item R1).
4. **Reversible partner.** Correct. The centre of $C_0(X,B(\mathcal H))$ is $C_0(X)$, an automorphism preserves it, the fibre maps are unitary conjugations, and the lowest spectral point then forces $g_t=0$. Without the lower bound the shift on a two-sided ladder is a counterexample. The energy half needs SEP, ADE, CON in every state and $H_q$ bounded below. F02 and P157 state these; FR47 and the run summary do not (R2). Larger algebras are correctly excluded.
5. **Rows.** The SPC split is right: state independence sits in EGN; equality between systems is proved for energy events. "QNT redundant for the steps, not for the floor" is right for FR05. For FR43 see R1.
6. **FR47 and P157.** The short answer is correct: it defines $\lambda$, names the three premises of the steps and says the list does not get shorter. The lists after it name every NEEDED row. No claim of novelty, confirmation or peer review was found, and the experiment is quoted as before with no bound. P157 renders cleanly.

### First-round findings

| finding | status |
|---|---|
| 1 one constant | resolved (rank theorem, both directions) |
| 2 NOO | resolved ($c_E$) |
| 3 short answer | resolved; see R3, R4 |
| 4 quantum premise, Koopman–von Neumann | resolved |
| 5 users of entries | resolved; see R1 |
| 6 SPC content | resolved |
| 7 count | resolved |
| 8 classical partner | resolved; see R2 |
| 9 scope of wall events | resolved |
| 10 wave rules | resolved |
| 11 technicalities | resolved |
| 12 QNT row, Brune | resolved |

### Remaining items

- **R1 ERROR (small; no conclusion changes).** FR47, F04 and P157 say FR43 needs QNT as a floor on $\lambda$, and that QNT stays because of FR05 and FR43. In the register FR43 has verdict QNT REDUNDANT, and its floor is a separate entry, FLO (NEEDED). FR43 has QNT only by inheritance from FR04's $p=\lambda k$. QNT stays because of FR05 alone (its floor, filed under QNT). The first round's finding 5 already noted FR43's verdict.
- **R2 GAP.** FR47 section 4 says a reversible classical partner "gets no back action and takes no energy", and RUN-001 says it "takes no energy". Add the conditions of the second claim: free before and after, additive energy conserved in every state, quantum energy bounded below.
- **R3 WORDING.** FR47: "The first three statements below need in addition positive norms and no other variable" cannot be followed. It should say that the displayed result also needs positive norms and no other variable.
- **R4 WORDING.** The short answer does not say that states evolve linearly and reversibly in a complex space. These rows are UNRESOLVED, not NEEDED, so the rule is met; an outside reader still lacks them. "Premise list" is not explained.
- **R5 WORDING.** FR47's row "rank $N-1$ (LNK)" should say that the energy-only condition is not the registered "non-collinear" one.
- **R6 WORDING.** P157, open questions: deriving $P=\lambda K$ "would settle SPC". The wall idealisation, the other reason SPC is not established, would remain.
- **R7 WORDING.** The registry and final-equation IDs F02 and F03 are the ladder and the constant; the run notes F02 and F03 are the constant and the transitions. Say that the paper's IDs are its own.
- **R8 WORDING.** RUN-001 and verification.txt still say that the reviewer's checks read the generated register. They no longer do.

**Weakest step now.** The use of the S operator for FR20's walls: a cavity has no scattering states. The documents say so and keep SPC unestablished.

