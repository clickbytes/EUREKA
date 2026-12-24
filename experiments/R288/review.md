# R288 · Independent review of FR64

2026-12-24. Reviewer: a separate worker. Internal review, not peer review. Outcome of the review: the theorem (F01, F02) holds. The causal half (F04 and the case page) needs two more premises before it is true. Checks: [review_independent.py](review_independent.py).

## Derived before opening the author's notes

From [PLAN.md](PLAN.md) alone:

- The partial-unitarity identity, and the flux integral with its boundary term: −4π Im f(0)/k, remainder O(1/kr) for smooth f, with no weight from the backward direction.
- The same current for a classical scalar wave; for light, only the forward component along the beam polarisation (I had linear polarisation in mind); other frequencies do not interfere on average.
- Norm preservation is not needed once removal is read off the flux; it is needed to equate the total with the listed outgoing rates.
- Two coherent beams bring in non-forward amplitudes; a Coulomb force makes the relation empty rather than false; one dimension gives −2 Re f.
- The once-subtracted relation; the Abraham–Lorentz charge obeys the optical theorem and has a pole at +i/τ; a term aω² keeps Im f, is a δ″ kernel at t = 0, and may conflict with unitarity.

Not derived beforehand: findings 1 to 3 and 6 below, and the experiment (I knew no values).

## Findings

1. **ERROR. The causal premises are not sufficient: decay of the response is missing.** The Abraham–Lorentz amplitude −r_e/(1+iωτ₀) is exactly the transform, for Im ω > 1/τ₀, of the kernel (r_e/τ₀)e^{t/τ₀}θ(t). That solution is causal (runaway): nothing arrives before the direct wave. It is linear, constant in time, real, bounded on the real axis and satisfies GRB, and the box fails. An inverted damped oscillator, f = ω²/(−2−ω²−iω), does the same with Im f > 0 for ω > 0 (check 5). F04 reads FSA as "F(ω)=∫₀^∞K e^{iωτ}dτ". That formula also assumes convergence on the real axis, which FSA does not give. Add the ledger's DEC (FR37 needs it for the same reason) to F04, F05, the table and the short answer. Then the Abraham–Lorentz charge breaks FSA only in its bounded, pre-accelerating reading, and breaks DEC in the other. F04 names both readings ("or") but lists no premise that selects one.
2. **ERROR. Complex polarisation breaks the box.** F is defined as e*·F(ω,0°) with any e, and F02 allows complex e. For circular e on a magnetised or optically active target, F₊(−ω) = F₋(ω)*, not F₊(ω)*. The target's kernel is real, so "a real input gives a real response" holds, yet the box fails for F₊ (check 6: lossless line in a magnetic field; by continuity the same with small damping). Restrict the causal relation to linear (real) polarisation, or state REA as F(−ω) = F(ω)* for the chosen amplitude. The optical theorem itself holds for complex e.
3. **ERROR (isolated frequencies). Periodic target.** "The same-frequency amplitude is the transform of the time-averaged kernel" is false at ω = mΩ/2. There the harmonic m of the negative-frequency input lands on the beam frequency, and the amplitude depends on the beam's phase (check 7). FR37 says so for Ω/2. Exclude these points. The verdict "TIM, periodic: REDUNDANT" also rests on "periodic", a premise that is not counted, and needs DEC for the averaged kernel.
4. **GAP. SRF, Coulomb.** The model does not make the relation false; it leaves both sides undefined or infinite. F03 also says the beam is never a plane wave far away, so the model breaks PLW too. The plan's rule (break one premise, keep all others) is not met. Verdict should be UNRESOLVED, or "needed for the sides to exist". Note also that a finite value of Im f(0) is all the formula uses; no model here shows that a finite full f(0) is needed.
5. **GAP. BAL is mainly a definition.** F01 defines σ_abs as the net inflow and σ_tot = σ_sc + σ_abs. With that, the boxed identity follows from SRF, PLW and NIW alone; BAL is not used (the limit of the flux exists from SRF, so "the same for every large R" is not needed either). The black-s-wave countermodel changes what is counted, not the physics. What is left as physics is a separate claim: the rate really removed (taken up by the target, or missing from the beam) equals the net inflow at the sphere, that is, a stationary state with a conserved flux and no sink or source outside. Say this in the table and on the page: "definition of the total, plus conservation outside the target".
6. **GAP. SRF as written already contains NIW.** F01's SRF fixes ψ_s ∝ e^{ikr}/r. The converging-wave model then breaks SRF as well as NIW. The ledger text proposed in F05 does not fix the direction and is the right one; use it in F01 and let NIW choose the sign. In the same way the one-dimensional countermodel needs SRF stated with r^{-(d−1)/2}.
7. **GAP. The proposed SRF text is weaker than what the proof uses.** The proof needs a smooth coefficient and a controlled remainder, also for derivatives. F01's own correction says so. "A finite value straight ahead" does not give it.
8. **GAP. F04 regularity.** "F continuous on the real axis and smooth at the points used", including a finite F(0) and F′(0), is used and is in neither the matrix nor the price.
9. **WORDING. Short answer of the case page.** The causal sentence omits "the target does not change in time" (LIN/LRS alone is listed there, while TIM general is UNRESOLVED), and also decay and linear polarisation (findings 1, 2).
10. **WORDING. Origin column.** "ledger" is not one of STO, imported, new. In the register NIW and NRM are new, DIM, LIN and CAU imported. FR37's table marks "real response" imported, not new.
11. **WORDING. NIW.** The register text is "No waves come in from outside". Here the beam comes in. Write "apart from the beam" or give the reuse a note.
12. **WORDING. GRB.** The case page calls it NEEDED (f+aω²) without F05's caveat that the model is not shown to come from a finite unitary target. In F04, partial waves ℓ ≤ ka₀ bound f on the real axis only; GRB is about the upper half plane, so more than the cut would be needed. GRB is close to the ledger's NIP read in forward scattering (χ ∝ f/ω²); say how they differ.
13. **WORDING. Two beams.** "Per unit incident intensity" uses the sum of the two intensities. Per local |ψ|² at the target the ratio is σ₁ again. State the normalisation; the point that the forward amplitude of one beam does not give the removed power stands.
14. **WORDING. Several channels.** Inelastic channels with another wave number k_b enter a flux-based σ with the factor k_b/k. F01 says they may be "listed in σ_sc", which is defined as ∫|f|².
15. **WORDING. Experiment.** The two totals share the elastic events as well as the luminosity. Price: add DIM to the premises of the written form 4π Im f/k.

No claim of novelty or experimental confirmation was found. The page says "Known results, reconstructed". The historical remarks are marked as from memory.

## Press points with no defect

- **Theorem and remainder.** Correct. The cross current is (k/r)(1+cos θ)Re[f e^{ik(r−z)}] minus Im[f e^{ik(r−z)}]/r² (check 2); the expansion in SRF controls both.
- **NRM.** The two results are stated clearly in F01, the matrix and the page. The identity and the countermodel are right.
- **Light.** The cross term and the factor e*·F(0) are right. Other frequencies are handled correctly for a linear, constant surrounding medium.
- **FSA against CAU.** The distinction is stated, and the step from a microscopic model is marked as not made.
- **Dispersion relation.** The subtraction, the dc pole F′(0)/ω (imaginary residue by REA) and the prefactor ω²/(2π²c) are right under the completed premises. The slab comparison with FR37 is right, including the free carrier. FR37 lists decay as needed; FR64 dropped it (finding 1).
- **Abraham–Lorentz.** It obeys the optical theorem exactly; pole at +i/τ₀.
- **f + aω².** Among the listed premises it breaks only GRB (and, unlisted, what finding 1 asks for is kept: the kernel dies away).
- **Which TOTEM rate uses the theorem.** 98.6±2.2 (elastic only) uses it; 99.1±4.3 (elastic plus inelastic, CMS luminosity) does not. I opened Nemes (table values, no method names), 1212.5096 (the labels "luminosity-dependent" and "ρ independent") and the INSPIRE abstract of EPL 101, 21004 (three methods). The labels are supported by inference from the three together, as sources.md says. The 1812.04732 statement matches its abstract.
- **New keys.** BAL, PLW, SRF, FSA, REA and GRB do not repeat a key in reconstruction/premises.json. Neighbours worth a line: NIP (finding 12), CAU, SHR, SMX. DEC already exists and should be reused.

## Verdict per premise row

| row | author | review |
|---|---|---|
| BAL, total = forward | NEEDED | holds as a definition of what is counted; not a physical premise by this model (finding 5) |
| PLW | NEEDED | agree |
| NIW | NEEDED | agree, after SRF is made direction-neutral (finding 6) |
| SRF (Coulomb) | NEEDED | UNRESOLVED as a necessity; the relation is empty there (finding 4) |
| DIM, form 4π Im f/k | NEEDED | agree |
| DIM, general form | REDUNDANT | agree; rests on imported stationary phase and SRF in d dimensions |
| NRM, total = forward | REDUNDANT given BAL | agree |
| NRM, total = listed outgoing rates | NEEDED | agree |
| linear target | REDUNDANT | agree |
| LIN beyond SRF and BAL | REDUNDANT | agree |
| quantum theory | REDUNDANT | agree |
| symmetry of the target | REDUNDANT | agree |
| FSA | NEEDED | agree, once DEC is listed (finding 1) |
| LRS | NEEDED | agree |
| REA | NEEDED | agree; the premise must cover complex polarisation (finding 2) |
| GRB | NEEDED | agree relative to the list; realisability by a unitary target open |
| TIM, periodic | REDUNDANT | CONDITIONAL: not at ω = mΩ/2, and with DEC (finding 3) |
| TIM, general change | UNRESOLVED | agree |
| (missing) DEC | not listed | NEEDED (runaway charge, inverted oscillator) |

## Weakest step

F04's passage from the words of FSA to a Fourier integral that converges at real frequencies. It hides the stability premise, and the statement "FSA, LRS, TIM, REA, GRB give the form" is false without it.

## Not checked

- The multipole expansion for scalar and Maxwell fields, stationary phase for general d, and the Coulomb asymptotics (used as standard results).
- Whether FSA follows from any microscopic model, and whether GRB follows from unitarity and finite size.
- The nonlinear surrounding medium.
- TOTEM review 1310.3178, the journal article itself, CDS, and the historical attributions.
- Paper P177, FINDINGS/, atlas/ and the board. I did not edit author files or run git writes.

## Second round

2026-12-24. Same reviewer. Read: the revised notes F01–F05, RUN-001.md, sources.md, the case page, P177 (tex, registry, final-equation sheet, README). The first round above is unchanged. Checks 9–11 were added to [review_independent.py](review_independent.py); `check.py` passes.

**Result: no ERROR remains.** Three gaps and some wording items are listed below.

### The points asked

1. **Three results.** Kept apart in F01, F05, the case page and P177: defined total (PLW, NIW, SRF), uptake plus scattering (adds BAL), listed outgoing rates (NRM). The new BAL countermodel is sound and keeps PLW, NIW and SRF. It can be built exactly: a hard core inside a delta shell with coefficient −iq−q cot qL gives S₀ = 0, the shell absorbs, the core takes nothing (check 9).
2. **Abraham–Lorentz for two premises.** These are two models: two different response kernels with one algebraic F, −(r_e/τ₀)e^{τ/τ₀} on τ<0 and +(r_e/τ₀)e^{τ/τ₀} on τ>0 (check 10 and F04.py). The first breaks FSA and keeps DEC. The second breaks DEC and keeps FSA. Both keep LRS, TIM, REA and RAX, and GRB as stated (a bound as |z|→∞; the pole is at finite z). In the runaway model F at a real frequency is the steady solution, not what a start from rest approaches; that is what DEC is about.
3. **REA and TIM.** REA with one linear polarisation is right and "imported" matches FR37. TIM UNRESOLVED, with the periodic special case stated with its extra premise, is right. The circular-polarisation claim is true, but F04.py and my first-round check 6 use a lossless line, which also breaks DEC and RAX. With damping (poles 2−i and −1−i/2) decay and regularity hold, σ₊ is not even in the frequency, so the box with σ₊ contains a ln ω term and cannot equal the rational Re F₊ (check 11; the logarithm step is by the residue theorem, not by machine).
4. **GRB.** "Relative to this list" with the caveat is in F05 and on the case page. See W2 for P177.
5. **TOTEM.** 98.6±2.2 mb: elastic rate, theorem, CMS luminosity, ρ from outside. 99.1±4.3 mb: elastic plus inelastic, CMS luminosity, no theorem. 98.0±2.5 mb: theorem, no luminosity. All three are stated correctly. See G1.
6. **Page and paper.** No claim of novelty, confirmation or peer review. The historical names are marked as from memory. The short answer is right, readable without the register, and names every NEEDED premise (PLW, NIW, BAL, NRM, DIM, FSA, DEC, LRS, REA, GRB). It does not present SRF, RAX or TIM as needed.

### First-round findings

| finding | state |
|---|---|
| 1 decay | resolved |
| 2 polarisation | resolved (damped model: check 11) |
| 3 periodic target | resolved |
| 4 SRF | resolved |
| 5 BAL | resolved in the notes and page; the registry still ties the identity to A02 (G3) |
| 6 SRF and NIW | resolved |
| 7 SRF text | resolved |
| 8 regularity | resolved (RAX) |
| 9 short answer | resolved; one smaller point (W3) |
| 10 origin column | resolved in the tables; "ledger" remains in F02 ("LIN, ledger") and F04 ("DEC (ledger)", "LRS, TIM (ledger)") |
| 11 NIW | resolved |
| 12 GRB | resolved in the notes and page; see W2 |
| 13 two beams | resolved |
| 14 channels | resolved |
| 15 experiment, price | resolved |

### Remaining items

- **G1 (GAP).** "ρ ... from a fit that uses dispersion relations" (F05, case page, P177) is not carried by an opened source. 1310.3178 says only that ρ may be taken from an external source. 1212.5096 says that COMPETE uses dispersion relations, not that TOTEM's ρ at 7 TeV came from it. The INSPIRE abstract of EPL 101, 21004 does not say where ρ came from. Open the TOTEM paper that states the source, or write "ρ taken from an external source".
- **G2 (GAP).** P177, "Alternative routes": "The identity follows ... from the norm of one state". F01 gives 2 Im T_ii = Σ|T_fi|². No step there or elsewhere connects T_ii with f(0) and the sum with a cross section, so 4π Im f(0)/k does not follow from that route as written. Say that the norm gives the S-matrix form of the identity.
- **G3 (GAP).** registry.json: F01 (and F03) list parent A02, which is BAL or NRM. The identity uses neither. A01 alone is the parent of the identity; A02 belongs to the two physical readings.
- **W1.** P177 abstract: "The identity needs ... a spherical scattered wave" and "Causality adds a second relation only together with ... regularity ..., a constant target" state necessity that the run leaves UNRESOLVED (SRF, RAX, TIM). Write "is proved from".
- **W2.** P177 table of F05: GRB is listed as "needed" without "relative to this list".
- **W3.** Short answer: the first paragraph speaks of quantum particles, and the second link does not cover them. Add that it is for light and other waves without mass and a finite target, and that one constant (the value at zero frequency) is not supplied.
- **W4.** Final-equation sheet, F05: the thin-medium formulas carry no premise (dilute, multiple scattering neglected). The registry has it.
- **W5.** F01 repeats "No premise says what happens inside the target." and "Without it".
- **W6.** sources.md, "follows from the last three": the rows meant are the TOTEM abstract, 1212.5096 and 1310.3178, not the last three of the table. P177 says "three sources" and does not list 1310.3178.
- **W7.** P177 README lists the causal premises without the linear polarisation, the constant target and regularity.

### Weakest step now

SRF: it carries the whole theorem and no model shows what fails without it. The run says so. In the causal half it is GRB, which no unitary finite target has been shown to satisfy or break.

### Not checked in this round

The eight PDF pages by eye (I viewed the final-equation PNG only; the PDF is as new as the tex). FINDINGS/, atlas/, the register and the board.
