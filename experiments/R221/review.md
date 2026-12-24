# R221 / FR02 · Independent review

Reviewer worked from [PLAN.md](PLAN.md) before reading F01–F05, the run note and [FR02](../../reconstruction/FR02.md). Replay: `.venv/bin/python experiments/R221/review_independent.py`. The author's `check.py` also passes. Zeeman's proof and the Gibbons–Gomis–Pope bound were not checked.

The F01 algebra and the reciprocity proof are correct. Four errors concern what the case page concludes from them.

## Findings

### ERROR

**E1. Premise U is missing from the case page.** The two-sentence answer and the table list homogeneity, relativity, reflection and continuity. The results also need U (one change per velocity).

- Without U, $\{\lambda B(v):\lambda>0\}$ satisfies H, C and P. The boost form fails.
- Without U, $SO(2)$ on $(x,t/k)$ is closed globally and satisfies H, C, P and continuity in the angle. So global closure alone does not give $K\ge0$. The half turn has $v=0$ and is not the identity.

$K\ge0$ follows from global C **with** U (finite $v$, one map per $v$) and $a>0$. The proof in F01 §6 is correct with these. Fix: add U to the table as NEEDED, and name it in the answer and in the $K\ge0$ row.

**E2. The homogeneity control does not test the premise.** F01 classifies the changes with a common origin. In de Sitter space those are $X'=\cosh\eta\,X-\sinh\eta\,T$ with $W$ fixed. In Beltrami coordinates they are exactly $B_K$: linear, so they satisfy H. Only the displacements are nonlinear, and F01 assumes nothing about displacements. The conclusion of F01 is unchanged in the "countermodel". The page itself says "Boosts at one event stay Lorentz".

A formal countermodel does exist. Take $\phi(X)=X\sqrt{1+t^2/\ell^2}$, a global diffeomorphism that keeps every line through the origin. Then $\phi^{-1}B_K\phi$ satisfies U, C, P, O and continuity, and is not linear. It is a change of coordinates, so F04 rejects it by its own rule (Fock–Lorentz). Fix: either cite this conjugate and write "NEEDED for linearity in the given coordinates only", or write UNRESOLVED. Keep de Sitter under "other consistent results" as a statement about translations. F04 also says de Sitter "relativity and C hold": the displacements close on the hyperboloid, not as a global family in the patch.

**E3. "Relativity or units remove the dilation" is false.** $L(\eta)=e^{k\eta}B(\eta)$ ($\eta$ rapidity, $k\ne0$) is a group with one map per velocity and $L(0)=1$. It keeps the cone. It has $\sigma\ne1$. This is F04's own Bogoslovsky law. F03 §3(a) correctly uses relativity **and** isotropy. The F03 outcome line, the RUN-001 F03 line and the table row "Unit convention or relativity against dilations" do not. Fix: "constant factor: units; velocity-dependent factor: relativity with isotropy".

**E4. The isotropy and relativity tests depend on synchronization.** In the Bogoslovsky law $d\tau/dt\simeq1-b\beta_x$. The first-order term is the exact differential $-b\,dx/c$.

- It cancels on any closed path. A slowly transported clock reads $t-bx/c$. If the frame sets its clocks that way, the term is zero by construction.
- "Compare moving clocks in opposite directions" therefore measures the difference between two synchronizations (light on the cone against clock transport). The page does not name the second one.
- With transported clocks, $h=b/c$, the F05 formula returns $K-2h/w-h^2$. So "velocity addition cannot see $b$" holds only for cone (Einstein) synchronization. F05 offers slow transport as a way to get $h=0$; in this law it does not.

Fix: state the synchronization in F04 §1, F05 and FR02 §5. Say that the one-way effect is slow transport against light synchronization, or quote only second-order or two-way tests.

### GAP

**G1. Preferred-frame law and F05.** $\mathrm{diag}$-rescaling and resynchronization turn $B_K(v)$ into the F04 §2 law: with $\mu=a/\gamma$ and $h=v(K-\kappa)/(1-\kappa v^2)$, apply $x\to\mu x$, $t\to(t+hx)/\mu$. So the law differs physically from Lorentz only if matter fixes the units in each $S_v$ and a stated rule fixes its clocks. F04 §1 says this for Bogoslovsky; F04 §2 does not. The value "$\kappa(u)$" returned by the three-velocity formula uses the clocks of $S_u$ inherited from $\Sigma$. Those are not shown to be reflection symmetric in $S_u$, which F05 requires. Another setting of $S_u$'s clocks gives another number. The verdict NEEDED stands as a statement about the coordinate family. The claim that the three-velocity test separates it from relativity needs the matter and clock premises.

**G2. What STO must add.** The countermodel in F03 §3(c) satisfies the two sentences of O1. It does not satisfy the single-metric reading that STO states elsewhere: proper time $=\sum m_i\tau_i$ for any motion (P1), with $\tau$ from one metric, "causal class plus a scale" ([correspondence.md](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/correspondence.md), dictionary). In the countermodel a clock's rate depends on its velocity relative to $\Sigma$, so no scalar factor on the cone describes it.

The sentence "a premise fixing this to $\gamma\tau_0$ is the Lorentz result itself" is too strong. The following premise set gives $\sigma=1$ with no isotropy or relativity argument:

1. matter's scale is one scalar on the cone, $g=\Omega^2\eta$, independent of the clock's velocity;
2. clocks read the arc length of $g$;
3. **every** inertial frame takes its units from that matter, so $g=\eta$ in its coordinates (constant $\Omega$).

Then $L^{\mathsf T}\eta L=\eta$. Items 1 and 2 are in STO's frozen sector. Item 3 is the addition. Items 1–3 assume that matter respects the cone; they do not derive it. Write: "O1 as worded does not; O1 with one velocity-independent metric and matter-calibrated frames does".

**G3. Time order premise.** "Time direction is kept" must mean that the future cone is preserved. "$t'$ increases at rest points" (F04 §2) is weaker: $(ct,x)\to(ct+2x,\,2ct+x)$ keeps the cone, passes it, has $\mu=-3$ and sends a future null ray to the past. In $d=1$ the weak reading does not remove $\mu<0$.

**G4. Cone route in FR02 §3.** The sentence "cone maps are Lorentz times dilations" needs linearity (or a global order bijection) and a preserved future cone. State them there. F03 §3(a) in $3+1$ also needs that the group contains no pure dilation (U).

### WORDING

- **W1.** F01 §7: "elements of $G$, connected to 1, that commute" must be "the identity component of the centralizer". Literally, the rotation by $\pi$ about $x$ is connected to 1 in $G$, commutes with the stabilizer, has $v=0$ and is not 1. U would then fail for Lorentz and Galilei. The proof's "centralizer component" shows the intended meaning. The mirrors are needed in this definition: with rotations only, $(y,z)$ may also rotate.
- **W2.** "Continuity of the point map REDUNDANT" replaces it by a stronger premise (lines to lines). Within the listed premises the verdict is UNRESOLVED; add the conditional remark.
- **W3.** "Closure REDUNDANT given relativity for all pairs" is true by definition; F01 defines C as relativity. Say so.
- **W4.** Premise O follows from $B(0)=1$, continuity and invertibility (F01 §§1–2). It is redundant.
- **W5.** F03 premise Q must hold at every event for the $1+1$ and Zeeman statements.

## The points the author asked to have attacked

| Point | Result |
|---|---|
| (a) U | Contains a unit convention ($v=0$ gives 1) and finite velocity. It does not contain reciprocity: the resynchronized families obey U near rest and have $a\ne d$. It is load-bearing (E1). |
| (b) $K\ge0$ from global closure | Proof correct with U. Not from closure alone (E1). A stronger local control: one rotation per $v\in\mathbb R$ satisfies H, U, O, P and inverses globally and fails only composition. |
| (c) 3+1 stabilizer | Correct with the identity component (W1). $\lambda$ even and $\lambda=1$ follow. |
| (d) Dilation and STO | Countermodel valid against O1's text, not against STO's single metric (G2). |
| (e) Removal controls | Isotropy: passes all other premises. Relativity: passes as a coordinate family (G1). Homogeneity: fails to test the claim (E2). Global closure: passes. |
| (f) Synchronization | The boost form and the $K=0$ control do not depend on it. Two experimental statements depend on a convention (E4, G1). |

## Verdict per premise (FR02 table)

| Row | Author | Review |
|---|---|---|
| Reciprocity | REDUNDANT | Confirmed, given U, C, P, continuity in $v$. |
| Homogeneity, symmetry route | NEEDED | Not shown by de Sitter. NEEDED only up to coordinates, by the conjugate; otherwise UNRESOLVED. |
| Continuity of point map | REDUNDANT if lines | UNRESOLVED (conditional remark true). |
| Continuity in $v$ | UNRESOLVED | Agreed. |
| Reflection / isotropy | NEEDED | Confirmed. Fix the test (E4). |
| Relativity | NEEDED | Confirmed for the coordinate family. Physical reading needs G1. |
| Closure given relativity | REDUNDANT | Confirmed; definitional. |
| Global closure for $K\ge0$ | NEEDED unless time order | Confirmed with U. |
| Finite invariant speed for $K>0$ | NEEDED | Confirmed. |
| Cone route linearity, $d\ge2$ | REDUNDANT | Accepted on the cited theorem; proof not checked. |
| Cone route linearity, $d=1$ | NEEDED | Confirmed. |
| Unit convention or relativity | NEEDED | Restate (E3). |
| U (missing) | — | Add: NEEDED. |

Target outcomes: F01 PROVEN (with U listed). F02 COUNTEREXAMPLE confirmed. F03 CONDITIONAL confirmed, wording E3 and G2. F04: isotropy and closure confirmed; homogeneity not established as stated. F05 CONDITIONAL confirmed; E4 and G1 limit the experimental reading.

## Second round (2026-12-24)

Scope: the corrected notes, F04 §4, the closed-trip formula, F05 and [P110](../../papers/P110/paper.tex). The first round above is unchanged. `review_independent.py` now also checks items 3 and 4 below (sections 8 and 9); `check.py` runs it and passes. The PDF layout was not inspected.

### The new material

**1. Ray conjugacy. Confirmed.** C with U already makes each change take rays to rays with the velocity law. With $\Phi_\theta X$ on the $t$ axis at time $s$, $s(\Phi_\eta X)=s(X)$ by the group law. So $\varphi(\Phi_\eta X)=B_K(-\theta+\eta)(s,0)=B_K(\eta)\varphi(X)$, and $\varphi$ is inverted through $\Phi_{-\theta}$. Limits: $1+1$, the open future timelike cone, the $K$ rapidity. $\varphi$ is continuous only if $\Phi$ is jointly continuous, and nothing is claimed at the apex.

**2. Differentiable changes. Confirmed.** The derivatives $D(v)$ at the common event obey $D(u)D(v)=D(w)$ with the same $w$, keep the line $x=vt$, satisfy P and U, and are linear. F01 then gives $D(v)=B_K(v)$. The step "$a>0$, $\det=1$" needs $D(v)$ continuous in $v$. F04 states this; P110 does not (S2).

**3. Continuity only. Confirmed.** The two sector formulas agree on $|x|=|t|$, where both are the identity. $\Phi_\eta\Phi_\zeta=\Phi_{\eta+\zeta}$ in each sector, so the maps are homeomorphisms with inverse $\Phi_{-\eta}$. Oddness of $g$ gives $P\Phi_\eta P=\Phi_{-\eta}$ in both sectors. $x'=0$ holds on $x=g^{-1}(\eta)t$, so $B(v)=\Phi_{g(v)}$ gives one change per $v\in(-1,1)$ with $B(0)=1$. O and continuity in $v$ hold. Only H fails. $w=g^{-1}(g(u)+g(v))$. For $g=\mathrm{artanh}+\mathrm{artanh}^3$, $g=z+\tfrac43z^3+\tfrac65z^5+\dots$; the cubic term would need $K=4$, and then the quintic term would be $\tfrac{16}5$. So no $K$ fits.

**4. Closed trip. Formula and order confirmed.** From $ds^2=(c^2dt^2-dx^2)^{1-b}(c\,dt-dx)^{2b}$ and $d\tau=ds/c$:

$$\frac{d\tau}{dt}=r(\beta)=\sqrt{1-\beta^2}\,e^{-b\,\mathrm{artanh}\,\beta}.$$

A leg of length $L$ at speed $\beta$ lasts $L/(c\beta)$. With $D(\beta)=r(\beta)-r(-\beta)=-2b\beta+\tfrac13 b(1-b^2)\beta^3+O(\beta^5)$,

$$\tau_+-\tau_-=\frac Lc\left[\frac{D(\beta_1)}{\beta_1}-\frac{D(\beta_2)}{\beta_2}\right]=\frac{b(1-b^2)}3\frac Lc(\beta_1^2-\beta_2^2)+O(\beta^4).$$

- What is compared: the trip and its mirror image. Out goes at $\beta_1$ and back at $\beta_2$ in both; only the directions flip. The time order of the two segments has no effect by itself.
- Convention: "the same speeds in mirrored directions" is not convention-free in general. It is here if the two trips are defined by one clock's records: a turnaround marker at the same two-way (radar) distance $L$, the turnaround seen at home at the same clock reading, and the return at the same clock reading. Light on the cone then gives equal $\beta_1$, $\beta_2$. Lorentz theory predicts equal traveller readings for these records in any synchronization. So the observable is sound.
- It assumes the clock hypothesis through the turnaround and A03.
- The difference is second order in units of $L/c$. Relative to the elapsed time $\sim L/(c\beta)$ it is of order $b\beta^3$.

### First-round findings

| Finding | Status |
|---|---|
| E1 | Resolved. U is in the table, the answer and P110. |
| E2 | Resolved. The conjugate witness replaces de Sitter. |
| E3 | Resolved in F03, FR02 and P110. The old RUN-001 line is kept and superseded. |
| E4 | Resolved in F04, F05 and FR02. P110 needs the trip definition (S1). |
| G1 | Resolved. |
| G2 | Resolved. P110 says the added premises assume the interval. |
| G3, G4 | Resolved. |
| W1–W5 | Resolved. |

### Remaining items

No ERROR.

**GAP**

- **S1.** P110 (F04 page and final page) and FR02 §5 give the closed trip without saying how $\beta_1$, $\beta_2$ are measured or what makes the two trips mirror images. F04 §1 says "found by radar". State the records listed in item 4, and add the clock hypothesis. Without them the reader can redo E4 with another synchronization.
- **S2.** P110, "If the changes are differentiable at the common event": add "with derivatives continuous in $v$". The same words are missing in the RUN-001 summary (ii).

**WORDING**

- **S3.** P110: "for a given velocity law, the group is flat boosts" should say "for the $K$ velocity law, in $1+1$, on the timelike cone".
- **S4.** P110 final page: "with continuity only, the velocity law is $w=g^{-1}(\dots)$" should say "can be". That every continuous family has this form is not shown here.
- **S5.** "NEEDED up to coordinates" for H needs one more sentence. By item 3, the listed premises with continuity only do not fix the velocity law, so H is NEEDED outright for the $K$ law. "Up to coordinates" describes the differentiable case. In the item 3 family the velocities are ray labels and free motion off the origin is not straight; say so next to the verdict in FR02 and P110.
- **S6.** "First toward $+x$, then toward $-x$" can be read as swapping two legs. Write "the trip and its mirror image". Call the size "second order in units of $L/c$, order $b\beta^3$ of the elapsed time".
- **S7.** P110 abstract: the cone result also needs linear (or global order-preserving) and future-preserving maps. "STO supplies none of these as an operator law" is unclear. In the registry, F05 is conditional on matter-fixed units (F05.md) but does not list A03 as a parent.
- **S8.** The sentences "have not been reviewed" (P110) and "not seen by the reviewer" (RUN-001) are now out of date.

### May P110 drop "unreviewed"?

Yes. The homogeneity results and the closed-trip formula hold as mathematics. Fix S1 and S2 in the same edit, because both sit in the newly reviewed material. Replace the sentence with a dated statement that a separate worker reviewed them. This is an internal agent review, not peer review, and Zeeman's proof and the published bound remain unchecked.
