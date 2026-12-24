# R253 review

2026-12-24. Reviewer pass by a separate worker. F01–F04 were derived from [PLAN.md](PLAN.md) before the author's notes were read. Analytical only. Exact checks: [review_independent.py](review_independent.py). Arithmetic and signs of the main formulas hold. Three statements are false and several verdicts need repair.

## Reviewer derivation

**F01.** For $N$ particles with any $m_a,q_a$, interaction $U$ of relative positions, $B\hat z$, in-plane $E$, put $u=E\times B/B^2$. Since $E=-u\times B$, the force is $q_a(v_a-u)\times B$. Hence
$$H'=\sum_a\tfrac12 m_a(v_a-u)^2+U$$
is conserved. With $U$ bounded below and $\Pi=\sum m_av_a$, $M=\sum m_a$: $\langle(\Pi-Mu)^2\rangle\le 2M(\langle H'\rangle-\inf U)$. So $\Pi$ stays bounded, the time average of $\dot\Pi$ vanishes, and $\bar J=\rho u$, $\sigma_{xy}=\rho/B$. Equal $q/m$ is not needed for dc. Kohn's theorem (sharp resonance, independent of interaction) does need it.

More generally $[\Pi_x,\Pi_y]$ is a c-number, so $\dot\Pi=\sum q_a(E+v_a\times B)$ with $v=\partial T/\partial\Pi$ for any kinetic energy $T(\Pi)$.

**F02.** Kubo or adiabatic response gives $\sigma_{yx}=(q^2/h)\,(2\pi)^{-1}\int F$, $F=i\,{\rm tr}P[\partial_{k_x}P,\partial_{k_y}P]$. Matching the transition phases at the corner of the Brillouin torus makes $(2\pi)^{-1}\int F$ an integer. For the two-band model, counting preimages of $\hat d=(1,0,0)$ gives $\sigma_{xy}h/q^2=0,-1,+1,0$ on the four intervals of $m$.

**F03.** Flux $h/q$ is a gauge transformation. A unique ground state at every flux of a finite torus has a gap, by compactness. The flux average of $-(q^2/\hbar)F$ is then $-c_1q^2/h$. A $d$-fold group gives $C/d$ for the equal mixture. No connectivity between the states is needed for that. Connectivity (or local indistinguishability) is needed before one says that each single state has $C/d$.

**F04.** A translation-invariant gapped model at filling $1/3$ with three ground states gives $1/3$. The value equals the clean result $\rho/B$. What the gap adds is robustness, not the number.

The author's formulas agree with these, including all signs. The two-band table is confirmed.

## Findings

1. **ERROR. The short answer of the case page is false.** "With no defect or localized state at all it is just carrier density over field." A perfect periodic crystal has no defect and no localized state and gives $Cq^2/h$ (F02; the two-band model has $\sigma_{xy}=\pm q^2/h$ at $B=0$, where $\rho/B$ is not even defined). The F01 result needs continuous translation invariance. Say "in a system that looks the same after any shift (no lattice, no disorder, no walls)".

2. **ERROR. The experiment does not separate what F05 and FR32 §5 say it does.** "Depends on band structure, such as (2) of F01" and "a value set by band structure and density alone". Equation (2) of F01 is $\rho/B$. It contains no mass, dispersion or band structure (F01 itself; finding 7 makes this stronger). Two materials at the same $\rho/B$ agree in the clean theory too. The comparison tests material independence of the plateau value. It could separate the integer law from a law with material-dependent corrections. It cannot separate it from $\rho/B$. What separates those two is the flat plateau while $\rho/B$ varies. The quoted numbers $8.6\times10^{-11}$ and $8.2\times10^{-11}$ agree with both arXiv abstracts, opened by the reviewer.

3. **ERROR. F03 and FR32, "SGP: NEEDED" in the average-integer list.** The list contains UGS (unique ground state). On the finite torus with $H$ smooth in the fluxes, UGS at every flux implies a gap; RUN-001 says so itself. The countermodel has an exact level crossing on $\partial D$. There the ground state is two-fold, so UGS fails as well ("$d=1$ off the curve" is not UGS). No model keeps UGS and drops SGP. Verdict: **SGP is REDUNDANT given UGS** (finite torus, discrete spectrum), or merge the two into "unique ground state at every flux", which the crossing model then shows NEEDED. A gap uniform in size would be a different premise and is not the one listed.

4. **ERROR. F02, thermal formula.** At $\mu=\hbar|\omega_c|$ one has $f(E_0)+f(E_1)=1$, so $\sum_nf(E_n)=1+\sum_{n\ge2}f(E_n)$. The note says $1+\sum_{n\ge1}$. The conclusion (strictly between 1 and 2 at low $T>0$) survives.

5. **GAP. "TZE: NEEDED" holds only at fixed chemical potential.** At fixed particle number the clean Landau level gives exactly $\rho/B=k$ at every temperature, by F01. The F03 list is stated for a closed finite torus with a ground group of $d$ states, so "F02 examples" (an infinite system with a reservoir) is not a countermodel there as written. A repair inside the list: the $1\times1$ two-band torus, $m=1$, one particle, thermal initial populations. Then $\sigma(\theta)=-(q^2/\hbar)F_-(\theta)\tanh(\beta|d(\theta)|)$; the persistent current $-(1/\beta)\partial_\theta\ln Z$ averages to zero. The average in $q^2/h$ is continuous in $\beta$, tends to 1 as $\beta\to\infty$ and to 0 as $\beta\to0$, so it takes non-integer values. FTR, CHS, GCV, UGS, DCL hold. The verdict NEEDED stands with this model. For the F02 row, state "grand canonical, $\mu$ fixed".

6. **ERROR. "Plateau in density" block of FR32 §2.** (a) Plain reading of the rows: "breaking of translation invariance: NEEDED" has no condition, while the block's reservoir row shows plateaus in a clean system. Those are plateaus in $\mu$ or $B$, not in density, so they do not belong under "plateau in density", and "the same, with a reservoir" reverses the control variable. (b) For "states blind to the fluxes: NEEDED" the evidence is the clean continuum system. It drops translation breaking too, so it does not keep the other premise of the block. It is not a countermodel. A correct one: the two-band lattice with a partly filled band (translation invariance broken by the lattice, no flux-blind states, $\sigma$ varies with filling); it needs the metal formula written out. (c) Even then this shows that one model without such states has no plateau, not that "exactly flux-blind states" are necessary. Anderson-localized states are not exactly blind. Suggested: keep "continuous translation invariance must be broken" as NEEDED (it is a theorem by F01), mark the flux-blind states as one sufficient mechanism, UNRESOLVED as a necessary one, and move the reservoir row to a remark.

7. **GAP (two verdicts can be closed).** (a) "Newtonian kinetic energy: UNRESOLVED" is **REDUNDANT**: the derivation above holds for any translation-invariant $T(\Pi)$, relativistic or not, given a bounded $\Pi$. The lattice example breaks CLE, not only NWT. (b) "MST, mixtures: not examined" is **REDUNDANT** for Newtonian mixtures with $U$ bounded below, by the conserved $H'$. This also supplies the step that the FR32 clean row needs for its "any mixture" reading. For general $T(\Pi)$ boundedness of $\Pi$ remains a premise (it can fail for a linear dispersion when $|u|$ exceeds the particle speed).

8. **GAP. F03, "CHS: NEEDED".** The charges $q$, $q/2$ are all integer multiples of $q/2$, so CHS as worded ("of one $q$") holds and the theorem with step $q/2$ gives the integer 5. That model only breaks "$q$ in the conclusion is the step". Only the irrational pair breaks CHS. There the flux torus has no common period, so "the average over $\theta$" must be redefined (average over all fluxes, or over each sector's own period). Say which; then $1+\alpha^2$ follows.

9. **GAP. F04 as witness.** The model is fair for the listed list: unique gap $U_2$ above three states, uniform in $N$, flux-covariant. Two limits are not stated on the case page. (a) The couplings are defined in the flux-dependent orbital basis. This is not a pair potential; each orbital spans the whole circumference $L_y$, so for $L_x,L_y\to\infty$ it is not a local two-dimensional interaction. GCV holds only in this projected sense. (b) The model is translation invariant, so its $1/3$ is $\rho/B$. It gives a gapped state at a fraction, not a fractional plateau. A witness for UGS with no such reservation: on the $1\times1$ torus, the flattened band $H=\hat d\cdot\sigma$ plus one flux-independent orbital at energy $-1$; the ground space is two-fold at all fluxes and the average is $\tfrac12q^2/h$. It does not show the Coulomb fraction.

10. **GAP. F02 Step 1 with several bands.** The derivation is for one non-degenerate band. SGP allows filled bands to cross, where "sum of the $F$" is undefined. Use the projector: $[H,\delta P]=i\hbar\,\partial_tP$ for the off-diagonal part, or cite it as standard.

11. **WORDING.** (a) F03, charge transported: with $V_y=-\dot\Phi_y$, raising $\Phi_y$ by $h/q$ carries $+c_1q$; "$-c_1q$" is for lowering it. (b) F03 single flux: state that the gap must be uniform in size (the source says non-vanishing gap, finite range, stretched exponential). (c) FR32 key: "gapped, $d$ ground states: $C/d$" should say "equal mixture". (d) CLE is tagged "imported (HOM)". It is a property of the sample (no walls, lattice or disorder), stronger than homogeneity of space; FR32 §3 repeats the conflation. (e) GCV is close to the existing key MCP. (f) F05: the size error falls as $e^{-a\min(L_x,L_y)}$. (g) The assertions for the corner condition in F02.py, and for the disc flux and "$\tfrac13\cdot3=1$" in F03.py, cannot fail; they check nothing.

## The other checks

- F01 sign, trap countermodel, finite-frequency formula: correct.
- F02 adiabatic sign, patching steps 1–4, two sections and transition function, degree table, $-\pi/9$: correct. Rational flux is a convenience, not a necessity (gapped irrational flux also gives integers, standard non-commutative result, not reproved); LAT is nowhere claimed NEEDED, which is right.
- F03 gauge unitary, current and voltage, average, $C/d$: correct.
- F04 orbital shift, ground states, translation algebra: correct.
- F05 thermal identity and bound, Poisson formula, $K_J^2R_K=4/h$, $K_JR_K=2/e$: correct.

## Verdict table

| Row (FR32 §2) | Author | Reviewer |
|---|---|---|
| Clean: CLE | NEEDED | NEEDED |
| interaction, statistics, temperature, equal $q/m$ | REDUNDANT | REDUNDANT (mixtures closed by finding 7) |
| MST, one species | REDUNDANT | REDUNDANT, also for mixtures with $U$ bounded below |
| Newtonian kinetic energy | UNRESOLVED | REDUNDANT, given bounded $\Pi$ |
| Band: SGP | NEEDED | NEEDED |
| Band: TZE | NEEDED | NEEDED at fixed $\mu$ (fix formula) |
| Band: DCL | NEEDED | NEEDED |
| Band: INF | NEEDED | NEEDED |
| Band: NIN, LAT | REDUNDANT | REDUNDANT for the averaged statement only |
| Average: SGP | NEEDED | **wrong**: REDUNDANT given UGS |
| Average: UGS | NEEDED | NEEDED (see 9) |
| Average: CHS | NEEDED | NEEDED by the irrational pair, after defining the average |
| Average: TZE | NEEDED | NEEDED, with the replaced witness |
| Average: DCL | NEEDED | NEEDED |
| average over fluxes | NEEDED | NEEDED |
| GCV | UNRESOLVED | UNRESOLVED |
| periodicity, free particles, weak disorder | REDUNDANT | REDUNDANT |
| Plateau: translation breaking | NEEDED | NEEDED at fixed $B$, in density |
| Plateau: flux-blind states | NEEDED | UNRESOLVED as necessary; countermodel invalid |
| Plateau: same with reservoir | REDUNDANT | a plateau in $\mu$ or $B$; not this block |
| Plateau: disorder | not needed | not needed, in the decoupled-orbital model |

Are the listed premises sufficient? Clean, band and average results: yes, with QM and linear response presupposed. The plateau block has no stated sufficient set for an interacting or mobility-gap system, as the note says.

The weakest step is the plateau block: it carries the physical phenomenon, rests on a decoupled-orbital model, and its necessity verdicts are not established.

## Second round (2026-12-24)

Read after the author's corrections: F01–F05 with their scripts, RUN-001, FR32, and P142 (source, seven PDF pages, final equations, registry, README). `check.py` passes. [review_independent.py](review_independent.py) is extended with checks S1–S5.

### The six requested checks

1. **Projector response and thermal sum.** Correct. $[H,\delta\rho]=i\hbar\,\partial_tP$, the identity for $\langle n|\partial H|m\rangle$ and ${\rm tr}(\partial_xH\,\delta\rho)=-\hbar F\dot k_y$ hold, including degenerate filled levels (S1). The group velocity is a total derivative even when filled bands cross. The sum $1+\sum_{n\ge2}f(E_n)$ is correct.
2. **Uniqueness and thermal witnesses.** Each drops one premise. Flat band plus orbital keeps FTR, CHS, GCV (exponentially decaying Peierls hopping), DCL, and TZE as the $T\to0$ equal mixture. Note that each of its two states alone gives an integer (1 and 0). The value $\tfrac12$ is a property of the mixture, not of a fractional state. The thermal torus keeps FTR, CHS, GCV, UGS and DCL, and the sign and the two limits are right. The merged gap premise is correct by compactness.
3. **Closed rows.** Correct. $H'$ is conserved also as a symmetrised operator, and $(\sum mw)^2\le M\sum mw^2$ holds (S5). Conditions: CLE, $B\ne0$, a uniform constant $E$, $U$ bounded below, finite $\langle H'\rangle$. For $T_a(\pi_a)$ the interaction stays velocity independent and bounded $\Pi$ stays a premise. Both are stated.
4. **Plateau split.** The partly filled band argument holds: $|d|$ has one nondegenerate maximum at $k=0$, $F>0$ there, and the mixed derivative is odd. Two repairs are needed (G1, G2).
5. **Graphene and GaAs.** The new reading is correct.
6. **Case page and paper.** See the list. The torus, averaging, mobility gap and edges are all stated as limits. The short answer is now true.

### First-round findings

| # | State |
|---|---|
| 1 short answer | resolved |
| 2 experiment | resolved |
| 3 gap premise | resolved |
| 4 thermal sum | resolved |
| 5 thermal witness | resolved |
| 6 plateau block | resolved in the main; G1, G2 remain |
| 7 two closed rows | resolved |
| 8 charge steps | the $q,q/2$ case is resolved; E1 remains |
| 9 fraction witness | resolved; W4 |
| 10 crossing bands | resolved |
| 11 wording (a–g) | resolved; W7 |

### Remaining items

**E1. ERROR. "$\alpha$ irrational" is not enough.** $\alpha=\sqrt2$ is irrational and $1+\alpha^2=3$. Then the conclusion holds and there is no countermodel (S2). F03 says the result "is irrational", which is false. Require $\alpha^2$ irrational, for example $\alpha=\sqrt2-1$, the value `F03.py` already uses. Affects F03, the FR32 table, the P142 witness and RUN correction 8. The first round missed this too: "the irrational pair" should read "a pair with irrational $\alpha^2$".

**E2. ERROR. P142, F02 example, sign.** "Counting preimages of the north pole with orientation ${\rm sign}(\cos k_x\cos k_y)$ gives $C=0,-1,+1,0$." That signed count is $c_1=0,+1,-1,0$. $C$ is minus the count (S3). The listed values of $C$ are right.

**E3. ERROR (small). General statements in tables that are false.** (a) Final equations: "finite $T$, finite frequency, one flux at small size: not an integer". At fixed particle number the shift-invariant full level gives exactly $k$ at every $T$, as F02 itself says. Write "need not be". The same for FR32 §4, "non-integers". (b) Final equations: "lattice, partly filled band: varies, none". It is shown for one model only. A real single band has $F=0$ and constant $\sigma_{xy}=0$. Write "can vary" or name the model.

**G1. GAP. The plateau witness sits at zero uniform field.** The block is at fixed $B$, and the F01 row beside it needs $B\ne0$. The two-band model as written has $B=0$. Repair: put one flux quantum through each cell. All nearest-neighbour Peierls phases are unchanged (S4), so it is the same $H$ at $B\ne0$.

**G2. GAP. "Plateau" admits the value zero.** At that same $B$, a partly filled real single band has $\sigma_{xy}=0$ at every density, with dispersive states that do respond to the fluxes. As the block defines a plateau, this answers "flux blindness is necessary" with no. Define a plateau as constant and nonzero, or require $\sigma_{xx}=0$. Then UNRESOLVED is right.

**W1. WORDING. Short answer.** It has three sentences; the brief asks for two. It omits the steady (slowly varying) field, although DCL is NEEDED. "Several lowest states" needs "separated from the rest and equally occupied". "Carrier density over field" should be "charge density over field". Otherwise it reads well without the project.

**W2. WORDING.** "Some further condition on the states at the Fermi level: NEEDED" names no premise that a model could drop. What is shown is "breaking translation invariance is not sufficient". Say that.

**W3. WORDING.** P142 witness "two ground states, $\tfrac12$" should say "equally occupied".

**W4. WORDING.** F04 and P142 call the thin-torus model "shift invariant" or "translation invariant". In $x$ it has only discrete orbital shifts, which is not the continuous invariance of A01. Its $1/3=\rho/B$ follows from the direct pumping count, not from the F01 theorem.

**W5. WORDING.** P142 A01 omits $B\ne0$ (the registry has it).

**W6. WORDING.** FR32 §5 and P142 say that a flat plateau while $\rho/B$ varies separates the two laws, but cite no opened measurement of it. Say it is recalled, or cite one with the density stated.

**W7. WORDING.** `F03.py` asserts `is_rational is False or ... is None`, which accepts "unknown". Assert the value of $\alpha^2$ instead.

**W8. WORDING.** F03, mobility gap. A finite disordered torus typically has a unique ground state at every flux, so the averaged integer applies, but only for drives slow compared with the smallest gap over the fluxes. State that order of limits instead of saying that the argument does not cover the case at all.

The weakest step is still the plateau block. No ERROR touches F01–F04's main formulas.
