# R225 · Independent review

2026-12-24 · [Plan](PLAN.md) · [Case page](../../reconstruction/FR05.md). The five targets were derived from the plan before the author's notes were read. Checks: [review_independent.py](review_independent.py) (passes). The author's `check.py` also passes. `tools/check.py --analytical --pins` was not run. No external source was reopened.

## Outcome by target

| Target | Review verdict |
|---|---|
| F01 | PROVEN. The proof, the infinite-variance case and the equality class are correct. |
| F02 | CONDITIONAL, as claimed. Bound and dust identity are correct. The premise list needs repair (G1, G2, W1). |
| F03 | PROVEN for Robertson, translations and circle. One false statement on the box (E1). |
| F04 | PROVEN. All numbers reproduce. One premise lacks its countermodel (G4). |
| F05 | Non-selection stands. One false statement about the restricted model (E2). |

## What was confirmed

- **F01.** $x|g|^2\to0$ follows from integrability of its derivative. Equality forces $g'=\alpha xg$ with real $\alpha<0$. If a second moment is infinite it is infinite about every centre, and the other spread is positive. Hermite states give $(n+\frac12)^2$.
- **Dust identity.** $|\lambda\psi'|^2=\lambda^2[(\sqrt\rho)']^2+\rho S'^2$ pointwise, and the mean is $\int\rho S'$. It shows that particle momenta give only the first term. The second term alone already satisfies $\Delta x^2\lambda^2\int[(\sqrt\rho)']^2\ge\lambda^2/4$ (Cramér–Rao form). So F01 says nothing about the particle term.
- **Circle.** $\frac12|1-2\pi|\psi(\pi)|^2|$ is right. Box twisted eigenstates and the half-line deficiency statement are right. The Mandelstam–Tamm identity and qubit equality are right.
- **Qubit.** $c/2=1$, $\epsilon_Z=0$, $\eta_X=\sqrt2$; no-interaction $\epsilon_Z^2=2$; Ozawa left side $\sqrt2$ in both. The unbiased joint bound and $\Delta M_A\Delta M_B\ge c$ follow from the stated premises. The four-outcome POVM saturates.

## Findings

### ERROR

**E1. Box, Dirichlet state (F03 table).** The note says $\Delta K=\|(K-\bar K)\psi\|$ "is not the spread of a sharp measurement". This is false. $\psi(0)=\psi(l)=0$ lies in the domain of every self-adjoint extension $K_\alpha$. So the spectral variance of each $K_\alpha$ equals that norm. For the ground state with $\alpha=0$, $l=1$: $|c_n|^2=8/[\pi^2(4n^2-1)^2]$ and $\sum|c_n|^2(2\pi n)^2=\pi^2$ (checked). The true statement is that the extensions are different observables with different distributions, and share mean and variance on these states.

**E2. The restricted model is not another route (F05, case page "other package").** It satisfies M0–M3. A covariance with $\det\gamma\ge\lambda^2/4$ equals a pure Gaussian covariance $\gamma\,\lambda/(2\sqrt{\det\gamma})$ plus a non-negative matrix. So each allowed ensemble has the position and momentum statistics of a mixture of Gaussian $\psi$. Replace "The package M0, M2, M3 is not necessary absolutely: the restricted phase-space model reaches the bound by another route". The model is a local hidden-variable *model of* M0–M3. That makes the non-selection result stronger: even M0–M3 do not select quantum mechanics. To show that M0–M3 are not necessary, use for example independent uniform $x,p$ with $\Delta x\Delta p\ge\lambda/2$.

**E3. The "line" countermodel does not keep M0.** M0 reads "a wave on the line, or a mixture". The circle violates it. The row "configuration space is a line — NEEDED, same M-premises" therefore fails the common rule. Fix: delete "on the line" from M0, state the line as its own premise, and restate M3 on the circle with Fourier coefficients. After that the verdict NEEDED holds.

### GAP

**G1. M0 is presupposed by M2 and M3.** Both speak of $\psi$. A preparation without $\psi$ satisfies them only vacuously. The real content of M0 is that *one* $\psi$ (or one weighted family) gives both distributions. A non-vacuous countermodel: positions follow $|\psi_1|^2$ and momenta follow $\lambda|\hat\psi_2|^2$, both narrow. Each outcome has a wave description and M1 holds, but the product can be arbitrarily small. Restate M0 as "the same $\psi$, with the same weights, serves M2 and M3" and use this model.

**G2. Import of $p=\lambda k$ from P112.** [P112](../../papers/P112/paper.tex) derives $p=\lambda k$ from covariance only with $K>0$ and, for one space dimension, parity. FR05 works on a line and states neither. In 1+1 without parity P112 allows $p=\lambda k+\kappa\omega$. With massless $\omega=|k|$ and $\kappa=\lambda$, a state with $\hat\psi$ supported on $k<0$ has $p=0$ and finite $\Delta x$: the product is zero (checked). Also:
- P112 lets $\lambda$ depend on invariant labels, including the action $J$. State independence and the floor are not consequences of covariance. They come from the quantum premise A05 (not derived), plus event linking for equality between species. The table's "new (FR04)" should say "quantum, P112 A05".
- $\lambda>0$ needs positive energy, an extra premise. The bound only needs $|\lambda|\ge\lambda_0$.
- "R223, which is under correction" is out of date if P112 revision 1 is the reviewed result. The coordinator should confirm.

**G3. The C70 citation does not test this inequality.** F01 states that an ideal slit has $\Delta k=\infty$ and that experiments use other widths, which the theorem does not bound. The case page cites Nairz et al. as agreement with "the expected trade-off" next to "would refute M0–M3". Say that it uses other width measures and is not a test of $\Delta x\,\Delta p\ge\lambda/2$. Its depth is "search result only".

**G4. Unbiasedness has no countermodel, and the case page drops "for all states".** A countermodel: the sharp $Z$ measurement with the $X$ output fixed at 0 gives $\epsilon_Z=0$, $\epsilon_X=1$, product $0<1$ (checked). Add it to F04. Write "unbiased for all states" on the case page.

**G5. Some controls cannot fail.** F02.py sets `particle_dp2 = 0` and then asserts that the product is zero. Its negative control, and the one in F05.py, compare two constants. F02.py also has a `conjugate(A) * 0` term. The identities that are really tested are fine.

### WORDING

- **W1.** F02 states M1 as "the same for every preparation" but proves and tables only a floor. State the floor. In the dust model, "M1 (the local relation) holds" swaps the Fourier wavenumber for a local one. Say that M1 is used there only as the constant $\lambda$.
- **W2.** F03: Pauli's argument excludes a self-adjoint conjugate time operator. It does not exclude every time observable. Drop or weaken "So there is no theorem". Mandelstam–Tamm: require $A$ self-adjoint and note that $\Delta_A=0=d\langle A\rangle/dt$ leaves $\tau_A$ undefined.
- **W3.** F03, half line with $\psi(0)\ne0$: $K$ is not symmetric, so say that $\bar k$ is any real number. The exponential example gives product exactly $\frac12$; only the lower estimate is zero. A state strictly below: $\psi\propto e^{-x^2/2}$ has $(\Delta x\,\|\psi'\|)^2=(1-2/\pi)/4$ (checked).
- **W4.** Case page: "only with further premises" should be "here with further premises". "$\lambda|\hat\psi|^2$" should be "$\lambda k$ with density $|\hat\psi|^2$". The λ row uses a verdict outside NEEDED/REDUNDANT/UNRESOLVED. "imported" for the $[x,p]$ and disturbance rows means "historical postulate", not a cited theorem.
- **W5.** Bell test. "Local hidden variables with independent settings give $S\le2$" is correct. It is a fair test of *local completions*, not of the knowledge restriction as such. The Gaussian model makes no spin prediction, and inside its domain it agrees with quantum mechanics. Say so. "Such as the one above" points at a one-particle Bohm example in which nonlocality is not shown; name Bohm theory for many particles. A violation also does not single out quantum mechanics among nonlocal theories.

## Verdict per premise in the case-page table

| Row | Author | Review |
|---|---|---|
| M0 wave description | NEEDED | NEEDED after restating it as "one $\psi$ for both statistics"; present countermodel is vacuous (G1) |
| M1 floor on $\lambda$ | NEEDED | Agreed for the floor; fix origin and 1+1 conditions (G2) |
| M2 position $\lvert\psi\rvert^2$ | NEEDED | Agreed (logical independence only, as the note says) |
| M3 momentum outcomes | NEEDED | Agreed (dust; reword W1) |
| position on the whole line | NEEDED | Verdict right, countermodel not admissible until M0 is edited (E3) |
| wave equation, linearity, dynamics | REDUNDANT | Agreed |
| $[x,p]=i\hbar$ postulate | REDUNDANT | Agreed, given multiplication by $x$, translations and $P=\lambda K$ |
| measurement disturbance | REDUNDANT | Agreed |
| finite variance | REDUNDANT | Agreed; proof complete |
| separate uncertainty postulate given M0–M3 | REDUNDANT | Agreed. M2 and M3 are themselves quantum postulates |
| value of $\lambda$ | none | Agreed; use a listed verdict or move out of the table |
| (F05) uncertainty selects quantum mechanics | no | Agreed; argument to be corrected (E2) |
