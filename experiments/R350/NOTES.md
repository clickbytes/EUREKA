# R350 · notes

2026-12-24, corrected 2026-12-25. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md) · [choices.patch](choices.patch) · [c5.patch](c5.patch). STO at `27f8d868`, read only. Nothing applied to it. **Corrected after review** ([review](review.md) for C5, [review-2](review-2.md) for the texts); the corrected text has not had a second read.

**Summary.** N10's cancellation is a slip in a number whatever was meant: it should be about 2e-8, not 4e-8. For N4 the record leaves two readings, and the proposal is to keep STO's words (one reduced Planck mass) and change the numbers to 8.7e-11 and 3.3e-8. All recommended choices have text in one patch, and C9 needs none. With either or both patches STO's runnable tests give the same 172 passed, 28 failed, 2 skipped, with the same failing names. The text is a proposal; the author has accepted none of it.

## The answer to C5

- **N10:** yes, a slip. STO's own energy formula takes d per reduced Planck mass, and the value is then read as a coupling per Damour and Donoghue's unit. No choice of words for N4 removes it. d > 0.026 stays.
- **N4:** two consistent readings. (a) The words are meant: one reduced Planck mass, so |d_g*| < 8.7e-11 and 3.3e-8. (b) The numbers are meant: one unit of DD's field (1.41 reduced Planck masses), so 1.2e-10 and 7e-8 stay and only the words change. Proposal: (a). The author decides.

## F01 · C5 from the record

**Fact (DD, as used by STO).** Damour and Donoghue's field is phi = kappa chi with kappa^2 = 4 pi G. With M^2 = 1/(8 pi G) its unit is sqrt 2 M = 1.41 reduced Planck masses.

| Place at the pin | Unit it names | Unit it uses |
|---|---|---|
| `docs/theory.md` N4, `docs/bridges.md` N4 | one reduced Planck mass | number is DD's unit |
| `proofs/core_numbers.py` docstring, N4 | "reduced Planck mass, DD's normalisation" (two different units) | `d_q = delta / delta_phi`, put straight into DD's charges: DD's unit |
| same file, N10 block | reduced Planck mass | rho = m^2 phi^2 / 2 against 3 H^2 M^2: canonical field over M. Then calls `n4_tuning`, which reads it as DD's field |
| same file, N11 | reduced Planck mass | `M_PL_REDUCED_EV` |
| `proofs/quadratic_field.py` (N12) | reduced Planck mass | M |
| `proofs/trace_coupling.py` | states kappa M = 1/sqrt 2, "NOT the reduced Planck mass" | DD's unit, converted correctly |

**History.** N4's words and number entered together in commit 10a3c135f6 (2026-12-07). N10 came in f8069f82b2 the same day. The correct conversion was written down on 2026-12-16 (4e893cbe0d, `trace_coupling.py`); N4 and N10 were not changed then, as their text at the pin shows.

**Verdict.**
- N10: the numbers are wrong. d is defined per reduced Planck mass by the energy formula, so DD's d_q is sqrt 2 d. No choice of words for N4 repairs this. [R347/LIST](../R347/LIST.md) C5 offers "fix the words (numbers stay)"; that option is incomplete.
- N4 alone: the record does not strictly settle it. The excursion "one unit" is an illustration, and the author could mean DD's unit. The N4, N10, N11 and N12 scripts that name a unit say reduced Planck mass; only `trace_coupling.py` uses DD's unit, and it says so. In N4's docstring "DD's normalisation" reads like a belief that the two are the same. That reading is an inference.
- So the slip is most likely in the numbers. `c5.patch` changes numbers (also in `bridges.md` "What bridge 2 decides"), names the unit of d and d_g* in N4 and N10, corrects the N4 docstring, the one code line in `n4_tuning` and one test bound. `docs/plan.md` still says "~10^-7": it is a row of the work log and is left on purpose.

**Not chosen, kept for the author.** Keep 1.2e-10 and 7e-8, and write "a field excursion of one unit of Damour and Donoghue's field (1.41 reduced Planck masses)". N10 must still go to 2e-8.

## F02 · Text of the choices

C9 (recommendation: add no assumption; LIST-PL and full list) needs no text.

### C1 (recommendation: full list)

`docs/theory.md`

- Old: "what is proposed is how the pieces are put together."
- New: "what is proposed is how the pieces are put together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe."

`README.md`

- Old: "What is proposed is how the pieces fit together."
- New: "What is proposed is how the pieces fit together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe."

`docs/summary.md`

- Old: "Unpublished and not peer reviewed. Every number below"
- New: "Unpublished and not peer reviewed. It is a way of putting known physics together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe. Every number below"

### C2 (recommendation: full list)

`docs/theory.md`

- Old: "| O3 | Scale is broken from two sources: classically by masses (from the Higgs value v and the strong scale Λ_QCD), and by quantum running (β-functions). |"
- New: "| O3 | Scale is broken by the masses written into the equations (made from the Higgs value v), and by the way coupling strengths change with energy (β-functions), which is where the strong scale Λ_QCD comes from. |"

### C3 (recommendation: full list)

`docs/theory.md`

- Old: "The ratio left absolute is v/Λ_QCD, the one O6 bounds."
- New: "Of the two ratios of F3, the one left absolute is v/Λ_QCD, the one O6 bounds. Here the rule is applied only to those two ratios of mass scales. The model also holds fixed pure numbers, among them the fine-structure constant α and the Yukawa couplings (N1); whether the rule should make them fields too is open."

### C4 (recommendation: full list)

`docs/theory.md`

- After: "Φ the total Compton phase of all matter in the history and V₄ its 4-volume."
- Add: "Whether matter that has fallen into a black hole still counts in Φ after it reaches the singularity is not decided."

### C6 (recommendation: LIST-PL only (the full list gives no recommendation))

`docs/bridges.md`

- After: "Ubachs et al. 2016, arXiv:1511.04476, Rev. Mod. Phys. 88, 021003 |"
- Add: "| methanol absorption in one galaxy, z = 0.89 | < 4.2 × 10⁻⁷ in total (2σ; one sight line) | Kanekar et al., arXiv:1412.7757 |
| ¹⁴⁹Sm resonance in the Oklo reactor, 1.8 billion years ago | < 4 × 10⁻⁹ in total (2σ), if the shift does not oscillate, counting u and d quarks only (no strange-quark term) and taking the solution with no shift (another allows about 1 × 10⁻⁸) | Flambaum and Wiringa 2008, arXiv:0807.4943 (passages read in EUREKA R309, outside this repository) |
| primordial helium, nucleosynthesis | between −3.5 × 10⁻³ and +7 × 10⁻³ (about 2σ), if the deuteron binding in units of Λ falls as the quark mass rises (d ln(B_D/Λ)/d ln(m_q/Λ) ≤ −0.41), with α, the Yukawa couplings, G_N Λ², the baryon-to-photon ratio and three neutrino species held fixed and the strange quark and the errors of the matrix left out; one 2024 calculation still allows 1 %. N12 quotes other windows, on δv/v with other premises | EUREKA R315 (E-270), outside this repository, from the matrix of Dent, Stern and Wetterich 2007, arXiv:0705.0696, and deuteron calculations (passages read there) |"

`docs/bridges.md`

- Old: "(iii) All bounds except DD are from abstracts."
- New: "(iii) All bounds except DD and the Oklo and helium rows are from abstracts."

### C7 (recommendation: LIST-PL only)

`docs/theory.md`

- Old: "| O4 | Foundation: the Higgs self-coupling and its β-function vanish at the Planck scale (F1, F2). | **postulate.** Known from Shaposhnikov and Wetterich 2009. D3 and D4 below say what it gives |"
- New: "| O4 | Foundation: the Higgs self-coupling and its β-function are both close to zero at the Planck scale, not necessarily exactly zero (F1, F2). | **postulate.** The exact form is known from Shaposhnikov and Wetterich 2009; with no unknown particles it disagrees with today's data (D3). Weaker forms, λ = 0 alone or both conditions at a scale below M_Pl, are about 2 standard deviations off (EUREKA R345, outside this repository). With new particles the exact form can be met in principle (D4, L11) |"

`README.md`

- Old: "(O4: λ = β_λ = 0 at M_Pl)"
- New: "(O4: λ and β_λ close to zero at M_Pl)"

`docs/correspondence.md`

- Old: "O4 (λ = β_λ = 0 at M_Pl)"
- New: "O4 (λ and β_λ close to zero at M_Pl)"

`docs/theory-space.md`

- Old: "the foundation O4 (λ = β_λ = 0 at M_Pl)"
- New: "the foundation O4 (λ and β_λ close to zero at M_Pl)"

### C8 (recommendation: LIST-PL only)

`docs/theory.md`

- After: "but an orbit timed by atomic clocks can."
- Add: "Lunar laser ranging gives Ġ/G = (−5.0 ± 9.6) × 10⁻¹⁵ per year (one standard error; Biskupek, Müller and Torre 2021, arXiv:2012.12032). In this model, with Einstein gravity, a constant Planck mass, uniform linear drifts, fixed Yukawa couplings and the Sun, Earth and Moon changing mass like the nucleon, and the atomic-clock limits on the other two drifts, that is d ln(m_N/M_Pl)/dt = (−2.5 ± 4.8) × 10⁻¹⁵ per year (EUREKA R342, outside this repository). It is the known limit on G in other words; no change is detected."

### C10 (recommendation: LIST-PL only for the yes; wording adapted from the full list)

`docs/theory.md`

- Before: "- **O6 is a theorem, in a stated model.**"
- Add: "- **What would count against the two-origin model.** A set of measured clock drifts and limits, at least one of them a detected drift, that no single drift of ln(v/Λ_QCD) explains with the log-slopes of E7 and each clock's calculated nuclear sensitivities, or a set of free-fall differences that no single gradient of ln(v/Λ_QCD) explains with the differences of S2 and S3. A drift of α larger than the small induced one of N1 would count against the premise that α is fixed. One drift of a ratio that depends on v/Λ_QCD tests nothing by itself, since one value of the drift of ln(v/Λ_QCD) can fit it; a drift between two optical clocks would be a drift of α. This tests the known assumption that only v/Λ_QCD moves, not anything particular to this theory."

### C11 (recommendation: full list, wording adapted)

`docs/theory.md`

- After: "they fix couplings and predict no observable. | numerical |"
- Add: "**Example for N1, not part of this theory.** A light scalar coupled to the Higgs mass term (Piazza and Pospelov 2010, arXiv:1003.2313) gives the two-origin model up to a shift of α of about 0.24 % of that of v/Λ_QCD (derived in EUREKA R348, outside this repository, from the relations of Dent, Stern and Wetterich 2008, arXiv:0808.0702; this agrees with N1's estimate of about 0.19 % of the change of v). A scalar coupled to gluons gives a shift of similar size and opposite sign. For the Higgs-coupled case an order-of-magnitude naturalness estimate in the same work says that a drift visible to present clocks needs fine-tuning."

### G1 (recommendation: none; added after review, needed if C6, C8 or C11 is taken)

`docs/theory.md`

- Old: "A number in these chapters comes from a proposition in `proofs/`; the suite checks the ones quoted in prose."
- New: "A number in these chapters comes from a proposition in `proofs/`, or is quoted with its source when it comes from outside this repository; the suite checks the ones from `proofs/` that are quoted in prose."

## F03 · Patches

Order: `common.patch`, `local.patch` (both from R347), then `choices.patch` and `c5.patch` in either order.

One shared hunk in `choices.patch`: C2 and C7 (adjacent rows O3 and O4 of `docs/theory.md`); to take one without the other, keep only its row. All other choices have their own hunks; C1, C6 and C7 have more than one. Each choice also applies alone, and all others apply without it, as text replacements on the base (checked in the scratch run). G1 is a separate sentence that goes with C6, C8 or C11.

`experiments/R352/a26.patch` (another worker) applies after these two, in either order of the two (checked against its version of 2026-12-25; rerun if it changes).

## F04 · Tests and other places

| Tree (common + local +) | passed | failed | skipped |
|---|---|---|---|
| nothing | 172 | 28 | 2 |
| choices | 172 | 28 | 2 |
| c5 | 172 | 28 | 2 |
| both | 172 | 28 | 2 |

The 28 failing test names are identical in all four. They were not all opened; R347 traces them to left-out files. Same eight test files as R347; three others need left-out data and were not run. The tests do not read most of the new sentences.

Search: `git grep` and `grep` for the old phrases and the topics of each choice in `README.md`, `docs/`, `proofs/`, `tests/`. Found and handled, or left as a stated tension:

- C5: `theory.md` "about 10^-7 (N4)" and `bridges.md` "one part in 10^7 or better" now say 3 x 10^-8.
- C6: `bridges.md` said all bounds except DD are from abstracts; changed. N12 quotes BBN windows (1.2 and 3.3 sigma) on a different quantity; the new row says so. A stricter author might also edit N12. The N9 field stays below the Oklo bound (about 2e-10 against 4e-9, longest lifetime, envelope; `check.py`). The falsifier table in `theory.md` is left without the new rows.
- C7: `README.md`, `correspondence.md` and `theory-space.md` said lambda = beta = 0; changed. Column headings of the F1 and F2 tests in `theory-space.md` stay, since they test the exact form. `theory.md` "What the proofs change" already says F2 is not met by the residents studied: consistent. Figures and `theory-space.md` L14 (what F2 means) were not changed.
- C10: `theory.md` calls the bounds "the refutable core" (O6 is a theorem). The new bullet names a different kind of failure. Both can stand, but the wording pulls two ways; the author may want to reword the older one.
- C11: 0.24 % of v/Lambda equals N1's 0.19 % of v (factor 7/9). N1's table row still says "alpha fixed" as a premise: consistent, since the example is marked as not part of the theory.
- C1: the title and many sentences still say "theory". Not contradictory, but the humbler sentence sits beside them.
- C3: the rule sentence "no absolute structure except the causal class" stays. The new sentence admits it is not applied to alpha, so the two are in tension by design. This is the closest case to the "fails if" clause.
- C2: S2's "two origins" (v and Lambda) stays and is compatible.

- G1: the Rules sentence of `theory.md` said every number comes from a proposition; the added C6, C8 and C11 numbers do not. Changed.

Numbers: C6 rests on E-264 and E-270, C11 on E-303, C8 on E-297, C7 on E-300 and STO's D3, C5 on E-253 and E-271. No number lacks a source. The sources of C6 and C8 are papers that STO has not read itself.

## F05 · Strongest reason against each recommendation

| Choice | Reason against |
|---|---|
| C1 | STO has a proved framework and a named optional hypothesis, and calling it only a way of arranging known physics may make readers skip what is proved. |
| C2 | The new sentence is longer and still mixes a parameter (masses) with a behaviour (running), so it may be no clearer than "two sources". |
| C3 | Saying the rule skips alpha shows that the headline rule is chosen to fit the model, which letting alpha vary would avoid. |
| C4 | "Not decided" leaves the content of the closure undefined whenever black holes exist, so the optional hypothesis cannot be evaluated. |
| C5 | Changing numbers assumes the author meant the reduced Planck mass for N4, which only the author knows. |
| C6 | Two of the three rows depend on nuclear models (strange quark, deuteron response), and one is EUREKA's own reading, so they may look firmer than they are. |
| C7 | "Close to zero" has no tolerance, so the postulate can no longer fail. |
| C8 | It imports a known limit on G that depends on premises STO does not state elsewhere, and the Sun's treatment in that fit was not verified (R342). |
| C9 (add none) | Without a new assumption STO still forbids nothing that its ingredients allow (E-299). |
| C10 | The test needs drifts that have not been detected, so it may never be applied. |
| C11 | An example that moves alpha, against N1's premise, invites reading it as STO's theory or as a contradiction. |

## Weakest step

The N4 half of C5 (intent) and the C6 helium row, whose premise on the deuteron response is disputed (E-270).
