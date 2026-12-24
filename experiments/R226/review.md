# R226 / FR06 · Independent review

2026-12-24. Internal review by a separate worker. Not peer review. The five targets were derived from [PLAN.md](PLAN.md) before the author's notes were opened. Checks: [review_independent.py](review_independent.py). Replay of `experiments/R226/check.py` passed (author scripts).

## Summary

The main theorem of [F03](F03.md) is correct as far as I could attack it. The weak points are elsewhere: the meaning of "charge invariance" in the Coulomb countermodel, an unnecessarily rough homogeneity countermodel, and the premise lists on the case page.

## (a) The theorem in F03

Exactly what is proved. Take one real vector field in 3+1 dimensions. The Lagrangian does not depend on $x$. It is invariant under proper orthochronous Lorentz maps with one $K>0$. It is analytic at zero in $A$ and finitely many derivatives (so it is local). The action is invariant under dilations with fixed constants. The coefficient of $F^2$ in the basis $\{F^2,(\partial\cdot A)^2\}$ is not zero. The canonical energy on the constraint surface is bounded below. Then $\mathcal L=-\frac\alpha4F^2$ with $\alpha>0$, up to total derivatives. This is classical. Conformal invariance and $T=0$ are not used. They come out.

Attacks tried.

- Term list. Mass dimension four allows $\partial A\partial A$, $A^2\,\partial\cdot A$, $A^\mu A^\nu\partial_\mu A_\nu$, $(A^2)^2$, and $\epsilon$ terms. $A^\mu A^\nu\partial_\mu A_\nu$ reduces to $A^2\,\partial\cdot A$. $\epsilon AA\partial A$ vanishes. $\epsilon\,\partial A\partial A$ is a divergence. $\Box\,\partial\cdot A$ is a divergence. The list is complete.
- $(A^2)^2$, both signs. It fails bounded energy also on the constraint surface. For $\lambda<0$ in the author's sign there is a second witness with oscillating $\phi$, besides the uniform $\mathbf a$ used in F03.
- $A^2\,\partial\cdot A$ with $\beta=0$. It contains a velocity term, correctly moved to $2\kappa\phi\,\mathbf a\cdot(\mathbf E+\nabla\phi)$. A one-dimensional wave gives zero average for this term, so a non-planar field is needed. The author's radial Gaussian supplies it.
- Ghost with $\beta\ne0$. The quartic and cubic terms do not rescue it. Fixed amplitude and short wavelength make the two-derivative term dominate.
- Field redefinitions. A local, scale-free, analytic redefinition of one vector is $A\to cA$. Higher powers need a dimensional constant.

No counterexample found.

## (b) F01

Correct under W. Without W the member $\alpha=0$, $\beta<0$, $\gamma<0$ is bounded, as the author says. All statements of "bounded energy forces $\beta=0$" that I found carry the $F^2$ condition.

## (c) Scalar QED with $\Phi=v$

Valid. It is gauge and Lorentz invariant, scale free as an action, has a Weyl-invariant completion and nonnegative energy, and $\Phi=v$, $A=0$ solves it. It breaks V only. The vacuum breaks dilations spontaneously. On $v=0$ the linear photon is massless with the scalar present. So V is needed because no premise selects the vacuum.

## (d) ModMax

Cones confirmed: on a magnetic background, $n_\parallel=e^\gamma$, $n_\perp=1$ across the field. $\gamma\to0$ gives Maxwell's cone continuously. For fixed $\gamma\ne0$ the splitting does not vanish as $B\to0$. The estimate $\gamma\lesssim4.6\times10^{-22}$ follows from the quoted PVLAS numbers as central value plus two standard errors. It is one-sided because $\gamma\ge0$. Published statements exist: $\gamma\le3\times10^{-22}$ citing Ejlli et al. ([arXiv:2406.19086](https://arxiv.org/pdf/2406.19086), PDF text searched at the PVLAS passage). A second figure, $1.18\times10^{-22}$, appeared in a search result for arXiv:2608.00758 (not opened). Neither was checked for its statistics. Stray static fields along the beam also split light in ModMax, whatever their strength. The estimate counts only the magnet field.

## (e) Homogeneity

The discontinuous $f$ is logically admissible only because no premise asks for continuity in $x$. It is avoidable. In fact a smooth $f(x)$ that is Lorentz and dilation invariant about one point is constant, so this form of countermodel dies with continuity. A polynomial one exists:
$$\mathcal L=-\tfrac14F^2+c\,(x\cdot x)^2(\mathbf E\cdot\mathbf B)^2,\qquad c>0\ \text{dimensionless}.$$
It is gauge and Lorentz invariant about the origin, scale free with fixed $c$, analytic everywhere, has an $F^2$ term, and has energy density $\frac12(E^2+B^2)+c(x\cdot x)^2(\mathbf E\cdot\mathbf B)^2\ge0$ (not conserved). It is not Maxwell. So H is NEEDED, with a smooth witness.

## (f) Coulomb route

The algebra is right: a resting source gives $q\mathbf E(1-\kappa^2/\gamma)$. The problem is "charge is invariant". The scalar's source is $\kappa q/\gamma$ per source particle, not $\kappa q$. In the usual Coulomb-plus-covariance derivation, charge invariance means: the flux of the force on unit test charges at rest does not depend on how the source charges move. For a source in uniform motion that flux is
$$Q_{\rm eff}(v)=Q\Big[1-\kappa^2\,\sqrt{1-v^2}\,\frac{\operatorname{artanh}v}{v}\Big]=Q\Big[1-\kappa^2+\frac{\kappa^2v^2}6+\dots\Big].$$
So it depends on speed. A neutral atom with fast electrons would push a resting charge. The countermodel satisfies invariance of the constant $q$ and of $\int J^0d^3x$. It violates operational charge invariance. With the operational premise, M1 is not shown to be needed. A possible proof: flux invariance plus covariance gives $\partial_\mu F^{\mu\nu}=J^\nu$ if the force has the form $qF^{\mu}{}_\nu U^\nu$; that form would then be the remaining premise. Not proved here.

The polarisable probe (M3) keeps the field equation linear, but its force is quadratic in the source charges. Forces from two sources do not add. It breaks "superposition" if that means superposition of forces. A linear witness for M3 is a probe with a magnetic moment (needs a spin variable); not worked out here.

W in the closure follows from the long-range force only after the $\alpha=0$ member is excluded: with a conserved source it gives contact forces only. One sentence would close this.

## (g) Charge conservation

Correct as stated. With $\gamma=0$ it is a consistency condition that the field equation puts on any source. It rests on the coupling $A\cdot J$, which is a premise outside theorem 2. With $\gamma\ne0$ it is an independent property of matter.

## (h) Against FR02 and P110

Consistent. Both say that no premise there gives $K>0$ and that light on the cone is a further premise passed to FR06. The case page says "for $K>0$" but its premise table has no row for $K>0$, which FR02 marks NEEDED (new). [sources.md](sources.md) still says FR02 was being corrected at read time.

## Findings

| # | Class | Finding | Suggested change |
|---|---|---|---|
| 1 | ERROR | F05 and FR06 state that Coulomb, superposition, charge invariance and covariance do not give Maxwell. The witness satisfies only coupling-constant invariance. Gauss-flux invariance fails (formula above). | Say "invariant coupling constant" everywhere, state that the witness violates flux invariance, and mark the operational version UNRESOLVED. Mark M1 NEEDED only for the weak reading. |
| 2 | GAP | M3 witness does not superpose forces. | Define "superposition" in C as linearity of fields in sources, or use a linear witness. |
| 3 | GAP | FR06 base set and two-sentence answer omit $K>0$ and locality, both used. Locality appears only as "UNRESOLVED / none" although theorem 2 assumes it. | Add both to the premise list; add a $K>0$ row (FR02). |
| 4 | GAP | Homogeneity witness is discontinuous; readers may reject it. | Use the polynomial witness above, or add it. |
| 5 | WORDING | W is "the quadratic part contains $F^2$". ModMax has no quadratic part, so it does not literally keep W in the analyticity row. Also name the basis in which $\alpha$ is read. | "Keeps every premise that is defined without analyticity." |
| 6 | WORDING | "This is not a published bound" for $\gamma$: published ModMax bounds exist. | Cite one and keep the own estimate labeled. |
| 7 | WORDING | $T=0$ row: "gauge symmetry and a quadratic action" also needs two derivatives. | Add "two-derivative". |
| 8 | WORDING | F01 countermodel "Q, quadratic: Born–Infeld keeps the others": BI also has more than two derivatives in total, which Q forbids. | Say which half of Q it breaks. |
| 9 | WORDING | F03.py "lambda>0 scaling" asserts $\lim(e^2-3/4)<0$; F05.py "gamma scale" checks a constant. Neither can fail because of the physics. | Remove or tie to the expressions. RUN-001 already says the unboundedness proofs are written. |
| 10 | WORDING | sources.md FR02 status is stale; case page says review pending. | Update. |

## Verdict per premise (case page table)

| Premise | Author | Review |
|---|---|---|
| Gauge symmetry | REDUNDANT | Agree (given the full base set, locality and $K>0$ included) |
| Linearity, two-derivative bound | REDUNDANT | Agree |
| Scale freedom | NEEDED | Agree (Proca, Born–Infeld) |
| Analyticity at zero field | NEEDED | Agree (ModMax); finding 5 |
| Light is the only field | NEEDED | Agree |
| One cone for light and matter | NEEDED | Agree |
| Bounded energy | NEEDED | Agree |
| $F^2$ term | NEEDED | Agree (witness is trivial: no propagating mode) |
| Homogeneity | NEEDED | Agree; better witness available |
| 3+1 | UNRESOLVED | Agree |
| Locality | UNRESOLVED | Agree that necessity is open; it is a premise of theorem 2 |
| $T=0$ | REDUNDANT / equivalent | Agree with finding 7 |
| Conserved current | REDUNDANT / premise for Proca | Agree |
| One potential | NEEDED | Agree |
| Single mediator, minimal coupling | NEEDED | Single mediator: only for the weak charge-invariance reading (finding 1). Minimal coupling: needed, finding 2 |
| $K>0$ | (missing) | NEEDED, from FR02 |

Outcome: theorem 2 PROVEN. F04 CONDITIONAL, agreed. F05 Coulomb counterexample CONDITIONAL on the reading of charge invariance.

## Second round · 2026-12-24

Scope: the corrected run, the two flux-reading witnesses, the $V(A^2)$ witness and [P115](../../papers/P115/paper.tex). The first round above is unchanged. New checks are in [review_independent.py](review_independent.py), items 8 and 9.

### First-round findings

All ten are addressed. Finding 1 was answered more strongly than I proposed. I accept that, see below.

### 1. The flux-reading witnesses

Both satisfy the listed premises. Coulomb, superposition, charge invariance (ii) and proper covariance hold.

- Witness 1, $q(\mathbf E'+g\mathbf B')$. Covariant under proper maps. $\oint\mathbf B\cdot d\mathbf S=0$, so the flux is unchanged. It breaks parity, for $q$ and $g$ parity even. It is not a duality rotation of Maxwell with magnetic charge: the sources carry the charge vector $(q,0)$ and the force carries $(q,gq)$. These are not parallel.
- Witness 2. With $h^\mu{}_\nu=\delta^\mu_\nu+U^\mu U_\nu$ the extra four-force is $q\ell^2[h^\mu{}_\nu J^\nu+(U^\alpha\partial_\alpha F^\mu{}_\nu)U^\nu]$. It is orthogonal to $U$ and reduces to $q\ell^2(\mathbf J+\partial_t\mathbf E)$ at rest. The derivative must not act on $U$. Otherwise a term $F^\mu{}_\nu a^\nu$ appears and $f\cdot U\ne0$. It keeps parity. A curl has no flux, also while sources cross the surface.
- Equal and opposite forces are not among the premises. Both witnesses lack them. Example for witness 1: $q$ rests, $Q$ passes at distance $d$ with speed $u$. The total force has a component $-gu(\gamma+1)\,qQ/4\pi d^2$ normal to the plane of motion. Maxwell's forces have none.

So the claim stands for the premises as listed. Its reach is narrow. If one asks that field sources and matter forces come from one action, or that total momentum is conserved, these witnesses are excluded and "minimal coupling: NEEDED" is open again. P115 says the forces come from no action. FR06 does not.

### 2. The $V(A^2)$ witness

Confirmed. It breaks only the quadratic half of Q. The quadratic part has $\alpha=1$ and $\gamma=4M^2>0$. $V$ is analytic at zero and has no derivatives. The constraint is $\nabla\cdot\boldsymbol\pi=2\phi V'(\mathbf a^2-\phi^2)$. Its right side rises strictly in $\phi$ without bound, so it has one solution. On it the energy density is $\boldsymbol\pi^2/2+\mathbf B^2/2+(V-XV')+V'(\mathbf a^2+\phi^2)$. $V$ is concave with $V(0)=0$, so $V-XV'\ge0$. $V'$ lies between $M^2$ and $3M^2$. Energy is nonnegative.

### 3. P115

The premise list P1–P8, the term list and the exclusion arguments match F03 and are correct. $\beta$, $\alpha$, $\lambda$ and $\kappa$ are excluded in a valid order. The Riva–Cardy statement (not reflection positive, Hamiltonian not positive) is in the source text; I searched it.

| # | Class | Finding | Suggested change |
|---|---|---|---|
| 11 | ERROR | The abstract lists the premises without homogeneity (P1). As stated the claim is false; the paper's own P1 witness contradicts it. | Add "homogeneity". Lorentz invariance is also only implied by "one cone". |
| 12 | GAP | "$K<0$ fails P8" is not shown. F01 says $K<0$ has no time direction and is not classified. | Say that $-\frac14F^2$ has indefinite energy there, or drop it. The $K=0$ witness suffices. |
| 13 | GAP | FR06 gives "minimal coupling: NEEDED" without saying that the witness has no action and no momentum balance. | Add that condition to the row. |
| 14 | WORDING | P115 table: "W is read on its $\cosh g\,S$ term". W is not defined in the paper. | "P7". |
| 15 | WORDING | "STO supplies none of P3, P5–P8". It also supplies no P1, P4 or $K>0$ (P110). | Extend the list. |
| 16 | WORDING | Step 2: "dominates at short wavelength" needs fixed amplitude of $\mathbf a$. | Add it. |
| 17 | WORDING | Witness 2: "$(U\cdot\partial)$ of $F^\mu{}_\nu U^\nu$" (F05) can be read as differentiating $U$. | Write the bracketed form above. |
| 18 | WORDING | FR06 §4: ModMax "birefringent on any background". Not for $\mathbf k\parallel\mathbf B$, and linearization fails at $S=P=0$. | "on generic backgrounds". |
| 19 | WORDING | final-equations table: the member $\beta<0$, $\gamma<0$ drops the $F^2$ term and also scale freedom. | List both, or use $\gamma=0$. |
| 20 | WORDING | F05 closure: "gives $A=J/\gamma$" assumes $\gamma\ne0$ and no free $\chi$ wave. | "the source produces only contact forces". |
| 21 | WORDING | $\kappa$ is the cubic coefficient and the scalar charge ratio. | Rename one. |
| 22 | WORDING | P115, RUN-001 and verification still say the new witnesses are unreviewed. | Update after this round. |

No remaining ERROR in F01–F05. New verdicts: flux-reading "C does not give Maxwell" — confirmed for the listed premises. $V(A^2)$ — confirmed. Single mediator under the flux reading — UNRESOLVED, agreed.
