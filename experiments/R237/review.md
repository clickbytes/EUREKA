# R237 internal review

2026-12-24 · [Plan](PLAN.md) · [checks](review_independent.py). Separate worker, not peer review. The targets were derived from the plan before the notes were opened.

**Outcome.** CONDITIONAL stands. The main algebra is correct. One REDUNDANT claim is wrong (the cone of $h$), the replay currently fails, and two statements about what is derived are stronger than the proofs.

## Errors

**E1. The cone of $h$ is not derived (F01, FR17 row "boosts", RUN-001).** F01 defines ONE as "all parts share the cone of $h$" and calls it redundant. The proof shows only that the *matter* parts share one cone $\eta_m$. It never uses the cone of the free action of $h$. Countermodel: take the Fierz–Pauli action on $\eta_h={\rm diag}(-c_h^2,1,1,1)$ and matter on $c=1\neq c_h$, with $J^{\mu\nu}=\kappa\sum T^{\mu\nu}$. The linearized Einstein operator of $\eta_h$ is identically divergence-free and gauge invariant for every $c_h$, and $J$ is conserved and symmetric. So ACT, LOC, GI, LCP and LNK hold, and boost invariance fails (check 1). Keep "matter cones coincide". State the cone of $h$ as a premise, or as UNRESOLVED until a second-order argument is given.

**E2. Replay fails.** `check.py` stops in F05.py. It reads files that other work is editing: `premises.json` (now contains MIN, so `assert not set(new) & set(prem)` fails), `R231/ledger-changes.json` (no key `new_entries`; the key is `entries`) and `R231/F01.md` (the text says "range 23 to 35", not "21 to 35"). `verification.txt` still says PASS. Pin a snapshot or drop these assertions. They test bookkeeping, not a claim. Out of scope but visible: SYNTHESIS.md says 21 to 35 and R231/F01 says 23 to 35.

## Gaps

**G1. What F04 derives.** Under ONF, MIN, LOC and covariance, the matter action of species $a$ is a functional of $\psi_a$ and $g$ with no derivative of $g$ beyond the covariant one. That already says that all matter sees one $g$. The lemma adds only that a hidden species tensor built from $g$ alone, $F_a(g)$, is $c_ag$. The lemma is correct; $c_a>0$ follows from the signature. So "one metric" is chiefly contained in the premises. Spin 2 contributes (i) one symmetric gravitational field and (ii) general covariance, both through the imported deformation theorem. Say this in F04, F05 and the first answer of FR17.

**G2. The redundancy of lowest-order universality is circular.** F04 defines SLF with "one transformation law shared by gravity and all matter". That is $\kappa_a=\kappa_h$. F01 defines SLF differently (gauge symmetry to second order, each species with its own $g_a=\eta+\kappa_ah$). Use one definition. The row should read "contained in SLF".

**G3. Premises of the second-order step.** The algebra $\sum\kappa_a(\kappa_a-\kappa_h)\Gamma^{(1)}T_a=0$ is correct, and $O(h^2)$ terms of $g_a$ do not enter. It assumes (i) exact covariance of the gravity side in $g_h$ and (ii) each sector covariant in its own $g_a$. (ii) is an assumption about matter; "the gauge symmetry survives" does not give it. The separate law $\partial\mathfrak T_a+\Gamma[g_a]\mathfrak T_a=0$ holds only for sectors that do not interact, so apply the step to linked blocks. A shorter route uses closure of the transformations: $\delta\psi_a=\kappa_a\xi\cdot\partial\psi_a$ closes only if $\kappa_a^2=\kappa_a\kappa_h$. State which is used. $\kappa_a=0$ stays allowed.

**G4. "Predicts $\eta=0$" (F05) needs point, spinless test bodies.** A finite body in a minimally coupled theory has effective worldline terms in the curvature (tidal response), and spin couples to curvature (standard results, sources not opened). The $R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}$ term of F04 is of the tidal form. So MIN is a statement about elementary fields or point bodies, and a small composition dependence from size is not evidence against MIN for the constituents.

**G5. ONF as worded excludes the Higgs field.** "No field other than the gravitational one sets the matter couplings" is false in the Standard Model. Say "no other field that varies over the domain" or "long-range".

**G6. The trade with R231.** R231/F01 steps 8 and 9 already read MET as "matter sees geometry only through $g$". That contains MIN. The R231 count of 26 does not include a MIN row. So "26 would become 25 if the list must contain MIN anyway" is not supported. Deriving MET from a set with MIN swaps one row for one at best. MET also needs MTO, NBG, NOF and LOC, and NOF (no force) is not the same statement as ONF (no other field). FR17 §4 states the derivation without these two reservations. **The joint count does not change.**

**G7. Helicity 3 and higher.** The gauge parameter is traceless, so the condition is $\sum\eta g\,p^\nu p^\rho=c\,\eta^{\nu\rho}$, not zero. F02 and F02.py set $c=0$. The conclusion survives: for the elastic witness the only solution is $g=c=0$ (check 3). Say "generic momenta".

**G8. Species basis.** $J=\sum\kappa_aT_a$ is diagonal by assumption. For degenerate masses a matrix $\kappa_{ab}$ is possible, and "linked" depends on the basis: $(\phi_1+\phi_2)^4+(\phi_1-\phi_2)^4$ is decoupled after a rotation (check 5). For the trace of a sum of several potential terms with separate weights, add one line: distinct monomials give independent derivatives.

## Wording

- W1. F01 matrix, transverse theory: it allows unequal trace couplings $\lambda_a$ and an offset of $\kappa_{\rm int}$. The matter $\kappa_a$ of linked fields stay equal (check 4). The countermodel breaks "one coupling strength", not "one $\kappa$". Write the target that way. Its trace mode is an added scalar.
- W2. FR17 first sentence: "everything that shares energy and momentum" is too broad for listed events. The condition is rank $N-1$ (R223 collinear examples). It is automatic for potential-coupled fields.
- W3. ONE means three things: ledger (one $K$ and symmetry), F01 (cone of $h$), F02 (Lorentz-invariant S-matrix). Use separate keys.
- W4. F05 says RAT is "contained in ONF". Model 2 keeps ONF and breaks RAT. Write "ONF with MIN".
- W5. F03, two massless tensors: the exit also breaks LNK. Interacting matter couples to one combination only.
- W6. The preferred-frame tensor of F02 couples to $T^{ij}$ only. Bodies at rest do not attract in it. It is a valid model against "one $g$" in the listed premises, with helicities 1 and 0 as stated, but it says nothing about fall. F03 adds a separate potential for that and says it drops GI.
- W7. LCP excludes non-linear-in-$T$ curvature terms by its own definition ($J$ linear in part stresses), yet a matrix row varies them. Define the row as dropping LCP.

## Attacks that failed

- F01 lemma and its identity with R223/F03: correct ($q_i=n_ik_i$, $c_i=\lambda_i$).
- Potential coupling: $Q_a=V_{,a}\partial\phi_a$, $Q_{\rm int}=-\sum Q_a$; rank is full. Trace terms vanish for massive scalars.
- Curvature mass term: exactly covariant, no new field, no term linear in $h$, sign and $288\,\ell^4M^2/r^7$ correct at first order (check 6). Equal fall of point bodies fails. It is consistent as a perturbative (effective) term; no second-order field equation is in the F04 premise list.
- Scalar, massive tensor, bimetric exchange factors: correct.
- Graviton exchange supplies the link: the residue $\propto g_ag_b[2(p_a\cdot p_b)^2-m_a^2m_b^2]$ is nonzero for massive legs.
- Weinberg's theorem: the abstract (seen through a search result, [APS](https://link.aps.org/doi/10.1103/PhysRev.135.B1049)) states Lorentz invariance, pole structure, zero mass and spin, and equality of gravitational and inertial mass. The full paper was not opened by the author or by me. Helicity 1 and 2 algebra is correct.

## Verdict per FR17 row

| premise | author | review |
|---|---|---|
| massless tensor, full gauge symmetry | NEEDED | agree (massive model; see W1) |
| massless helicity 2 | NEEDED | agree |
| boosts, S-matrix route | NEEDED | agree (W6) |
| boosts, field route | REDUNDANT | **disagree** for the cone of $h$ (E1); agree for matter cones among themselves |
| every species couples | NEEDED | agree |
| linked, linear order | NEEDED | agree; the premise is rank $N-1$ |
| linked, given second order or exchange | REDUNDANT | agree for $\kappa_a\ne0$, under G3 |
| self-consistent completion | NEEDED | agree; the $h_{\mu\alpha}h^\alpha{}_\nu$ model is test matter only (its source is not conserved at second order) |
| no curvature couplings | NEEDED | agree (point bodies) |
| no other field | NEEDED | agree (G5) |
| lowest-order universality | REDUNDANT | true but contained in SLF (G2) |
| curvature terms in the source | REDUNDANT charge / NEEDED local | agree |
| other tensors, FAC, CON, ACT, LOC | UNRESOLVED | agree |

## Second round

2026-12-24. Same reviewer. The author's corrected F01–F05, RUN-001, FR17 and P126 were read. Checks 7–10 were added to [review_independent.py](review_independent.py). `check.py` passes.

**Outcome.** CONDITIONAL stands. The new second-order step is correct. It changes what may be said about "one metric": part of the first-round G1 no longer holds, and two sentences now contradict the author's own countermodel.

### The second-order step (F01)

Correct under its premises.

- Step 1: the covectors that annihilate every trace-free $X_\mu{}^{\alpha\beta}$ are $\delta^\mu_{(\alpha}B^\nu{}_{\beta)}$. Step 2: symmetry of $S$ for every $\mathfrak T$ gives $B=\lambda 1$. Step 3: ten field components make $\partial g/\partial h=\lambda(h)1$ integrable only for constant $\lambda$. Step 4: $D_\lambda$ is free.
- **Normalization.** $\kappa_ag_a^{-1}=\kappa_hg_h^{-1}$ gives $\kappa_h\eta_a=\kappa_a\eta_h$, so $g_a=(\kappa_a/\kappa_h)g_h$. $\kappa_a=\kappa_h$ and $c_a=c_h$ follow because F01 writes $g_a(0)={\rm diag}(-c_a^2,1,1,1)$. State this with the premise (check 8).
- **GEN does not hide the conclusion.** It says nothing about $h$, $g_a$ or $\kappa_a$. It can be met: for a collisionless gas in flat space, superposed streams span all 36 components of $\partial_\mu T^{\alpha\beta}$ that conservation allows (check 9, exact rank). So "GEN is not proved" can be narrowed to single fields. This supports GEN at the flat point only, which is what the leading order uses.

**The starred verdicts** (LNK and CNH redundant, universality redundant) **survive**, as statements about blocks that already have one metric each. See N1.

### The rejected G3 sentence

The author is right and my sentence was wrong. $g_a=\eta+\kappa h+q(h,h)$ changes the source $M\mathfrak T$ by $2qh\mathfrak T$. Its divergence contains $2q\,\partial h\,\mathfrak T$, which has the order of $\Gamma\mathfrak T$ (check 7). The redone step removes such terms. G3 is otherwise met.

### The cone of $h$

Correct. The linearized operator of $\eta_h$ is identically divergence free and $J$ is conserved and symmetric for every $c_h$. The F01 matrix row "CNH: NEEDED for $h$ to share the matter cone" has the premise as its own target. Write "not derived at linear order".

### New findings

**N1 (GAP, the most important).** The all-orders premise gives each *non-interacting block* one tensor $g_a$. A block is a whole linked set. So the step never derives that two species which interact share a metric at all orders; it assumes it. Since ordinary matter is all linked, "one metric" for ordinary matter is an input. What is derived is that each block metric equals $g_h$, hence that separate blocks agree, and that model-1 functions of $h$ are excluded. Linear order does derive equal $\kappa$ inside a block for potential couplings. FR17, the abstract, A05 and the F04 display do not say this. Add one sentence, for example: "The argument assumes that species which interact already share one geometry; it shows that this geometry is the field's own." A block with several tensors is untested: UNRESOLVED.

**N2 (ERROR, partly caused by my G1).** F04 "How much this says", F05, FR17's short answer, the P126 abstract, F05 box and README, and registry F05 say that "one metric" is mostly contained in no other long-range field, no curvature couplings and locality. Model 1 satisfies these (MIN, LOC, ONF, one tensor per block) and has species-dependent metrics. The premises now allow each block any algebraic $g_a(h)$ with the flat background; the consistency step removes that freedom. My G1 applied to covariance under one shared law, which is only the F04 lemma. The accurate statement is N1: what is contained in the premises is one metric *per linked block*.

**N3 (ERROR).** "Constant ratios of rest energies and the absence of other forces follow from A05" (P126), "contained in ONF with MIN" (F05 table) and "RAT and NOF follow from ONF together with MIN" (F04). Model 1 keeps A05 and has $g_{00}$ that differs between species at order $h^2$ (check 10). The statement needs SLF and GEN too. My W4 asked only for MIN and was not enough.

**N4 (WORDING).**
- FR17 first sentence: "massless spin-2 field" needs "with its full gauge symmetry". The transverse theory is massless and allows unequal strengths. "Linked" is not explained to an outside reader. A second field "can let" bodies fall differently; with equal charges it does not.
- FR17 display: the three equations come from three premise sets, and $g_a=\eta_a+\kappa_ah$ is shown without any. Label them. "STO" and "F03 §2" are not readable without the project.
- FR17 §5 and P126: "separated by light" for the massive tensor holds at linear order; screening was not examined (F03 says so).
- P126 final equations: the F04 heading omits "one metric per linked block" and "no other long-range field". In the comparison table, "one $\kappa$, yes" holds at linear order only.
- P126 F03: "$1+\frac43(M_f^2/M_g^2)e^{-mr}$ within one sector" is sector 1 only; sector 2 has $M_g^2/M_f^2$.
- F03 still uses the key ONE for broken boosts and "ONF (no other field)".

No other claim in FR17 or P126 was found to exceed the evidence. The short answer "only partly" is right. Its stated reason needs N1 and N2.

### First-round findings

| finding | state |
|---|---|
| E1 cone of $h$ | resolved |
| E2 replay | resolved |
| G1 what F04 derives | applied; superseded by N1 and N2 |
| G2 SLF, circularity | resolved |
| G3 second-order premises | resolved; my sentence on $O(h^2)$ withdrawn |
| G4 point bodies | resolved |
| G5 long-range field | resolved (F03 table not updated) |
| G6 trade with R231 | resolved |
| G7 helicity 3 | resolved |
| G8 species basis | resolved |
| W1, W2, W5, W6, W7 | resolved |
| W3 key ONE | open in F03 |
| W4 ONF with MIN | applied; see N3 |

**Remaining.** ERROR: N2, N3. GAP: N1. WORDING: N4.

## Third round

2026-12-24. Same reviewer. Scope: the subsection of F01 "Interacting species need not be assumed to share a tensor", and N1–N4 in FR17 and P126. Checks 11–13 were added to [review_independent.py](review_independent.py).

### Verdict

**Correct with a stated extra premise.** The conclusion holds when each species has a non-degenerate gradient term, for example canonical scalars, $\mathfrak T_p$ being then built from $\psi$ and $\partial\psi$. With that premise GEN need not be assumed. As written, the proof has one gap (T1).

### Attacks

- **On shell.** The force law $\partial\mathfrak T_p+\Gamma[g_p]\mathfrak T_p=g_p^{-1}F_p$ has the right sign. The source $\sum M_p\mathfrak T_p-2\,\partial W/\partial h$ has the right factor. $W$ may be any density in $\psi$ and $h$.
- **Genericity for one field per species.** The field equation fixes only the trace of the Hessian. The trace-free Hessians alone give all shifts: $M\,\partial\mathfrak T=0$ for them has a four-dimensional solution space per index $\nu$, which is $M=\delta B$ (check 11). The degree-two part of $\mathfrak T$ spans all ten symmetric tensors (check 12). So steps 1–4 hold with a single scalar in each species. Interaction terms do not enter, because $W$ has no derivatives. The limit "GEN is not proved for single fields" can be removed for canonical scalars.
- **Mixed derivative.** $\kappa_pg_p^{-1}W_{,ij}=\kappa_qg_q^{-1}W_{,ij}$ follows from differentiating the gradient-linear condition twice. A coupled and an uncoupled species cannot interact.
- **Two scalars.** $V=\lambda\psi_1^2\psi_2^2$ with $g_2-g_1\neq0$, a model-1 term, a conformal factor $\Omega(h)$ or an interaction written in one species' tensor all fail. No counterexample was found among canonical scalars.
- **Where the premise matters.** A scalar kinetic term $\sqrt{-g}\,(g^{\alpha\beta}\partial_\alpha\psi\partial_\beta\psi)^2$ is Weyl invariant in four dimensions. Then $g_p=\Omega(h)g_h$ gives the same action, so $g_p=g_h$ holds only up to that invariance. The same applies to light, which is outside this step. This is not a physical counterexample.

### Findings

**T1 (GAP, proof text).** (a) GEN "per species" treats $\mathfrak T_p$ as independent of $\psi$ and $\partial\psi$. For finitely many scalars it is a function of them. (b) "The terms in $\partial h\,\mathfrak T_p$ are even in the gradients" omits other even terms: $-2(\partial_h W^{\mu\nu})\partial h-2\Gamma[g_h]W^{\mu\nu}$, of degree zero (check 13). Repair: separate by degree in $\partial\psi$. Degree two gives $\kappa_p(\Gamma[g_h]-\Gamma[g_p])\mathfrak T_p^{(2)}=0$ and hence $\kappa_p=0$ or $g_p=g_h$, using check 12. Degree one gives the author's condition on $W$. Degree zero is a further condition on $W$ and on species potentials. With the other two it says that the $\psi$-independent remainder is covariant too, so the interaction of coupled species is covariant in $g_h$. It does not weaken any conclusion.

**T2 (WORDING).** The premise "non-degenerate gradient term" should be listed, and "scalar fields, derivative-free interactions" kept in the verdict rows. After T1 the step counts as reviewed; FR17, P126, registry F04 and README still say "not reviewed".

**T3 (WORDING).** P126 F05 and F05.md say "one metric" also follows without spin 2 from "general covariance ... locality". By N2 this needs one shared transformation law and no fixed background. F05.md names NBG; P126 should say "no fixed background" too.

### N1–N4

| finding | FR17 | P126 |
|---|---|---|
| N1 shared tensor inside a block | resolved | resolved (abstract, A05, F04 display, registry) |
| N2 "mostly contained in the premises" | resolved | resolved; see T3 |
| N3 ratios and forces need SLF and GEN | resolved | resolved |
| N4 wording | resolved | resolved; F03 keys also fixed |

RUN-001 keeps the older sentences in its history tables, followed by their corrections. That is acceptable.

**Remaining.** ERROR: none. GAP: T1. WORDING: T2, T3.
