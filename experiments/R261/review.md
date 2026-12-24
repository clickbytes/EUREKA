# R261 / FR40 · Independent review

2026-12-24. Reviewer worker. Derivation made from [PLAN.md](PLAN.md) before the notes were read. Checks: [review_independent.py](review_independent.py). Not peer review.

## A. Own derivation

**F01.** Take fields that lower a charge $Q$ by $q$. Translations, Lorentz invariance, $p^2\ge s_0>0$ in the forward cone and positive norm give
$\langle\chi\chi^\dagger\rangle=\int d\rho^+\,\Delta^+(x)$ and $\langle\chi^\dagger\chi\rangle=\int d\rho^-\,\Delta^+(-x)$. Outside the cone $\Delta^+(x)=\Delta^+(-x)$, so a local bracket gives $\int d(\rho^+\mp\rho^-)W_s=0$, hence $\rho^+=\pm\rho^-$ by Laplace uniqueness. Weights count vectors reached by fields, not species. A partner needs a field that reaches the particle. Equal numbers need a field set that reaches all states on both sides: then the Gram matrices have equal rank. The fields must shift the charge by a definite amount. Without that, $a+a^\dagger$ is local and has no partner.

**F02.** Define an antiunitary $\Theta$ with $\phi(x)\to\phi^\dagger(-x)$, $A\to-A^\dagger(-x)$, $\psi\to i\gamma_5\psi^*(-x)$. A Fermi reordering gives $\Theta(\bar\psi_1\Gamma\psi_2)\Theta^{-1}=(-1)^n(\bar\psi_1\Gamma\psi_2)^\dagger(-x)$. Invariant tensors have even rank, so every Lorentz-scalar term goes to its adjoint at $-x$. Hermiticity then gives $\Theta\mathcal L(x)\Theta^{-1}=\mathcal L(-x)$. Constant couplings, a finite polynomial in derivatives and canonical brackets preserved by $\Theta$ are needed.

**F03.** Without locality, two free species of masses $m\ne m'$ work. Without relativity, a chemical potential alone only shifts $H$ by $cQ$, which is not a mass difference. A real model needs a split that no shift removes, for example different inertial masses. For infinitely many components with interactions I have no result.

**F04.** C or CP alone would force equality. P and T do not relate $X$ to $\bar X$. CPT gives equal diagonal resolvents, so equal masses and total widths. Partial widths can differ when channels rescatter.

The notes agree with this on the main lines.

## B. Findings

1. **ERROR (case page, short answer and CHG row).** A needed premise is missing: the creating field must itself lower the charge by $q$. The page says only that the particle "carries a conserved charge" and is created by a field that commutes at spacelike separation. Countermodel: species $a$ (mass $m$, charge $q$), no partner, field $\chi=a+a^\dagger$ (plus a neutral or unrelated sector if wanted). $Q=qN_a$ is conserved. $\chi$ is local, relativity, finite speed and lowest energy hold, and every particle is created by one local field. There is no partner. So the sentence is false as written. F01's table has $[Q,\chi]=-q\chi$; the page must say it. The same model shows that a conserved charge without charged local fields is not enough. The two-species model of F03 §1 also has local Hermitian fields $a+a^\dagger$, $b+b^\dagger$. It breaks locality only for the *charged* fields. Say this in the LFC row.

2. **ERROR (F02, HOM countermodel; case page "constant couplings are needed for $\Theta$").** $g(x)\phi^\dagger\phi$ with a generic $g$, $g(x)\ne g(-x)$, is not Lorentz invariant. It drops REL as well as HOM, so it proves nothing. A repair exists: $g(x)=1+\theta(x^0)\,\theta(x\cdot x)\,h(x\cdot x)$. It is invariant under proper orthochronous Lorentz transformations, breaks only translations, and no reflection $x\to c-x$ preserves it (the support is one future cone).

3. **ERROR (case page §5 and F05).** "A difference that is the same in all frames would point to nonlocality" does not follow. The page's own CRE countermodel (a species that no field creates) is local and Lorentz invariant and gives a frame-independent difference. So do other failures in the list, such as interacting infinite multiplets (unresolved). Also, a finite-precision null on frame dependence does not exclude a preferred frame: in a rotation-invariant frame the velocity dependence can be small. Safe text: a confirmed frame dependence would show that relativity fails; absence of frame dependence does not identify the failed premise.

4. **GAP (case page §2).** "Redundant for the existence of a partner at spin 0" (BND) uses positive norm and keeps $p^2\ge s_0>0$ (only the sign of the energy is dropped; spacelike momenta stay excluded). The page lists positive norm as removable in the next rows. The two cannot be dropped together on this proof. The partner may have negative energy, and equal *numbers* do not survive: one field can reach two charge-$q$ states (one of each energy sign) while one charge $-q$ state has weight $\sqrt2$.

5. **GAP (domain).** BND in F01 includes a mass gap, and PSN and the counting assume isolated simple masses. The short answer names neither. It should say "massive particles". The invariance of the vacuum is also used (REL row of F01), not only of the law.

6. **GAP (PSN and statistics, spin ½).** F01 §4 argues both only for spin 0. The table rows carry no spin restriction. The extension looks direct (signed $\rho_X$ with CRE; a commutator gives $\rho_X=-\rho'_X$), but it is not written. Write it or restrict the rows to spin 0. F05's matrix also omits "isolated simple masses" for PSN.

7. **GAP (F02 premises on the case page).** The page gives no verdict for spin–statistics or finitely many components under $\Theta$, and the table has no row for Hermiticity, constant couplings for $\Theta$, or spin–statistics. F02 leaves spin–statistics UNRESOLVED ("another $M$ not excluded"). This can be closed for maps $\psi\to M\psi^*$ with commuting fields: $\psi^\dagger\psi$ needs $M^TM^*=-1$, but $M^TM^*=(M^\dagger M)^T$ is positive. No $M$ works.

8. **GAP (F03 §2, minor).** "No particle rest energy equals any antiparticle rest energy" is not invariant under $H\to H-cQ$, which the note itself calls unobservable. The claim survives: no $c$ makes the two rest-energy sets equal (the quartic is not even about any point), and the inertial masses differ. State the shift-invariant form.

9. **WORDING (case page).** The displayed chain $\rho^+=\rho^-\Rightarrow N_{+q}=N_{-q}$ needs CRE; write it over the arrow. "For free fields, finitely many components are not needed" should add "with finitely many masses per two-point function". §4 gives no partner count there, only mass existence.

10. **WORDING (F03 §5).** With the form $\mathrm{sign}(E)\,A_i$, $A_i(-\omega_i,k)$ is the antiparticle weight at $-k$, not minus it. The proof is unaffected.

11. **WORDING (checks).** The negative control at $m=0$ in [F03.py](F03.py) asserts $k^2-k^2=0$. It cannot fail.

Sources. The PDG kaon bound and its equal-width assumption were read in the PDF and match. The BASE ratio $1.000\,000\,000\,003(16)$ matches the arXiv abstract page. ALPHA and Oksak–Todorov did not load; they are not verified by this review. The Greenberg, Chaichian, Dütsch and Colladay texts were not reopened.

## C. Verdict table

| Row | Author | Reviewer | Note |
|---|---|---|---|
| LFC | NEEDED | agree | model keeps the other premises with fields $a+b^\dagger$; say "charged fields" (1) |
| REL | NEEDED | agree | positive $H$, local, both inertial masses differ; speed is finite but not an invariant of the whole law |
| FIN | NEEDED | agree | Galilean relativity replaces Lorentz |
| CRE | NEEDED | agree | decoupled species keeps all others |
| BND, spin ½ | NEEDED | agree | |
| BND, spin 0 | redundant (existence) | agree with conditions | needs PSN and $p^2\ge s_0$ (4) |
| CHG, distinct partner | NEEDED | agree, but incomplete | field must carry the charge (1) |
| PSN | REDUNDANT | proven for spin 0; spin ½ not written | (6) |
| statistics | REDUNDANT | proven for spin 0; spin ½ not written | (6) |
| FRF given FNC | REDUNDANT | agree | |
| FNC, free fields | REDUNDANT | agree | finitely many masses; existence only |
| FNC and FRF | UNRESOLVED | agree | |
| HOM (masses) | UNRESOLVED | agree | |
| $\Theta$: REL, HER | NEEDED | agree for this form of $\Theta$ | |
| $\Theta$: HOM | needed | not shown as written; repairable | (2) |
| $\Theta$: SPS | UNRESOLVED | can be NEEDED for $\psi\to M\psi^*$ | (7) |

F01 is correct as stated in the note. F02's derivation is correct at the formal level; preservation of the canonical brackets by $\Theta$ is used in step 4 and not shown. F04 is correct, including the unitary amplitude witness.

**Weakest step.** The passage from the note's premises to the case page: the charged local field is lost (1), and the experiment paragraph infers a cause from frame independence (3). Inside the notes, the weakest step is the HOM countermodel (2).

**Overall.** CONDITIONAL is the right outcome. Findings 1 to 3 should be fixed before the case page is released.

## Second round · 2026-12-24

Same reviewer. Read: the revised notes, [FR40](../../reconstruction/FR40.md), [P150](../../papers/P150/paper.tex) with its final equations and registry. Added checks 8–10 in [review_independent.py](review_independent.py). The author checks pass. The first round above is unchanged.

### New claims

- **Count at spin ½: correct.** The Gram matrices are $M_\pm\gamma^0$, and $M_-=\mp\gamma_5M_+\gamma_5$ holds identically in $p$ and the four weights (check 8). Ranks are equal. It uses CRE, a nondegenerate metric, the forward cone and an isolated simple massive state.
- **No partner without positive norm and lowest energy: correct.** $a e^{-ipx}+c e^{ipx}$ with $[c,c^\dagger]=-1$ is local, lowers the charge, creates both states, and there is no charge $-q$ state (check 9). All other premises hold.
- **Count failure at spin 0 without lowest energy: correct.** Two charge-$q$ states of different energy sign face one charge $-q$ state.
- **No matrix $M$ for commuting spinors: correct** for maps $\psi\to M\psi^*(-x)$. The free kinetic term needs $M^TM^*=-1$; up to a total derivative this is forced, and $M^TM^*=(M^\dagger M)^T$ is positive. The countermodel is the free Dirac Lagrangian. This is stated with the right scope.
- **Charge-lowering premise and $a+a^\dagger$: correct.** Every other premise holds. The creation premise holds in its plain reading.
- **Homogeneity: correct.** $g$ is smooth, real, invariant under $SO^+(1,3)$, and no reflection $x\to c-x$ keeps a single future cone.
- **Split of the lowest-energy rows: correct,** with the stated conditions.
- **Experiment text:** the withdrawal is right. The sentence that remains is too strong (R1 below). I proposed that sentence in the first round; my proposal was incomplete.

### First-round findings

| # | Status |
|---|---|
| 1 | resolved |
| 2 | resolved |
| 3 | resolved as to frame independence; see R1 |
| 4 | resolved |
| 5 | resolved in the table; the new short answer overstates it (E2) |
| 6 | resolved |
| 7 | resolved |
| 8 | resolved |
| 9 | resolved in the case page |
| 10 | resolved |
| 11 | resolved |

### Remaining items

**E1. ERROR (P150 final equations).** The F01 and F02 headers omit that energy is bounded below. $s\ge s_0>0$ alone does not give it. $N_{+q}=N_{-q}$ is false under the listed conditions: the paper's own unfilled Dirac sea and its "two against one" model satisfy them. Add "energy bounded below (forward cone)" to both headers. The body (A02), registry and README are right.

**E2. ERROR (FR40 short answer, "Drop any one and there is a model with no partner of equal mass").** False for the sixth item: without a charge, the real-field model has one particle, which is its own partner of equal mass; no *distinct* partner is needed. Not shown for two parts of other items: massless particles and a non-invariant vacuum under an invariant law are both UNRESOLVED in the table. Safe text: "For each of the first five there is a model that breaks it and has no partner of equal mass. Without a charge the partner need not be a second particle. Massive particles and an invariant empty state are conditions of the proof; whether they are needed is open."

**E3. ERROR (FR40 short answer, scope).** "A particle that carries a charge has a partner ... if six things hold" has no restriction on spin or field type. The proof covers spin 0 and one Dirac-type field. Spin 1 and higher are not treated, and infinite-component interacting fields are UNRESOLVED. The later "Shown for" line does not repair the first sentence. Say "a charged particle of spin 0, or of the one Dirac-type field treated here".

**G1. GAP (FR40 short answer, a NEEDED premise is missing).** The table has "positive norm or BND, at least one" as NEEDED. The short answer says lowest energy is not needed at spin 0 and positive probabilities are not needed. Read together this is false. Add: "but one of the two, lowest energy or positive probabilities, is needed".

**R1. GAP (FR40 §5, F05, P150 experiment).** "If it changed with the velocity or orientation of the apparatus, relativity would be shown to fail" needs an isolated experiment. A Lorentz-invariant law with a long-range vector field sourced by the surroundings splits particle and antiparticle by $2u\cdot V=2\gamma V^0$, which depends on velocity (check 10). Add "once external fields and sources are excluded".

**W1. WORDING (FR40 table).** The LFC row says "creating fields of definite charge". Definite charge is the CHF row; keep the two apart. The rows "free fields, given finitely many components" and the displayed chain should keep the spin 0 / one Dirac field restriction and the lowest-energy condition.

**W2. WORDING (FR40 short answer).** Say "conserved charge". "Taken far apart at one instant" should read "at two different places at one instant": the condition holds at every separation.

**W3. WORDING (P150 body).** "Each word of A04 and A05 is used" includes "finitely many", which no model shows to be needed. The infinite-component paragraph should name positive norm and the creation premise. The abstract's "weights are equal" should carry the spin restriction. The F05 box should say "two-channel amplitude model".

**W4. WORDING (records).** "The corrections were not reviewed again" (P150) and "have not had a second review" (RUN-001) are now out of date.

### Verdict

The mathematics of the new claims holds. The case page table is sound. The outcome CONDITIONAL is right. E1–E3 are statement errors in the summaries and should be fixed before release. **Weakest step:** again the compression from the table to the short answer and the final equations.
