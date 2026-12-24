# R252 · FR33 · Independent review

2026-12-24. Internal review by a separate worker, not peer review. Targets were derived from the plan before the notes were opened. Replay: `.venv/bin/python experiments/R252/review_independent.py`. The author's `check.py` also passes.

## Derivation

**F01.** Take $\Psi$ single-valued and nonzero on a loop $C$ around the hole. Then $\oint d\theta=2\pi n$. Suppose "$J=0$" forces $\nabla\theta=qA/\hbar$ and $J=0$ on $C$. Then $\Phi=\oint A=nh/q$. No transformation law is used. Without that form: let $J=J(\nabla\theta,A)$ vanish at one value $\nabla\theta=f(A)$. Gauge invariance gives $f(A+\nabla\chi)=f(A)+q\nabla\chi/\hbar$, so $f=qA/\hbar+k_0$. Inversion or time reversal gives $k_0=0$.

**F02.** A product with $N$ electron fields and $M$ conjugates has weight $-(N-M)e$. Parity makes $N+M$ even. $|N-M|=2$ is an extra input. One-particle gauge covariance gives only period $h/e$ (Byers–Yang). Period $h/2e$ needs a free energy that sees the flux only through the pair field.

**F03.** With $k=0$ no material constant appears. $k=0$ fails for current (thin or finite wall), a moving material ($\hbar k=Mv$, so $\Phi=nh/q-2M\,\Omega\cdot S/q$), $g_{0i}\neq0$, and a normal thermoelectric current in a two-material loop.

**F05.** $\hbar\dot\theta+q\phi=-\mu$ gives $\dot\gamma=qV/\hbar$. $f=|qV|/h$ also needs a current that is a function of $\gamma$ with a nonzero first harmonic (or coprime harmonics).

The author's results agree with this except as listed below.

## ERROR

1. **GAU is not shown to be needed, and the countermodel is wrong under the plan's rule** (F01 countermodel 5; case table). CZK is stated as "$J=0$ only if $k=\nabla\theta-qA/\hbar=0$". In the $-\sigma A$ model, $J=0$ gives $k\neq0$. So the model drops CZK as well as GAU. CZK already contains $q$ and the covariant form, and SGV, NZR, CFL and CZK alone give $\Phi=nh/q$. As listed, GAU is REDUNDANT. "CZK then read as one zero-current gradient" changes the premise. Repair: split CZK into (a) $J=0$ at one value of $\nabla\theta$ only, and (b) no built-in offset. With GAU, (a) and (b), each has a countermodel: $-\sigma A$ (drops GAU), built-in gradient (drops b), double well (drops a). The derivation above proves sufficiency.
2. **The premises listed for $f=|qV|/h$ do not imply it** (case table block "SGV, GAU, TIM"; boxed result of F05). F05 itself gives models that keep all three with another frequency: a $\sin2\gamma$ junction ($2f$) and a two-valued junction state ($f/2$). Add the premise: the junction current is a $2\pi$-periodic function of $\gamma$ alone, with a first harmonic.
3. **F02 §4, wrong reason.** "That energy grows with the length of the loop." At fixed windings and cross-section it falls: $W=\pi\rho_1\rho_2(n_1-n_2)^2/(\rho_1+\rho_2)R$ for equal charges. The states are still not ground states, because equal windings cost less.

## GAP

4. **OPR NEEDED.** CZK has no counterpart for two phases (F02 §4 says so). The two-condensate model therefore does not keep every other premise. OPR is presupposed by SGV, NZR and CZK. Mark it as presupposed, or UNRESOLVED, and keep the fraction formula as an exit. The same holds for the normal ring "drops OPR".
5. **TIM.** The countermodel is only described. A complete one: keep SGV, GAU, one $q$ and $I=I_c\sin\gamma$, and set $\hbar\dot\theta_j+q\phi_j=-\mu_j-\delta_j$ with $\delta_2-\delta_1=\kappa qV$, a gauge-invariant shift (for example pair and quasiparticle potentials that differ). Then $f=|1+\kappa|\,|qV|/h$. With this, NEEDED holds. Also say that $\mu$ is per condensed object (the pair), so that $\mu/q$ is the electron electrochemical term.
6. **Pair-field counterexample (F02 §5).** It does not show that a condensate exists. For winding 1 at $f=1/2$ the energy is minimised at $\Delta=0$ when $|U|\le2\sqrt2\,t$. The sentence "a charge-$2e$ pair field exists" needs $|U|>2\sqrt2\,t$. Then $\Delta\ne0$ at both fluxes (at $f=0$ for any $U$), and the verdict stands. This window does not overlap the Weyl window $|U|<0.83\,t$ of the many-body model, which has no pair amplitude.
7. **Exponential bound.** Proven only at the points $\Phi=Mh/2e$. RUN-001 says the mean field "violates it only exponentially", which is a statement about every flux. It is easy to close: at flux $f$ set $\delta=f-M/2$. The pair energies are $\xi_s\mp2u\delta$ with $\xi_s=u^2-(\mu-\delta^2)$. While $|\delta|<\Delta/2\sqrt\mu$ the gap is open and the ground sum is the same $\sum g(u)$ with $\mu\to\mu-\delta^2$. The same Poisson bound then compares $F_M(f)$ with $F_{M+1}(f+1/2)$. For a long ring the nearest winding has $|\delta|\le1/4$ inside this range. Fixed uniform $\Delta$ and $\mu$ remain assumptions.
8. **Parity averaging.** Only the mean of $E/N$ has period $1/2$ exactly. The mean energy (or current) of an odd and an even ring differs by $1/4$ (in the note's units) between $f=0$ and $1/2$: an $h/e$ part of relative size about $1/4M$ remains. The case line "period $h/2e$ after averaging" should say "approximately", or "per electron".
9. **F04 exits drop more than the named premise.** (a) The one-junction ring at finite $\beta_L$ carries current $I_c\sin\vartheta$ through the junction, which every loop crosses. It drops CFL too; only as $L\to\infty$ does the current vanish. (b) Slips: a sector with $E_n\propto(n-x)^2$ carries current. With weak screening even one sector is not stepped, so "stepped flux is then a property of one sector" needs CFL. With strong screening (thick ring) every sector has $nh/q$ and only the **mean** is continuous; single measurements still give steps. "No steps" must say "of the mean".

## WORDING

10. The keys GAU and COM already mean other things in `reconstruction/premises.json` (gauge symmetry of light; comoving source and observer). Rename, as the plan asks to use those keys where they fit.
11. Short answer. It is right, but it does not say "ring" or end with the step $h/2|q_e|=h/2e$, and "gauge-invariant phase gradient" is not explained. Suggested: "... makes the flux through a ring $n\,h/q$ ... With pairs, $q=2e$ and the step is $h/2e$."
12. "The pairing sign comes from the alternatives of FR21" should read "exchange sign".
13. COM defines $\Psi$ as an expectation value that changes particle number. Say that this presumes a symmetry-broken or large-system description.
14. F01 "if instead of CFL the local law is $J=(q\rho/\hbar)k$": this replaces CFL and CZK.
15. Section 5 separates only a material-dependent coupling from a universal one. It does not separate $2e$ from locked $4e,6e$ or LFD from its failure. The page says part of this; the proposed ring experiment of F05 could be added.

## Sources

Opened by the reviewer (abstract pages, partly paraphrased by the fetch tool): Tsai et al. (indium microbridge and planar niobium junction with copper; same constant to about 2 parts in $10^{16}$), Jain et al. (7.2 cm, $2.35\times10^{-21}$ V, below $10^{-22}$ V), Tate et al. ($1.000084(21)$, theory $0.999992$). The numbers in the notes agree. The Tsai result tests equality of $f/V$ between two junctions, not the value of $q$; the page says so. Other sources were not reopened.

## Verdicts on the case table

| Premise | Author | Reviewer |
|---|---|---|
| SGV | NEEDED | NEEDED |
| NZR | NEEDED | NEEDED |
| CFL | NEEDED (flux) | NEEDED |
| CZK | NEEDED | NEEDED |
| GAU | NEEDED | REDUNDANT as listed; NEEDED after the split of item 1 |
| OPR | NEEDED | UNRESOLVED (presupposed by the other premises) |
| mechanism, functional, relativity, dimension | REDUNDANT | REDUNDANT |
| QNT | REDUNDANT for steps | REDUNDANT |
| FER | NEEDED | NEEDED |
| FPS | NEEDED | NEEDED |
| PRS | NEEDED | NEEDED |
| FER, FPS given PRS | REDUNDANT | REDUNDANT (given COM) |
| attraction giving PRS | UNRESOLVED | UNRESOLVED |
| LFD | NEEDED | NEEDED (with item 6 for the mean-field version; the many-body ring suffices) |
| TIM | NEEDED | NEEDED with the model of item 5; UNRESOLVED on the note's text alone |

## Weakest step

The steps block. CZK carries the covariant coupling, so the listed premise set is not minimal and the GAU countermodel does not test what the table says.

## Second round (2026-12-24)

Checked: the current notes F01–F05, RUN-001, sources, the case page, P141 (all 8 PDF pages) and its registry. The first round above is unchanged. New checks are items 9–12 of `review_independent.py`.

### Slips in the first round

- **Sign of $\kappa$.** The author is right. With $\hbar\dot\theta_j+q\phi_j=-\mu_j-\delta_j$ and $\delta_2-\delta_1=+\kappa qV$ the factor is $|1-\kappa|$. The note's $-\kappa qV$ gives $|1+\kappa|$.
- **1/4 and 1/8.** The author is right. $1/4$ is the difference of the sum; the mean differs by $1/8$.
- **Harmonic size.** My "about $1/4M$" was also wrong. The ratio of the $h/e$ to the $h/2e$ harmonic is $4/(4M+1)$. The note's "about $1/M$" is right.
- **Missed.** I did not flag the junction sentence of F04 (item R1 below).

### Points asked

1. **Split zero-current premise.** Correct. ONZ (read as "exactly one") and GCV give $f(A)=qA/\hbar+f(0)$ under the stated locality, and NBO gives $f(0)=0$. The three witnesses each keep the other two: built-in gradient (NBO), double well (ONZ; $k=0$ is still a zero), $-\sigma A$ (GCV; $g\neq0$ assumed).
2. **Frequency.** The list is sufficient. TIM gives $\gamma$ linear in $t$ at constant $V$; CPH gives fundamental period $2\pi$ in $\gamma$. Both witnesses are valid. It is more than sufficient: see R2.
3. **Bound at every flux.** Correct with fixed uniform $\Delta>0$, $\mu>0$. The pair sum is exactly $\sum(S-\sqrt{S^2+\Delta^2})$ while the gap is open; the range, $y_0(\mu')\ge y_0(\mu)$, the sum over odd $m$ and $R>\hbar v_F/4\Delta$ are right. It compares winding $M$ with $M+1$. A statement about $F$ needs the nearest winding to minimise, which is stated as assumed.
4. **Pair range.** Correct, including "only if". The notes check only winding 1 at $f=1/2$. All four windings give $E_1=-4\sqrt{2+\Delta^2}$, $E_{0,2}=-2\sqrt{2+\Delta^2}-2\max(\sqrt2,\Delta)$, $E_3=-4\max(\sqrt2,\Delta)$. So $E_1$ is lowest at every $\Delta$, and no winding condenses for $|U|\le2\sqrt2\,t$.
5. **Short answer.** Right. See R5 for readability.

### First-round findings

| No. | Finding | State |
|---|---|---|
| 1 | gauge premise | resolved for the flux block; the same pattern remains in the frequency block (R2) |
| 2 | frequency list | resolved (CPH) |
| 3 | mismatch energy | resolved |
| 4 | one field | resolved (UNRESOLVED) |
| 5 | TIM model, $\mu$ per pair | resolved |
| 6 | condensate range | resolved |
| 7 | every flux | resolved |
| 8 | parity average | resolved |
| 9 | exits drop more | resolved as to CFL and slips; see R1 |
| 10 | key names | resolved; no new key collides with the ledger |
| 11–15 | wording | resolved |

### Remaining

**ERROR**

- **R1. Reversed junction (F04 §1; paper page 5).** "The current is zero at a phase step $\pi$, not $0$" is false. $J\propto\sin\gamma$ vanishes at both. So NBO as now worded ($0$ is a zero) holds. What differs is that the energy minimum (stable zero) is at $\pi$. Every junction also has two zeros per period, so ONZ, a premise on the bulk law, does not apply to junctions as written. "Drops NBO", and the "as well as A06" in the paper, do not follow. That A04 fails at finite inductance stands. Repair: say the junction's stable zero is at $\pi$, so it drops "no built-in offset" read for the energy minimum, or keep only the SGV description (antiperiodic $\Psi$, all couplings positive). The equation $\vartheta=\beta_L\sin\vartheta$ and the half-quantum limit are unaffected.

**GAP**

- **R2. Frequency block (case page; registry F05).** SGV and GCV are marked "assumed, not tested". The plan asks for a verdict. Both are REDUNDANT as listed: CPH states $2\pi$ periodicity, and TIM with the definition of $\gamma$ already contains $q$ and the covariant form. Mark them so, or drop them from the list.
- **R3. Source depth in the paper.** It states the depth for [1], [5], [7], [8] only. [2] was a title page, [6] and Barash in [4] search results, [3], Loder and [9] abstracts. "Three-junction cuprate rings show the effect [6]" and what Byers and Yang "related" rest on unread sources. Say so.

**WORDING**

- **R4.** ONZ and NBO should say "where $|\Psi|>0$". Where $\Psi=0$, $J=0$ for every phase gradient, so the cut-amplitude witness (NZR) would break ONZ as worded.
- **R5.** Short answer: say the loop goes **around the hole**. "No current fixes the change of the field's phase from the magnetic potential alone" is hard to read; suggest "where no current means that the phase changes exactly as the magnetic potential dictates".
- **R6.** Paper page 2 heading "Each premise has a witness" is followed by "A01 has no witness". Use "A02–A07 each have a witness".
- **R7.** Paper page 4: add that winding 1 is the lowest at $h/2e$ (point 4), since "the minimiser" is over all windings.
- **R8.** The FER witness must be electrons with Bose statistics, so that CMP is kept; "a boson of charge $-e$" should say that.

No claim on the case page or in the paper goes beyond the evidence apart from R1 and R3.
