# R269 · FR48 · Review

Separate worker, 2026-12-24. Internal review, not peer review. The derivation below was done from [PLAN.md](PLAN.md) before the author's files were read. Checks: [review_independent.py](review_independent.py) (no import of the author's code).

## A. Independent derivation

Signature $(-,+,+,+)$, $c=1$.

**Vector, two derivatives.** Up to total derivatives, $\mathcal L=-\frac\alpha4F^2-\frac\beta2(\partial\cdot A)^2-\frac\gamma2A^2$. The parity-odd $\epsilon\,\partial A\,\partial A$ is a total derivative. One vector has no one-derivative Lorentz scalar. A mass for only some components is not Lorentz invariant.

- $\alpha\ne0$, $\beta\ne0$: $A_0$ has kinetic coefficient $-\beta/2$ and gradient coefficient $-(\alpha k^2+\gamma)/2$. The energy is unbounded.
- $\beta=0$: Maxwell or Proca. Bounded iff $\alpha>0$ and $\gamma\ge0$.
- $\alpha=0$: at most one scalar. It is healthy for $\beta,\gamma<0$. Pure $(\partial\cdot A)^2$ has no local mode.
- So bounded energy plus a massless helicity $\pm1$ mode gives Maxwell.

**Vector, any finite order.** Kinetic function $P_1(z)\theta+P_0(z)\omega$, $z=k^2$, $\theta+\omega=\eta$. Locality forces $P_0(0)=P_1(0)$. A massless helicity $\pm1$ pole gives $P_1(0)=0$. If $P_0\not\equiv0$, the exchange has either a double pole at $z=0$ or a simple pole with residue $\eta+g\,kk$. On the cone $\det(\eta+g\,kk)=-1$, so that residue is indefinite for every $g$. A positive spectral representation excludes both. So $P_0\equiv0$ as a polynomial: the whole quadratic action is gauge invariant, not only its pole. This needs that every state the field creates is admitted (finding 4).

**Tensor, massless.** Bounded energy in the helicity-1 sector needs $b=-2a$. The action then has transverse diffeomorphisms. The spin-0 velocity form has determinant proportional to $6b'-3(1-2a'+3a'^2)$ in the Alvarez et al. parameters. Its zero is the family without a scalar. It contains Diff (up to $h\to h+l\eta h$) and WTDiff. On one side the scalar is healthy, on the other it is a ghost. An $h^2$ term is allowed: with no scalar it forces $h=0$. That gives two more actions, one on each kinetic class.

**Tensor, massive.** The kinetic terms must satisfy the massless bound, so $b=-2a$. In spin 0 the pencil is $zQ+M^2R$. A healthy kinetic form $Q$ would need $b'>(1-2a'+3a'^2)/2\ge1/3$ and $b'<1/3$ at once. So a pencil of degree two always has a ghost, and $\det Q=0$. Then $Q$ has rank one and the unhealthy sign. A pole survives unless the mass form vanishes on the null direction of $Q$. That is Fierz-Pauli in the Diff class. In the Weyl class the null direction drops out and the ghost stays. So a massive spin 2 gives Fierz-Pauli only, up to the redefinition.

**Interaction.** A Maxwell left side forces $\partial\cdot J=0$. For $-\frac14F^2-\lambda(A^2)^3$ the energy is $\frac12(\pi^2+B^2)+\lambda X^2(\mathbf a^2+5\phi^2)\ge0$, $X=A^2$. The constraint $\nabla\cdot\pi=6\lambda\phi X^2$ has up to several roots. Short waves are superluminal.

A stronger statement holds. Take any analytic potential $V(A^2)$ with $V'(0)=0$ and $V'=cX^n+\dots$, $n\ge1$. The characteristic cone is $V'k^2+2V''(A\cdot k)^2=0$. For small spacelike $A$ this gives $k^2\simeq-2n(A\cdot k)^2/X<0$ when $A\cdot k\ne0$. That is faster than light, for either sign of $c$. So **every** massless potential model of one vector is superluminal near the vacuum. Choosing another potential cannot repair the countermodel.

**Mass and price.** Proca and Fierz-Pauli remain. The massless limit of the massive tensor keeps a scalar. For one vector with no other field, a free identity and $m=0$ are the same condition. This says nothing about an interacting identity.

## B. Findings

1. **ERROR. The relativity countermodels do not break relativity** (F01 countermodels; F04 §4; FR48 rows REL, vector and tensor). $\frac12\sum_\mu[\dot A_\mu^2-(\nabla A_\mu)^2]$ is Lorentz invariant: the four fields are scalars. What it breaks is VPT (the four-vector law), or MSL if helicity is read from that law. The verdict NEEDED can be kept with a real witness. For the vector take $\frac12\dot{\mathbf A}^2-\frac{c_T^2}2(\nabla\times\mathbf A)^2-\frac{c_L^2}2(\nabla\cdot\mathbf A)^2$ with $c_L\ne0$, $c_L\ne c_T$. It has positive energy, massless helicity $\pm1$ and no gauge symmetry. For the tensor take $\frac12\dot h_{ij}^2-\frac{c^2}2(\partial_kh_{ij})^2-\frac{c'^2}2(\partial_ih_{ij})^2$.
2. **ERROR. Sign of the trace equation** (F01 §4.2). The note has $2\kappa\Box h=\nu h$. It must be $2\kappa\Box h+\nu h=0$. The table ($m^2=\nu/2|\kappa|$) and F01.py are right.
3. **ERROR in a reason; the conclusion stands** (F01 §4.3). "Its $nn$ entry is $-\kappa$" holds only at $c=2a$. In general $K_{nn}=a-c-d=-\kappa+3(2a-c)^2/(8a)$. Since $a<0$, $K_{nn}\le-\kappa$, so the sign argument survives. F01.py checks only the sign at $c=0$.
4. **GAP. A premise is missing: all states are admitted** (ALLS in premises.json). $-\frac12\partial A\,\partial A$ with the condition $\partial\cdot A^{(+)}|\psi\rangle=0$ has no negative probabilities among physical states. Its action is not gauge invariant. F01 mentions this in the countermodels. The premise table, F04 §1 and the case page do not list it. "No negative probabilities" alone is not enough. The same applies to the classical route: BND is on all solutions, with no side condition.
5. **GAP. The interaction verdict is stronger than its witness.** (a) The model is classical. PSN, "no negative probabilities", is not shown for it: the third mode has no quadratic term at the vacuum. (b) The constraint is not unique, so there is no well-posed start. (c) It is superluminal, and by §A so is every potential model. The short answer says "The demands do not force the symmetry to survive interaction". The plan's demands include locality, relativity and positive norms. Recommendation: verdict **UNRESOLVED** in the case page. If the row keeps "NEEDED within this list", following FR24, the short answer must say that the only example found is classical, superluminal and without a unique evolution. Premise FIN gives an invariant speed. It does not forbid faster signals.
6. **GAP. The LIN row has the same weakness.** It reads NEEDED, "initial-value problem not examined". F02 §2 did examine it for this model: the constraint is not unique. By §A, no potential model avoids superluminality. Qualify the row as the IDN row is qualified.
7. **GAP. Premises missing from the short answer.** The classical vector statement needs two derivatives (row "FST, classical route" is UNRESOLVED). So does the whole tensor statement. The first and third paragraphs do not say it. The parenthesis "(in quantum terms: ...)" joins two routes with different premises. "No other field" is also needed (finding 8).
8. **GAP. The price.** "Identity and masslessness are equivalent" needs one potential and no other field. F03 §1 gives the counterexample itself: Stueckelberg has an identity and a mass. It also needs a nonzero $F^2$ term. "One for one" leaves out VPT, which is tagged new and must be counted under the plan. IDN is the survival of the identity under interaction. MSL replaces only the free symmetry. It does not replace IDN at all. The case page's "For free vectors" sentence is right in that narrow sense.
9. **WORDING. "Three actions"** (F01 §4.2, FR48 §2). An $h^2$ term can be added to the Diff kinetic term or to the Weyl kinetic term. These are different actions. There are two without $h^2$ and two with it, each class up to redefinitions where they apply. Say "at least three kinds" or list four.
10. **GAP. Scale freedom does not replace IDN by itself.** FR06 also uses analyticity, an $F^2$ term and light alone. The short answer names only "no built-in scale" ("light alone" is there).
11. **WORDING. Graviton bound.** $2.42\times10^{-23}$ eV is confirmed in the current arXiv PDF. The same text gives the earlier GWTC-2 bound as $3.09\times10^{-23}$ eV. The PDG value $1.76\times10^{-23}$ eV is the unrevised GWTC-2 number. Say so, or drop it. The photon bound $10^{-18}$ eV is confirmed on PDG. Its reduced Compton wavelength is $2.0\times10^{11}$ m.
12. **WORDING. What carries the all-orders claim.** The whole-action result is F01 §2, which rests on Källén-Lehmann (not opened). F01 §3, the representation argument, only explains why a potential needs a redundancy. It concerns the states, not the action. The Weinberg link in sources.md is a search URL. RUN-001 should say that "gauge invariance" holds at any finite order, not "$-\alpha F^2/4$": F01 §2 does not analyze complex roots.
13. **WORDING.** F01 should say that parity-odd two-derivative terms are total derivatives and that no one-derivative term exists. FR48 should explain "identity" at first use. "Three quarters of the identity" is a slogan; say "three of the four gauge functions".

Not checked: positivity of the massive Fierz-Pauli energy for all solutions (standard), the CLT theorem, the two-form and STO remarks.

## C. Verdict on every premise row of FR48 §2

| row | author | reviewer |
|---|---|---|
| free vector: gauge symmetry, given the rows below | REDUNDANT | Agree, with "all states admitted" and "no other field" added |
| MSL (vector) | NEEDED | Agree (Proca) |
| BND (classical) | NEEDED | Agree |
| PSN | NEEDED | Agree, with ALLS stated |
| REL (vector) | NEEDED | Verdict right, witness wrong (finding 1) |
| FST, given PSN | REDUNDANT | Agree, under Källén-Lehmann as an imported theorem |
| FST, classical | UNRESOLVED | Agree |
| LOC; ACT; VPT; HOM; finite $c$ | UNRESOLVED | Agree |
| free tensor: MSL | NEEDED | Agree |
| free tensor: BND | NEEDED | Agree |
| free tensor: REL | NEEDED | Verdict right, witness wrong (finding 1) |
| free tensor: FST | UNRESOLVED | Agree |
| full symmetry: HL2 | NEEDED | Agree. It removes the scalar and is not sufficient |
| LIN | NEEDED | Within this list only; UNRESOLVED for well-posed causal theories (finding 6) |
| conserved source: MSL | NEEDED | Agree |
| conserved source: BND | NEEDED | Agree |
| SADD | UNRESOLVED | Agree |
| IDN, one field | NEEDED within list | UNRESOLVED (finding 5) |
| scale freedom in place of IDN | NEEDED | Holds classically within FR06's set (the witness keeps its $F^2$ term and analyticity); same health warning |
| IDN, given FR06's set | REDUNDANT | Agree (FR06's result) |
| IDN, several fields | NEEDED within FR24's list | Agree as quoted; not re-derived |

## D. Weakest step

The claim that interaction does not force the identity. It rests on one classical model that is superluminal and has no unique evolution. The free-field results are sound once "all states admitted" is stated. The massless tensor split and "Fierz-Pauli only" were confirmed independently.

## Second round

2026-12-24. Read: the revised F01-F05, RUN-001, sources, [FR48](../../reconstruction/FR48.md) and [P158](../../papers/P158/paper.pdf) (all 8 pages). `check.py` passes. [review_independent.py](review_independent.py) has new checks for this round. The first round above is unchanged.

### 1. Relativity witnesses

The new actions do break relativity (two wave speeds). They have positive energy, gapless waves of highest helicity, two derivatives and no side condition. Two repairs are needed.

- **The dropped components.** In the vector witness $A_0$ is absent. If it is a component, its field equation is $0=0$, and $\delta A_0=\partial_t\lambda$ leaves the action unchanged. By the page's own definition that is an identity. If it is not a component, VPT is broken too. The same holds for $h_{0\mu}$. Adding healthy own terms, such as $\frac12\dot A_0^2-\frac{c_0^2}2(\nabla A_0)^2$, cures both. The verdicts NEEDED stand.
- **The tensor condition.** $c'\ne0$ is not stated (F01, P158). At $c'=0$ there is one speed, the components are relativistic scalars, and relativity is not broken. This is the error of the first round again.

Removing REL also removes FIN, "one finite invariant speed". That is harmless, since FIN is part of relativity here.

### 2. All states admitted, tensor

Correct. The action $b=c=0$, $d=-a/2$ is not transverse invariant. On waves that obey the harmonic condition, $h^*\!\cdot h-\frac12|{\rm tr}\,h|^2=\frac12|h_{11}-h_{22}|^2+2|h_{12}|^2$. So the selected states have no negative energy and only helicity $\pm2$. Without the condition the form is indefinite. The model keeps relativity, masslessness, two derivatives and one field.

### 3. Converse row

Correct. The Stueckelberg action is local, relativistic, has bounded energy and the symmetry, and has a mass. It breaks only "no other field". The converse also needs $\alpha\ne0$; F04 and P158 say so.

### 4. Interaction

The rows are now UNRESOLVED and match the evidence. FR48 §2 and F02 claim no more than the potential lemma and the one model support. FR24 is quoted with its classical list. One sentence in the P158 abstract is too wide (item B below).

### 5. Price

Right as written: "massless" replaces the free symmetry of one vector potential; IDN and GIT stay; nothing leaves the list. One bookkeeping point for the coordinator. In premises.json, VEC already reads "Light is one vector field with transverse waves and no other field present", and LGT already reads "Light is massless and moves on the shared cone". This run uses VEC for "no other field" only and adds MSL and VPT. For light, MSL and VPT largely overlap LGT and VEC. The count errs on the safe side, but the keys should not get two meanings.

### 6. Short answer and paper

Every NEEDED premise is named. The first two paragraphs can be read without knowing the project. Remaining problems are listed below.

### First-round findings

| finding | state |
|---|---|
| 1 relativity witness | resolved in substance; repairs in §1 |
| 2 sign of the trace equation | resolved |
| 3 $K_{nn}$ | resolved (note, F01.py, P158) |
| 4 all states admitted | resolved, vector and tensor |
| 5 interaction verdict | resolved |
| 6 LIN row | resolved |
| 7 premises missing from the short answer | partly: the tensor sentence still omits two derivatives |
| 8 price | resolved; the new short-answer sentence on the converse is wrong (item A) |
| 9 four kinds of action | resolved |
| 10 FR06 premises | resolved |
| 11 graviton bound and wavelength | resolved |
| 12 what carries the all-orders claim | resolved; the Weinberg record was opened and matches |
| 13 wording | resolved |

### Remaining items

- **A. ERROR** (FR48, short answer): "With the symmetry given, light is massless only if no other field is present." This says that massless light excludes other fields. That is false. The result is the reverse: with the symmetry, light is sure to be massless if no other field is present; a second field can give it a mass. Suggested: "With the symmetry given, light has no mass if no other field is present; a second field can give it one."
- **B. GAP** (P158 abstract): "the potential models that lack the symmetry are faster than light." Proca lacks the symmetry and is not. The lemma covers massless analytic potential models. Say so.
- **C. GAP** (FR48 second paragraph, P158 abstract, RUN-001 F01): the tensor result needs two derivatives (row FST is UNRESOLVED) and all states admitted. The paragraph names neither two derivatives nor "one field".
- **D. GAP** (FR48 third paragraph): "A massless, linear light field with bounded energy does need a conserved source." It also needs SADD, that the source leaves light's own terms unchanged, which is UNRESOLVED, and the coupling $J\cdot A$. The classical route also uses two derivatives. The P158 final-equations page F05 omits bounded energy, without which the statement fails.
- **E. GAP** (F01, F04, P158): the dropped components in the two relativity witnesses (§1).
- **F. GAP** (F01, P158): state $c'\ne0$ for the tensor witness (§1).
- **G. WORDING** (FR48 short answer): "No other field may be present" reads as proven necessary, but VEC is UNRESOLVED there; write "is assumed". "The demands" and "for the converse" need plain words, for example "these conditions" and "for the reverse step, from symmetry to no mass".
- **H. WORDING**: the VEC key (§5).

### Weakest step

Unchanged in kind: interaction. It is now reported as unresolved, which is what the evidence allows. Among the claims that remain, the weakest are the two relativity witnesses as written (E, F). Both are easy to repair.
