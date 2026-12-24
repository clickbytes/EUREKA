# R233 independent review

[Plan](PLAN.md) · [check](review_independent.py). The targets were derived from the plan before the notes were read. Replay `.venv/bin/python experiments/R233/review_independent.py`.

No central mathematical result is wrong. One verdict in the F05 matrix does not meet the plan's rule, one row of the case table bundles premises, and several statements need a narrower or stronger wording.

## (a) The claim against R228/F01: confirmed

With $\gamma=\beta-\alpha$ and $h={\rm tr}\,h_{\mu\nu}$, ${\rm tr}\,E=2\alpha(\partial\partial h-\Box h)-3\gamma\Box h$. Then $E'=E+(\gamma/2\alpha)\eta\,{\rm tr}E$ has the coefficient $\beta$ both on $\partial_\mu\partial_\nu h$ and on $\eta_{\mu\nu}\partial\partial h$. So $E'$ is self-adjoint. ${\rm det}M=1+4\lambda=(2\beta-\alpha)/\alpha$. This needs $\alpha\ne0$ and $\beta\ne\alpha/2$.

The source: $S=\int\big(\tfrac12h^{\mu\nu}E'_{\mu\nu}[h]-\kappa h^{\mu\nu}T'_{\mu\nu}\big)$ with $T'=T+(\gamma/2\alpha)\eta\,{\rm tr}T$ gives $M(E-\kappa T)=0$. $T'$ is not conserved: $\partial^\mu T'_{\mu\nu}=(\gamma/2\alpha)\partial_\nu{\rm tr}T$. $E'$ is not gauge invariant and not divergence free.

New here: at $\beta=\alpha/2$ the space of all constant $10\times10$ matrices $M$ (no covariance assumed) with $ME$ self-adjoint is one-dimensional and has rank 9. So no invertible constant multiplier exists there. Non-constant multipliers were not examined.

What remains of "gauge invariance or an action removes it":

- Gauge invariance: true. It is a property of the equations, so no multiplier changes it.
- Action: true only in the sense "$E_{\mu\nu}$ itself is the Euler–Lagrange expression, with $h$ coupled to $T$".
- The R228 countermodel to gauge invariance has an action when $\beta\ne\alpha/2$.
- The second-order obstruction and the nonlinear theorem are unaffected.

Corrected sentence:

> Gauge invariance of $E$ gives $\beta=\alpha$. So does the demand that $E_{\mu\nu}$ itself be the Euler–Lagrange expression of an action in which $h^{\mu\nu}$ couples to $T_{\mu\nu}$. The mere existence of an action for the equations does not: for $\alpha\ne0$ and $\beta\ne\alpha/2$, $E+\frac{\beta-\alpha}{2\alpha}\eta\,{\rm tr}E$ is such an expression, with the same solutions and the non-conserved source $T+\frac{\beta-\alpha}{2\alpha}\eta\,{\rm tr}T$.

The old wording is in `experiments/R228/F01.md` (header and bullet), `experiments/R228/RUN-001.md`, `reconstruction/FR09.md`, `papers/P117/paper.tex` (line 33), `papers/P117/final-equations.tex`, `papers/P117/registry.json` and `atlas/README.md`. The case page FR13 does not yet link a correction in those files.

## (b) No multiplier for $\ddot x=-\dot y$, $\ddot y=-y$: complete, and it can be strengthened

$\Phi={\rm diag}(0,1)$. $g\Phi$ symmetric gives $g_{12}=0$. The off-diagonal line of $\Gamma g=gN+N^Tg$ then gives $g_{11}=0$. No regularity or special dependence of $g$ is used. A non-symmetric multiplier cannot occur, since the coefficient of the acceleration in an Euler–Lagrange expression is a Hessian.

Two extensions close doors the note leaves open:

1. Degenerate first-order $L$. If every solution of the law solves its equations, then $E_i=g_{ij}(a^j-f^j)$ identically (a combination free of $a$ must vanish on all $(q,v)$). Rank 1 gives one equation for two accelerations, so strictly more solutions. Rank 0 gives no equation. So no first-order $L$ at all has the solution set of the law.
2. Higher derivatives with an algebraic multiplier. If any $L$ of finite order had $E=g(t,q,v)(a-f)$ with ${\rm det}\,g\ne0$, this expression would be variational. So it would satisfy the Helmholtz conditions, which have no solution here.

The doubled action, the degenerate second-order Lagrangian, its energy $\tfrac12\dot X^2+\tfrac12(\dot y^2+y^2)$ on solutions, and the Hamiltonian with $\{x,y\}=-1$ were recomputed and are correct. The second-order one is equivalent to the law through a differential operator with a differential inverse.

## (c) F04: correct locally

Both directions of A ⇔ B check. ⇐ needs a neighbourhood with contractible fibres, where $\theta_0$, $S$ and $H$ exist. Global statements are not proved in either note.

## (d) F05, FR01

The derivation is correct for $n\ge2$. The premise set is not weaker than ACT. It is a different and, in conclusions, stronger one:

- The new list returns $L_s=-A_s\sqrt{1-Kv^2}+B_s$ for every species. So it implies the action for each free body.
- ACT with boosts and conservation ([R220/F02](../R220/F02.md)) does not imply SPN: the exchange network uses ACT bodies.
- [R220/F04](../R220/F04.md) assumes the vector law of totals directly. That is a third, shorter premise, which states most of the result.

So the plan's "weakest premise" was not found. The note says so ("a trade"). "Not weaker for one free body" understates it.

$n=1$ can be closed, with reflections and $K=1$ in rapidity $\theta$. The premises give $p'=-(\beta E+d)$, $E'=-\alpha p$, $E'=\tanh\theta\,p'$. Hence $p'=C\cosh^{-\beta}\theta$, and the second relation forces $\alpha=\beta=-1$. So $p=C\sinh\theta+p_0$, $E=C\cosh\theta+E_0'$. Parity of $p$ gives $p_0=0$. Checked in the script.

Countermodels: the exchange network (SPN), $\mathbf p\to2\mathbf p$ (WRK) and the Newtonian gas (FIN) each keep the other listed premises.

## (e) F05, FR04

For one mode, $E=J\omega$ follows from the definitions alone: GEN defines $E$ from $\Sigma$, $J$ is defined from $\Sigma$, and $\Sigma(u,u)=0$ by antisymmetry. The substance is that $\mathbf P$ shares the same $J$, that cross terms vanish (this uses invariance), and that $E$ is the physical energy.

SYM with GEN is a Hamiltonian structure on the solution space. It is a first-order action in phase-space variables, $\int dt\,[\tfrac12\Sigma(z,\dot z)-H]$ up to sign. In the example it is the action of $(X,\dot X,y,\dot y)$. So what is removed is the action with commuting field variables $x,y$, not a first-order action as such. F04's table ("invariant symplectic form ... no") is right about the action in $q$; the case page should say the same.

The constant-matrix test is sufficient for the R223 class: a quadratic constant-coefficient first-order Lagrangian with the same solutions has equations $M\times$(operator) with constant $M$.

## (f) F03 and the experiment

$H_2=h(u)-h(w)$, both spectra, the brackets and the two friction energies are correct. Canonical quantization is an imported premise and should be tagged.

The source was opened. It reports $(11.2,18.2,29.8)$ MHz, $\langle n_x\rangle=0.47(5)$ after precooling and $0.014(10)$ after Raman cooling, and also 3D cooling to $(0.033,0.022,0.029)$. So all three modes were cooled, which the note could cite. The inference is sound: with $[q,m\dot q]=-i\hbar$ the extreme state would lack the blue sideband, not the red. The notes state the limits: standard coupling and analysis, no degenerate pair.

## Findings

| # | Class | Finding | Fix |
|---|---|---|---|
| 1 | GAP | F05 matrix, "LIN NEEDED": the $\lvert\phi\rvert^4$ model does not satisfy SYM and GEN as stated (bilinear form on solutions). It breaks more than LIN. | State SYM as an invariant closed nondegenerate 2-form and GEN as $dE=$ its contraction with $\partial_t$; then the model keeps both. Otherwise mark UNRESOLVED. |
| 2 | GAP | Case table: "no added variables, first derivatives, algebraic multiplier, NEEDED" bundles three premises. The second-order $L_3$ breaks two at once. "First derivatives" is redundant given an invertible algebraic multiplier (b.2). | Two rows: added variables (NEEDED, doubling); "equations are $g(a-f)$ with invertible algebraic $g$" (NEEDED, $L_3$). |
| 3 | GAP | The FR04 replacement is a phase-space action (e). "REDUNDANT" is easily read as "no action needed". | Write "configuration-space first-order action"; name the phase-space one. |
| 4 | WORDING | F04 and case page: "$C\not\Rightarrow B$, $D\not\Rightarrow C$, neither arrow reverses". At regular points C and D both hold for every law (flow box). | Say the separations are near an equilibrium (D, C) and, for $C\not\Rightarrow B$, for the F02 law. Keep "local" next to the boxed equivalence. |
| 5 | WORDING | Case answer: "only after variables, derivative order and multiplier are fixed". With an algebraic multiplier the order does not matter. | "after the variables and the multiplier class (algebraic or differential) are fixed". |
| 6 | WORDING | "Trade, not a proven weakening" for FR01. | "The new premises imply the action for each body and add SPN; no weakening was achieved." |
| 7 | WORDING | F05 matrix lists $n=1$ as not treated. | Optionally add the proof in (d). |
| 8 | WORDING | SPN speaks of smooth invariants; $D_{\mathbf n}E$ is only $C^1$ for $C^2$ $E$. | Require smooth $E_s,\mathbf p_s$, or $C^1$ invariants. |
| 9 | WORDING | F05.py "mode identity" assertion holds by construction. | Label it as a definitional check. |
| 10 | WORDING | Table row "Existence of a first-order action ... NEEDED (does not follow)": origin "the question" and the verdict do not fit the rule. | "does not follow (counterexample)". |
| 11 | WORDING | The FR09 multiplier needs $\alpha\ne0$; say so. $\beta=\alpha/2$ can be stated (a). | Add both. |

No ERROR was found in R233. The R228 sentence that R233 corrects is an ERROR in R228, FR09 and P117.

## Verdicts on the case page table

| Premise | Author | Review |
|---|---|---|
| first-order action from determinism | NEEDED (does not follow) | Confirmed: it does not follow |
| one degree of freedom, local | REDUNDANT | Confirmed |
| no added variables, first derivatives, algebraic multiplier | NEEDED | Split: added variables NEEDED; algebraic multiplier NEEDED; first derivatives REDUNDANT given that multiplier |
| ACT in FR01 | REDUNDANT | Confirmed; the replacement is stronger, not weaker |
| SPN | NEEDED | Confirmed |
| WRK | NEEDED for $K$ | Confirmed |
| first-order action in FR04 | REDUNDANT | Confirmed for configuration variables; a phase-space action remains in the premises |
| GEN | NEEDED | Confirmed, relative to a given $\Sigma$ |
| action in FR09 linear route, multiplier 1 | NEEDED | Confirmed for $\alpha\ne0$, $\beta\ne\alpha/2$; at $\beta=\alpha/2$ no constant multiplier helps |

Not checked: the STO keyword search, the F04 table rows for FR03, FR07 and FR11, and the existence theorems used from memory.

## Second round · 2026-12-24

Read: the revised F01, F02, F05, case page, run log, P122 (text, registry, final equations), and the corrections to R228, FR09, P117 and `FINDINGS/EVIDENCE.md`. No ERROR in R233 or P122. One ERROR remains outside the run: `atlas/README.md` still has the old sentence. The script has new second-round checks and passes.

### 1. SYM, GEN and LIN

The one-mode proof is right. With $\Omega=F\,dr\wedge d\theta$ on the plane, $\partial_t\phi=-\omega\,\partial_\theta$ and $\partial_j\phi=k_j\,\partial_\theta$, GEN gives $dE=\omega F\,dr$ and $dP_j=k_jF\,dr$, with the stated signs. $E$, $\mathbf P$, $J$ vanish at $z=0$ and LIN keeps $\omega,\mathbf k$ fixed. For a bilinear $\Sigma$, $J=-i\Sigma(u,\bar u)$, as in R223. Tacit conditions: a periodic box (otherwise $\Omega$ diverges on a plane wave) and $(\omega,\mathbf k)\ne0$, so that translations rotate $z$. Nondegeneracy and closedness are not used for one mode.

"LIN NEEDED (one mode)" is supported. The $\lvert\phi\rvert^4$ plane waves have the canonical $\Omega$, the energy generates, and the symplectic area of the family is the Noether $J=2a\omega r^2V$. $E=J\omega-agVr^4$.

### 2. The split row

Both splits are sound. Doubling keeps an invertible algebraic multiplier and first derivatives in the extended variables. $L_3$ keeps the variables. "First derivatives REDUNDANT" is proved: the two conditions used follow from self-adjointness for any order. In general the third condition ($\partial_vg$ symmetric) also follows, from the acceleration terms of $M_1+M_1^T=2\,dg/dt$.

One qualifier is missing. "No added variables" must mean the given variables. With $X=x-\dot y$ and $y$, the same number of variables has $L=\tfrac12\dot X^2+\tfrac12(\dot y^2-y^2)$ with an algebraic multiplier. The row should read "the given variables (none added, no velocity-dependent change)".

### 3. Damping

$({\rm tr}A)\,\Omega_0=0$ is a $2\times2$ identity. So the statement holds when the damped mode is the whole system, or for the restriction of $\Omega$ to that mode's plane. "Every invariant 2-form vanishes" is false in a larger system. A damped and an antidamped oscillator have a nondegenerate invariant form at rest that pairs the two (Bateman; in the script).

### 4. P122 and its registry

The paper says plainly, in the abstract, in "What this trade is" and in the final equations, that the body premises are stronger than an action. The registry says so too. Claims to tighten:

- Abstract: "The wave relations ... need a symplectic structure". Necessity is not shown; SYM is UNRESOLVED. Write "follow from a symplectic structure with its generators, shown for one linear mode".
- "GEN is needed" omits "for a given $\Sigma$". The paper also omits that $\Sigma$ is not unique and that SYM is unresolved.
- "For $\alpha\ne0$ ... P117 ... stated that an action forces $\beta=\alpha$": this is revision 1 of P117. Revision 2 no longer says it. F05.md has the same stale tense.
- "The space of constant matrices has dimension one and rank 9": write "the constant $M$ with $ME$ self-adjoint form a one-dimensional space, and its elements have rank at most 9".
- "Sarlet gave the conditions [2]": [2] is the Do–Prince survey. Caldirola and Kanai have no reference; mark this as memory.
- The wave section does not define $a$, $g$, $V$, $A$ and omits the periodic box.

### Corrections to R228, FR09 and P117

The new sentences are right: $\alpha\ne0$, $\beta\ne\alpha/2$ ($\gamma\ne-\alpha/2$ in P117), the source $T+(\gamma/2\alpha)\eta\,{\rm tr}T$, and what gauge invariance still does. They are consistent across R228/F01, R228/RUN-001, FR09, P117 (revision 2, final equations, registry) and `FINDINGS/EVIDENCE.md`. `atlas/README.md` line 2869 still reads "gauge invariance or an action gives gamma=0". It needs regeneration.

### First-round findings

| # | Status |
|---|---|
| 1 LIN and SYM | Resolved |
| 2 bundled row | Resolved; new qualifier in item 2 above |
| 3 phase-space action | Resolved |
| 4 domain of F04 separations | Resolved on the case page and in P122 |
| 5 derivative order | Resolved |
| 6 stronger, not weaker | Resolved |
| 7 $n=1$ | Resolved |
| 8 smoothness | Resolved |
| 9 definitional assertion | Resolved |
| 10 verdict vocabulary | Resolved |
| 11 $\alpha\ne0$, $\beta=\alpha/2$ | Resolved |

### Remaining items

| # | Class | Item |
|---|---|---|
| S1 | ERROR | `atlas/README.md` line 2869 keeps the corrected R228 sentence (outside this run). |
| S2 | GAP | Case table: "no added variables" needs "the given variables" (item 2). |
| S3 | WORDING | F05 damping statement needs the one-mode qualifier (item 3). |
| S4 | WORDING | P122 abstract "need"; GEN relative to a given $\Sigma$; SYM unresolved and $\Sigma$ not unique. |
| S5 | WORDING | P122 rank sentence; "P117 revision 1"; reference attributions; undefined symbols and periodic box. |
| S6 | WORDING | Case page uses "$C\not\Rightarrow B$" without defining B and C. |

Not checked: the P122 page layout, the STO search and the FR03 harmonic-clock remark.
