# R232 / FR12 · Independent review

2026-12-24. Reviewed: working tree on base `3e6f570` (the run files are uncommitted). The targets were derived from [PLAN.md](PLAN.md) before the notes and the case page were opened. Checks: [review_independent.py](review_independent.py) passes. The author's `check.py` passes. `tools/check.py` was not run. No external source was opened.

**Summary.** The main negative answer stands: the contact laws of F03 conserve no additive function of the velocities. The Noether identities of F02, the converse theorem of F04 and the Galilean identical-pair exception are correct. Three parts of the premise ledger do not stand: space and time translation are not shown NEEDED in the presence of boosts, the separation countermodel does not break additive balance, and the joint count omits premises that the page itself lists as new.

## Errors

**E1. "Space translation NEEDED" and "time translation NEEDED" fail against the listed boosts.** The page lists rotations and boosts as imported premises. The only countermodels, $\Phi=\mathbf g\cdot\mathbf X$ and $\Phi=-hT$, break boosts. The bracket that F02 itself quotes settles this. With $B=t\,\partial_n+K(n\cdot x)\,\partial_t$:

$$[\partial_t,B]=\partial_n,\qquad[\partial_n,B]=K\,\partial_t .$$

For an event term with strict boost invariance, $\partial_T\Phi=0$ gives $\nabla_X\Phi=0$ at any $K$. For $K>0$, $\nabla_X\Phi=0$ gives $\partial_T\Phi=0$. So space translation is REDUNDANT given time translation and boosts of the whole action. For $K>0$ time translation is REDUNDANT given space translations and boosts. $\Phi=-hT$ is a valid countermodel only at $K=0$, or if boosts are not assumed. F05 "Each premise is needed" checks ACT+, HOM+, SEP, CLS only, so it does not keep "all the other listed premises". The two rows and the two rows "rotations, boosts REDUNDANT" cannot all hold for one premise list.

**E2. The separation countermodel conserves additive energy and momentum.** $L=\tfrac12m_1v_1^2+\tfrac12m_2v_2^2+\kappa v_1v_2-V$. Put $M_a=m_a+\kappa$. Then $P=M_1v_1+M_2v_2$, which is additive. Far from the range of $V$, $H=P^2/2(M_1+M_2)+\tfrac12\big(M_1M_2/(M_1+M_2)-\kappa\big)u^2$ with $u=v_1-v_2$. So $|u|$ is the same before and after, and $\sum\tfrac12M_av_a^2$ is conserved too. The model is an ordinary Galilean pair with masses $m_a+\kappa$. It breaks the formula only with coefficients $m_a$, which is the "fixed coefficients" row again. The text "the energy has a cross term at any distance" is true but does not show failure of an additive balance.

Repair: use three bodies, the same mixing on the pair (1,2), and a third body that scatters from body 1. The true $P$ and $H$ are conserved. $\sum M_av_a$ is conserved. $\sum\tfrac12M_av_a^2$ is not (exact rational witness, check 2). Then SEP is NEEDED.

**E3. Boosts are not redundant for the FR01 result, and "HOM+ in every frame" does not give $\Delta\sum B=0$.** The case page says "rotations, boosts: REDUNDANT once invariance is strict". F05 derives $\Delta\sum B=0$, which FR01 needs, from boosts. The premise table of F05 has no boost premise. A scalar action that is strictly translation invariant is so in every coordinate system, including the case $\Phi=0$, $\Delta\sum B\ne0$: the boosted action has terms $\gamma B_a(dt'+K u\cdot dx')$, which are still translation invariant. What fails is that the boosted action has the same free terms with no event term. State the premise: the action of the whole process, events included, is boost quasi-invariant with the same free terms in every frame (BOO extended to events). Redundancy holds only for "conservation in one frame".

**E4. The joint count.** The page says the count "falls from 24 to 23 at most, and stays 24 if the separation premise is listed on its own". The same page lists strict invariance of the action as a **new** premise. Listed on their own, strictness and SEP give 25. The figure 23 also reads ACT as "one action for the whole process" and HOM as "strict invariance of that action". The ledger texts say neither. Report: CON can be traded for stronger premises; no reduction is shown. If E1 is accepted, strictness with boosts may reduce the list again, but that needs a stated proof for events and interactions.

Also: during this review `reconstruction/premises.json` and its matrix were changed in the working tree to 11 cases and 62 premises. F05 counts the five-case matrix of base `3e6f570`. The count must be restated against the current file, where FR08 is now included.

## Gaps

**G1. F01: position-dependent momenta exist.** In one dimension, law N conserves a momentum for each body, as a smooth function of the present state. The relative motion $\ddot r=-kr-\lambda r^3$ is periodic with $r(t+T/2)=-r(t)$. Put $g=-\tfrac12\int_0^{T(E)/2}r(t+s)\,ds$. Then $\dot g=r$, so $v_1+kg$ is conserved. The same construction with $r^3$ gives one for $v_2$. Both are translation, boost-covariant and time independent. The relative energy is also conserved (the note says so). So the headline "can conserve no energy and no momentum" is true for law N only for functions of the velocities alone. State that class in the case answer and in RUN-001, or rest the answer on the contact laws, where positions drop out of the in/out states. Three dimensions: UNRESOLVED here.

A restriction to velocities is fair for in/out balance. It is not fair as a statement about energy, which normally contains a potential.

**G2. "Law N lacks a translation-invariant action" (RUN-001, F01) is not proven.** A strictly invariant $L(r,v_1,v_2)$ gives momentum $\sum\partial L/\partial v_a$, which may depend on $r$. Conserving no function of velocities alone does not exclude it. What is shown: law N follows from no action whose translation charges are functions of the velocities alone.

**G3. Locality, REDUNDANT for a finite delay.** The plan allows REDUNDANT only with a proof. F02 treats one two-body potential and momentum only. The energy statement is missing. For that model it does hold: with $f(t)=x_1(t)-x_2(t-\tau)$,
$$E=\sum\tfrac m2v_a^2+W(f(t))-\int_t^{t+\tau}W'(f(s))\,v_2(s-\tau)\,ds$$
is constant. Also needed: $W(+\infty)=W(-\infty)$ or an offset counted in $B$, and pairs that separate. A general finite-delay action is not treated. Verdict: UNRESOLVED, with a proven example.

**G4. Locality, NEEDED.** The delay countermodel is not boost invariant ($f$ shifts by $u\tau$). It breaks a listed premise. It shows only that $m(v_1+v_2)$ varies, not that no function of the present state is conserved.

**G5. Strictness, NEEDED.** The planar field breaks boosts and reflections; the uniform field breaks rotations (at $K=0$ it keeps Galilean boosts). The row says "without a further symmetry", which is right. But ISO and BOO are on the ledger. For a free body with $K>0$, $D\ge2$, E5 below shows that quasi-invariance already reduces to strict invariance up to a total derivative.

**G6. F04, "without an action it need not".** The example shows that conservation of $v_1+v_2$ does not imply translation invariance. It does not show that $Q$ comes from no symmetry of the equations. Say only the first.

## Finding on R220/F05 R1

**E5 (correction available). The open entry can be settled: space translations are REDUNDANT given time translation, for $K>0$, $D\ge2$, up to a total derivative.** The commutator in F02 is necessary but not sufficient, because it gives only quasi-invariance. The remaining step is this. Premises: $L(x,v)$ of class $C^3$, no explicit $t$, boost quasi-invariance in every direction.

1. The bracket gives $n\cdot\partial_xL=dM_n(x,t)/dt=\partial_tM_n+v\cdot\nabla M_n$.
2. The left side has no $t$. So $a=\partial_tM_n$ and $b=\nabla M_n$ are time independent. Closedness $\nabla a=\partial_tb=0$ makes $a$ constant.
3. Integrating, $L=L_0(v)+e\cdot x+\tfrac12F_{jk}x_jv_k+d\chi/dt$ with $e$, $F$ constant. Let $\Phi$ be the constant two-form of $e\cdot x\,dt+\tfrac12F_{jk}x_j\,dx_k$.
4. Under a boost, $L_0\,dt$ changes by $g(v)\,dt$. The other part changes by a form linear in $x$ with exterior derivative $\mathcal L_B\Phi$. The sum must be $d\Lambda(x,t)$. At $x=0$ this makes $g$ affine, so $g\,dt$ is closed. Hence $\mathcal L_B\Phi=0$.
5. $\delta t=K\,n\cdot x$, $\delta x=nt$ gives $\delta F_{jk}\propto K(e_jn_k-e_kn_j)$ and $\delta e_j\propto F_{jn}$. For all $n$ with $D\ge2$: $F=0$ and $e=0$.

So $L=L_0(v)+d\chi/dt$. In 1+1 a uniform field survives, and at $K=0$ the uniform field $e\cdot x$ survives (excluded by rotations). Check 5 confirms step 5. R220 should get a dated correction, not an edit.

## Wording

- W1. F04 corollary: $\Lambda=p\cdot\xi-Q=0$ identically. The invariance is strict; drop "up to a term $d\Lambda/dt$".
- W2. F04: $L=|v|^4$ is not regular at $v=0$. Restrict to $v\ne0$.
- W3. F03 and the case page: the identical-pair result is Galilean and for instantaneous forces $F_a(x,v)$. In the Lorentz contact law exchange keeps the centre velocity only; neither momentum nor energy is conserved. Say "Galilean boosts".
- W4. F03: "no momentum and no energy" means no additive function. A one-shot event map has non-additive invariants.
- W5. F02: for the planar field, "an extra symmetry that removes $\Lambda$" means a symmetry that forces $b=0$. The field is not Galilean or reflection invariant. Say so.
- W6. Case page "only if ACT means one action": this is a necessary condition that is not proven (the identical pair gets momentum without any action). Say "follows if". List HOM+, SEP and CLS with it.
- W7. F04: add one line that two characteristics giving the same $Q$ coincide for regular $L$; this closes the "no point symmetry" step.

## Attacks that failed

- Contact laws: covariant, deterministic, bodies separate, subluminal. The Pexider-type argument is complete (check of $f_1'=\tfrac34f_2'$, then $f_2''=0$). They are legitimate in/out laws. They are defined only at collisions and are not reversible, as the note says.
- Law N velocity-function proof: correct, including boosts and time reversal.
- F02 identities, signs of $\Lambda$, finite order: correct. Delay solution and history charge: correct.
- F03 exception: inversion is listed, and it is needed (a force $c\,r\times u$ is rotation and exchange compatible). Pair friction and the three-body example are correct.
- F04 theorem: correct under $W$ invertible, $L\in C^3$, $Q\in C^2$. Runge–Lenz and the two oscillator actions: correct.
- F05 end-point variation signs: correct.

## Ledger cases

| case | verdict |
|---|---|
| FR01 | CON follows under ACT+, HOM+, SEP, CLS **and** boost invariance of the whole action (E3). The contact law shows that free actions per body are not enough. Upheld with that addition. |
| FR04 | Upheld for the event realized as a coupling in one translation-invariant field action with asymptotically free waves: $\sum\Delta J_ik_i=0$ is (B) with $\Delta J_i=m_i\lambda_i$. CONDITIONAL; particle events stay outside. |
| FR07 | Upheld for the $m_a/m_p$ row only: a pair force $-\nabla V$ with kinetic coefficients $m_i$. Re-weighted masses $m_im_a/m_p$ confirmed. The free-fall result does not use CON. |
| FR08 | Upheld for static pair sources, as FR07. FR08 is not in the five-case count. |

## Verdict per premise (case page table)

| premise | author | review |
|---|---|---|
| one action covering events | NEEDED | **Upheld** (contact law). |
| space translation of the action | NEEDED | **Not upheld.** REDUNDANT given time translation and boosts (E1). NEEDED only if boosts and rotations are not assumed. |
| time translation of the action | NEEDED | **Upheld at $K=0$ only.** For $K>0$ REDUNDANT given space translations and boosts (E1). |
| strict invariance | NEEDED without a further symmetry | **Upheld as worded**; not needed once ISO and BOO apply to a free body with $K>0$, $D\ge2$ (G5, E5). |
| free and unmixed in/out states | NEEDED | **Verdict correct, countermodel wrong** (E2). Independent of free motion: in the mixing model the bodies move uniformly. Use the three-body repair. |
| complete system | NEEDED | **Upheld.** |
| locality in time | NEEDED / REDUNDANT / UNRESOLVED | **UNRESOLVED** (G3, G4); one example proven for momentum, and for energy by G3. |
| first-order action | REDUNDANT | **Upheld** for conservation. |
| rotations, boosts | REDUNDANT once strict | **Upheld for conservation in one frame. Not for FR01** (E3). |

Outcomes: F01 COUNTEREXAMPLE, for functions of velocities only. F02 PROVEN. F03 COUNTEREXAMPLE with the Galilean exception PROVEN. F04 PROVEN. F05 CONDITIONAL, to be corrected for E1–E4 before publication.

## Second round

2026-12-24. Reviewed the corrected notes, case page, RUN-001, F01.py, F02.py, F05.py, P121 (source, registry, final equations, two rendered pages). `check.py` passes and now also runs the review controls. No external source was opened. `tools/check.py` was not run. The first round above is unchanged.

### 1. The qualification of E1 and E3: correct

My first round took "strict boost invariance" of $\Phi$ and ignored the offsets in the free terms. The quantity that boosts see is $\Psi=\Phi-\Delta B\,T$. So $\Phi=\Delta B\,T$ passes boosts and space translations with $\Delta B\ne0$. The author's boxed condition is correct.

Is "time-independent event term" natural? It does **not** follow from time translation of the whole action. $\Psi=$ const is time translation invariant for any $\Delta B$. Given boosts, space translation and $K>0$, the statement $\partial_T\Phi=0$ is equivalent to $\Delta B=0$. In that case it restates the conclusion. It is a derivation only when the offsets $B_a$ are fixed independently of this event, or when $\partial_T\Phi=0$ is taken as the premise from the start (then space translation and $\Delta B=0$ both follow). Otherwise $\Delta B$ is a choice of how the action is split, as F05 says.

What does not depend on the split: $\Delta\sum(E+B)=\Delta\sum A\gamma=0$ and $\Delta\sum\mathbf p=0$. So $Q=-\Delta\sum m/K$, the FR01 release law, follows from boosts and one of the translations alone. The case page should say that the "NEEDED" row for $\Delta\sum B=0$ is relative to a time-independent event term, and that the release law does not use it.

### 2. Three-body witness: correct, two hypotheses to state

$d_2=-\kappa/(m_1m_2-\kappa^2)\ne0$, $J=-2(v_1-v_3)/(e^Td)$ does not contain $v_2$, and the increments force each $f_a$ to be affine. The affine invariants are then $c\propto(m_1+\kappa,m_2+\kappa,m_3)$ only. So no additive energy exists. In $D\ge2$ a single collision is a complete in/out process for generic positions of the untouched body.

- **GAP S1.** The step "increment independent of $v_2$, so $f_2$ is linear" needs $f_a$ continuous (or measurable). Without it there are non-linear additive solutions of the Cauchy equation. State continuity in F05 and P121. "Linear" should read "affine".
- **W.** State that $W$ is positive definite ($m_1m_2>\kappa^2$).

### 3. The E5 theorem in F02: complete and correct

I checked the five steps. $\Lambda_n=\Lambda_n(x,t)$ for a point symmetry; the gauge of the commutator is $\partial_t\Lambda_n$; closedness gives constant $a$; integration gives $L_0+e\cdot x+\tfrac12F_{jk}x_jv_k+d\chi/dt$ (the sign of $F$ is a convention); at $t=0$, $x=0$ the Lie derivative vanishes, so $g$ is affine; the invariance of $\Phi$ under all boosts gives $F=0$, then $e=0$ for $D\ge2$. The hypotheses (one body, $C^3$, no explicit $t$, one $K>0$, all directions) are all used or harmless. The open entry of R220/F05 R1 is settled. R220 still needs its own dated correction, by the coordinator.

The 1D momenta in F01 and the finite-delay identities in F02 are also correct.

### 4. P121

The main counterexample is correct: both contact laws, the functional equation and both derivative steps. The registry and the final equations agree with the notes.

- **ERROR S2 (one line).** The abstract says: "For contact events, boosts of that action make one translation invariance imply the other." At $K=0$, which the paper includes, space translation does not imply time translation ($\Phi=-hT$). Write: "time translation implies space translation; for $K>0$ the converse holds too, up to the split of $B$". The same "$K>0$" is missing before "$\nabla\Phi=0$ forces $\partial_T\Phi=\Delta B$; the whole action is then time invariant and $\Delta\sum(E+B)=0$" (F05 page; the F05 note has it in its heading).
- **GAP S3.** The paper's theorem on space translation does not say "one body". The note and the registry do. Add it.
- **W.** The definitions allow $K\ge0$, but $L=-A\sqrt{1-Kv^2}+B$ with $E=A\gamma-B$, $\mathbf p=AK\gamma\mathbf v$ is the $K>0$ body. At $K=0$ use $\tfrac12mv^2+B$.
- **W.** $c_0$ (a fixed speed) and $c=1$ in the Lorentz law are not stated.
- **W.** "No additive invariant" means none except constants. Add that every pair of velocities lies on a line, so the line argument covers all of velocity space.
- **W.** In the verdict table "(contact events, one body)" reads as one condition. The evidence is two: contact events (F05), and one free body (F02).
- **W.** "The converse ..., the flow-box theorem and ... non-reciprocal forces are known; see Ivlev et al. [1]" attaches [1] to all three. It supports the last only.
- **W.** The case page (effect on other cases) says "time translation". Write "a time-independent event term". By item 1 the weaker reading does not give $\Delta\sum B=0$. Define "time translation of the whole action" in F05 ($\Phi-\Delta B\,T$ constant).

### First-round findings

| ID | status |
|---|---|
| E1 | Resolved, with a correct qualification. Residue: S2. |
| E2 | Resolved; stronger witness. Residue: S1. |
| E3 | Resolved, with a correct qualification. Wording: item 1. |
| E4 | Resolved. No count is claimed. |
| E5 | Resolved. Theorem proven. Residue: S3 in the paper. |
| G1, G2 | Resolved. |
| G3, G4 | Resolved: UNRESOLVED, one proven example. |
| G5, G6 | Resolved. |
| W1–W3, W5–W7 | Resolved. |
| W4 | Resolved in notes and case page; see the paper item above. |

### Remaining, and the review remarks

ERROR: S2. GAP: S1, S3. The rest is wording. None changes an outcome: F01 COUNTEREXAMPLE, F02 PROVEN, F03 COUNTEREXAMPLE with a proven Galilean exception, F04 PROVEN, F05 CONDITIONAL.

I found no "not independently reviewed" remark for R232 in its notes, FR12 or P121. The new material (boost section, extended witness, E5 theorem, 1D momenta) is now reviewed, so any such remark about R232 can go once S1–S3 are fixed. This is an internal review by a separate worker, not external review. The pending-review remarks in FR13, FR14 and SYNTHESIS belong to other runs and are not covered here.
