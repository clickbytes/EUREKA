# R267 review · FR46

2026-12-24. Reviewer: a separate worker. F01–F04 were derived from the [plan](PLAN.md) before the author's files were read. Exact checks: [review_independent.py](review_independent.py). This is an internal review, not peer review.

## A. Own derivation

**F01.** Body energy $K(p)$, fluid ground energy set to zero, momentum of body and fluid conserved, body in a momentum state. Then $E=K(p)-K(p-P)$. If $K$ lies above its tangent plane at $p$, then $E\le V\cdot P$, $V=\nabla K(p)$. If every reachable fluid state has $E\ge v_*|P|$, then $|V|<v_*$ leaves only $E=P=0$. For flow past static walls one also needs the moving state and its excitation energies. A Galilean boost gives $\epsilon(p)+v\cdot p$. An excited body with internal energy must be excluded.

**F02.** The condition is a statement about excitations of one state. It does not supply a current. Ring condensate, winding 1, modes $1\pm k$: the energy Hessian is $\begin{pmatrix}e(k^2+2k)+U&U\\U&e(k^2-2k)+U\end{pmatrix}$, $e=\hbar^2/2mR^2$, $U=g\bar n$. It is positive for all $k\ne0$ iff $U>3e/2$. The mode frequencies $2ek\pm\sqrt{ek^2(ek^2+2U)}$ are real for every $U\ge0$. So the threshold is for a local energy minimum, not for dynamical stability.

**F03.** A single-valued field $\psi$, nonzero on the loop, has $\oint\nabla\theta\cdot dl=2\pi n$. With $v=\hbar\nabla\theta/m_*$ the circulation is $nh/m_*$. A field continuous in time and never zero on the loop keeps $n$. This gives no lifetime.

**F04.** $\rho_n$ is the momentum response to slowly moving walls. The order must be fixed: $w\to0$, then size $\to\infty$, then $T\to0$ (or the transverse $q\to0$ limit). At fixed finite size and $T=0$ a gapped finite spectrum gives no response, even for free fermions. Translation invariance and $T=0$ alone do not give $\rho_s=\rho$: a free Fermi gas, a crystal and a density wave are exceptions. A static potential gives $\rho_s/\rho\le L^2/(N\int dx/n)$ in one dimension.

## B. Findings

1. **ERROR (F04, case table, short answer). The quasiparticle premises already contain the result.** F04 lists "the rest is at rest" among its premises. At $T=0$ there are no excited quasiparticles, so the content of $\rho_s=\rho$ is that sentence. The case page does not list it: its block reads "quasiparticle gas, Galilean, TZE, NZD, NBG". Without that sentence the set does not give $\rho_s=\rho$. A crystal has a linear sound spectrum, no fixed background and $T=0$, and rotating walls carry it rigidly (standard fact, source not opened). F04 itself says that a spontaneous density wave lowers $\rho_s$, and such a wave satisfies TZE and NBG. One caveat: in a modulated state the sound quanta carry quasimomentum, so the loose wording "momentum $p$" in the quasiparticle premise should be fixed too. Fix: list "the state without quasiparticles does not follow the walls" as a premise, mark it new and close to the result, and name it in the short answer.

2. **ERROR (F04). NZD does not give $\rho_n=0$ for bosons.** Take $\epsilon\propto p^4$ in three dimensions. The momentum weight below $E$ grows as $E^{5/4}$, so NZD holds. Near the origin $-\partial n/\partial\epsilon\approx T/\epsilon^2$, and $\int p^4(-\partial n/\partial\epsilon)\,dp\sim T\int dp/p^4$ diverges. The stated implication is right for Fermi occupation. For Bose occupation it needs a stronger condition, for example $\int_{\epsilon<E}(p^2/\epsilon^2)\,d^3p<\infty$, or weight $O(E^a)$ with $a>2$ and then $T\to0$. Phonons and free bosons satisfy this.

3. **ERROR (case table). NBG is not shown needed by the plan's rule.** The periodic-potential condensate breaks NBG and also Galilean invariance, which is listed in the same block. Its quasiparticles carry quasimomentum, so the quasiparticle premise as stated changes too. The table marks NBG NEEDED and Galilean invariance UNRESOLVED, and F04 says that the lattice breaks both. Fix: merge them into one premise "Galilean invariance, no fixed background" with verdict NEEDED.

4. **ERROR (F01, BCV countermodel). The invented model has no lowest energy.** With $f=q^2/2-q^4/4$, take $q^2>2$ and $\rho=-f>0$. The energy density is $-f^2/2\to-\infty$. A fixed total mass does not help, because $q$ can be large in a region. So TZE and SPE, which refer to the lowest state, are not satisfied. Mass and momentum $\int\rho q$ are defined and conserved. The verdict survives with a repair: $f=q^2/2-q^4/4+q^6/16=q^2[(q^2-2)^2+4]/16\ge0$. At fixed mass the uniform state at rest is then the minimum, the rest sound speed is 1, and at $q=3/5$ one has $v<1$ with $v^2>\rho f''>0$, so $\omega$ takes both signs. SPE still means small excitations only, as the note says.

5. **ERROR (F02, case §4, RUN-001). "Linearly stable iff $U>3e_1/2$" is wrong as worded.** The threshold and its conventions are correct. It is the condition for a local energy minimum (energetic, or Landau, stability). Linear dynamical stability holds for every $U\ge0$, see A. Write "a local minimum of the energy exactly when".

6. **GAP (F02). Energy sink.** The limits say that the wall takes angular momentum and no energy. The ideal-gas argument "moving particles one by one lowers the energy at every step" needs a sink for that energy. The conclusion can be kept: a static wall couples windings $+1$ and $-1$, which are degenerate, and so reverses particles elastically. Or say that the wall may also take energy. The same remark applies to "energetically unstable implies decay".

7. **WORDING (F02, RUN-001). A warm superfluid is not an example with $v_*=0$.** It removes TZE, not $v_*>0$. Only the nodal model shows "not necessary" for the speed condition. RUN-001 cites both.

8. **GAP (F02, "not sufficient").** The filled band lives on a lattice. It breaks CON and BCV, and F01 rejects a lattice elsewhere for that reason. With umklapp momentum a moving body can excite a gapped lattice at small speed (weakly for a smooth body), so the F05 entry "probe feels none below gap threshold" is not derived. The vacuum has no fluid. Both refute only "$v_*>0$ implies that there is a current". They do not refute F01's flow statement: with BCV and the other premises, $v_*>0$ does give no emission for flow past walls. Say this. The band identity itself is correct.

9. **GAP (F01, CVX). Convexity is sufficient, not the needed condition.** The proof uses only the tangent plane at the body's own momentum, and the bound needs still less: $K(p)-K(p-P)<v_*|P|$. A band body with $J<v_*$ is not convex and never emits. The band countermodel is correct (with $p$ a true momentum on the real line, $V=0$ at $p=\pi$, release $v_*|P|$ at $P=\pi/2$). So the verdict means "cannot be dropped without a replacement". Say so on the case page.

10. **GAP (F01, scope of the body).** $V=\nabla K(p)$ is the velocity of a momentum state. A wave packet or superposition needs the bound for every momentum in its support, not for the mean velocity. An accelerated, confined or oscillating body is outside CON and can emit at small speed. Combined and higher-order processes are covered, because only total $E$ and $P$ enter. Add "uniform motion, or each momentum component" to the statement.

11. **GAP (F01, SPE).** The set "states the body can create" must be fixed independently of the result, and it can depend on body strength and speed (vortex nucleation). Then the content left beyond SPE is: the recoil and convexity step, the case $P=0$, additivity over several excitations, and the reading of $v_*$ from spectra. The note says SPE is close to the result; this is accurate. The bullet on several excitations assumes energies add. SPE stated for states already includes them. For a prescribed obstacle the argument covers only excitations that leave the obstacle; states bound to it have no momentum label.

12. **GAP (F04, response definition).** The order of limits is not fixed, and the controls use different ones. The free-boson line says "linear response in a finite box". In a finite ring at $T=0$, free fermions also give no response for $w<\hbar/2mR$, hence $\rho_s=\rho$, against the Fermi control. Define $\rho_n$ as in A. With that order all three results (phonons, free bosons, free fermions) are right. The case page should say that $\rho_s$ for the ideal gas and nodal pairs is meant in this sense.

13. **GAP (F03, F05, lifetime).** The claims about NZA and the barriers are careful and no lifetime is stated. Two points. The soliton energy $\tfrac43\hbar nc$ is for a fluid without current; it is not shown to be the saddle of a current-carrying ring, so "the barrier does not grow with length" is an estimate. The F05 table gives "metastable" for roton and paired fluids; nothing in the run derives this. Mark them as recalled.

14. **WORDING (case §5, F05).** Numbers match the opened source (onset about 1.6 mm/s, peak sound 6.2 mm/s, about 60% condensate, no uncertainties). "Separates the interacting condensate from the ideal-gas value" is a comparison with theory: no ideal gas was measured, and the authors expect finite dissipation below the crossover. The paper also gives a vortex estimate of about 0.7 mm/s and argues that nucleation dynamics sets the onset. The experiment does not test $v_*=\inf E/P$ quantitatively. Zieve statements (peaks at 0 and $h/m$, $2h/m$ rare and unstable, $h/2m_3$) match the review.

15. **WORDING (case short answer).** It is readable. It names CON, TZE, SPE, CVX, NSE, BCV, SGV, NZR, PHV and NZA. $m_*$ and $\hbar$ are not explained there. The $\rho_s$ sentence omits Galilean invariance, the quasiparticle picture and the premise of finding 1. "As for any ordinary body" is fine. "No friction" means no emission; reversible forces are not excluded, as F01 says.

16. **WORDING (F03).** The relativistic PHV example gives one value, $\pi c^2$ times a unit factor. Say that it changes continuously with the potential, which is what shows that no steps exist.

The checks in F01–F05 pass. They do not test the statements in findings 1–6.

## C. Verdict on each premise row

| row | author | review |
|---|---|---|
| CON | NEEDED | agree (body plus third party; other premises kept) |
| TZE (no drag) | NEEDED | agree |
| SPE | NEEDED, close to result | agree |
| CVX | NEEDED | agree as "cannot be dropped"; weaker replacement exists (9) |
| NSE | NEEDED | agree |
| heavy body; one at a time | REDUNDANT | agree |
| Galilean or Lorentz, resting fluid | REDUNDANT | agree |
| condensate, phase, statistics, interaction | REDUNDANT given SPE | agree |
| BCV | NEEDED | agree only after the repair (4) |
| SGV | NEEDED | agree |
| NZR | NEEDED | agree (kinematic) |
| PHV | NEEDED | agree |
| OPR | UNRESOLVED | agree |
| statistics, temperature, interaction, $v_*>0$ for steps | REDUNDANT | agree |
| NZA | NEEDED | agree |
| $v_*>0$, TZE, interaction for winding | REDUNDANT given NZA | agree |
| NZA from repulsion | UNRESOLVED | agree |
| TZE ($\rho_s$) | NEEDED | agree |
| NZD | NEEDED | Fermi countermodel is correct; sufficiency claim is wrong for bosons (2) |
| NBG | NEEDED | disagree as stated; merge with Galilean invariance (3) |
| Galilean invariance; quasiparticle gas | UNRESOLVED | Galilean: see (3). Quasiparticle gas: UNRESOLVED |
| state without quasiparticles stays at rest | not listed | missing; NEEDED (crystal, density wave) and close to the result (1) |

**Weakest step:** the $\rho_s=\rho$ block (findings 1–3 and 12).

## Second round (2026-12-24)

Read: the revised notes, the case page, P156 (source and final page) and the corrections table. New exact checks are sections 7–11 of [review_independent.py](review_independent.py).

### The points asked

**1. Merged premise GNB.** The author is right to reject my "NEEDED". With NDR listed, the periodic potential breaks two premises, so it shows nothing about GNB. I withdraw that part of finding 3. UNRESOLVED is cautious, but the stated reason is weak. The boxed derivation never uses GNB: NDR removes the ground term and NZD removes the excitation term. It enters only through what $p$ means. The formula is right if each excitation carries true momentum $p$. QPG now allows quasimomentum, and then the mass current of an excitation need not be $p$, so the formula does not follow. Either say "true momentum $p$" in QPG, and then GNB is REDUNDANT by the displayed proof, or keep quasimomentum and give the current. See R2.

**2. Two densities.** The block is much better. It says plainly that NDR holds almost all of the result. The Bose bound $-\partial n/\partial\epsilon\le T/\epsilon^2$ and the Fermi integration by parts are correct. The order of limits is now stated. Three points remain (R1, R3, R4).

**3. Repaired model.** Correct. $f\ge0$, so the energy is bounded below. At fixed mass the uniform rest state is the minimum (Cauchy–Schwarz). Mass and $\int\rho q$ are conserved. At $q=3/5$ the flow is hyperbolic and $\omega$ takes both signs. BCV is NEEDED. One remark: $f''<0$ for part of the range of $q$ (for example $q=0.9$), where the equations are not well posed. The note uses small excitations near $q=0$ and $q=3/5$ only.

**4. Ring and band.** The threshold and the words "local energy minimum" are right. The sink is stated, and elastic $+1\leftrightarrow-1$ reversal covers the ideal gas. The band is now limited correctly. "Only into a sink" is too strong (R5).

**5. Rows close to the result.** NEEDED is the right word under the plan's rule, and the paper defines it that way. SPE and NDR are rightly labelled as close to the result. For CVX, "NEEDED: cannot be dropped. Sufficient, not necessary" is consistent: needed in this list, not a necessary condition of the physics. The weaker condition $K(p)-K(p-P)<v_*|P|$ is correct.

**6. Experiment.** Matches the opened text: onset about 1.6 mm/s, peak sound 6.2 mm/s, vortex estimate 0.7 mm/s, local-sound estimate 2.6 mm/s, no uncertainties. "So $v_*=\inf E/P$ is not tested quantitatively" is right. The bound is one-sided, so an onset above the vortex estimate does not contradict it. Resolved.

**7. Case page and paper.** The short answer is readable. It names CON, TZE, SPE, CVX, NSE, BCV, the four circulation premises, NZA, NDR and NZD. It does not say that the zero-temperature statement holds only in a picture of independent excitations (R7). Other overstatements are R6, R8 and R9.

### First-round findings

| finding | status |
|---|---|
| 1 ground-state premise | resolved (NDR); see R1 for its countermodel |
| 2 bosons | resolved; see R3 |
| 3 GNB | merge done; my NEEDED withdrawn; see R2 |
| 4 field model | resolved |
| 5 "linearly stable" | resolved |
| 6 energy sink | resolved; see R5 |
| 7 warm superfluid | resolved |
| 8 filled band | resolved |
| 9 convexity | resolved |
| 10 scope of body and motion | resolved |
| 11 state set | resolved |
| 12 order of limits | stated; not applied to two arguments (R1, R4) |
| 13 lifetime wording | resolved in the notes and tables of the text; see R8 |
| 14 experiment | resolved |
| 15 short answer | mostly resolved; see R7 |
| 16 relativistic family | resolved; integral checked |

### Remaining items

**R1. GAP (F04, paper: NDR countermodel).** The crystal argument minimises $H-w\cdot P$ at $T=0$ and fixed $w$. That is not the declared order. At $T=0$, fixed size and small $w$, the centre of mass is quantised and does not move. The conclusion holds in the declared order: the centre of mass is a rotor with $I=NmR^2$. At $T>0$ its equilibrium has $\langle L\rangle=I\Omega$ up to terms $e^{-2\pi^2IT/\hbar^2}$, and $IT/\hbar^2\to\infty$ as the size grows. Replace the two lines. Note also that counting the centre of mass as part of the state without excitations is a choice of the split; say so.

**R2. GAP (F04, QPG).** "Momentum (or quasimomentum)" with the weight $p^2$ is not justified for quasimomentum. See point 1. The caveat came from my finding 1; adding the word does not settle it.

**R3. GAP, small (F04, NZD).** "The rest is exponentially small" needs growth at large $p$, for example $\int p^2e^{-\epsilon/T_0}d^3p<\infty$ for some $T_0$. A dispersion that saturates satisfies NZD and makes the integral diverge. The Fermi step needs the same.

**R4. GAP (F04, static potential).** The bound is stated for the twist response of the finite ring's ground state. The run defines $\rho_s$ in another order and says that the ground-state twist does not detect superfluidity. So the bound is not shown for the run's $\rho_s$. It does hold there. Apply the same phase factor $U$ to the thermal state $\sigma$: the variational principle gives $F(\Phi)\le F(0)+{\rm Tr}\,\sigma\,(U^\dagger H_\Phi U-H)=F(0)+\frac{\hbar^2}{2m}\int n_T\theta'^2dx$, the cross term vanishing for a real Hamiltonian. Add this line.

**R5. GAP (F02, paper).** "Below the threshold ... decays through these modes only into a sink" is not shown, and resonances contradict it. With $e_1=1$ and $U=105/128$, two quanta of $k=-1$ and one of $k=-2$ have total energy zero. A static wall that takes angular momentum may create them. Write "is linearly stable in time; a decay needs a sink or a resonance".

**R6. GAP (paper, "Routes").** "The speed limit and the winding number are independent arguments ... there the threshold agrees." The winding argument has no threshold. The agreement is between F01's $v_*$ and the Bogoliubov energy minimum of F02. These are one computation seen from two frames, not two independent arguments.

**R7. WORDING (case short answer, abstract).** Add "in a picture of independent excitations" to the zero-temperature sentence. The key TZE also means two things: no excitation at the start, and the limit $T\to0$.

**R8. WORDING (final equations, table F05).** "Metastable above the ring threshold" contradicts "'Metastable' is used for recalled results only"; write "local energy minimum". "Crystal, $v_*>0$" counts phonons only. Walls that carry the crystal create rigid motion, with $E/P\to0$, so by F01's own rule for the state set $v_*=0$ there. The case table says "not treated".

**R9. WORDING (F05 and paper tables).** $\rho_s=\rho$ for the repulsive condensate and the nodal pairs is not marked (r), but it rests on NDR, which the run does not derive for any fluid ("Open"). Write "$\rho$ given NDR".

No ERROR remains.

### Verdict rows after revision

| row | verdict | review |
|---|---|---|
| CON, TZE, NSE, BCV | NEEDED | agree |
| SPE, CVX | NEEDED | agree |
| redundancies, drag | REDUNDANT | agree |
| SGV, NZR, PHV, NZA | NEEDED | agree |
| OPR, NZA from repulsion | UNRESOLVED | agree |
| redundancies, circulation and winding | REDUNDANT | agree |
| NDR | NEEDED | agree; repair the countermodel's limit (R1) |
| NZD, TZE | NEEDED | agree |
| GNB | UNRESOLVED | acceptable; REDUNDANT once QPG says true momentum (R2) |
| QPG | UNRESOLVED | agree |

**Weakest step now:** QPG and NDR in the $\rho_s$ block, with the order of limits applied to its countermodel and its bound (R1, R2, R4).
