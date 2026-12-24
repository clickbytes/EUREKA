# R347 . review of LIST.md and the three patches

2026-12-24. Reviewer did not write them. LIST, NOTES and the patches were read first, so this is not a blind derivation (the A20 identity was re-derived by hand). STO read at `27f8d868` with `git grep`, `git show` and a lean `git archive` in the scratchpad; nothing written there.

## What was run

- `.venv/bin/python -B experiments/R347/check.py`: `quotations checked: 109`, `PASS R347`.
- Extra check, list against patch: applying only the listed Old/New pairs to the pinned files reproduces both patched trees, except the added code already named under A24 (`KAPPA_Q_CS`, `drift_bound`, the comment, its two call sites). No unlisted change and no listed change missing.
- Not rerun: STO's pytest suite (the counts in NOTES F03 are unchecked here). The EUREKA runs were opened through their EVIDENCE entries, the T notes and selected lines of R300, R316, R335, R336, R340, not all in full.

## ERROR

**E1. A4 is contradicted by text it leaves in place.** `docs/summary.md:53` still says a drift above N2, N5 or N6 "would rule out O6 as stated". Both patched trees then say the opposite of theory.md. Add to `common.patch`.

- Old: the first bullet under "## How it can fail" ("A composition-dependent drift of v/Λ_QCD above the bounds ... unless the field that carries it decays.")
- New: "- A drift or a free-fall difference above the bounds of N2 and N5 would not end O6: it would be the effect O6 describes. N7 and N8 limit particular fields; a larger shift since recombination would count against those fields, not against O6."
- Related, same fix: `docs/theory.md:194` and `docs/bridges.md:63` call O6 with its numbers "the refutable part"; `docs/theory.md:167` calls the table "the falsifier". Replace "What is refutable is O6 with its numbers (N2, N5)." by "What can be tested is O6: one number, ln(v/Λ_QCD), behind matter clocks and free fall (S2, S3); N2 and N5 bound it." and "O6, the falsifier in one table" by "O6, the bounds in one table". `proofs/absolute.py:29` has the same phrase.

**E2. Both closure patches leave STO saying the choice is open.** Add to `global.patch` and `local.patch`:

| Place | Old | New (global) | New (local) |
|---|---|---|---|
| `docs/correspondence.md:27` | "the choice of form is **open**" | "the theory takes the global form" | "the theory takes the local form; the global one is optional" |
| `README.md:78` | "open (the author's choice)" | "global form taken" | "local form taken; global optional" |
| `docs/decision-o5.md:56` | "The decision is the author's. Until it is made, the theory keeps both forms and marks every result that depends on the global one." | "Status: global form taken (see the top)." | "Status: local form taken (see the top); results that depend on the global one stay marked." |
| `docs/decision-o5.md:40` | "The fork remains the author's. " | (delete) | (delete) |

**E3. A18 is incomplete.** `docs/theory.md:183` still has "Fluids give a negative residual (Avelino; H7)." New: "Fluids with p ≤ ρ/3 give a negative residual (Avelino; H7)."

## GAP

**G1. A4 puts a new falsifier in the author's mouth.** Removing "a larger measurement ends O6" is a fair correction. Naming what would count against the model is decision 4 of R344, which offers the author another answer. Keep in `common.patch` only: "A measurement above these numbers would not by itself end O6: it would be the effect O6 describes, and would replace the bound." **Move to choice:** "What would count against the two-origin model is ... A drift of α would break the premise of the model." If it is accepted, use: "What would count against the two-origin model is a set of detected clock drifts or free-fall differences that one d ln(v/Λ_QCD), with the log-slopes of E7 and the differences of S2 and S3, cannot explain." ("f_A − f_B of S2" is for rest masses; A3 itself says clocks need log-slopes.) Also say in the A4 reason that the old clause "or a recombination shift without the switch-off" is dropped; the list does not say so now.

**G2. A20 (closed space).** The identity is correct: a³R = 6(a²ä + aȧ² + ak) = 6 d(a²ȧ)/dt + 6a(k − ȧ²). The end term is not positive, the integral term is negative for k ≤ 0 once the history expands. It also survives jumps in ȧ. So the claim is supported, by hand only (R340 review-sto, and here). But it sits under "What the proofs change" in a document that promises a proof for every proposition, and no program asserts it. Keep as a correction only if marked. Replace "from R = 6(ä/a + ȧ²/a² + k/a²)," by "by an identity that is not among the programs in `proofs/`: from R = 6(ä/a + ȧ²/a² + k/a²)," and "(integral taken between the stated ends or cuts)" by "(at a singularity or a cut the end values are taken as limits)" ("stated" points to nothing in STO). Better: add it to STO's `proofs/`, and at least assert it in R347 `check.py`. Cite R340 `review-sto.md` in the list; E-294 and E-295 do not state it.

**G3. A22 overclaims the straight-line result.** R335 proves it only in a fixed class with a match to today. Replace "a straight-line potential cannot do it (EUREKA R335; ...)" by "a straight-line potential cannot do it in a uniform closed universe with radiation, dust and that one non-interacting field, today's measured matter share and curvature of at most 0.0031 (EUREKA R335; Ferreira and Avelino reported this first)". Whether STO should cite runs "not in this repository" at all is the author's choice.

**G4. N6 trend span is stale and missing from the list.** "about 8 to 15 months" (`theory.md:153` and `:173`) depends on the clock bound; R316 scales it to about 7 to 13. NOTES F03 mentions it, LIST does not. Either patch ("about 7 to 13 months of span (scaled to the new bound, not refitted)") or list under "left out".

**G5. A7 is applied in one place of four.** The N7 row says "2 to 3 × 10⁻⁶"; `theory.md:176`, `correspondence.md:47` and `summary.md:13` still say "about 2 × 10⁻⁶", while the estimate is 2.7. Use "about 2 to 3 × 10⁻⁶" in all (the summary then needs its line in `test_prose_numbers_match_the_proofs` changed), or record in LIST that they are kept.

**G6. A19 is applied in one place.** `docs/decision-o5.md:18` lists the same refuters without the caveat (T00 raised exactly this file). Append to that cell: " (the last two cannot be shown by any finite record)".

**G7. Proposals lost** (neither patched, listed as a choice, nor listed as left out):

- T00, "The global closure": STO could mention that Kaloper and Padilla conclude after eq. 47 that a large old universe needs closed space.
- T00, same section: the limit of H8 does not apply to a linear potential.
- T01: the question whether matter clocks and gravity clocks keep the same time.

Add one line for each under "Proposals left out on purpose". All eight R344 decisions and T03 and T04 are accounted for.

**G8. `local.patch`, O5 row.** The row now states the local form, but its "Standing" cell still opens "**derived under global sequestering**". Prefix it with "For the optional hypothesis: ". In the same tree, common text "would end O5 in its global form" (`theory.md:185`) should read "would end the optional hypothesis ΔΛ = 0".

## WORDING

- A6: "2.3 and 1.06 times weaker" gives more digits than the input (1.1 × 10⁻¹⁶). New: "2.3 and about 1.1 times weaker than N5".
- A9: the new clock limit is not computed through m_e/m_p in the list's own words, yet it weakens the same way. Replace "the bounds through m_e/m_p weaken" by "the bounds from clocks and quasars weaken".
- A12, reason: "hold only when" to "are shown only for constant v/Λ_QCD".
- A13: say what the difference is. Replace "and the walls carry the difference (E6)." by "and the walls carry the remaining 3pV beyond their own energy, so the closed box reads its whole energy (E6)."
- A16: T01 says "a definition, or else doubtful". New: "it is a definition, or else doubtful, and not a result".
- A19: replace "although that cannot be observed at any finite time" by "although no present observation can show this".
- A21, reason: "only an open space can refute" to "among shapes of space only an open one can refute"; the constant dark energy refuter remains in the text.
- A25, `tests/test_quadratic_field.py:68`: "V185 F1: V185 gave" is garbled. New: "# V185 F1: an independent root-finder gave 9.265e-30 eV at the old clock bound; at 1.04e-16 the lower edge is 7.40e-30 (not re-checked by V185); upper edge 5.077e-29 eV; top shift 0.057; C_min 0.25".

## Per item

| Item | Verdict |
|---|---|
| A1 | OK; matches R344 decision 3 exactly |
| A2, A3, A5, A8, A10, A11, A14, A15, A17, A23, A24 | OK |
| A4 | E1, G1; second half to choice |
| A6 | OK numbers; G4, WORDING |
| A7 | G5 |
| A9, A12, A13, A16, A21, A25 | WORDING |
| A18 | E3 |
| A19 | G6, WORDING |
| A20 | supported; G2 |
| A22 | G3 |
| B | E2, G8. Both are rightly marked choice |

**Move to choice:** the second half of A4. All other A items are corrections or clarifications, given the fixes above.

**Weakest step:** the refutation wording (A4): it is patched in one file while summary.md still says the opposite.

## Final check

2026-12-24, on the corrected LIST and patches. `check.py`: `quotations checked: 137`, `PASS R347`. Both forms were applied to a lean extract of the pinned commit (scratchpad) and searched for the superseded phrases. STO's pytest suite was not rerun.

**Fixed:** E1, E2, E3, G1 to G8 and the wording points above. The new falsifier is now choice C10.

**The one-"yes" group (A1, A3 to A8, A21, A23 to A25):** only corrections and their arithmetic. No hidden choice found. A4 now only withdraws the wrong refuter; the reason line says which old clause is dropped.

**Rescore of the registered prediction:** honest. It names the old input, keeps the old score, dates the new one, gives 0.84 (free field), 1.02 (xi = 1) and 1.5 (union), says the excess depends on dv = 1 percent exactly, and that no kill condition is met.

### Still to fix

**F1. ERROR, both forms (missed in my first pass).** `docs/bridges.md:88` still says "The theory now has a fork it must settle: ..." and ends "So the principle does not decide, and the choice is recorded as open." Keep the dated paragraph and change only its last sentence.

- `global.patch`, New: "So the principle does not decide; the theory takes the global form as a choice (status of 2026-12-24)."
- `local.patch`, New: "So the principle does not decide; the theory takes the local form as its base and the global one as an optional hypothesis (status of 2026-12-24)."

**F2. GAP, `common.patch` (under A4).** Two sentences still call the numerical bounds the refutable form, next to "A measurement above these numbers would not by itself end O6".

- `docs/theory.md:165`. Old: "**O6 has a refutable form (N2, N5).**" New: "**O6 has measured bounds (N2, N5).**"
- `docs/bridges.md:47`. Old: "The core of the theory (O6) thus has its refutable form:" New: "The core of the theory (O6) is thus bounded:"

**F3. WORDING, A20.** The New sentence has two colons in a row. Replace "for any matter: by an identity that is not among the programs in `proofs/`: from R = " with "for any matter. This follows from an identity that is not among the programs in `proofs/`: from R = ".

**F4. WORDING, optional.** `tests/test_quadratic_field.py`, the comment above the widths: replace "With the 1.04e-16 bound it holds" with "It was registered with 8.4e-17; rescored with 1.04e-16 it holds".

**Verdict:** ready once F1 to F3 are applied (add the F1 and F2 pairs to LIST so that list and patches still match). Nothing else found that is newly wrong.
