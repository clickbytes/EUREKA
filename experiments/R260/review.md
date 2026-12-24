# R260 · FR39 · Independent review

2026-12-24. Reviewer of F01–F05, RUN-001, sources.md and [FR39](../../reconstruction/FR39.md). The derivation in §1 was written from [PLAN.md](PLAN.md) before the author's notes were read. [Checks](review_independent.py).

## 1. Derivation from the plan

**F01.** Differentiate $V(e^{\epsilon T_a}\phi)=V(\phi)$ twice at a minimum $v$: $V''T_av=0$. So there are at least $\mathrm{rank}\{T_av\}$ flat directions. For $K\ddot u+(V''+S(k))u=0$, min-max gives that many branches with $\omega^2\to0$ if (i) $S(k)\to0$, (ii) $K(k)$ stays bounded below as $k\to0$, (iii) there is no first-order time term, (iv) the uniform state is stable. (i) needs a coupling summable uniformly in the volume. $J=g/N$ on $N$ sites gives $S(k\ne0)=g$. Without (ii): $K\propto k^2$, $S\propto k^2$ gives a gap. Without (iii) two flat directions can pair into one branch.

**F02.** Lattice: finite-range $H$, on-site charge, $[H,Q]=0$, a stationary state with $\omega([Q,a])\ne0$, a Lieb–Robinson bound. The commutator $\omega([Q_R(t),a])$ does not depend on $t$, so its Fourier weight sits at zero energy and, with translations, near $k=0$. This gives spectral weight, not a sharp mode. With relativity, locality, positivity and a conserved current give $\rho(\mu^2)=Z\delta(\mu^2)$ (standard result, source not opened).

**F03.** Quadratic theory with $M$ (first order, rank $2r$), inertia $g$, stiffness $h>0$, $g>0$ on $\ker M$: $\det(-\omega^2g+i\omega M)$ vanishes to order $2(n-r)$, so $n-r$ branches go to zero. Ferromagnet: $n=2$, $r=1$. Antiferromagnet: $r=0$. Crystal: translations and rotations are spacetime symmetries, and the rotations give no independent fields.

**F04.** Coulomb: $\omega^2\propto k^2U(k)$, a gap for $D=3$ only. Gauge field: the order parameter is not gauge invariant, so the premise "order" changes meaning. Low dimension at $T>0$: Bogoliubov's inequality gives $m^2\le\beta C/\int d^Dk/(ck^2+c'|h|)$. This removes the order, not necessarily the gapless excitations. Explicit breaking: a gap.

The author's notes agree with this on the main lines. The algebra of F01 §2, F02 §1–2 and §4, F03 §2 and F04 §3 is correct.

## 2. Findings

1. **ERROR** (F01 §3, FR39 row SHR). "$\sum_r|J(r)|<\infty$ gives $\omega\to0$" is used as the meaning of SHR. The countermodel satisfies it: $\sum_{r}g/N=g(N-1)/N<g$, bounded uniformly in $N$, and the gap is $g$. So the model that "drops SHR" does not drop it as written, and the bullet is false for volume-dependent $J_N$. Required: one $J$ independent of the volume on $\mathbb Z^D$, or uniformly vanishing tails $\sup_N\sum_{|r|>R}|J_N(r)|\to0$. Dominated convergence needs this.
2. **GAP, the most serious** (FR39 headline and table). The page lists CSY, SYM, BRK, SHR, GLB for claim A and calls ACT redundant. A premise is missing: the inertia must not vanish as $k\to0$. Model: $L=\tfrac12(\nabla\dot\theta)^2-\tfrac12(\nabla\theta)^2$ on a lattice. It is local, shift symmetric, ordered, frictionless, with positive stiffness and no gauge field. Every mode with $k\ne0$ has $\omega^2=1$. F01 has this premise (a constant positive definite $K$ inside ACT), but the page drops it. The charged superfluid of F04 §1 is the same mechanism: $U(k)=4\pi q^2/k^2$ is an inertia $\propto k^2$ for $\theta$. Either add a row "inertia bounded below (NEEDED)" or define SHR for the whole Hamiltonian, including the momentum terms. Caveat: in the model the uniform mode is undetermined and its charge vanishes. That is what the missing premise would exclude. The redundancy of ACT also needs local equations of motion.
3. **GAP** (F01 §2, F03 §4). The premise definitions do not fit the NCM countermodel. ACT demands a positive definite $K$, but the F03 Lagrangian allows $g=0$ and the quantum ferromagnet has none. NDM is defined in F01 as "the $q^2$ term of the dispersion is positive". The ferromagnet has $\omega^2\propto k^4$, so it fails that wording. Repair: define NDM as positive gradient stiffness $h>0$, and state the countermodel with $g>0$. Then the verdict holds: one branch $\omega\approx hk^2/\mu$ and one gapped $\omega\approx\mu/g$.
4. **ERROR** (FR39 §4). "explicit breaking (gap$^2\propto$ breaking)" is false for the ferromagnet in a field, where gap $=h$ (F02 §5, F04 §4). Restrict it to the case with inertia and no first-order term.
5. **GAP** (F02 §3). "the double commutator is $\le ck^2$" and $\chi\ge m^2/(ck^2)$ in finite volume. A finite-volume Gibbs state with no field has $m=0$. With a field the bound derived in F04 §3 is $ck^2+c'|h|$. Write $\chi\ge m^2/(ck^2+c'|h|)$.
6. **GAP** (F02 §4, FR39 row HOM). The redundancy of translation invariance is proven for ground states only, and needs uniqueness (stated) and uniformly bounded interactions and charges (not stated). Without translation invariance, §1 needs these bounds for the boundary sum. Thermal states are not covered.
7. **GAP** (FR39 row REL). "REDUNDANT (lattice proof)" removes REL only by replacing the setting: finite-dimensional sites and finite range on a lattice. F02 "Limits" leaves bosons, the continuum and power laws open. Write "REDUNDANT on that lattice domain".
8. **GAP** (F02 §1). The parenthesis "the proof works for any interaction with a Lieb–Robinson bound of exponential tail" is not shown. The text counts only boundary terms of finite range. Exponentially decaying interaction norms would do it, and need one more line.
9. **GAP** (F05, FR39 §5). The stated discriminator is the power of $q$. For La$_2$CuO$_4$ the linear law in the opened text is a statement of spin-wave theory ("At low energies the spin waves disperse linearly"). The note does not rely on any measured velocity. So the measured side of the comparison is the manganite alone, and its $q^2$ law is the form that was fitted. As F05 says, neither branch count separates, since the lattices give one and two branches anyway. Say that the antiferromagnet's power is theory here, or open a measurement such as the Coldea et al. dispersion that the source reproduces.
10. **WORDING** (FR39 short answer). "gradient stiffness", "generators" and "zero mean commutators" are not explained, so the answer is hard to read without the project. "only if" claims necessity in general. The evidence is one countermodel per premise: write "each of these cannot be dropped". The answer also gives no domain: proven for a linear classical theory and a finite-range lattice.
11. **WORDING** (F02, F04 premises). One-site translation invariance excludes the Néel state, one of the two examples. Use invariance under a sublattice of translations. The F04 §3 proof in fact needs no translation invariance if $m$ is read as the volume (or staggered) average; the text uses it silently when it writes $m=\omega([q_0,a_0])$.
12. **WORDING** (F05 matrix, FR39 row ISY). The crystal state is only periodic, so it keeps HOM and the "uniform static state" of F01 only in that sense. Say so. Also $D\ge2$ is needed for $D<D(D+1)/2$. The proof of F02 uses ISY for claim A, while the table lists ISY under C only. Stationarity is a premise of claim A that has no row.
13. **WORDING** (F02 §5 and FR39 row CSY). The Ising countermodel has a continuous symmetry (rotation about $z$), which is unbroken. The premise dropped is "the broken symmetry is continuous". The classical double well has no such problem. BRK defined through a charge $Q$ must also be restated for a discrete symmetry.
14. **WORDING** (RUN-001 F01 line). "with an action and a gradient energy at least as many branches go to zero" omits "no first-order time term". The ferromagnet contradicts the line as written.
15. **WORDING** (FR39 §1, §4; F03). "the last two names" should name the two opened abstracts. $\sigma$ in $k^{\sigma/2}$ is not defined on the page. F03 should state that there are no other gapless fields (a metal has some). In F03 §2 the gapped partners need the Schur complement of $g$ to be positive, not only $g_{uu}>0$.

Sources checked (arXiv PDFs, 2026-12-24). [Zhang et al.](https://arxiv.org/abs/0708.2891): $188\pm8$, $\Delta=0.75\pm0.40$ meV, $176\pm5$ and $\Delta<0.02$ meV appear as quoted. [Tranquada](https://arxiv.org/abs/cond-mat/0512115): gaps 5.5(5) and 2.8(5) meV appear as quoted. The arithmetic $1.3\sigma$ is right. Lieb–Robinson and the counting-rule papers were not re-opened.

## 3. Verdicts

| row on the case page | author | review |
|---|---|---|
| CSY, A | NEEDED | agree (finding 13) |
| SYM, A | NEEDED | agree |
| BRK, A | NEEDED | agree |
| SHR, A | NEEDED | agree with the verdict; the definition must change (finding 1) |
| GLB, A | NEEDED, reading-dependent | agree, only for BRK as a non-invariant minimum (classical). Under the F02 definition of BRK the model has no order |
| inertia bounded below, A | no row | NEEDED (finding 2) |
| HOM, A | REDUNDANT | agree for unique ground states with uniform bounds |
| REL, A | REDUNDANT | agree on the finite-range lattice only; otherwise UNRESOLVED |
| $D\ge3$ given BRK | REDUNDANT; BRK fails for $D\le2$, $T>0$ | agree |
| ACT, A | REDUNDANT classically | agree given local equations and the inertia premise |
| ACT, B | NEEDED | agree |
| NDM, B | NEEDED | agree, with NDM as stiffness (finding 3) |
| NCM, B and C | NEEDED; REDUNDANT given REL | agree within the imported quadratic theory (finding 3) |
| ISY, C | NEEDED | agree (finding 12) |
| sharp quasiparticle | UNRESOLVED | agree |

**Weakest step.** The meaning of "short range" and of the kinetic premise (findings 1 and 2). The headline sufficient set is not sufficient as the page states it.

**Overall.** CONDITIONAL is the right outcome. Findings 1, 2 and 4 should be repaired before the case is recorded as reviewed.

## Second round (2026-12-24)

Read: the corrected F01–F05, RUN-001, sources.md, `check.py`, [FR39](../../reconstruction/FR39.md), [P149](../../papers/P149/paper.pdf) (all 7 pages, final equations, registry, README). The arXiv PDFs of [Steinhauer et al.](https://arxiv.org/abs/cond-mat/0111438) and [Marti et al.](https://arxiv.org/abs/1404.5631) were opened. `check.py` passes. New checks 9–11 in [review_independent.py](review_independent.py).

### The six points

1. **Inertia.** $K(k)\ge\kappa>0$ with a volume-independent $J$ closes the gap in the classical argument: min-max gives $\omega^2\le G(k)/\kappa$ on the flat space. The countermodel keeps the other premises, and its caveat is stated. On the quantum lattice the claim "part of SHR" is right: a finite-range momentum term has bounded $K^{-1}$. With $G(k)\ge0$, the classical premises for claim A are now sufficient. The lattice premises, with sublattice translations, are sufficient too.
2. **Short range.** The single-$J$ definition is right and excludes $g/N$. The family version is still incomplete (item S5).
3. **Ferromagnet and stiffness.** NDM as positive stiffness and $g>0$ repair the countermodel. One definition still clashes (item S6).
4. **Finite volume.** $ck^2+c'|h|$ is now right. The volume-average form of F04 §3 and its bound $m^2\le\beta\max\|a_x\|^2/(N^{-1}\sum_k(ck^2+c'|h|)^{-1})$ are right.
5. **Experiment.** Quoted numbers match the sources: speed $2.0\pm0.1$ mm/s; $\alpha=2.04\pm0.01$ (stat); $m^*/m=1.038\pm0.002\pm0.008$; gap $h\times2.5\pm0.1\pm0.2$ Hz. What separates is the magnon power. It rejects two linear spin waves. The sound measurement is in a spin-polarized gas where only the phase mode is probed, so it adds no information on the count. The pages say that no single system measured all three generators. Items S1, S2, S8.
6. **Case page and paper.** No claim of novelty, confirmation or peer review. The domain is now stated. The first paragraph of the short answer is correct. Items S3, S4, S7.

### First-round findings

| no. | status | note |
|---|---|---|
| 1 | resolved, with a remainder | S5 |
| 2 | resolved | INR in F01, matrix, table, headline and paper |
| 3 | resolved, with a remainder | S6 |
| 4 | resolved | |
| 5 | resolved | |
| 6 | resolved | |
| 7 | resolved | |
| 8 | resolved | |
| 9 | resolved; the replacement has new items | S1, S2 |
| 10 | partly resolved | S3, S7 |
| 11 | resolved | |
| 12 | resolved | the key ISY labels two rows with different wording; harmless if the two are meant as one premise |
| 13 | resolved | |
| 14 | resolved | correction table; the old line is kept as first written |
| 15 | resolved | |

### Remaining items

- **S1 · ERROR** (FR39 §5, F05, P149 experiment page). The magnon was measured in a 115 mG field. The source says this field gives a gap $\hbar\omega_L$ with $\omega_L=2\pi\times80$ kHz, which is removed by going to a rotating frame. The pages quote only the residual $h\times2.5$ Hz "from dipolar forces". By the page's own SYM row, a ferromagnet in a field has gap $h$. State the Larmor gap and the rotating frame (the source also gives a quadratic shift of 0.9 Hz). Also, the exponent is that of the frequency above the gap: the method measures $\omega(k)-\omega(0)$.
- **S2 · ERROR** (RUN-001, correction row 9). "both powers measured" is false. No exponent was fitted to the sound data. The speed comes from a fit of the Bogoliubov form, which is linear at small $k$ by construction, with $\mu$ free. FR39 §5 itself says only "linear at low $k$", which the source supports.
- **S3 · GAP** (FR39 short answer). The internal-symmetry premise (NEEDED for claim C, the crystal) is not named. The second paragraph gives conditions for a fixed speed, not for the count. Add one sentence, for example: "Counting one wave per broken symmetry also needs the symmetry to act inside each point, not to move points."
- **S4 · GAP** (P149 final equations F02; same in the registry). The boxed implication lists finite range, stationarity, $[H,Q]=0$ and $m\ne0$, but not translation invariance. Without it "$k\to0$" has no meaning. Add "invariant under a sublattice of translations".
- **S5 · GAP** (F01 §3). For a family $J_N$, uniformly small tails are not enough. Nearest-neighbour $J_N=N^3$ has no tail, and $\omega^2$ at $k=2\pi/N$ grows like $N$. Add $\sup_N\sum_r|J_N(r)|<\infty$. RUN-001 row 1 repeats the short form. The paper states only the single-$J$ version and is correct.
- **S6 · WORDING** (F01 premises, P149 A01). ACT is defined to exclude first-order time terms in F01. The ferromagnet then drops ACT as well as NCM. Let ACT mean an action without friction and list "no first-order time term" separately (it is NCM in the quadratic theory). The first-order exclusion is not needed for claim A: $\det V''=0$ keeps a root at zero.
- **S7 · WORDING** (FR39 short answer). "For that the motion must have no friction, it must cost energy …" reads as necessity, and the second "it" has the wrong subject. "Partners" is used before any explanation. Say "conserved quantities that do not commute on average", then call them partners.
- **S8 · WORDING** (FR39 §5). Say that the sound condensate is held in a magnetic trap with a 2 G bias field, so its spin is fixed and only the phase symmetry is tested. The separation rests on the magnon.
- **S9 · WORDING** (F01 §3, F04 §1, P149). The two-dimensional Coulomb example is offered as "not summable, still gapless". In the Lagrangian reading its coupling is local and its inertia vanishes as $k$. So it shows that INR is not necessary either. Say which premise it breaks.
- **S10 · WORDING** (P149 F05 text). "Conservation needs an action or a Hamiltonian" is stronger than [FR12](../../reconstruction/FR12.md), which also obtains momentum balance for an identical pair without an action. Write "does not follow from symmetric equations alone".

### Verdicts after the second round

All verdict rows on the case page are supported on their stated domains, including the new INR row. ISY and stationarity for claim A are correctly UNRESOLVED. The weakest step is now the experiment's description (S1), then the unproven step from the finite-range lattice to the gases used in it. CONDITIONAL remains the right outcome. S1–S4 should be repaired before the case is recorded as reviewed.
