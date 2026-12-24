# R249 · FR23 · independent review

2026-12-24. Internal review by a separate worker, not peer review. Own checks: [review_independent.py](review_independent.py). Replay `.venv/bin/python experiments/R249/review_independent.py`. The author's `check.py` passes.

## 1. Derivation made from the plan

- **Conservation.** If light's equation is $\alpha\,\partial_\mu H^{\mu\nu}=-J^\nu$ with $H$ antisymmetric, then $\partial\cdot J=0$. With a mass term $-\gamma A^\nu$ on the left, $\partial\cdot J=\gamma\,\partial\cdot A$ and nothing forces zero. A phase symmetry conserves its Noether current. That current is the source of light only if $A$ enters through $\partial-igqA$. FR06's $F^2$ premise is, in [R226/F01](../R226/F01.md), "$\alpha\ne0$, so transverse waves are possible". It does not exclude a third wave, so Proca and the $\beta$ action keep it.
- **Compactness.** $\theta\mapsto(e^{iq_a\theta})$ has compact image iff the ratios are rational (finitely many $q_a$). Charges $1,\sqrt2$ with a Maxwell field are consistent.
- **Pole.** A wave on two patches gives $qg=2\pi\hbar n$. For dyons only $q_1g_2-q_2g_1$ is fixed. A pole with no electric charge ($q_2=0$) still gives $q_1g\in2\pi\hbar\mathbb Z$.
- **Anomalies.** Without $\nu^c$ and mass terms the four conditions give $\{u,d\}=\{-4q,2q\}$, $l=-3q$, $e=6q$, or $q=l=e=0$, $u=-d$. Without the gravitational one $e$ is irrational in general. With $\nu^c$ and no mass terms $e=4q+u$, $n=2q-u$ solves all four for any $u$. With $\nu^c$ and the mass terms $q/h$ is free. A Majorana mass removes this.
- **Experiments.** Neutrality of matter tests particular charge sums. Electron stability tests one channel. A pole search tests the premise of the pole route.

## 2. Findings

### ERROR

1. **"Phase symmetry plus action" does not give conservation of electric charge.** Case short answer; table row "IDN, given a phase symmetry and an action: REDUNDANT"; F05 route "matter symmetry". Countermodel:
   $$\mathcal L=-\tfrac14F^2-\tfrac12\big(M^2+2c|\Phi|^2\big)A^2-|\partial\Phi|^2-V(|\Phi|),\qquad c>0.$$
   It has a real action and the phase symmetry $\Phi\to e^{i\theta}\Phi$ with $A$ untouched. Its Noether current is conserved. The source of light is $J=-2c|\Phi|^2A$, and on solutions
   $$\partial\cdot J=M^2\partial\cdot A=-\frac{2cM^2\,A\cdot\partial|\Phi|^2}{M^2+2c|\Phi|^2}\ne0 .$$
   The energy is non-negative. F01 §2 states the missing condition ("If $A$ couples by $\partial\to\partial-igq_aA$"). The case drops it. `premises.json` already has the key MCP. Fix: add MCP to the short answer, the row and F05.
2. **"With at least one fermion mass ... the electric charges are fixed" is false** (F04 outcome line). F05 repeats it: "a mass term" gives "$2/3,-1/3,0,-1$". With only the up-type term all four conditions also allow $(q,u,d,l,e;h)=(1,2,-4,-3,6;-3)$, where $Q(u_L)=1/3$, and $(0,1,-1,0,0;-1)$, where $Q(u_L)=1/2$. Up plus down terms still allow both. The electron term plus one quark term gives the Standard Model values uniquely. One term gives rational charges only, as F04 §1 itself says.
3. **The case short answer omits the mass-term premise.** "Exactly the known particles with quantum consistency and no free $B-L$ direction" does not give equal units. F04 §1 shows that without a Higgs mass term the Higgs hypercharge, hence $Q_{\rm em}$, is free.
4. **"One kind of pole does not quantize the electric charges of dyons"** (F03, PUR) holds only if that pole is itself a dyon. A pole with $q_2=0$ gives $q_1g\in2\pi\hbar\mathbb Z$ for every dyon. The witness is a world with dyons only. So PUR is NEEDED only if POL allows the pole to carry electric charge. State this.

### GAP

5. **HOL and POL are not independent in the solenoid witness.** A thin solenoid has $\nabla\cdot\mathbf B=0$: the flux returns along it. It has the pole field only away from the line. So either the particle reaches the line and sees a field that is not the pole field, or it cannot, and then the sphere is punctured (ACC). Define POL as "$\mathbf B=g\hat{\mathbf r}/4\pi r^2$ everywhere the particle goes, except possibly one line". Then the witness keeps the other premises.
6. **Conservation route through FR06: premises without a verdict.** $K>0$, one field and the $F^2$ term are not discussed; only ANA, HOM and $3+1$ are declared open. For the $F^2$ term there is a witness: $\mathcal L=-\frac\beta2(\partial\cdot A)^2+A\cdot J$ with $J=\partial s$ has solutions $\partial\cdot A=-s/\beta$ and $\partial\cdot J=\Box s\ne0$. Add it or say open.
7. **§5 of F01 is more cautious than needed, or SADD must be narrowed.** If SADD reads "matter leaves light's own action unchanged", then for dynamical matter too $\alpha\,\partial F=-\delta S_{\rm matter}/\delta A$, and route A conserves that source. Then VEC false does not stop the argument. The open point is only whether light's own terms stay Maxwell's when matter is present.
8. **"Exactly one phase symmetry" must mean the rank of the whole symmetry group.** $\dim\ker N=1$ in one field basis does not exclude a second commuting symmetry that is not diagonal in that basis (degenerate charges). Say "the symmetry group of the whole Lagrangian has rank one". The word "polynomial" is then not needed.
9. **Checks that test nothing.** F04.py, $L_e-L_\mu$: the line sums $[1,-1]$ and would pass for any hypercharges. The mixed terms $Y^2X$, $YX^2$ are not checked (they do cancel, see my script). F02.py: `exp(2*pi*I*n*sqrt(2)) != 1` is a structural comparison.
10. **Neutron charge.** The rescaled Bressi value is right. A direct neutron-beam bound on $Q_n$ exists (PDG, Baumann et al., about $(-0.2\pm0.8)\times10^{-21}e$; from memory, not opened). It tests $\epsilon$ without rescaling. Cite it or say it was not looked up.

### WORDING

11. "IDN (gauge symmetry in another form)" holds for equations from an action. $H=f(A^2)F$ has the identity without gauge symmetry if no action is required.
12. The short answer is not readable without the project: "identically zero divergence", "phase symmetry", "quantum consistency", "$B-L$ direction". Suggested: "Charge cannot disappear if light stays massless and matter only adds a source to Maxwell's equations, or if charge is the quantity kept by a symmetry of matter and light couples to exactly that quantity. Equal units need more: for example one magnetic pole, or the known particles with their Higgs mass terms, quantum consistency, and a neutrino that cannot carry charge."
13. "one more premise" in the short answer: every route needs several.
14. Table: verdicts "restates" and "not sufficient" are not among NEEDED, REDUNDANT, UNRESOLVED. The spherical-pole row has no origin. EWB, the gauge group and the angular-momentum route have no row. IDN is "imported" in one row and "new" in another; the registry says new.
15. F05 "No route uses the premises of another": the anomaly route uses Higgs mass terms, which are vertices of the interaction route.
16. F04: "No Higgs" means no Higgs mass term; EWB and $h$ are kept. "Absence of $\nu^c$ does the same" should not read as "breaks $B-L$". In §4, $l=-3q$ comes from $[2]^2Y$, not from the mass terms. §1 "every solution is commensurate" holds without $\nu^c$; with a free $\nu^c$ and no mass terms even hypercharge ratios can be irrational.
17. F02 "compactness adds nothing else": on nontrivial topology it also allows magnetic flux bundles, as F02 §2 hints.
18. MoEDAL is a pair-production search at collider energies. "No pole found" should say so.

## 3. Points that hold

- Massive vector with a phase-breaking scalar: $\partial\cdot J=ig\kappa(\Phi^2-\Phi^{*2})$, $V\ge(m^2-|\kappa|)|\Phi|^2$, energy non-negative. It is the Stueckelberg-gauge-fixed form of a positive sigma model, so it is consistent classically.
- $\beta=\alpha$ action: $\alpha\Box A=-J$ for any $J$; energy unbounded. Correct.
- Compactness equivalence for finitely many species; the closed-subgroup argument.
- Patch and angular-momentum derivations, signs included.
- Anomaly algebra, the four drop-one witnesses, the two-of-three redundancy with three mass terms, $Q_{\rm SM}+\epsilon(B-L)$.
- $146/76$: the paper defines $q$ per nucleon, $\delta q/(Z+N)$, assuming $q_n=q_p+q_e$ (PDF text read). $(146/76)(-0.1\pm1.1)=-0.2\pm2.1$.
- Borexino $6.6\times10^{28}$ yr, 90% C.L., and "no presently viable theory" (PDF text read).
- A search of the pinned STO tree found no statement on electric charge, monopoles or hypercharge.

## 4. Verdicts on the case table

| row | author | review |
|---|---|---|
| conserved source, given IDN | REDUNDANT | agree |
| IDN or a phase symmetry | NEEDED | agree |
| IDN, given phase symmetry and action | REDUNDANT | **reject**; true only with MCP (1) |
| action, in the symmetry route | NEEDED | agree |
| waves on the cone instead of IDN | not sufficient | agree; relabel |
| scale freedom; bounded energy | NEEDED | agree on R226's reading ($F^2$ term exists). If only transverse waves are assumed, both UNRESOLVED |
| compact acting phase group | restates | agree |
| one phase symmetry left | NEEDED | agree, with rank wording (8) |
| compact $G$, whole unbroken $U(1)$ | NEEDED | agree |
| pole exists, wave, access, no other flux | NEEDED | agree |
| invisible string | NEEDED | conditional on the definition of POL (5) |
| pure electric particle | NEEDED | only if the pole may be a dyon (4) |
| spherical pole | REDUNDANT | agree |
| field content | NEEDED | agree |
| a Higgs mass term | NEEDED | agree; it does not suffice for unique values (2) |
| no $\nu^c$ or Majorana mass | NEEDED | agree, given the mass terms |
| each condition without mass terms | NEEDED | agree, for the field list without $\nu^c$ |
| $[3]^2Y$ with three mass terms | REDUNDANT | agree |
| one of $[2]^2Y$, $Y^3$, ${\rm grav}^2Y$ | REDUNDANT | agree |
| colour confinement | UNRESOLVED | agree |

## 5. Weakest step

The passage from a conserved phase current to conserved electric charge. The case states it without the coupling premise.

## Second round · 2026-12-24

Read after the author's corrections: the notes, [FR23](../../reconstruction/FR23.md), [P138](../../papers/P138/paper.pdf) (all six pages), and the PDG 2020 neutron listing. `check.py` and the extended [review_independent.py](review_independent.py) (items 7–10) pass.

### The rejection of part of finding 2

**The author is right. I withdraw that part.** $(1,2,-4,-3,6;-3)$ is not a second set of charges. The list of electric charges of one generation, over all left-handed states, is its own negative. So reversing the photon sign and exchanging the names $u^c,d^c$ gives the observed list exactly. My $Q(u_L)=1/3$ was the charge of a state that this solution calls $u_L$ and the observed set calls $\bar d$.

All seven non-empty subsets of mass terms were solved again. The only other list is branch C (charges $\pm1/2$ and $0$). It appears exactly when the lepton term is absent. The lepton term alone excludes it. The rest of finding 2 stands and is fixed.

### New witnesses

- **$K>0$.** Holds. $-\frac12\mathbf B^2-\frac12(\nabla\cdot\mathbf a)^2+A\cdot J$ is invariant under Galilei maps with $\mathbf a'=\mathbf a$, $\phi'=\phi-\mathbf v\cdot\mathbf a$. $\mathbf a=\nabla X^4$, $\rho=0$, $J_x=-24X$ solves it and breaks continuity. It is static and has no waves, as R226's own $K=0$ witness. The note says so; the case row does not.
- **Light is the only field.** Holds for the narrow statement about an external source. An exact solution: $\phi=v$ constant, $A^\mu=fk^\mu$ with $k$ null. Then $A^2=0$ and $\partial\cdot J_{\rm ext}=g^2v^2\,k\cdot\partial f\ne0$. The term enters $\mathcal L$ with a minus sign; say so. Charge passes into the $\phi$ term and the total source is conserved. The case row should carry that clause.

### Other checks

- **Conservation rows.** The disjunction "identity, or symmetry with action and MCP" is NEEDED in the charter sense, and the MCP row is correct. The disjunction is sufficient, not necessary (finding 19).
- **Dyons.** Correct. With $q_2=0$ the condition reads $q_1g\in2\pi\hbar\mathbb Z$. In the patch route, one line would close the step: the magnetic part $g_1$ feels only a single-valued potential of the neutral pole's $\mathbf B$, so it adds no loop phase.
- **Neutron charge.** Confirmed in the listing: average $-0.2\pm0.8$, Bressi $-0.1\pm1.1$, Baumann $-0.4\pm1.1$, in $10^{-21}e$.

### Status of the first-round findings

| finding | status |
|---|---|
| 1 | resolved; the short answer now lacks "action" (21) |
| 2 | resolved; the second solution I named is withdrawn |
| 3–8, 10, 11, 13–18 | resolved |
| 9 | resolved |
| 12 | mostly resolved; see 21 |

### Remaining items

**ERROR**

19. F05: "At least one of them (or something implying it) is needed". Final equations of P138: phase symmetry "is charge conservation only if $J=-gj$". Both claim necessity that is not shown and is false. Take massive light with the matter coupling $\tfrac12F_{\mu\nu}M^{\mu\nu}$, $M$ antisymmetric. The source $\partial_\mu M^{\mu\nu}$ is conserved identically, with neither route. Write "is guaranteed if", and delete "or something implying it is needed".
20. FR23 row "photon is the mixture left by one Higgs doublet: NEEDED". The witness (a triplet vacuum, no doublet value) gives no fermion any mass. So it does not keep the lepton mass term. With a mass from a doublet value, the massless field must leave that value unchanged, so it is $T_3+Y/2h$. EWB is then not a separate premise. Mark the row as part of the mass-term premise, or UNRESOLVED. P138 page 4 ("a second photon mixture ... can also be irrational") should add that the fermions are then massless.

**GAP**

21. The short answer of FR23 and the P138 README say "a symmetry of matter also does it" and omit the action. The table marks the action NEEDED. The P138 abstract has it.
22. P138, "Electrodynamics without conservation": no Lagrangian, no minimal coupling, no $\lambda>0$, and $m$ is undefined. The model cannot be rebuilt from the paper.

**WORDING**

23. P138 F05: "Free hadrons and leptons have integer charge only if colour is confined" is wrong for leptons. Write: "That every free particle has integer charge also needs colour confinement, so that no quark is free."
24. P138: "neutron fraction, 146/76" is its inverse. "With $\nu^c$ and its Dirac mass term all conditions hold for every $q/h$" also needs the other three mass terms. The row "quark mass terms only" needs $\epsilon=0$.
25. F03 outcome line: the bracket about dyons breaks the sentence.
26. Short answer: "Maxwell identity" and "quantum consistency" are not explained. Suggested text:
    > Charge cannot disappear if light's equations keep the built-in balance law of Maxwell's theory, so that matter only feeds them. It also cannot if matter obeys an action with a phase symmetry and light couples to exactly the quantity that this symmetry keeps. Equal units need more: for example one magnetic pole in a quantum world, or the known particles with no extra ones, a theory free of quantum inconsistencies, a neutrino that cannot carry charge, and masses from the Higgs field (the electron's gives the observed values).

**Verdict on the paper.** The claims match the notes and the evidence apart from 19, 20 and 22. It claims no novelty and fits no data. The short answer is right after 21, and mostly readable.
