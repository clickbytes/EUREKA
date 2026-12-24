# R220 · Independent review

Reviewer derived F01–F05 from [PLAN.md](PLAN.md) before opening the author's notes. Exact checks: `.venv/bin/python experiments/R220/review_independent.py` (passes). The author's `check.py` also passes. STO rows E3, E6, E6c, P1–P3, ARC-026 and the cited P001, P086 and P095 registry entries were spot-checked. External papers were not opened. `tools/check.py` was not replayed.

## Result

The central formulas are correct: the F01 class, $m=KA$, $E_0=m/K-B$, $\Delta\sum B=0$, $M=KH_0$ and the Galilean balance. No forbidden input was found. Two statements are wrong (E1, E2). Several verdicts need narrower wording or a repaired countermodel.

## Findings

### ERROR

**E1. F05 W1, second countermodel.** The note says an agent that exchanges nothing in the first frame "is not a body of F01 type". This is false. The boost acts on $H=E+B$, not on $E$. A F01 body with $E_0=0$ (that is, $B=m/K$) at rest has $E=p=0$ and $H\neq0$. Witness, $K=1$: incoming bodies $(m,B)=(3,0)$ and $(1,1)$ at rest; outgoing two bodies $(1,\tfrac12)$ with $\gamma=2$ and opposite velocities. $E$ and $p$ balance in every frame and $\sum B$ is conserved. An observer who omits the second incoming body sees balanced $E,p$ in one frame and $\Delta\sum B\ne0$. So the countermodel works, but for the opposite reason: the agent is an ordinary, invisible F01 body. A simpler witness with $B=0$ everywhere: a body with $m=3$ at rest gives two listed bodies $m=1$, $\gamma=5/4$, and an unseen body $m=\tfrac12$ at rest. Then $Q_{\rm listed}=\tfrac12$ and $-\Delta m_{\rm listed}=1$.

**E2. F03, limit section.** The heading says "at fixed m". The text then derives $\Delta\sum m=K\,\Delta\sum U\to0$, so masses depend on K. With species masses literally independent of K, finite $U_i$ and $\Delta\sum B=0$ give $\Delta\sum U=\Delta\sum m/K$. A finite limit then forces $\Delta\sum m=0$ and $Q=0$. The correct statement: one body has a limit at fixed m; a reaction family with $Q\ne0$ needs $m_i(K)=m_i^{(0)}+O(K)$, with $m_i(K)=K(U_i+B_i)$, $b^TS=0$. The final Galilean balance is unaffected.

### GAP

**G1. F05 W1, first countermodel.** The radiation subsystem has no action $L(v)$. It does not satisfy the first-order, quasi-invariance premises, so it is not a countermodel "keeping the others". The table row also merges two premises. "Point body" is not needed for $M=KH_0$: F04 proves it for any complete system with jointly transforming totals. "Complete" is needed (E1 witness, or the open stress). Split the row.

**G2. F05 W3, boosts.** C1 includes a free $B$. The log-cosh body with $K$ any positive constant and $B=m/K-E_0$ satisfies $E_0=m/K-B$. Also $E_0=amc^2$ uses a $c$ that no premise supplies once boosts are dropped. One body therefore does not break C1. A reaction does: in the single frame take species $U=am$ (units $c=1$), a parent $(a,m)=(2,3)$ at rest and two products $(1,1)$. Then $Q=6-2=4$ while $-\Delta m=1$. Also state that without boosts the premise "conservation in every frame" cannot be kept as written. The countermodel drops it, or must restrict it to one frame.

**G3. Photons and fields are outside F02.** Massless bodies are not of the form $L(v)$ (F01 says so). F02 therefore does not cover a reaction that emits light. The case page's separating experiment (neutron capture, gamma emission) needs a further premise: radiation energy and momentum transform together, with its own offset counted in $b^TS=0$. F04 "Emission" states this premise. The case page does not list it under coupling assumptions. Also $Q$ in F02 means change of kinetic energy of F01 bodies only.

**G4. F05 W2, what it breaks.** The solution is correct (verified below). It does not break inertia $=K\times$ rest energy. The action is strictly invariant, so $(H,P)$ is a four-vector along the worldline and the boosted circle has inertial mass $KH_0$ exactly. It breaks only $H_0=A$, that is, "one state, one scale A". With $m=KA$ the statement $E_0\ne m/K$ compares the energy of the circular state with the inertia of the straight state. Note also that $m=\partial p/\partial v$ of F02 is undefined here. The note does say $M=KH_0$ survives; the case page does not.

**G5. F05 R1, translations.** The proof uses conservation of the canonical $p,E$ of the chosen $L$ in free motion. That is the content of translation invariance, so the premise is moved, not removed. It also depends on the gauge: $L+dF/dt$ has $x$ dependence and a non-conserved canonical $p$. A stronger statement is available for $K>0$ and $d\ge2$. Keep strict space translations, $L(t,v)$, and boost quasi-invariance. The boost defect is $-K(n\cdot x)\,\partial_tL-n\cdot[\ldots]$. It must be a total derivative for all $n$. Affinity gives $\partial_tL=p(t)+q(t)\cdot v$; closedness gives $\dot q=0$ and $n_iq_j=n_jq_i$, so $q=0$. The time dependence is a total derivative. So time translation then follows without using conservation. In $1+1$ dimensions this fails (uniform force is boost quasi-invariant).

### WORDING

**W1. W2 continuum and ℓ.** The circle is one member of a family. For $K=1$: $\ell^2\alpha^2=S^2/(2+3S^2)$ with $S=\gamma u$, $r=S\sqrt{2+3S^2}\,\ell$, and
$$H_0(u)=\frac{2A\sqrt{1-u^2}}{2+u^2}\in(0,A].$$
$u=\tfrac12$ gives $4A/(3\sqrt3)$. $H_0$ does not depend on ℓ. So "a second scale ℓ now matters" should read: rest energy depends on a continuous internal state $u$; ℓ sets the radius. These are $P=0$ states with a moving body, not a body at rest.

**W2. "$E_0=mc^2$ up to a conserved charge".** Suggested text: $E_{0i}=m_i/K-B_i$, where the constants $B_i$ (J per body of species $i$) obey $\sum_{\rm out}B=\sum_{\rm in}B$ in every reaction. "Charge" means only this linear balance, not a known physical charge. Say that $B=0$ is forced when the reaction network has no conserved count. The two-sentence answer should say "not forced by these premises" and that the inertia of a complete system is $K(E_0+B)$, not $KE_0$.

**W3. Rotations.** The verdict is correct. Two boosts generate a rotation at $K\ne0$ (Thomas), so quasi-invariance under boosts in all directions already contains rotation quasi-invariance, up to $C\cdot dx$. "Boosts in all directions with one K and unchanged transverse coordinates" already contains kinematic isotropy. ARC-026 is $1+1$ dimensional and supplies only the collinear family. Tag the three-dimensional family as imported or new, not only STO. Boosts along two axes only would not suffice.

**W4. K row.** "K>0 NEEDED" is shown against $K=0$. $K<0$ is not examined here. Say so.

**W5. F04.** "$M\ne\sum m_i$ unless the internal energy vanishes" should read "unless $\sum T_i+U_{\rm int}=0$".

**W6. F05 anisotropic witness.** It also sets $K=0$. It shows rotations are needed only at $K=0$, as the table says; "violates only P4" omits the $K>0$ row.

**W7. Case page, STO.** "STO's convention is B = 0" is an inference from the choice of action. STO does not state it.

## Points attacked and found sound

- **Boosts alone give isotropy (F01).** Infinitesimal boosts in all directions give $\nabla L-Kv(v\cdot\nabla L-L)=c+Mv$. The $w\varphi$ substitution, the curl identity and $M=\mu I$ for $n\ge2$ are complete. Mixed directions need no extra condition because the class found is invariant, up to $C\cdot dx$, under every finite boost and rotation. A group argument agrees: affine boost defects of the Lorentz algebra are removable by an affine term (standard cohomology lemma, source not opened).
- **W2 solution.** An independent covariant first integral, $P=A(1-3\ell^2\alpha^2)u+2A\ell^2\,du_{\rm acc}/d\tau$ with $u$ the four-velocity, gives $P=0$ and $H=4A/(3\sqrt3)$ at $u=\tfrac12$. No momentum hides in a boundary term: translation Noether charges are the Ostrogradsky $P$ and $H$, and the boundary term in $dt$ form changes neither.
- **$\Delta\sum B=0$ (F02).** One frame with $u\ne0$ suffices. $A>0$ is not used. Assumptions used, all stated or added by G3: every participant is a F01 body with one common $K$; $B_i$ is fixed per species and the same in all frames; participants are asymptotically free; the list is complete.
- **F03 witness and F04 composite.** Correct under their premises.

## Verdict per case-page row

| Premise | Author | Reviewer |
|---|---|---|
| Free point body, complete reactions | NEEDED | "Complete" NEEDED (repair per E1). "Point" not needed for $M=KH_0$; split (G1). |
| First-order L(v) | NEEDED for one scale | Confirmed for one scale per body. Not needed for $M=KH_0$ (G4). |
| Translations | REDUNDANT | Holds as stated but close to circular. Better proof in G5. |
| Rotations | REDUNDANT $K>0$, NEEDED $K=0$ | Confirmed (W3). |
| Boosts with one K | NEEDED | Verdict holds; evidence must be replaced (G2). |
| K > 0 | NEEDED | Confirmed against $K=0$ (W4). |
| Quasi-invariance | Leaves B free | Confirmed. |
| Conservation in every frame | NEEDED | Confirmed; W4 arithmetic is correct. |
| Mass shell, norm | Not used | Confirmed. |

Outcome: CONDITIONAL. Fix E1, E2 and G1–G4 before evidence is appended.
