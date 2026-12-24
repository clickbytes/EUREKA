# R278 · FR55 · Independent review

2026-12-24. Separate worker, not peer review. Checks: [review_independent.py](review_independent.py) (PASS). The author's `check.py` also passes.

## What was derived beforehand

From [PLAN](PLAN.md) alone, before the notes:

- F01: $P=Ek/\omega$ per travelling mode from translation symmetry and a quadratic action, with no relativity; $|P|\le E/c$ for packets; zero for a standing wave.
- F02: a ratio known only at large amplitude leaves the first step free; a mean ratio in every state is an operator identity; $H=\lambda G^0$ with a common boost law gives $P=\lambda G$ (de Broglie), also the Galilean sign argument.
- F03: mean conservation in every state with a unitary map gives $[S,P]=0$; a general channel does not; an unsharp atom has no definite recoil.

Not derived beforehand: F04 (it needs the ledger). The coordinator's brief already named the $E'$ model, the $f(M^2)$ model, MCV and the two lists, so those were not blind.

## Findings

1. **ERROR · medium (page §4, F02, F05).** The page says the momentum given to matter "can differ" from $\lambda\mathbf k$, "for example $n\hbar k$ in a gas of index $n$". In [Campbell et al.](https://arxiv.org/abs/cond-mat/0502014) (abstract re-opened) $k$ is the **vacuum** wave vector. The wave number in the gas is $nk$. So $n\hbar k_{\rm vac}=\hbar k_{\rm medium}$: the measurement **equals** $\lambda\mathbf k$ with the page's own $\mathbf k$. It is not an example of a difference. It also shows that $P/E=k/\omega=n/c$ carries over; only the vacuum value $1/c$ does not. A momentum that does differ is the Abraham (kinetic) one, $\hbar\omega/(nc)$. Say which $k$ is meant in all three places.

2. **ERROR · short answer (page).** "A wave carries momentum equal to its energy times wave number divided by frequency, so a light step of energy λω carries momentum λk." The "so" does not follow, and F02 shows it: the classical ratio does not give the step (model $N+1-\delta_{N0}$). It needs either a boost law for energy and momentum, or the ratio in every quantum state. Name that premise in the first two sentences. Also "a wave" must be "a travelling wave": a standing wave has $P=0$.

3. **GAP · MCV is the conclusion, given the other premises of list A.** With $E=\lambda G^0$ and $G^\mu$ covariant, the statement $U^\dagger P^\mu U=\Lambda P$ is **equivalent** to $\mathbf P=\lambda\mathbf G$. One direction is Theorem A, the other is immediate. So the countermodel $\mathbf P=2\lambda\mathbf G$ is just the negation of the result, and NEEDED is trivial. The theorem is still sound and MCV has an independent meaning (energy-momentum is a four-vector; de Broglie's argument). The page must say that the result is as strong as this input. MCV also bundles two statements, covariance of $G$ and of $P$; the model drops only the second.

4. **GAP · MMR is the conclusion in other words.** "The classical ratio holds for the means in every state" is, by polarisation alone, the operator identity $\mathbf P=\sum(\mathbf k_n/\omega_n)E_n$. F01 proves the ratio for classical waves. No step carries it to quantum states. So list B assumes the momentum of a mode, which the plan allows only as an examined premise. Say that F01 does not supply MMR.

5. **GAP · FLO is removed without answering R272.** [R272/F01](../R272/F01.md) (in the working tree) refused "FLO from QNT, SPC, WAV": "that the step is the constant between momentum and wave number is a further clause with no row", and "SPC is a row of the light cases only". R278 does not cite it. [R272 review](../R272/review.md) finding 3 offered exactly the R278 argument as the alternative to counting the clause. The two runs cannot both enter the record without a note.

   My answer: **depends on reading.**
   - *Ledger reading* (WAV in FR05 and FR43 carries all of FR04's premises, with their FR04 meaning): **yes**. $p=\lambda_ak$ with $\lambda_a$ fixed per species by SPC; $E=J\omega$, $\mathbf P=J\mathbf k$ (ACT, LIN) and $J=n\lambda_a$ (QNT) make the step and the momentum constant one number, so the clause R272 missed is covered by FR04's premise (C) and R223/F04. The countermodel $\lambda_\psi\to0$ lets one species have many constants. It breaks SPC (and state-independent QNT), so it no longer keeps all other listed premises.
   - *Bare reading* (WAV means only $p=\lambda_\psi k$): **no**. The old models stand.

   Three cautions for the yes. (a) QNT alone ("state-independent steps", R223/F04) already gives state independence; R225/F02 says so in words. (b) $\lambda\ne0$ rests on the wording "fixed steps"; the page's Open section still asks "why $\lambda\ne0$" and should say that here it is read into QNT. (c) The inheritance is coarse: FR43 also receives LNK and CON from FR04, which it does not use. The removal is bookkeeping, not new physics. FR05's QNT row changing to REDUNDANT changes no count, since QNT stays in FR05 through WAV. No loop: FR04 does not use FLO.

6. **GAP · the count depends on the rows registered.** Recomputed at 1394edc: 275; FLO redundant gives 274; adding MCV gives 275. But the page table also marks **MMR** NEEDED. `tools/premises.py` counts every row that is not REDUNDANT, so registering the table as written gives **276**. Either MMR stays out of the ledger (say so on the page, not only in F04) or the total rises. Also [FR04](../../reconstruction/FR04.md) already has "$(E,\mathbf p)$ is a covector, imported (FR01)", NEEDED. The page calls the same classical statement a new key and does not say how MCV relates to that row, to REL with ACT, or to FR01. If FR01 supplies the four-vector part, the new content is only its operator form. UNRESOLVED; examine before registering.

7. **GAP · the EGN countermodel does not touch a single massless step.** In $P^\mu=f(M^2)G^\mu$ one massless quantum has $M^2=0$, so $E=G^0$, $\mathbf P=\mathbf G$ exactly. In every joint eigenstate $\mathbf P/E=\mathbf G/G^0$, so momentum still has the same factor as energy. The model breaks "one constant for all states" (two non-collinear quanta, or a massive quantum with factor $f(\mu^2)$). It does show EGN NEEDED for the boxed $\mathbf P=\lambda\mathbf G$, but not that the ratio of one light step could differ. Say this.

8. **GAP · F03 "each event".** The polarisation step is correct for a unitary $S$ (on a domain with finite mean, preserved by $S$). Unitarity matters: an isometry also obeys $V^\dagger PV=P$ on its input and can still spread $P$. What is proved is that the whole **distribution** of total momentum is preserved. "$\mathbf p'=\mathbf p-\lambda\mathbf k$ in each event" needs a sharp initial momentum $\mathbf p$ (F03 says so). For an unsharp atom a single run has no earlier value to compare with. The page omits this, and also omits the outcome rule, free states before and after, and additivity, which the theorem uses (UNRESOLVED rows). "Two things are needed" reads as if they suffice.

9. **GAP · FIN "redundant".** The Lorentz form of MCV presupposes a finite speed. The Galilean proof uses another premise: a central $\mu$ and $E'=E-\mathbf v\cdot\mathbf P+mv^2/2$. That is not "transforms like the shifts" literally; $m=\lambda\mu$ comes out. The verdict holds only if MCV is worded as "energy transforms like the time shift, up to central mass terms". Also $c_0$ cancels in the Galilean law, so $c_0=0$ is Lorentz only. The page's displayed equation "$E=\lambda G^0+c_0$ and covariance $\Rightarrow c_0=0$" omits that.

10. **GAP · small ones in proofs.** (a) F03's channel is defined only on states with no light, while the premise quantifies over all states. Extend it by $\rho\mapsto\Phi(V\rho V)+Q\rho Q$, $V$ the vacuum projector, $Q=1-V$. (b) F02 cites Husimi for a "bounded operator"; $X$ is unbounded. Polynomial growth in the number basis is enough; say that. (c) The "energy steps" countermodel is a classical wave, which does not keep the background state space. The Koopman field of FR47 does.

11. **WORDING · page.** "For one λ in all systems": "Momentum is conserved" should be "energy and momentum"; the FR47 rank condition uses energy. It also needs each system to obey $\mathbf P_i=\lambda_i\mathbf G_i$ first. "All frequencies and directions" needs $D\ge2$ and is per polarisation; say that boosts of momentum are used there too.

12. **WORDING · page.** De Broglie (1924) is missing from the historical premises; Theorem A is his covariance argument (FR04 names him). The experiment's limits should add that Compton and Simon assume the kinematics with one constant (F05 has it, the page does not).

## Verdict per premise row

| row | verdict of this review |
|---|---|
| ACT, classical ratio | NEEDED, agreed. $E'\propto\sum\omega^3J$ keeps HOM, LIN, REL |
| LIN | NEEDED, agreed. The $\lvert\phi\rvert^4$ wave keeps HOM, ACT, REL |
| Lorentz invariance, particular dispersion | REDUNDANT, agreed (proof uses neither; rechecked with a non-invariant cross term). Domain excludes gauge fields before gauge fixing; light needs the radiation gauge, not stated |
| HOM (classical) | UNRESOLVED, agreed |
| EGN | NEEDED for $\mathbf P=\lambda\mathbf G$; narrower than it reads (7) |
| MCV | NEEDED, trivially (3) |
| FIN | REDUNDANT only for a kinematics-neutral MCV (9) |
| action, linear equation, classical ratio in Theorem A | REDUNDANT, agreed |
| MMR | NEEDED; equivalent to the conclusion given the steps (4) |
| equal energy steps | NEEDED, agreed with the repair 10(c) |
| reversible evolution | NEEDED, agreed (repair 10(a)) |
| CON as mean in every state | NEEDED, agreed |
| conservation in each event as a premise | REDUNDANT, agreed, in the distribution sense (8) |
| free states, additivity, outcome rule | UNRESOLVED, agreed |
| LNK, CON, HOM for one $\lambda$ | NEEDED, agreed; rank arithmetic and the FR47 example check |
| SEP, ADE | UNRESOLVED, agreed |
| F04: FLO leaves | depends on reading (5) |
| F04: SPC stays | agreed |
| F04: QNT stays | not established that it can leave, agreed; the two-rung mode is correct |
| F04: total does not fall | agreed (275, 274, 275 or 276) |

The page claims no novelty and no confirmation. Compton and Simon and Campbell et al. were re-opened as abstracts; the Compton-Simon numbers match. Barnett matches and is not quoted on the page. Readable without the project, apart from "premise list", "cases" and the price bullets (FLO, SPC, QNT, MCV are glossed only in part; MCV is not).

## Not checked

Operator domains in infinite dimension. The Husimi and Bargmann standard results at source. Compton-Simon beyond the abstract. FR01's derivation of the four-vector. R272's graph rerun with FLO removed. The papers and atlas (none yet for this run).

## Weakest step

The passage from the classical ratio to one quantum step. Both routes assume it in another form: MCV (with EGN) or MMR (with the steps) is equivalent to the result. The run shows what may be assumed to get $\mathbf p=\lambda\mathbf k$; it does not force it from weaker facts.

## Second round · 2026-12-24

Same reviewer. Read: the corrected notes, [RUN-001](RUN-001.md), [FR55](../../reconstruction/FR55.md), [P167](../../papers/P167/paper.tex), its registry and the final-equations image. Not every PDF page was inspected. `check.py` passes, with the extended [checks](review_independent.py). The first round above is unchanged.

### Answers

1. **Main message.** Said in both places. The page's second paragraph (bold) and the abstract say that each second premise is, given the rest, equivalent to the result, and that nothing forces it from weaker facts. The wording is accurate.
2. **Theorem A.** Correct for both kinds of boost. Lorentz: the offset term $c_0(\gamma-1)/(\gamma\beta)$ is odd in $\beta$, so $c_0=0$. Galilean: $c_0$ cancels, $\mathbf v\cdot(\mathbf P-\lambda\mathbf G)=(m-\lambda\mu)v^2/2$, parity in $\mathbf v$ gives $\mathbf P=\lambda\mathbf G$ and $m=\lambda\mu$. Only the energy law is used there. The converse holds too, so "equivalent" is right for both. MCV is homogeneous in the Lorentz case, so a shifted momentum zero is excluded by the premise. The group law for $G$ now sits in the background; it carries relativity into route 1, and the background is correctly called untested.
3. **One event.** Correct. The distribution is preserved; "each event" is tied to a sharp initial total momentum; SEP, ADE, BOR are named as used and untested. The extended channel is completely positive, trace preserving and keeps the mean in every state.
4. **FLO and counts.** UNRESOLVED with two readings is what I would write. Recomputed: 275, 276, 277 adopted; 274, 275, 276 in the ledger reading. The FR04 covector row is quoted correctly and left unresolved. These totals assume that the other rows of the FR55 table map onto registered keys; I did not check that mapping.
5. **Medium.** The wave number is now the one in the medium, and $\hbar k_{\rm med}=n\hbar k_{\rm vac}$ is right. See N2 and N3.
6. **Page and paper.** No claim of novelty or confirmation. The short answer is right, readable, and names every NEEDED premise of the table. One displayed formula of the paper claims more than the proofs (N1).

### First-round findings

| finding | status | what is left |
|---|---|---|
| 1 medium wave number | resolved | [sources](sources.md) still says "recoil $n\hbar k$" without "vacuum" |
| 2 "so" in the short answer | resolved | the second sentence names the second premise only; "also" can read as "classical ratio plus boost rule". The lists below are right |
| 3 MCV equivalent | resolved | none |
| 4 MMR equivalent | resolved | none |
| 5 FLO and R272 | resolved | none |
| 6 counts and FR04 row | resolved | N6 |
| 7 EGN model | resolved | none |
| 8 each event | resolved | the page says "reversible"; the proof needs unitary (F03 and the paper say an isometry is not enough) |
| 9 FIN and $c_0$ | resolved | none |
| 10 small proof gaps | resolved | sources.md still says Husimi fixes a "bounded" operator |
| 11 wording of "one λ" | partly | section 2 and F05 say that each system first needs $\mathbf P_i=\lambda_i\mathbf G_i$; the short-answer list does not |
| 12 de Broglie, kinematics | resolved | none |

### Remaining items

**N1 · ERROR (final equations, registry F02).** The F02 box covers both routes ("EGN with MCV, or equal steps with MMR") and states $\mathbf P=\lambda\mathbf G$ with one $\lambda$. Route 2 gives $\mathbf P=\sum_n\lambda_n\mathbf k_n(N_n+h)$, with one constant per mode (Theorem B). Two modes with constants 1 and 2 obey equal steps and MMR and have no single $\lambda$. One constant for all frequencies needs Theorem C, hence MCV, also in route 2, and still not across polarisations. Write the box as "route 1: $\mathbf P=\lambda\mathbf G$; route 2: one step $(\lambda_n\omega_n,\lambda_n\mathbf k_n)$; with MCV for momentum: $\lambda_{\Lambda k}=\lambda_k$". The registry expression needs the same change.

**N2 · GAP (medium).** The page says "A medium: momentum follows the wave number in the medium" as a general result, without a link. The evidence is one recoil measurement in a dilute gas (abstract). F02 and F05 say that the shift generator of the pattern "gives $\lambda\mathbf k$". With MCV failing for the wave alone, neither route derives that the constant there is the vacuum $\lambda$. Say "in the cited gas experiment the recoil is $\hbar k_{\rm med}$", link Campbell et al., and mark the constant of the pseudomomentum in a medium as not derived.

**N3 · WORDING (Abraham).** $\hbar\omega/(nc)$ is the kinetic momentum without dispersion. With dispersion the group index enters (standard result, from memory, not checked at source), and Campbell's gas is dispersive. Add "without dispersion".

**N4 · WORDING (paper, scope).** "The search for prior work was short and targeted." [sources](sources.md) records no search. Record it or remove the sentence.

**N5 · WORDING (paper, Theorem B).** "$E_n=\lambda_n\omega_n(N_n+h)$ is given by FR47." FR47 needs the classical energy form for the endless ladder, which F04 says is not in the list. The result $\mathbf P=\sum(\mathbf k_n/\omega_n)E_n$ needs no ladder formula. Say which is used.

**N6 · WORDING (F04, paper).** "For classical waves [the covector statement] follows from a Lorentz invariant action." This holds for the totals of a finite isolated packet. F01 itself notes that box integrals of a nonlinear plane wave are not a four-vector. Say "of a finite free packet".

### Not checked

The PDF page by page; the SVG; operator domains in infinite dimension; Barnett, Bargmann and Husimi at source; the mapping of the FR55 rows to ledger keys.

### Weakest step

Unchanged: the passage to one quantum step assumes a statement equivalent to it. The page and the paper now say so.
