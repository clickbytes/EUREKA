# R279 · review (FR56)

2026-12-24. Internal review by a separate worker. Not peer review. Checks: [review_independent.py](review_independent.py).

## Derived before reading the notes

From the [plan](PLAN.md) only:

- Spin one: invariance under $\varepsilon\to\varepsilon+\alpha q$ gives $\sum\eta g=0$, if the hard amplitude is not zero, each pole joins states of equal mass, and the infrared problem is set aside.
- Spin two: $\sum\eta gp=0$. Equal $g$ follows only for species connected by non-forward scattering, one link per extra species.
- "Momentum conservation is needed" looked like a possible relabelling $\pi=gp$.
- Equal coupling gives equal fall only if no other long-range field acts.
- Spin $\ge3$: no soft coupling at generic momenta. A mass removes the shift.

Not derived beforehand: the tangent-space lemma, the two dressed countermodels, the exchange argument for linking, the price table. I knew the case list from the plan and the Weinberg results from memory, so this is not blind.

## Findings

1. **ERROR · "every species couples" and "only one graviton".** [F02](F02.md) and the FR56 table call "every species couples" and linking redundant given each other, and also call "only one graviton" redundant. Both cannot hold. Take two decoupled copies of gravity, species $a$ in one and $b$ in the other, with different strengths. Every species couples to a massless helicity-two quantum. SMX, POL, REL, HE2 and CON hold. There is no single $g$. With coupling vectors $(1,1)$ and $(1,-1)$ the tree exchange between $a$ and $b$ also cancels. The exchange argument assumes that $a$ and $b$ couple to the *same* quantum with a sum that does not cancel. Repair: LNK follows from "every species couples" only with one graviton (or with $\sum_Ig^I_ag^I_b\ne0$). Several gravitons are harmless only given LNK. FR17 section 4 already lists the two-graviton world.

2. **ERROR · "no long-range force at all".** The first paragraph of FR56 says quanta of spin three or more "cannot give a long-range force at all". The proof excludes only the $1/q$ coupling, hence a $1/r$ potential from one-quantum exchange. [F03](F03.md) itself says couplings with more derivatives give forces that fall faster; those can still be power laws. Write "cannot give a force that falls like gravity or the electric force (inverse square)".

3. **GAP · CON countermodel.** The model is consistent, but it does not change any motion. With $\pi_a=k_ap_a$ it is the ordinary theory. Velocities are $p/E=\pi/E_\pi$. All bodies still fall equally: the force on $a$ is proportional to $k_am_a$, and so is its inertia (checked). Unequal $g_a=gk_a$ is strength per unit wave number. In fact $\sum\eta gp=0$ alone gives $g(p\cdot\varepsilon)^2/(p\cdot q)=(\pi\cdot\varepsilon)^2/(\pi\cdot q)$ with $\pi=gp$: coupling one for every species, per unit of a conserved momentum (for $g>0$). So NEEDED holds only if $p$ is defined as the wave vector of the state, apart from conservation, which is a different action constant per species. The note says this in two sentences; the table and the page do not. Either state the definition in the row and on the page, or mark the row UNRESOLVED as a physical premise.

4. **GAP · REL and POL countermodels do not conserve momentum.** $S=W(S_h\otimes1)W^\dagger$ is unitary (a controlled displacement, with both cutoffs). But $W$ does not commute with translations. The one-quantum element has matter momentum $p_\beta=p_\alpha$ and an extra quantum of momentum $q$. So CON, which [F02](F02.md) lists as kept, holds only at leading order in $q$. F01 does not use CON, so the spin-one rows are not affected.
   - REL can be repaired: a preferred-frame transverse field with coupling $\int\mathbf A_T\cdot\mathbf J$ to a non-conserving matter Hamiltonian is unitary and conserves momentum exactly (not written out or checked by me). The [R237/F02](../R237/F02.md) preferred-frame model also serves: extra helicities 1 and 0 break no listed premise. So the "correction" that dropped it was not required.
   - POL has no exact-momentum version in the notes. A translation-invariant exponent with recoil would probably do it. Until then say "at leading soft order".

5. **GAP · linking by exchange uses a premise that is not listed.** POL speaks only of poles from a *soft external* quantum. The LNK argument (F02) and "no separate scattering premise" (F03) need factorization on an *internal* exchange line, and analyticity, to get a nonzero amplitude at generic momenta. Add this to POL or name it.
   - The recalled residue itself is correct. On shell with complex null $q$ and $p\cdot q=0$, put $p\cdot\varepsilon_+=imu/\sqrt2$, $p\cdot\varepsilon_-=im/(u\sqrt2)$. Then $\cosh y=-p_a\cdot p_b/(m_am_b)$ with $e^y=u_a/u_b$, and the two-helicity sum is $2(-m_am_b/2)^s\cosh sy$ (checked for $s=1..4$). So "not derived here" can be removed. For $s\ge3$ the like-species exchange has a positive sum over several quanta, so finding 1 does not hit F03.

6. **GAP · CON redundant for spin $\ge3$.** F03 covers "a linear law" and "no law". Other laws are not covered. And the second REDUNDANT claim (the exchange supplies a process) uses momentum transfer, hence CON. The two are not proven together. Claim: CON is redundant given that the amplitude is nonzero on an open set of an on-shell set cut out by a linear law or by nothing.

7. **GAP · spectator premises of the pages.** The premise tables omit: the hard amplitude is not zero (it is in the boxed statement only); the infrared separation is Lorentz invariant (folded into SMX and POL, though an energy cutoff is frame dependent); a finite speed shared by matter and quantum. The ledger's REL also allows Galilean relativity, so the price needs FIN and ONE as well as REL.

8. **GAP · massive countermodels.** A massive quantum has $q^0\ge\mu$, so "$q\to0$" in POL reads as the window $\mu\ll\omega\ll E$. Proca or Fierz–Pauli with a non-conserved source is unitary only below a cutoff, while SMX asks for a unitary S-matrix. F01 says "effective theory" but F02 and the table do not discuss it. The dressed construction with all massive polarizations would give an exact unitary soft-sector model. The verdict NEEDED survives.

9. **WORDING · measurements.** The plan allows numbers only from opened sources. [sources.md](sources.md) lists MICROSCOPE as "search result" and Borexino as "not opened". I opened both abstracts on 2026-12-24: $\eta$(Ti,Pt) $=[-1.5\pm2.3\,({\rm stat})\pm1.5\,({\rm syst})]\times10^{-15}$ ([arXiv:2209.15487](https://arxiv.org/abs/2209.15487)) and $\tau>6.6\times10^{28}$ yr at 90% C.L. ([arXiv:1509.01223](https://arxiv.org/abs/1509.01223)). Both values are right. Update the depth to "abstract".

10. **WORDING · page readability.** The brief asks for a two-sentence answer first; there are two paragraphs. "Spin" and "charge" are not explained; "charge" here means the emission strength, which may be zero, and then the statement is empty. The short answer should say: collisions that actually occur, in three space dimensions, and that the finite common speed is assumed. The row "exactly three space dimensions (any $D\ge4$ works)" mixes space and spacetime; "helicity $\pm1$" is a $D=4$ notion.

11. **WORDING · notes.** F01 says the hard amplitude "is invariant (a phase for spinning legs)"; massive spinning legs get a Wigner rotation matrix, so it is covariant. [F04.py](F04.py) sets `removed = set()` by hand, so its last assertion tests no verdict. [F01.py](F01.py) has `assert ... or True`. [F02.py](F02.py) assigns `legs6` twice.

## The points pressed

- **Little group.** Yes. The two null rotations give $W\varepsilon_h=\varepsilon_h+\alpha q$ with complex $\alpha\ne0$ for one helicity (checked). Finite spin (no continuous spin) is inside HE1/HE2. In and out signs are right. Pole terms, leading order and $\mathcal M\ne0$ are stated; see finding 7. Matrix couplings among equal masses are handled for one quantum.
- **R237/F02 remark.** Right. The shift from one helicity has $\Lambda=\alpha\varepsilon+\alpha^2q/2$, so $\Lambda\cdot q=0$. $\Lambda\cdot V=0$ for all such $\Lambda$ gives $V\propto q$, and two directions of $q$ give $V=0$. R237's conclusion stands.
- **Number of processes.** A connected graph of non-forward processes, $N-1$ elastic ones for $N$ species, is enough. The tangent-space lemma is correct. Species that never scatter with each other keep separate $g$.
- **Equal fall.** The step also uses the static potential (imported, UNRESOLVED, so "equal fall" is conditional on it) and one-quantum exchange at weak field. ONF is shown needed by a formula, not by a full model; I accept it.
- **Price.** No entry leaves: agreed. The users listed (CHG: FR40; IDN: FR23, FR24; BLK: FR17; GIT: FR17, FR44) match the register. None of SMX, POL, HE1, HE2 is an existing key. SMX overlaps PSN (positive norm) and SEP (free before and after) in content, and HE1 overlaps LGT, so "four" is an upper figure for new content. See finding 7 for FIN and ONE.
- **Claims.** I found no claim of novelty or confirmation.

## Verdicts

| row | author | review |
|---|---|---|
| charge conservation, gauge symmetry, momentum conservation for charge balance | REDUNDANT | agree, given SMX, POL, HE1, REL and $\mathcal M\ne0$ |
| HE1 (massless), spin one | NEEDED | agree (finding 8) |
| REL, spin one | NEEDED | agree |
| POL, spin one | NEEDED | agree at leading soft order |
| SMX | UNRESOLVED | agree |
| HE2 (massless) | NEEDED | agree (finding 8) |
| REL, spin two | NEEDED | agree after the repair in finding 4 |
| POL, spin two | NEEDED | at leading soft order only (finding 4) |
| CON | NEEDED | only if $p$ means wave vector; otherwise UNRESOLVED (finding 3) |
| LNK or "every species couples" | NEEDED | agree |
| each given the other | REDUNDANT | LNK given "every species couples" is false with several gravitons (finding 1) |
| only one graviton | REDUNDANT | only given LNK |
| ONF | NEEDED | agree |
| static potential | UNRESOLVED | agree |
| spin $\ge3$: massless, REL, POL | NEEDED | agree; POL at leading soft order |
| spin $\ge3$: CON; scattering premise | REDUNDANT | scattering premise: agree once exchange factorization is named; CON: not jointly proven (findings 5, 6) |
| three space dimensions | REDUNDANT | agree for $D\ge4$ spacetime dimensions (finding 10) |

## Not checked

- Weinberg 1964 and 1965 were not opened. Porrati and hep-ph/0210267 were not opened.
- The normalization and sign of the static potential.
- Unitarity of the massive theories below their cutoffs; the exact preferred-frame Hamiltonian of finding 4.
- Massless hard particles with collinear singularities; loops; infrared dressing.
- The linear-theory statements on massive spin two beyond the algebra of F03, and the cited FR17/FR48 results.

## Weakest step

The imported factorization (POL with SMX) in the presence of infrared divergences: with charged particles the bare amplitude vanishes, and a Lorentz-invariant separation is assumed. Among the run's own steps, the weakest are the CON verdict and the exchange-linking argument.

## Second round

2026-12-24. Read: the revised F01–F05, F04.py, the ledger snapshot, FR56, RUN-001, sources and the P168 source, registry and final equations. Sections 8 and 9 were added to [review_independent.py](review_independent.py). It and check.py pass. The snapshot's keys and users match `reconstruction/premises.json` at commit 1394edc. The first round above is unchanged.

### First-round findings

| # | status |
|---|---|
| 1 several gravitons | resolved: lists A and B |
| 2 long-range force | resolved |
| 3 CON as wave vector | resolved; see S3 for the price |
| 4 momentum in REL and POL models | resolved for REL; POL is labelled; the new EXF model needs the same label (S2) |
| 5 exchange factorization | resolved: EXF listed, residue derived |
| 6 two redundancies at spin $\ge3$ | mostly resolved (S4) |
| 7 missing premises | resolved |
| 8 massive models | resolved |
| 9 sources | resolved. A fetch summary of the Weinberg 1964 abstract page agrees with what FR56 attributes to it |
| 10 page readability | partly (S5) |
| 11 wording and dead code | resolved |

### The points pressed

- **List A** gives one $g$: the lemma plus connectedness. With several quanta each $g^I$ is one number. A, B and the models for HE2, REL, CON and LNK keep the rest of list A, the POL model at leading soft order.
- **List B** gives one $g$: the spin-two exchange residue is not zero. Exchanges of spin 0 and 1 cannot cancel it at all $y$ (checked: $1,\cosh y,\cosh2y$ are independent). Models: the free species and the two-quantum world keep the rest. The two-sector model against EXF has $V=0$ exactly, so its dressing equals the usual soft factor (checked in a frame with moving total momentum). See S1 and S2.
- **LNK and CON wording** are sound. "Not shown needed for equal fall" is right.
- **Fixed-frame fields.** Both are local and translation invariant, so momentum is conserved exactly. They keep SMX (as perturbative field theories), POL, the massless quantum, CON, linking, and the list-B premises. Extra helicities break nothing listed.
- **POL at leading soft order**: correctly stated for list A.
- **Price.** Five is a fair lower figure (S3).
- **Page and paper.** I found no claim of novelty or confirmation. MICROSCOPE and Borexino numbers match the abstracts.

### Remaining items

- **S1 · ERROR · OCC and EXF at spin $\ge3$ are not shown needed.** The model is free particles, $S=1$. FR56 defines $g_n$ as the strength with which particle $n$ emits. In a free theory nothing is emitted, so $g_n=0$ and the conclusion holds. Calling $g$ "arbitrary" gives it no meaning. If the spin-$s$ premise includes "can be emitted" (registry A01 says so), the model breaks that premise too. By the plan's rule both rows (OCC in list A, EXF in list B) should be UNRESOLVED, not "NEEDED (only trivially)". The short answer may still list them as assumptions.
- **S2 · GAP · EXF model at leading soft order.** Its dressing does not conserve momentum beyond that order, like the POL model. F02's list-B table, FR56 and the paper table list CON and the rest as kept with no qualifier. Write "EXF (at leading soft order)".
- **S3 · GAP · price bookkeeping.** CON is counted as already in the ledger. The ledger's CON is "Energy and momentum are conserved in every frame". R279's CON also says that $p$ is the wave vector with one action constant for all species, and the run shows that this part carries the verdict. Say so, or count it. "Seven names in all" also leaves out list B's "every species couples", "one quantum" and the two preparable particles. "At least five" stands.
- **S4 · GAP · list A at spin $\ge3$.** Without CON the proof needs the open set to be cut out by a linear law or by nothing. That condition is a premise of list A. Put it into OCC, not only into the CON row. The paper's F03 final formula "(or EXF and CON)" and the page's "OCC replaced by EXF and CON" also omit the two preparable particles of one species.
- **S5 · WORDING · short answer.** It is readable without the project and names the NEEDED premises, with two gaps: the first paragraph has four sentences, not two; and for spin three or more, the passing-between-particles route also needs momentum conservation, which the text states only "for gravity".
- **S6 · GAP · what counts as a species.** In every dressed model the soft quanta are free. If the quantum counts as a species, the POL model also breaks LNK and the EXF model breaks "every species couples". Say that "species" means matter species in LNK and in "every species couples".
- **S7 · WORDING · paper abstract.** "For helicity two all linked species have one coupling" leaves out conserved momentum, on which the verdict depends. Add it.

### Not checked in this round

The paper's PDF and figures (source only). The Weinberg abstract only through a fetch summary. Unitarity of the fixed-frame and massive theories beyond the statements above. Everything listed under "Not checked" in the first round, except that the fixed-frame field is now written out.

### Weakest step now

S1 among the verdicts. In the argument itself, still the assumed factorization with a Lorentz-invariant infrared separation.
