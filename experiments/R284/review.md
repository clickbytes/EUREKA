# R284 review · FR60

Independent internal review by a separate worker, 2026-12-24. Not peer review. Exact checks: [review_independent.py](review_independent.py).

Overall: the frequency result is sound for decoupled pieces at a constant voltage (CONDITIONAL). Three verdicts or statements are wrong (1–3). The premise list misses one assumption (4).

## Derived before reading the author's notes

Derived from [PLAN.md](PLAN.md) alone:

- F01: the rate is the energy difference of states that differ by one pair, over $h$. It is sharp for two states and spreads for a wide superposition.
- F02: gauge symmetry gives a drive period $h/eV$ (one electron). $2eV/h$ also needs $2\pi$ periodicity (no protected crossing), a periodic state and, for a line at $f$, a first harmonic. Subharmonics and Landau–Zener transitions are exits.
- F03: $q$ is the charge of the pair field. Quartets give $4e$. The flux step uses the same $q$.
- F04: $K_J^2R_K=4e_J^2h_H/(h_J^2e_H^2)$. With $h$ and $e$ defined, the test needs an independent realisation or a pure-number closure.

Not derived beforehand: the split into EQP and NZR, the phase-noise model, the sufficient ground with UGS, the CON/ADE/CNT/LNK table. I did not work out an experiment with numbers.

## Findings

1. **ERROR. CNT is not shown NEEDED.** [FR47](../../reconstruction/FR47.md) finds CNT REDUNDANT given AEQ and the vertex, and says it can leave the list. F04 marks it NEEDED and does not mention this. The countermodel (two pairs per quantum, $\lambda_\gamma=2\lambda_J$) puts the light at $\omega=qV/\lambda_J$. A two-pair vertex carries $e^{2i\gamma}$ and turns at $2\omega$. A first-order transition into a mode at $\omega$ is then off resonance. So the model breaks the joint linear evolution or the amplitude equation. At resonance, $\omega_\gamma=k\omega_J$, and conservation gives $\lambda_\gamma=\lambda_J$ for every $k$ (check 4). Fix: REDUNDANT, citing R268 F03.
2. **ERROR. The NZR countermodel does not keep EQP.** With vortices in the lead, $\bar V_{\rm probe}=\bar V_J+(h/q)\nu\ne\bar V_J$. The voltmeter then does not read the $\bar\mu_j$ of the junction pieces, or the lead is not at one potential. Either way EQP fails. The other model (one normal side) has no $\gamma$, so HR1 cannot hold in it. Given EQP, the F01 proof uses no field in the leads: NZR "on the path to the probes" is REDUNDANT there. NZR in the pieces is presupposed, so UNRESOLVED, like OPR.
3. **ERROR (page, section 5). The triangle does not test $K_J^2R_K=4/h$.** It tests $K_JR_KQ_p=2$. With one charge and any common constant, $h$ cancels (check 5). The page puts "$K_J^2R_K=4/h$" and "such as the triangle" together. F04 has it right: the Kibble balance measures $h_x=4/(K_J^2R_K)$. Name the Kibble route on the page and keep the triangle for charge.
4. **GAP. A periodic state (in effect a constant voltage) is a premise and is not listed.** F02 puts it under "Setting". It is absent from the matrix, the price and the page. F02 also says $V$ need not be constant and the circuit cannot change the period. Countermodel with NJS intact: $I=I_c\sin\gamma$, $\gamma=\omega t+a\sin(\omega t/2)$. The mean frequency is $f$, and there is a line at $f/2$ with weight $-a/2$ (check 3). An incommensurate circuit mode gives lines at $f\pm\Omega$. So "circuit REDUNDANT" and "all lines are multiples of $f$" need the premise. Note that EQP as written already forces a constant $V$. Then the F02 sentence about a varying $V$ is outside the premises, and F01 has no proof for it. "HR1 if and only if" also needs uniform $\gamma$. A current-driven junction is not treated.
5. **GAP. EQP is two premises.** (a) The condensate state is stationary under $H-\bar\mu N$. (b) The voltmeter reads that same $\bar\mu$. Part (a) is close to a definition of $\bar\mu$ for the condensate. Part (b) carries the physics, and the charge-imbalance model aims at it. Either count two entries (five new, not four) or say why they are one. A varying voltage can be covered: if $H(t)=K+\mu(t)N$ and $\rho$ commutes with $K$, the phase is $N_e\int\mu\,dt/\lambda$.
6. **GAP. The F01 theorem is for decoupled pieces.** It uses $[H,N]=0$ for each piece and a stationary $\rho$. With the junction coupled, neither is exact. "Apart from the junction current" needs a stated limit (large reservoirs, weak coupling) or a premise. Also, $\langle\Psi_j\rangle\ne0$ needs a superposition of charges. For a system of fixed total charge only $\langle\Psi_2^\dagger\Psi_1\rangle$ can be nonzero. The same proof works for that product. Say so.
7. **GAP. NJS is nearly the conclusion.** Given constant $\dot\gamma$, "all junction observables have period $2\pi$ in $\gamma$" is "period $h/|qV|$". The proof is one line, so NEEDED is automatic. The page should say this plainly: the period $2\pi$ is assumed, not derived. NJS also joins two things that the register has nearly separately: no own variable (compare IRR) and no other source (SNG, ONR). Only the 4π model keeps everything else. The second drive and the phase jumps also disturb the constant $\bar\mu$ of EQP. The UGS route gives a $2\pi$-periodic current, not NJS as worded. "REDUNDANT as separate premises" is not a verdict on a listed premise.
8. **GAP. The one-constant table is bookkeeping.** The CON and ADE models multiply or shift one equation. They do not exhibit "keeps the rest", which the plan requires for NEEDED. [R268 F02](../R268/F02.md) has explicit CON, ADE and LNK models; cite them. Its theorem is a scattering theorem with SEP and a joint linear space, and it excludes permanently coupled systems. A driven junction is permanently coupled. So "$\lambda_\gamma=\lambda_J$" rests on the unlisted statement that the field is driven at the same $\omega$, with SEP left open. The page should name this.
9. **GAP. SAM and the wire.** F04 links the samples by "a wire that passes electrons". If electrons pass and charge is conserved (CHG), both samples hold the same charge, and SAM follows. The SAM countermodel is valid only when the link is by radiation alone. Also, $h_H$ enters through the coupling of the phase to flux, $g=q/\lambda$. That is MCP on the Hall side ([FR33](../../reconstruction/FR33.md) notes $g=q/\hbar$ separately). The table does not list it.
10. **GAP (small). Induced-emf countermodel for MCP.** Coupling the pair with $(1+\kappa)q\mathbf A$ either breaks gauge invariance or makes the pair charge differ from two electron charges. State which. It is acceptable as a failure of minimal coupling.
11. **WORDING. "Gauge symmetry alone allows 4π".** The conclusion is right. The argument depends on the representation. With the phase in the pairing potentials, $H$ is exactly $2\pi$-periodic ($U=1$), and the levels still exchange. Example: $E\cos(\gamma/2)\,[\cos(\gamma/2)\sigma_z+\sin(\gamma/2)\sigma_x]$ (check 2). So the point is not which operator is single-valued. It is that a continued state, held by conserved parity, need not return. "A term $\propto e^{i\gamma/2}$ is gauge invariant" holds only after a gauge change that is double-valued in $\gamma$. 4π is excluded here by NJS only. Physically that means parity relaxes or there is no protected crossing.
12. **WORDING (page).** The first sentence should say: constant voltage, lines at $2eV/h$ and its multiples. "$(15\pm49)\times10^{-8}$ for $K_J$" is a fractional correction to $2e/h$, not a value of $K_J$. "A fixed constant times that rate of turning" is clear. The list of page assumptions covers each NEEDED row of the matrix, but not the periodic state of finding 4.

## Verdict per premise row

| premise | author | reviewer |
|---|---|---|
| EGN | NEEDED | agree (model is nonlocal but keeps the listed premises) |
| EQP | NEEDED | agree for the pair; two premises (5) |
| NZR | NEEDED | disagree: leads REDUNDANT given EQP; pieces UNRESOLVED (2) |
| MCP, steady | REDUNDANT | agree; the scalar potential sits inside $\bar\mu$ |
| MCP, induced | NEEDED | agree, with 10 |
| OPR, CHF, CHG | UNRESOLVED | agree |
| NJS | NEEDED | agree, but it is nearly the conclusion (7) |
| UGS, TZE, DCL | REDUNDANT | a sufficient ground only |
| HR1 | NEEDED | agree for uniform $\gamma$ (4) |
| flux premises | REDUNDANT | agree: not used |
| shape, material, size, temperature | REDUNDANT | agree |
| circuit | REDUNDANT | only with the periodic-state premise (4) |
| PRS | NEEDED | agree |
| periodic state | not listed | NEEDED (4) |
| SAM | NEEDED | agree only without an electron link (9) |
| CON, ADE, LNK | NEEDED | agree on the strength of R268 F02, not of F04 (8) |
| CNT | NEEDED | disagree: REDUNDANT (1) |
| SEP, SPC | UNRESOLVED | agree; note that FR47 finds SEP NEEDED |

## Other points pressed

- **One $e$ and FR47.** The rank condition is used correctly in form (rank $N-1$). Its premises are not all met here (8).
- **Present SI.** The statement that $K_J$ and $R_K$ are defined is right. See 3. "Compare $h_x$ with $h$ from recoil and spheres" is pre-2019 language: with $h$ defined, those routes realise a mass.
- **Duplicates.** EQP, HR1 and SAM have no equal key at 1394edc. NJS overlaps SNG, ONR and IRR (7).
- **Novelty.** No claim of novelty or confirmation found.
- **Sources.** Reopened: Tsai, Jain and Lukens (abstract, through a fetch tool: at least 2 parts in $10^{16}$); Deacon et al. (abstract text: both coherence times agree); Scherer and Camarota (PDF text: the three corrections agree).

## Not checked

Pereverzev et al. and the ³He formula beyond dimensions. The adiabatic theorem. The thermal Andreev current. The statements on history. The FR32 and FR33 results themselves. The author's F05 price beyond reading the script. No infinite-system limit.

## Weakest step

The one-constant block of F04. It contradicts FR47 on CNT, its models are single equations, and it applies a scattering result to a permanently driven junction.

## Second round (2026-12-24)

Read: the corrected notes, [RUN-001](RUN-001.md), [the case page](../../reconstruction/FR60.md), [P173](../../papers/P173/paper.tex) (source and final equation page). `check.py` passes. Checks 7–9 in [review_independent.py](review_independent.py) are new.

### First-round findings

| finding | state |
|---|---|
| 1 CNT | resolved. REDUNDANT with resonance; the balance per event is named as missing |
| 2 NZR | resolved |
| 3 triangle | resolved; see W1 |
| 4 periodic state | resolved (SST); see G1 |
| 5 EQP | resolved (EQS, VMR) |
| 6 coupled pieces, fixed charge | resolved as a stated limit; see W2 |
| 7 NJS | resolved in the short answer and the abstract; see G1 |
| 8 one-constant models | resolved; see W3 |
| 9 SAM, Hall coupling | resolved |
| 10 induced emf | resolved |
| 11 gauge argument | resolved |
| 12 page wording | resolved |

### The points asked

- **EQS / VMR.** The split is sound. VMR is NEEDED. EQS UNRESOLVED is right: without it there is no $\bar\mu$ for VMR to refer to. EQS also holds "the junction current does not disturb it". That part is not a definition. It carries the unproved coupled limit.
- **NZR rows.** Correct. Leads REDUNDANT given VMR. At fixed total charge $\langle\Psi_j\rangle=0$, so NZR in the pieces should read $\langle\Psi_1^\dagger\Psi_2\rangle\ne0$.
- **SST, mean voltage, circuit, SNG.** The verdicts hold. $\bar V$ is well defined through SST, and the short answer starts from a constant $V$. "Circuit REDUNDANT given SST" is right. See G1 for how NJS, SNG and SST are worded.
- **Fixed total charge.** The formula and its sign are right (check 7). The limit to decoupled pieces is stated in F01, P173 and the Open list.
- **NJS.** Said in the short answer (third assumption) and in the abstract.
- **One constant.** CNT, SAM with and without a wire, and the Hall flux coupling are right. The coupling factor in `F04.py` is inserted by hand, not derived from a Hall model.
- **Price.** Six new entries agrees with the list. It is a lower bound: the coupled limit and the event balance are open and not counted. FR47's joint linear space (JSS) is used for one $h$ and is not a register entry. SNG is registered for interfering sources; its use here is wider and should be said.

### Remaining items

No ERROR found.

- **G1 (GAP). NJS still excludes outside sources.** "Its state is fixed by the two field values" is false for a barrier modulated from outside (check 9). So the SNG model does not keep NJS as worded. Also, an outside ac voltage acts on the junction, so SNG as worded overlaps SST. Suggested: NJS, "the junction has no dynamical variable of its own, and its law has period $2\pi$ in $\gamma$"; SNG, "no source acts on it except through $V(t)$". The SST model should then say that its modulation comes through $V$.
- **G2 (GAP). Method of the Tsai comparison.** F05 gives "voltages opposed in a superconducting loop" and a growing current with the citation "(abstract)". The abstract, reopened through a fetch tool, names the two junctions and the bound but no method. The page repeats "voltages opposed". Mark the method as recalled, or drop it. The number is right.
- **G3 (GAP). A line at $f/2$ does not single out NJS.** By the run's own SST model it can also come from the circuit. F05 says to "watch the emission" for a junction without NJS. P173 states that the Deacon junction "does not satisfy NJS on short times" as fact. Write "would not, on the authors' model; a periodic-state failure would also give such a line".
- **W1 (WORDING). "$h$ cancels".** It cancels when junction and Hall sample have the same $h$. The triangle does test $h_H/h_J$ (check 8). "It tests the charges and the pair number, not $h$" should say "not the value of $h$".
- **W2 (WORDING).** The abstract and the README say "all results are conditional" but not that the phase rate is proved only for decoupled pieces.
- **W3 (WORDING).** The page table marks CON, ADE, LNK NEEDED without "in the scattering setting", which P173 adds. That setting excludes the wire that the SAM sentence uses.
- **W4 (WORDING), page short answer.** It is right and readable. It names every NEEDED premise for the frequency and the Hall comparison. It does not say that light is a third comparison with an open balance. It does not say that the Hall value has its own premises (FR32).
- **W5 (WORDING).** F03 and P173 say a unique gapped lowest state removes both fractions. Add zero temperature and slow drive.
- **W6 (WORDING).** RUN-001 says `review_independent.py` is unchanged. It was extended in this round.

### Claims and sources

No claim of novelty or confirmation found. No number from an unopened source found. Pereverzev et al. and the CODATA values were not reopened in this round; the latter were checked in the first.

### Weakest step

Still the one-constant block: $h_J=h_H$ for connected samples and the balance with light are both open. For the frequency itself, it is the coupled limit.
