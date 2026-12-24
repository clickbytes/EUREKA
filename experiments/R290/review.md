# R290 · Review of FR65

2026-12-24 · [Plan](PLAN.md) · [reviewer checks](review_independent.py) · [case page](../../reconstruction/FR65.md). Reviewed: the uncommitted working files F01–F05, RUN-001, sources.md, check.py and FR65.md.

## Order of work

Derived from PLAN.md alone, before opening the author's files:

- F01: the classical law from the semigroup and no return, without continuity; the rank-one quantum law and its whole-line spectrum.
- F02: the logarithmic-integral obstruction, extended to a cell by $p\ge|\langle\psi|U\psi\rangle|^2$; the $o(t)$ start from a finite $\int|E|\,d\mu$.
- F03: $|a-e^{-g^2Zt}|\le g^2m_1(1+g^2m_0t)$ with the same proof, and the failure of $m_1$ for $J\propto E^\alpha$, $\alpha\le1$.
- F04: the start rate of the cut Lorentzian, $N\Gamma/2$.

Not derived beforehand: the constant $10/3$, the countermodels of F02 §3 and F03 §4, the ledger comparison and the experiments.

The four theorems (F01 Theorems 1 and 2, F02 A and B, F03 C) agree with my derivations. I found no error in their proofs. The findings concern verdicts, general sentences and the page. The author's `check.py` passes. My checks end with `PASS R290 review`.

## Findings

1. **ERROR · F02 §3 and page, date independence (GRP) for "no linear start".** The countermodel does not keep the finite mean energy (FME). For $H(t)=\dot\theta\sigma_y$ one has $|H(t)|=\dot\theta$ in every state, so the mean absolute energy of the prepared state diverges as $t\to0^+$, and $H(0)$ does not exist. The verdict "NEEDED only against $H(t)$ unbounded at the start" is also none of the three allowed verdicts.
   *Repair (checked).* Take $\theta=\sqrt{\Gamma t}$ and $H(t)=\dot\theta\sigma_y+(c/t)\,|\psi_\perp(t)\rangle\langle\psi_\perp(t)|$ with $\psi_\perp=(-\sin\theta,\cos\theta)$. The added term annihilates $\psi(t)$, so $\psi(t)=(\cos\theta,\sin\theta)$ still solves the equation. Then $p=1-\Gamma t+O(t^2)$. $\langle\psi_0|H(t)|\psi_0\rangle=(c/t)\sin^2\theta\to c\Gamma$. The lowest eigenvalue tends to $-\Gamma/4c$. So the mean of $|H(t)|$ stays bounded and $H(t)$ is bounded below. GRP is then plainly NEEDED. The sentence about uniformly bounded $H(t)$ can stay as a remark.

2. **ERROR · page §5 and F05, Rothe et al.** Both say the change of law is seen "after more than 20 lifetimes". The abstract, read through a summary, says the decays were measured over more than 20 lifetimes. It gives no onset there. The preprint 2509.17163 puts earlier onsets at 8 to 20 lifetimes. Write "in decays followed over more than 20 lifetimes".

3. **ERROR · page §4.** "A lowest energy with infinite mean: linear start at about half the middle rate, power-law tail." This is false as a general statement. The density $\tfrac12(1+E)^{-3/2}$ on $E\ge0$ has a floor and an infinite mean, and $1-p\simeq\sqrt{2\pi t}$. The linear start belongs to tails $\sim C/E^2$. "Half" belongs to the cut Lorentzian with $\Gamma\ll\omega_0$. The exact rate is $N\Gamma/2$, which tends to $\Gamma$ as $\omega_0\to0$. Write "The cut Lorentzian: …".

4. **ERROR (small) · F04 Theorem 2.** "So no kernel with a transient state is exact" does not follow. The proof excludes only exponential emptying. With countably many cells a transient state can empty by a power: the simple random walk in three dimensions returns like $t^{-3/2}$ (standard result, source not opened). Say "finitely many cells", or "no cell that empties exponentially".

5. **GAP · page, first paragraph and "at late times".** The theorem needs a closed system: the *total* energy is bounded below and the *state vector* evolves unitarily. The page says "a quantum system whose energy has a lowest value" and "probability is kept". Amplitude damping of a two-level system fits both phrases and both "quantum theory" and "date independent", and it decays exactly exponentially (F04 §2 says so). Add "isolated" or "whole system".

6. **GAP · exact quantum law (AMF).**
   - With continuity and $|a|\le1$, AMF is the statement $a=e^{-zt}$, with $\operatorname{Re}z\ge0$. It is the law for the amplitude in other words. The page should say so. QM, GRP and NRM serve only for the Lorentzian, not for the exponential.
   - The NEEDED verdict is correct on this route. It does not make AMF necessary for an exponential $p$ in general. For a two-state cell, two shift models with different centres give $p=e^{-t}$ exactly while $\langle\psi|U(t)\psi\rangle=e^{-t/2}(1+e^{-i\omega t})/2$ does not factorise (checked).
   - The page table omits the F05 row "QM, GRP, NRM, CTY: UNRESOLVED".

7. **GAP · classical premises.** $S(t)=1$ at $t=0$ and $0$ afterwards obeys KER and NRT. F01 excludes it by "$0<S(t_1)<1$". This premise is missing from the F05 matrix and from the page ("two things hold"). "Continuity is redundant" is correct for real times: a non-increasing solution of the product equation with one value in $(0,1)$ is $e^{-\Gamma t}$, by the rational squeeze.

8. **GAP · middle range, what the bound says.** It bounds the amplitude, absolutely, and grows linearly in $t$. The target is $|e^{-g^2Zt}|=e^{-\Gamma t/2}$. So it says something only while $g^2m_1(1+g^2m_0t)\ll e^{-\Gamma t/2}$, roughly $\Gamma t$ below $2\ln(1/g^2m_1)$. No window is stated on the page, and no bound for the probability, which is the quantity of the question: $\bigl||a|^2-e^{-\Gamma t}\bigr|\le\delta\,(2e^{-\Gamma t/2}+\delta)$ with $\delta$ the right side of Theorem C. "Good approximation over the middle times" needs this window.

9. **GAP · "weak coupling" (WKC).** Theorem C holds for every $g$. WKC is not one of its premises; it is the condition that the bound be small, best written $g^2m_1\ll1$. The rows of F03 §4 are tested against "a small error and $\Gamma>0$", which is not a stated theorem with a time window. Also, $g^2>\omega_0$ is not "strong": for small $\omega_0$ it holds at arbitrarily small $g$. The page line "Strong coupling: part of the level never decays" should read "a level close to the floor, $g^2>\omega_0$".

10. **GAP · LVB.** The dark-state model breaks only "one level". "One quantum" and "one band" were not tested. Split the key or narrow the verdict to "one level".

11. **GAP · SMC, scope.** With a floor at the edge $J\propto E^\alpha$, $m_1$ is finite only for $\alpha>1$. A linear edge ($J=Ee^{-E}$, $|K|=(1+\tau^2)^{-1}$) is outside Theorem C (checked). The page should not suggest that every emitting atom is covered.

12. **GAP · page §5, what the experiment decides.**
    - $p=0.0035$ is a rejection at the 1% level. "Marginal" understates this for that band.
    - The quoted errors come from the fit covariance only. No systematic error is quoted in what I read.
    - A regular edge gives $p\sim t^{-2}$, an intensity power $\beta=3$. The fitted $1.56$ and $2.02$ need a divergent spectral density at the edge. F05 says this; the page does not.
    - The page should say plainly: a tail cannot establish a floor (other mechanisms exist), and a missing tail cannot refute one (it may come too late). The experiment can only count against an exact exponential for that signal, if the signal is survival.
    Values, errors and $p$ values match table 2 of 2509.17163v2. The reading of 2610.00603 is right: one band cannot separate, two bands disfavour its simple delayed-fluorescence model.

13. **WORDING · F04 §2, discrete steps.** The qubit ring keeps the kernel only for $n\le L-1$, not "exactly". A stronger model exists with bounded $H$ for every $n$: the bilateral shift with $\psi=\sum_{m\ge0}\sqrt{1-q}\,q^{m/2}|m\rangle$ gives $\langle\psi|U^n\psi\rangle=q^{n/2}$ (checked).

14. **WORDING · F04 §3 table.** In `premises.json` at a276b31, KER carries a verdict only in FR11. For FR18 and FR42 the UNRESOLVED entries are rows on the case pages, not ledger entries; FR61 uses KER in a side variant without a verdict. The conclusion "no case uses both KER and BND" holds. FR57 with GLD beside LOW is correctly reported; its "only lowest order" rests on F04 Theorem 1, not on F03, which does not treat absorption.

15. **WORDING · new keys.** Nine are proposed: NRT, AMF, FME, LVB, EMB, SMC, WKC, RSB, IMS. None repeats a ledger key exactly. WKC is the first half of GLD. AMF is KER with NRT for one quantum state. EMB is close to NIW and IND but not the same. The page "Price" should give the count.

16. **WORDING · F02 §3.** FME for a mixture must mean $\sum w_i\int|E|\,d\mu_i<\infty$; finiteness for each part is not enough for dominated convergence. In the classical countermodels to QM, "energy bounded below" and "finite mean energy" are only labels, and in the NRM countermodel "bounded below" refers to the real part. Say so.

17. **WORDING · page readability.** STO, $H(t)$, FR57, GLD and "the cut line above" are not explained on the page. "Laws that stay finite and do not change with time" mixes two statements.

## Verdict per premise row (page §2)

| row | my verdict |
|---|---|
| classical, KER NEEDED | agree |
| classical, NRT NEEDED | agree; add non-triviality (7) |
| classical, continuity REDUNDANT | agree |
| quantum, AMF NEEDED | agree on this route; it is the law restated (6) |
| tail, BND NEEDED | agree; all other premises kept |
| tail, QM NEEDED | agree, with (16) |
| tail, GRP NEEDED | agree; the smoothed $H(t)$ keeps QM, NRM, BND |
| tail, NRM NEEDED | agree, with (16) |
| tail, single state REDUNDANT | agree; the proof is complete for any projector, also of infinite rank |
| start, FME NEEDED | agree |
| start, QM and NRM NEEDED | agree, with (16) |
| start, GRP NEEDED "only against …" | **the model fails (1)**; NEEDED with the repaired model |
| start, BND given FME REDUNDANT | agree |
| both, CTY UNRESOLVED | agree |
| rate, LVB NEEDED | only for "one level" (10) |
| rate, EMB, SMC NEEDED | agree, against a small error (9) |
| rate, WKC NEEDED | not a premise of the theorem; restate (9) |
| rate, RSB NEEDED for $\Gamma>0$ | agree (it is almost the definition of $\Gamma>0$) |
| rate, QM, GRP, NRM UNRESOLVED | agree |

**Paley–Wiener step for a cell.** Valid. Each component $\langle e|U(t)\psi\rangle$ with a floor is bounded analytic in a half plane, and its modulus is at most 1, so decay on the half line $t>0$ alone makes the logarithmic integral diverge. Exact example: $H=E$ on $L^2(e^{-E}dE)$, $\psi=1$, cell spanned by the Laguerre polynomials $L_0,\dots,L_{N-1}$, gives $p=1-\bigl(t^2/(1+t^2)\bigr)^N\simeq N/t^2$.

**Finite mean energy.** The proof is complete. $4\sin^2(Et/2)/t\le2|E|$ and tends to 0. No variance is needed.

No claim of novelty or of experimental confirmation was found. The short answer is right for an isolated system (5).

## Weakest step

The GRP verdict for the linear start as written (1); it can be repaired as above. After that, the middle-range verdicts: they are tested against an informal target without a time window (8, 9).

## Not checked

- Stone's theorem and the half-plane Jensen theorem: used from memory, as the author does.
- Full texts of Rothe, Norman and Wilkinson. I saw summaries of the three abstracts only. The half-life of $^{56}$Mn, the value of $\hbar$ and the assumed floor heights were not rechecked against a source.
- The historical attributions on the page.
- Appendix A of 2509.17163 and the fits themselves.
- Case pages other than by keyword lines.

## Second round

2026-12-24. Reviewed: the revised notes, `reconstruction/FR65.md`, `papers/P179` (source, registry, README, final equations) and RUN-001. The first round above is unchanged. New exact checks are sections 8 to 10 of `review_independent.py`. The author's `check.py` passes. RUN-001 says it runs the reviewer file "unchanged"; the file is now extended.

### First-round findings

| # | status |
|---|---|
| 1 | Resolved. The new model keeps $H(t)\ge-\Gamma/4c$ and $\langle H(t)\rangle\le c\Gamma$. |
| 2, 3, 4 | Resolved. |
| 5 | Resolved by CLS. See R5. |
| 6 | Resolved. The two-state example is correct. |
| 7 | Resolved. See R6 for the quantum row. |
| 8 | Partly. The probability bound is right. The window is overstated (R1). |
| 9 | Resolved for WKC and the bound state. See R4. |
| 10, 11 | Resolved. |
| 12 | Resolved, with one wording point (R7). |
| 13 | Resolved. |
| 14 | Partly. A table row still says otherwise (R8). |
| 15, 16, 17 | Resolved. |

### The points asked

1. **CLS, SDC, NRM, QM, GRP.** Amplitude damping drops CLS and keeps GRP and trace; there "lowest energy" and "finite mean" refer to the system's energy only. The classical SDC models are right. NRM and QM rows stand, with the labels remark. Both GRP models keep the listed premises if CLS means "all participants listed" (R5).
2. **Middle range.** $\bigl||a|^2-|x|^2\bigr|\le\delta(2|x|+\delta)$ with $|x|=e^{-\Gamma t/2}$: correct. The number $5\times10^{-4}$ at $\Gamma t=1$ is correct. Weak coupling as a condition is right, since Theorem C holds for every $g$. "One band redundant" is right: kernels add. OQU as UNRESOLVED is right. The edge statement $\alpha>1$ is right. The window and the dark-state formula are not (R1, R2).
3. **Refusing GLD** is sound. GLD contains "rates follow the golden rule", which is Theorem C's output. Weak coupling then appears as a condition on the bound. FR57 keeps GLD as UNRESOLVED, and nothing is claimed about it beyond that.
4. **Eight keys.** I found no exact duplicate at a276b31. EMB is close to NIW ("no waves come in from outside"): the EMB countermodel has incoming waves. The case should say why NIW is not reused. SMC is stronger than DEC. None of the eight can be dropped from a result that lists it, except that OQU is part of the model and is untested. The count 15 omits $J(\omega_0)>0$ (R4) and IMS, which section 4 uses.
5. **AMF** is now stated as the law restated, and not necessary for an exponential $p$. Correct.
6. **Data.** "Can only count against an exact exponential for that signal, if the signal is survival" is right. A tail and a missing tail are treated correctly.
7. **Claims.** No claim of novelty or confirmation. The short answer needs one more condition (R3).

### Remaining items

- **R1 · ERROR · window** (F03 §3; page "The window"; paper "Window" and abstract). $\Gamma t=2\ln(1/g^2m_1)$ is only an upper limit. Since $g^2m_0t=(m_0/2\operatorname{Re}Z)\,\Gamma t$, the window also needs $g^2m_1\,m_0/(2\operatorname{Re}Z)\ll1$. For $J=E^2e^{-E}$, $g=1/100$: $g^2m_1=2\times10^{-4}$ and $2\ln(1/g^2m_1)\approx17$, but at $\omega_0=10$ the window ends before $\Gamma t=12$, and at $\omega_0=20$ the bound exceeds 1 already at $\Gamma t=1$ (checked). State the condition as $g^2m_1\bigl(1+x\,m_0/(2\operatorname{Re}Z)\bigr)\ll e^{-x/2}$ with $x=\Gamma t$. "In particular $g^2m_1\ll1$" is not enough. The limit $g\to0$ at fixed $x$ stays correct.
- **R2 · ERROR · dark state** (F03 §4; paper table). The limit is $p\to\tfrac14\bigl|1+e^{-x(1+i\kappa)}\bigr|^2$ with $\kappa=\operatorname{Im}Z/\operatorname{Re}Z$. The level shift is of the same order as $\Gamma$ and does not drop out, because it is a phase between the two parts. $((1+e^{-x})/2)^2$ holds only for $\operatorname{Im}Z=0$; for the floor band at $\omega_0=1$, $\operatorname{Im}Z\ne0$. The verdict on SLV stands.
- **R3 · ERROR · short answer** (page, second sentence; also F05 "Answer"). "One level, one particle, empty band, weak coupling" does not suffice: one sharp mode satisfies all four and gives $\cos gt$. Add "the band forgets quickly" and "has states at the level's energy".
- **R4 · GAP · $J(\omega_0)>0$.** The target of F03 §4 is a limit with $\Gamma>0$. That needs $J(\omega_0)>0$. It was dropped from the premise list and from the count. The page states it in a sentence only. List it as a condition of the statement in the matrix and the paper, or count it.
- **R5 · GAP · CLS against GRP.** The paper glosses CLS as "isolated". A reader takes a date-dependent $H(t)$ to be an outside drive, so both GRP countermodels would break CLS. Say that the models are read as a law which itself changes with the date, with no outside participant. If CLS is meant to exclude that, GRP is part of CLS and its rows are not NEEDED.
- **R6 · GAP · SDC on the quantum route.** F01 §2 is cited but gives no model. One exists: a stationary state, $a=e^{-i\omega t}$, keeps QM, GRP, NRM, CTY, AMF and has no Lorentzian or positive rate (checked). Add it.
- **R7 · WORDING · "regular edge".** $\beta=3$ belongs to a finite non-zero density at the edge. A density that vanishes regularly gives $\beta>3$. The conclusion (divergent density) stands.
- **R8 · WORDING.** F04 §3 table still says that the KER verdicts of FR18, FR42 and FR61 are UNRESOLVED; FR61 has none. Page: "A two-way case with infinite mean energy is unresolved" should add "with a lowest energy".
- **R9 · WORDING.** Paper "Open": "as for simple emitters" has no source and depends on the form of the coupling. Drop it or support it. The FR57 "lowest-order" remark uses Theorem 3, so it assumes finite mean energy; say so.

### Verdicts on the revised rows

All NEEDED, REDUNDANT and UNRESOLVED verdicts of page §2 stand. Conditions: CLS and GRP with the reading in R5; SDC (quantum) once the model of R6 is added.

**Weakest step now:** the window of the middle range (R1). Theorem C is right; the sentence about where it is useful is not.

**Not checked:** the layout of the PDF and the figures; the other items listed under "Not checked" in the first round. Sources were not reopened in this round.
