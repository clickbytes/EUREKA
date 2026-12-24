# R292 review (FR67): momentum of light in a medium

Independent internal review by a separate worker. Not peer review. [Own checks](review_independent.py): `.venv/bin/python experiments/R292/review_independent.py` ends with PASS. `experiments/R292/check.py` also ran to PASS.

## Order of work

**Derived before opening the author's notes** (from the plan; F03 after reading the parents FR47, FR55 and FR12):

- F01: $K=J\mathbf k$ for a shift of the wave alone, $P=K+M$ for a shift of everything, $K/W=k/\omega$, energy flux over $W$ equal to $d\omega/dk$.
- F02: the centre of energy follows $P$. An embedded body gets the flux of $K$ (phase index), provided the medium adds no other net push, for example by a pressure that does not balance.
- F03: the three values $\lambda\omega/c$, $\lambda\omega/(cn_g)$, $\lambda k$. The total needs a step that came from vacuum. The part that moves with a pulse can carry atom momentum beyond $E/(cn_g)$. $\lambda k$ follows from steps plus the classical ratio for $K$.
- F04: nothing beyond the last line.

**Not derived beforehand:** the two-field model, the vacuum-gap mirror, the split of the input into KGN and CRL, the price count, the experimental numbers.

The central algebra agrees with mine. The findings concern scope, one countermodel, the price and one data statement.

## Findings

1. **ERROR. "All of light and medium together hold $\lambda\omega/c$" is false for a step made inside the medium.** Take F02's own rules. An atom at rest inside a free medium emits one step. It recoils with $-\lambda k=-n\lambda\omega/c$. Everything started at rest, so light plus medium hold $+n\lambda\omega/c$. The centre-of-energy identity then gives the atoms of the medium $(\lambda\omega/c)(n-1/n_g)$, not $(\lambda\omega/c)(1-1/n_g)$. The value $\lambda\omega/c$ holds for a step that **came in from vacuum, without reflection**, with momentum conserved. F03 says "a step taken from vacuum". The case page (short answer, third bullet), F05 and RUN-001 drop that condition. State it wherever the total is stated. The same restriction applies to the slab formulas.

2. **ERROR. The countermodel to UNI, as written, also breaks HOM.** F01 gives $\mathcal L=\tfrac12n(x)^2u_t^2/c^2-\tfrac12u_x^2$ and says the material is shifted along. This Lagrangian has no material variable. It depends on $x$ explicitly, so $P$ is not conserved either (here $P=K$). F01.py tests only $\dot K\ne0$. Repair: $n=n(X(x,t))$ with a dynamical label field and a material action. My check confirms that the repaired model conserves $P$ off shell and that the written one does not. The verdict NEEDED survives the repair.

3. **ERROR. The liquid table has seven liquids, not six.** Table I of quant-ph/0406222v2 lists methanol too: $1.3281\pm0.0018$, $n=1.3275$, $1/n_g=0.7453$. F05.md says "Six liquids are listed" and F05.py asserts `len(rows) == 6`. The conclusion (all within 1.7 standard deviations of $n$) holds with seven. The benzene numbers on the page are correct. The table also excludes the Minkowski value $n^2/n_g$ (21.5 standard deviations for benzene); the page need not say so.

4. **GAP. The plain list for "the part that travels with the light" is not sufficient.** The page lists BOO, FIN and NAB. The only proof given (F02) also uses ACT, HOM, CLS (for $d\int xh/dt=c^2P$) and LIN with uniformity (for $v_g=c/n_g$), and a reflectionless entry. The table marks HOM, CLS, ACT and LIN UNRESOLVED. That is a fair verdict on necessity, but the reader will take three assumptions to be enough. Say that the proof also uses the others and that it is not known whether they are needed. Say also that $\mathcal E/(cn_g)$ is what remains after taking out the motion of the atoms' rest mass; some of that motion also travels under the pulse (F02 says this is not computed).

5. **GAP. The assumptions for one step are incomplete.**
   - The total $\lambda\omega/c$ needs momentum conservation (HOM, CLS, or CON) and the vacuum origin of finding 1. Neither is in F03's premise table, F05's matrix or the page's step list.
   - F03 uses one $\lambda$ for the vacuum mode and for the coupled mode in the medium. That is the business of FR47 and FR55 (energy conserved, bodies free, enough exchanges, or ONL). It is not listed.
   - The value a body gets per step also needs NPM, UNI, ACT and LIN. The step section names only KGN, CRL and the steps.

6. **GAP. The price may be one too high, and two ledger entries are not discussed.**
   - KGN plus CRL, given the steps, is the same as "the classical ratio $K=kE/\omega$ on average in every state of the mode" (FR55's MMR, applied to $K$). Expectation values in every state fix the operator, and the operator is $\lambda kN$. My check 5 shows this on a truncated ladder. So one new key does the work of two: four new entries, not five. If two are kept, give the reason.
   - `WAV` in the ledger is "Momentum follows the wave vector, $p=\lambda k$". It is the answer for $K$, and the plan forbids it as input. F04 should say so, and should say that KGN plus CRL amounts to WAV for the pseudomomentum.
   - `TRA` in the ledger is "Free wave evolution commutes with translations". For a free wave in a medium this is close to UNI. F04 compares UNI only with UNF and HOM. "None duplicates a ledger entry" is not shown until TRA is addressed.
   - The count "five" agrees between the page, F04 and RUN-001.

7. **GAP. CLS and HOM are not separated.** The CLS countermodel is the HOM countermodel "with the support left out of the list". The action of the listed parts then depends on $x-X$, so it breaks HOM as well. No model is given that breaks CLS and keeps HOM. Either give one or mark the two as needed jointly.

8. **GAP. ACT for the recoil has no countermodel.** The page row says "one action (ACT), for $P$, $K$ and the recoil: NEEDED", with FR12's contact law as evidence. That law has no wave, no medium and no body in one. It shows that translations alone give no additive momentum, so it serves for $P$. It does not exhibit UNI and NPM holding while $\Delta p_b\ne-\Delta K$. For $K$, note that $K$ is defined through the action. The R278 model cited for ACT in F01 breaks the ratio, not conservation.

9. **GAP. NPM is stated too loosely.** It is a premise and not the result, but only in the sharp form that F02's proof uses: the body's action does not depend on where the material is, so body and wave can be shifted together. "Pushes the body only through the wave" can be read as "the force is the flux of $K$" (circular), or as allowing wave-induced electrostriction (then $\Delta p_b=-\Delta K$ does not follow). A solid in a liquid also does not satisfy the sharp form literally, since it displaces the liquid. What the mirror needs is zero net mechanical force. The page and F02 say this is not derived. The NPM countermodel (tied body) is described but not computed.

10. **GAP. EGN, AEQ, IRR "NEEDED" for the total per step.** The total uses EGN, MCV and conservation. AEQ and IRR only say that there is a step of size $\lambda\omega$. F03 says the R268 models keep MCV; those are single-mode models with no boosts, and this is not checked.

11. **GAP. Checks are thin at some claims.** F01.py's $P=K+M$ check is an identity of four symbols with $\pi_\xi=-\pi_X$ put in; no label field appears in any model. F02.py solves the centre equation it assumes. The tie countermodel is unchecked. None of this hides an error that I found.

12. **WORDING. A source value looks wrong in the source.** sources.md quotes "recoil frequency 156268(39) Hz at +520 MHz" from Campbell's figure caption. The same paper's Fig. 3 runs from about 14.5 to 17 kHz, and $4\omega_{\rm rec}/2\pi$ for Rb at 780 nm is about 15.1 kHz. It is probably a misprint of 15626.8. Note this or drop the value. The page does not use it.

13. **WORDING. Page.**
    - The second sentence ("A mirror or atom inside feels one of them") is unconditional. F02's vacuum gap shows that it holds for a body with the uniform medium right up to it.
    - "Which part is called the momentum of the light is a choice" is good. Keep it.
    - The NAB countermodel removes the light, so it shows little; a partly absorbing slab would show that $v_g$ is not the energy velocity.

## Points pressed, with no fault found

- $P=K+M$: definitions and signs are consistent ($\pi_\xi=-\pi_X$, $M=\int\pi_\xi$).
- $K/W=k/\omega$ and energy flux over $W=d\omega/dk$: confirmed for a two-oscillator medium.
- Phase index for the recoil, $F=(2n/c)S_{\rm inc}$, and the gap values $2n/c$ and $2/(nc)$: correct.
- CRL: the notes and page say openly that, given KGN and the steps, it is the answer in other words.
- No loop with FR12, FR47 or FR55. FR55 route 1 is used for the whole system only, as it must be.
- Experiments: benzene and Campbell values match the opened preprints. The page says the Jones–Leslie original was not opened. F05 gives the limits of the atom experiment; the page keeps one of them.
- No claim of novelty or of confirmation.

## Verdict per premise row

| row on the page | review |
|---|---|
| ACT for $P$, $K$, recoil: NEEDED | accept for $P$; recoil not shown (8) |
| HOM, CLS for $P$: NEEDED | HOM accept; CLS not separated (7) |
| HOM, CLS for $K$ and recoil: REDUNDANT | accept |
| UNI for $K$: NEEDED | accept after repair (2) |
| UNI for $P$: REDUNDANT | accept |
| LIN for $K/\mathcal E$: NEEDED | accept |
| weak dispersion: REDUNDANT | accept (mode identities imported) |
| UNI at the body: NEEDED | accept |
| UNI far from the body: REDUNDANT | accept, for a join without reflection |
| NPM: NEEDED | accept in the sharp form (9) |
| BOO, FIN: NEEDED | accept |
| NAB: NEEDED | accept; weak witness (13) |
| HOM, CLS for slab and centre: NEEDED | HOM accept; CLS as in (7) |
| HOM, CLS, ACT, LIN for $\mathcal E/(cn_g)$: UNRESOLVED | accept; the proof uses them (4) |
| EGN, AEQ, IRR: NEEDED | accept for $\lambda k$; for the total only EGN is shown to matter (10) |
| MCV for the total: NEEDED | accept; list conservation too (5) |
| KGN: NEEDED on this route | accept; may merge with CRL (6) |
| CRL: NEEDED on this route | accept; same |

## Not checked

The Jones–Leslie original, Balazs, Gordon and Noether. The averaged-action identities in general. Three dimensions, polarisation, reflecting or absorbing media. The quantum use of the centre identity beyond means. STO. No paper exists yet.

## Weakest step

F03. Its total rests on an unlisted condition (the step came from vacuum, with the same $\lambda$ before and after entry), and its body value $\lambda k$ rests on KGN and CRL, which together are the answer. The classical results of F01 and F02 are sound.

## Second round

2026-12-24. Read: the revised F01–F05, RUN-001, sources, the checks, the case page FR67 and P181 (source, all seven rendered pages, final equations, registry, README). `experiments/R292/check.py` passes; it now also runs my script, which has three new checks (8–10).

### What was checked

1. **Step made inside.** Rederived. Atom $-nE/c$; everything started at rest, so light and medium hold $+nE/c$. Centre at rest: $-c^2nE/c+Ev_g+c^2p_{\rm med}=0$, so the medium's atoms have $(E/c)(n-1/n_g)$. Correct. The value $E=\lambda\omega$ with $nE/c$ per step also needs the premises for $\lambda k$, so KMR.
2. **New countermodels.**
   - Graded index with $n(X)$: keeps ACT, HOM, CLS, and LIN at small amplitude. $\dot K\ne0$ to leading order. Sound.
   - Unlisted particle: keeps HOM if HOM speaks of the law of the whole world, listed or not. Under that reading it separates CLS from HOM, and the given external potential separates HOM from CLS. Sound.
   - Tied body: at the first instant the material is undisturbed, so $\dot K=0$ while $\dot p_b\ne0$. Keeps the other premises. Sound.
   - Resonant absorber: keeps ACT, HOM, CLS, BOO, FIN, LIN, UNI, and reflection at entry is second order in $f$. $n_g\approx-1$ survives the full square root (check 8). Sound.
3. **Changed verdicts.** FIN UNRESOLVED: a little cautious, since the formula has no meaning without $c$, but defensible. ACT for $K$ and for the recoil: right. EGN, AEQ, IRR for the total: right. FR55 notes that a single massless step keeps $P=E/c$ even when the constant depends on $M^2$, so NEEDED would have been too strong.
4. **KMR.** One key is right. The page, the paper (abstract and "Status of the input"), the notes and the final equations all say that it amounts to the answer.
5. **Register and price.** One verdict per premise is stated, with the results it refers to. The price of four (UNI, NPM, NAB, KMR) is the same on the page, in F04, F05, RUN-001 and the paper. WAV and TRA are discussed. The paper's table has a weak-dispersion row that the F05 register table lacks; this is harmless.
6. **Claims and doubled edits.** No claim of novelty or peer review. I found no doubled text in F01–F05, RUN-001, FR67 or paper.tex. I found one half-made edit (item R1).

### First-round findings

| finding | status |
|---|---|
| 1 total only from vacuum | resolved |
| 2 UNI countermodel broke HOM | resolved |
| 3 seven liquids | resolved |
| 4 premises of $\mathcal E/(cn_g)$ | resolved; the same omission remains in two other lists (R2) |
| 5 step premises | resolved |
| 6 price; WAV, TRA | resolved |
| 7 CLS and HOM | resolved |
| 8 ACT for the recoil | resolved |
| 9 NPM wording | partly: the premise is sharp; the old wording remains (R4) |
| 10 EGN, AEQ, IRR for the total | resolved |
| 11 thin checks | resolved as far as claimed |
| 12 caption value | resolved |
| 13 wording | resolved |

### Remaining items

- **R1. ERROR (small, one line).** F03.md, header: "Missing premise for the value $\lambda k$: KGN below." There is no KGN below; it should say KMR. In F03.py two comments still name KGN and CRL.
- **R2. GAP.** Case page: "For a second kept quantity, the pseudomomentum, this is needed: the medium is the same everywhere" and "For a body inside to receive it" do not say that the proof also uses the action (ACT, verdict UNRESOLVED there). The slab list likewise omits that the proof uses ACT and a finite top speed. Add one sentence "The proof also uses ...", as for the other lists.
- **R3. GAP.** Case page, short answer. It opens with "two momenta" and then gives three numbers; $\lambda\omega/(c\,n_g)$ is neither $P$ nor $K$. It states $\lambda\omega n/c$ flatly, and the reader learns only much later that this value is assumed. Say in the short answer that the third number is a part of the total chosen by convention, and that the step value $n\lambda\omega/c$ rests on an assumed rule. The bullet on a step made inside rests on the same rule.
- **R4. WORDING.** "Pushed only through the wave" remains in the paper's abstract, the README and RUN-001 (F02 line). Use the sharp form: the body's law does not depend on where the material is.
- **R5. WORDING.** Case page, section 5: "So a body inside takes $K$" reads as confirmation of the premises. "This agrees with $K$ and not with $1/n_g$ as the force on the mirror" is what the numbers show.
- **R6. WORDING.** Case page: "The fourth says ..." and "Why the fourth holds" make the reader count bullets. Name the rule.
- **R7. WORDING.** final-equations: the F02 heading omits the uniform medium up to the body, and the F03 heading omits NPM and uniformity for the value a body gets. F01.md's HOM row should say that it keeps CLS, because the potential is part of the law.

### Second-round verdict

All three first-round errors are fixed. The physics and the premise verdicts stand. R1–R3 should be fixed before commit. The weakest step is still $\lambda k$, which is assumed through KMR; the run says so.
