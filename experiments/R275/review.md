# R275 · FR52 · Independent review

2026-12-24. Targets F01 to F04 were derived from [PLAN.md](PLAN.md) before the author's notes were read. Checks: [review_independent.py](review_independent.py) (ends in PASS). The author's `check.py` also passes (under 3 s). This is an internal review by a separate worker, not peer review.

## Own derivation, in short

- F01. Linear, norm-preserving evolution with a generator $G=\mathrm{Op}^w(H_\lambda)/\lambda$, $H_\lambda$ real in a symbol class uniformly in $\lambda$, gives transport of observables along the flow of $H$ at fixed time (Egorov). The phase-space action follows. A Lagrangian needs $\det\partial_p^2H\ne0$, no hidden variables and localized states.
- F02. All flows of smooth symbols occur. A date-free regular symbol preserves volume, so no attracting rest point. A law without a first-order Lagrangian can still occur with non-commuting coordinates.
- F03. Free modes carry over. Interaction needs a constructed theory and a limit theorem.
- F04. An action for a linear wave is the same as a conserved positive form. Which form is extra data.

These agree with the author's main line. The differences are below.

## Findings

1. **ERROR. FR04 replacement (F04).** "The FR04 countermodel $E'=\omega^3J$ breaks EGN" is false. NRM does not say which norm. The wave with $E'=E[\partial_t\phi]$ also preserves $\psi^\dagger M'\psi$ with $M'=\omega^2M$, and $E'$ is the generator in that norm. So LIN, NRM and EGN all hold, with $J'=\omega^2J$ and $E'=J'\omega$. [R233/F05](../R233/F05.md) says exactly this ("$\Sigma$ is not unique"). "$E=J\omega$ follows" is then a definition of $J$ unless $J$ or the norm is fixed independently. That is a further premise. The assertion `w**3*J - w*J != 0` in F04.py does not test the claim. (E5.)
2. **ERROR. EGN redefined.** The ledger key EGN reads "The energy is a constant times the generator". F02 reads it as "energy and momentum are one constant ... for all species". FR04 also concludes $\mathbf P=J\mathbf k$, which the ledger EGN does not give. The route needs a momentum premise (and translations, HOM).
3. **ERROR. "1D drag $-\gamma\dot x$ is excluded by item 1" (F02).** Item 1 needs an asymptotically stable rest point. Pure drag has a line of rest points. For $\dot x>0$ it even has a regular date-free action, $L=v\ln v-\gamma x$ (in [R233/F02](../R233/F02.md)), with $H=e^{p-1}+\gamma x$. Here $p$ only decreases, so $e^{p-1}$ can be continued with bounded second derivatives above the start. So drag with positive velocity arises under list C. Friction is excluded near rest states (the volume argument can be extended to a line of rest points), not in general. (E2.)
4. **ERROR. "$\ddot x=-\dot y$, $\ddot y=-y$ has no Lagrangian in $(x,y)$ at all" (F02).** R233/F02 excludes a first-order $L$ and any algebraic multiplier. The same note gives a second-order Lagrangian $L_3=\tfrac12(\dot x-\ddot y)^2+\tfrac12\dot y^2-\tfrac12y^2$ whose equations are equivalent to the law, in $(x,y)$. Say "no first-order Lagrangian, with any multiplier". The case page words "laws with no action" need the same limit. (E3.)
5. **ERROR. RUN-001, F02 line.** "Laws without an action arise when ... EGN is dropped, each with a model." Most models do not give such a law. GRP, HOM and EGN give laws with an action. SLS, ONC and PKT give no single law. HSR gives a first-order law. NRM gives no second-order law. The last sentence of the case-page answer has the milder form of this.
6. **GAP (serious). SLS as written does not carry Result A.** "$H_\lambda\to H$ with error $O(\lambda)$, $H$ smooth, derivatives of order $\ge2$ bounded" puts no condition on the derivatives of $H_\lambda$. Take $H_\lambda=p^2/2+\lambda\cos(x/\lambda)$. It is real, within $\lambda$ of $p^2/2$, linear, norm preserving, one component. The generator couples wave numbers $\pm1/(2\lambda)$ resonantly with strength $1/2$. A wide packet with $p=+1/2$ has $p\simeq-1/2$ at $t=\pi$, up to errors that vanish with $\lambda$ and the inverse width. The flow of $H$ keeps $p=+1/2$. So Result A is false under this reading. The condition needed is uniform: $H_\lambda=H+\lambda H_1+\lambda^2R_\lambda$ with bounds on **all derivatives** of $R_\lambda$, bounded first and higher derivatives of $H_1$, uniform in $\lambda$ and in $t$ on compact intervals. Observables need all derivatives bounded. (E1.)
7. **GAP. Theorem and its scope.** The theorem cited is Egorov. For $H$ with quadratic growth the form needed is, from memory, Bouzouina and Robert (2002); source not opened. A compactly-supported or bounded-symbol version does not cover $p^2/2$. For date-dependent $H$, essential self-adjointness at each date does not by itself give a propagator, so "reversibility is redundant" needs a further standard result.
8. **GAP. PKT is not defined.** Result B needs the variances in $x$ and $p$ to vanish with $\lambda$ (a probability statement alone does not control means of unbounded observables). PKT must be a condition on the **initial** state. Otherwise the SLS step model and the ONC model also break PKT, since each splits one packet into two, and then they do not keep all other listed premises.
9. **GAP. EGN countermodel.** The two-species model is a one-$\lambda$ model: $i\lambda\partial_t\psi=\mathrm{Op}^w(H)\psi$ with $H=p_1^2/2m_1+r\,p_2^2/2m_2+V$, $r=\lambda_2/\lambda_1$. It has one action and a conserved momentum $m_1\dot x_1+(m_2/r)\dot x_2$. It fails only the momentum built from masses "fixed beforehand". That definition of mass is an unlisted premise. The key at stake is closer to WAV or SPC ($p=\lambda k$, one $\lambda$ for all) than to EGN. (E7.)
10. **GAP. HSR.** "A degenerate $A\dot x-V$ gives no differential equation" is true in one variable only. In two variables $\tfrac12(x\dot y-y\dot x)-\tfrac12(x^2+y^2)$ gives a first-order differential equation. So a law $\dot x=v(x)$ can have a first-order action in $x$ alone. The one-variable model still breaks Result B. For C and D the verdict is true only because B is part of them. (E4.)
11. **GAP. "For wave laws the premise is a restatement."** Proved for finitely many components, a constant positive $M$ and a sesquilinear (phase-invariant) action. The case page drops "positive" and "sesquilinear". F04 applies it to fields (FR04, FR39), which have infinitely many components. There $G$ must be self-adjoint on a stated domain (Stone, with continuity in $t$), and the variations taken in that domain. For FR39 in a periodic box the uniform mode $\ddot\theta=0$ preserves no positive form, so NRM fails (E6). In infinite volume the energy norm may work; this was not shown.
12. **GAP. Price wording.** "No case can drop ACT" is not right as stated. The ledger at 1394edc already has ACT REDUNDANT for FR09 and FR45, and for claim A of FR39. F04 and the page also say that ACT can be replaced in FR01, FR04 and FR39 B at a higher count. The supported statement is: no entry is newly removed with a shorter list. Row by row:

    | case | ledger ACT | is "stays" right? |
    |---|---|---|
    | FR01 | UNRESOLVED | yes (count rises). FST could also leave, so "one premise leaves" can be two |
    | FR04 | NEEDED | yes, but the replacement is incomplete (findings 1, 2) |
    | FR06 | UNRESOLVED | yes: route does not apply |
    | FR09 | REDUNDANT | already out |
    | FR17 | UNRESOLVED | yes: route does not apply |
    | FR24 | UNRESOLVED | yes: route does not apply |
    | FR39 | REDUNDANT for A, NEEDED for B (no friction) | A already out; B needs finding 11 |
    | FR44 | UNRESOLVED | yes: route does not apply (gauge potentials) |
    | FR45 | REDUNDANT | already out |
    | FR48 | UNRESOLVED | yes, but for free light the obstacle is the gauge redundancy, not the "loop" |
    | FR50 | UNRESOLVED | yes, but "no constructed evolution without cutoff" is unchecked; F03 says so |

    F04.py asserts hand-typed premise sets against a minimum count. It does not test that any route works.
13. **GAP. PSX, CLS and GIV.** The ledger already has GIV: "none added, no velocity-dependent change" (from FR13). CLS plus PSX is that premise in two parts ($x=X+p_y$ is $X=x-\dot y$). Say so, or reuse GIV. CLS must be read as a count of degrees of freedom: in the PSX model $X$ is a wave position that is not listed.
14. **GAP. Fields and interaction.** "Known constructions start from an action" is universal and unsupported (no lower-dimensional search was made, as F03 says). The loop objection also needs care: for particles the run accepts a chosen symbol $H$, which it calls "the Lagrangian content". The difference should be stated. The missing step itself is fair: an interacting evolution with the needed symmetries and a proved $\lambda\to0$ limit.
15. **WORDING. Yang-Mills status sheet (F03).** It is unverified and nothing in the run depends on it. The case page does not use it. Remove it from F03, or keep one sentence that says it was not used. The $\phi^4_4$ sentence is also not needed.
16. **WORDING. LIN and Result A.** In the state-dependent model each solution still moves by its own date-dependent quadratic symbol. What fails is **one action for all states**. Put that into the boxed Result A. "The flow is not canonical for any $H$" means for the wave's bracket; with $\{x,y\}=-1$ it is canonical.
17. **WORDING. ONC.** The model gives two actions, not no action. A many-component wave with a scalar leading symbol (spin coupled at order $\lambda$) still obeys Result A. The needed condition is a scalar leading symbol.
18. **WORDING. Short answer of the case page.** It does not say that the result holds only as the wavelength scale $\lambda\to0$, at fixed times. "Slow motion" (answer) and "slow limit" (candidate queue) are not defined, and "slow" suggests small speed. It omits the bound on the growth of $H$, which also excludes a quartic well. "Without these conditions, friction and other laws with no action can occur" is wrong for several conditions (finding 5), and friction has a date-dependent action.
19. **WORDING. Readability.** "Premise list", "STO", "ACT", "lists A, B, C" and the FR numbers are not explained for a reader outside the project. No claim of novelty or confirmation was found.
20. **WORDING. F05.** $H=c\sqrt{p^2+\lambda^2\kappa^2}$ gives the free action with $A=c\lambda\kappa$. State that $\lambda\kappa$ is held fixed as $\lambda\to0$; with fixed $\kappa$ the action vanishes.

## Verdict per premise row (FR52 table)

| row | author | review |
|---|---|---|
| LIN | NEEDED | agree (for one action common to all states) |
| NRM | NEEDED | agree; the model keeps the rest. It does not fix which norm (finding 1) |
| SLS | NEEDED | agree with the step model, given PKT at the start only; restate SLS (finding 6) |
| ONC | NEEDED | agree with the model; premise can be weakened (17) |
| CLS | NEEDED | agree |
| PSX | NEEDED | agree; overlaps GIV (13). $\{x,y\}=-1$ checked |
| HSR | NEEDED | agree for B (one variable); trivial for C, D; wrong side remark (10) |
| PKT | NEEDED | agree, once defined (8) |
| GRP | NEEDED | agree |
| HOM | NEEDED | agree (nearly immediate) |
| EGN | NEEDED | **not accepted as written**: UNRESOLVED, or NEEDED only with a stated definition of mass and another key (2, 9) |
| reversibility | REDUNDANT | agree for date-free $H$; date-dependent case needs a cited theorem (7) |
| date independence (A, B) | REDUNDANT | agree with bounds uniform in $t$ |
| one $\lambda$ for existence | REDUNDANT | agree (all $\lambda_i\to0$ together) |
| ordering | REDUNDANT | agree for symbols inside the class |
| smooth phase, caustics | REDUNDANT | agree |
| growth bound | UNRESOLVED | agree |

## Not checked

- The statement of any Egorov theorem, and self-adjointness results. Both from memory.
- Hepp, Aizenman and Duminil-Copin, the status sheet and Broz et al.: not opened by me. The limit $5.4\times10^{-12}$ was not verified.
- The free-field four-site computation and the Maxwell rank beyond reading the code.
- The Bateman spread contrast and the FR12, FR14 relations beyond reading.
- `SYNTHESIS-3.md` and the other untracked runs.
- The resonance countermodel of finding 6 rests on standard perturbation theory for the far levels (gap $1/\lambda$, coupling $1/2$); the script checks the resonant block and the gaps.

## Weakest step

The passage from the premises to "ACT can be traded" in F04: the FR04 replacement (findings 1, 2). In the main derivation, the weakest step is the statement of SLS feeding an Egorov theorem that was not opened (findings 6, 7).

## Second round (2026-12-24)

Read: the corrected F01 to F05, RUN-001, sources.md, F04.py, the added parts of F02.py, [FR52](../../reconstruction/FR52.md) and the sources of [P164](../../papers/P164/paper.tex) (paper, final equations, registry, README). The first round above is unchanged. [review_independent.py](review_independent.py) has three further checks (S1 to S3) and passes. `check.py` now also runs it.

### The six points

1. **SLS.** The new condition is enough for the Egorov step as recalled: $H_1$ has bounded derivatives from order one and $R_\lambda$ from order zero, uniformly. The remark that the ripple breaks Result A only is **correct**. Far from resonance, at $\delta=(p-1/2)/\lambda$, the transfer is at most $1/(1+\delta^2)$. A packet with vanishing variance in $x$ cannot keep a finite share of its momentum in a window of width $\lambda$ (that needs a spread in $x$ of order one). So the share in the window vanishes for every PKT state, not only for Gaussians (S1 checks the two-level bound).
2. **Linear drag near rest.** The proof is **correct**. $\rho=1/|\partial_p^2H|$ is positive and smooth under HSR, and $v\,\partial_x\rho-\gamma v\,\partial_v\rho-\gamma\rho=0$ forces $\rho=0$ at $v=0$. The same equation in $n$ variables has $n\gamma\rho$ and the same conclusion. For $v>0$, $\rho=1/v$ solves it (S2), which matches the one-way drag model.
3. **GIV, TRA, PKT.** **Accepted.** One model breaks "none added" and one breaks "no velocity-dependent change"; either suffices for NEEDED. TRA is the registered translation premise and the model breaks it. PKT on the initial state is kept by the step, Stern-Gerlach and both GIV models.
4. **One $\lambda$; date-dependent reversibility.** UNRESOLVED is **accepted** for both. With one constant the two-body momentum is conserved (S3); what is open is whether one constant is needed.
5. **Price.** **Accepted** for all eleven rows. The FR04 row and its detail are now right: $M'=\omega^2M$ passes LIN, NRM and EGN, and momentum needs its own premise. F04.py tests exactly this. It tests no route for the other cases, and claims none.
6. **Case page and paper.** No claim of novelty or confirmation. "Slow limit" is defined in both. The page's short answer names every NEEDED premise (LIN, NRM, SLS, ONC, GIV, HSR, PKT, GRP, TRA) and is right apart from item W1 below. It is readable for a physicist outside the project. No remark on Yang-Mills remains in the page, the paper, the notes, the run or the sources (only in the first round of this review, which records it).

### First-round findings

| finding | state |
|---|---|
| 1 FR04 norm | resolved |
| 2 EGN redefined | resolved |
| 3 one-way drag | resolved |
| 4 coupled law | resolved |
| 5 RUN-001 summary | resolved |
| 6 SLS | resolved |
| 7 theorem and time dependence | resolved (theorem recalled, and marked so) |
| 8 PKT | resolved as to the definition; see G1 |
| 9 EGN model | resolved (UNRESOLVED); see W1, W2 |
| 10 degenerate actions | resolved; see W5 |
| 11 wave action | resolved |
| 12 price | resolved |
| 13 GIV | resolved |
| 14 fields | resolved |
| 15 Yang-Mills | resolved |
| 16 one action | resolved |
| 17 ONC | resolved |
| 18 short answer | resolved; see W6 |
| 19 readability | resolved |
| 20 $\lambda\kappa$ | resolved |

### Remaining items

No ERROR.

- **G1 (GAP, small).** Result B says that $\langle x\rangle,\langle p\rangle$ follow one orbit. The Egorov statement used covers observables with bounded derivatives, and $x,p$ are not bounded. One line is missing: a Gronwall bound on the second moment about the orbit, using the bounded second derivatives of $H$ and Garding's inequality (standard, not opened). The centre of the initial state must also converge. The claim itself looks right.
- **W1 (WORDING, fix before release).** FR52 short answer: "Whether it is also the momentum of several bodies, with one Planck constant for all, is open." With one constant it is (S3). Say: "Whether all bodies need the same Planck constant for this to be their total momentum is open."
- **W2.** The WAV row of FR52: the registered WAV is $p=\lambda k$. "One $\lambda$ for all species" is not in its text.
- **W3.** Paper, "What cannot happen": "so $H$ can be bounded above the start" has lost its meaning. F02 has the right words: $H$ can be continued with bounded second derivatives above the start.
- **W4.** Paper, FR04: "$\psi^\dagger M\psi$ gives energy $\sum\omega_nJ_n$". $\psi^\dagger M\psi$ is the norm. The energy is $\psi^\dagger MG\psi$.
- **W5.** Paper, HSR: "in one variable no degenerate one". The argument covers Lagrangians linear in the velocity.
- **W6.** FR52 short answer: "depend regularly on momentum" is not explained (the velocity must determine the momentum, $\det\partial_p^2H\ne0$). The opening "Quantum evolution supplies one" is better as "can supply".
- **W7.** Paper, momentum section: "where $p_i=k_i$ here" clashes with $p=\lambda k$ in the definitions, and $\dot x_i=\lambda_ik_i/m_i$ is not stated. TRA model: say that momentum is not conserved.
- **W8.** F02, ONC: "It with both spin components splits" is garbled.
- **Coordinator.** SLS, HSR and PKT are not yet in premises.json.

### Not checked in this round

The PDF pages and the figures (only the TeX sources were read). The text of any external source, including Bouzouina and Robert and Broz et al. F01.py, F03.py and F05.py beyond running them.

### Weakest step

Step 3 of F01: the whole positive result rests on an Egorov theorem that is recalled, not read.
