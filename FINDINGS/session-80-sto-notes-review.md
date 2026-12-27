# Review of the notes handed to STO after session 80 (STO-CORR-08 to 10, 2026-12-27)

One AI referee, not a physicist. It read the first commit of STO pull request 128 (670a8d0). All six required changes were made in the second commit (5f47d01) before the merge (5220b139). Kept here unchanged below this line.

Commit reviewed: 670a8d0fc25f7093b3ba8a295897546189cf8ab6 (parent 2bc1e7a235e77a42b912b363d2659e10f1b60b60). AI referee, not a physicist. Nothing was edited in either repository.

## MUST

1. **All 12 new source links are broken** (STO-CORR-08: 3, -09: 3, -10: 6). Each reads `]($https://github.com/...`. Replace every `]($https://` with `](https://`. The parent commit has none of these.

2. **STO-CORR-09, Status. A referee that did not exist.** R608 has no review file; its note says "Two AI readers, no physicist" (FINDINGS/REVIEW.md, E-564, says the same). Only R613 has a referee, and that referee did not reopen R608's main source.
   - Wrong: `two source checks in EUREKA, each with a separate AI referee; no physicist has read it.`
   - Replace: `two source checks in EUREKA by AI readers; only the second (R613) had a separate AI referee; no physicist has read it.`

3. **STO-CORR-09, Uncertainty. Wrong count.** R613 "Not opened" lists Su et al. 1994, Adelberger et al. 1990 and Braginsky and Panov 1971, plus the Fischbach and Talmadge book.
   - Wrong: `four older experimental papers and one book named in R613 were not opened`
   - Replace: `three older papers and one book named in R613 were not opened`

4. **STO-CORR-10, Why it matters. decision-o5.md does not say this.** The file never mentions the local value or a Hubble tension; "the gap" in that line is a gap in the literature.
   - Wrong: `[decision-o5.md](docs/decision-o5.md) names a heavier electron as one way the fits approach the local value and N12 as a field that could carry it; this bounds that use in one case and shows where no bound exists.`
   - Replace: `[decision-o5.md](docs/decision-o5.md) lists a varying electron mass (Δm_e/m_e ≈ 1 %) among the things to be fitted and names N12 as a coupling that can carry such a shift; this bounds what such a shift can do for the Hubble constant in one case and shows where no bound exists.`

5. **STO-CORR-08, Next question. Claims absence from the literature.** R612 supports only "no fit read here" (its CARD says "Nobody has published", which its own search does not establish either).
   - Wrong: `no fit of a closed universe with a decaying field is in print; which group could make one?`
   - Replace: `no fit read in EUREKA R612 has a closed universe with a dark energy that decays and lets space recollapse; has one been published, and if not, who could make it?`

6. **N12 note and STO-CORR-10 Statement: the slope condition of 1.70 is missing.** 1.70 holds only for slopes up to 2.48 (P190 quotes 1.86 at 2.71; its referee ruled this omission a MUST, M3). The N12 note only hints at it with "(1.25 at the median published slope)".
   - N12, wrong: `and H₀ rises by at most 1.70 km/s/Mpc, from 68.17 to 69.87,`
   - Replace: `and, at the largest slope published for a fit with DESI data (2.48), H₀ rises by at most 1.70 km/s/Mpc, from 68.17 to 69.87,`
   - STO-CORR-10, wrong: `and the Hubble constant inferred from the microwave background with DESI distances rises by at most 1.70 km/s/Mpc,`
   - Replace: `and, at slopes up to 2.48 (the largest published with DESI data), the Hubble constant inferred from the microwave background with DESI distances rises by at most 1.70 km/s/Mpc,`

## SHOULD

1. N4 note: `What remains ours is the application ... It was not found in the papers listed` is the form the R613 referee asked to soften, and it denies priority but not novelty. Replace `What remains ours is the application to a dilaton-type coupling tuned to the Earth's composition, with the numbers above. It was not found` with `The application to a dilaton-type coupling tuned to the Earth's composition, with the numbers above, was not found`, and `establishes no priority` with `establishes neither priority nor novelty`. STO-CORR-09 (3) "what N4 may call ours" could read "what N4 may describe as not found in print".
2. STO-CORR-09: `The numbers of N4 and N10 do not change.` R608 and R613 recomputed nothing. Use `The numbers of N4 and N10 were not recomputed and are left as they are.`
3. N12 note: `published fits with DESI distances give slopes d ln H₀/d ln m_e of 1.5 to 2.5` is the flat-space range (1.53 to 2.48); curved fits give 1.40 to 2.07. Use `published flat-space fits with DESI data give slopes ... of about 1.5 to 2.5`.
4. STO-CORR-10, Limitations: add that the 2.48 slope takes its baseline from another paper (1.98 without such rows), and that the central-response edges let the baryon density follow the electron mass, while STO-CORR-07's headline holds it fixed.
5. N4 note, first sentence: R608 says the printed statement is for light fields with a small potential (far below eV⁴) and that its premises were not matched line by line with N4's. Add "for light fields, premises not matched line by line". Also "for its benchmark" after "one model with a single field".
6. The register links point to `blob/main`. For transferred results `blob/b79467bce388ce6849e2b6ecb9062314dab63f81` would be immutable (older entries also use main). The EUREKA evidence IDs (E-564, E-567 to E-569) are not quoted.

### Plain English

1. "a neutron-proton input not below 1.71 MeV" (N12, -10): "assuming that the part of the neutron-proton mass difference that comes from the quarks is at least 1.71 MeV".
2. "For one of the two power countings within one standard error of the lattice response, ... the scan ends at 1.20 % without a limit": "In one of the two ways of organising the nuclear calculation, if the lattice numbers are moved by one standard error, the largest shift tried (1.20 %) still passes, so no upper limit is found."
3. "removes the direction one source cannot see" (N4): "can bound the combination of charges to which one source alone is blind".
4. "it stands, with a smaller upper error" (-08): "the 'about 2σ' still holds; only the upper error is smaller".
5. "so that fit stands next to the global form and does not contain it" (decision-o5): "so the fit tests a neighbouring model, not the global form itself".

## Holds

- **Note one and STO-CORR-08 numbers.** The PDF (arXiv:2504.15190v3, page 4, Figure 5) prints 10⁶Ω_Ki = 7.3 +3.0/−3.4 and Ω_ri = 0.2440 ± 0.0015. The text gives Γ = 5 (n = 1/4) with V = V₀φ^(−n), and needs "data-informed priors" without printing them. R612/check.py passes: 3.29, +1.35, −1.53, 2.15 standard errors, 3.09 to 3.51 for 1+z_i 1066 to 1137, and +3.9 would give 1.76.
- **"Read twice on 2026-12-27"** is supported: R612/review.md says the page was rendered and read, and I read the same value in the PDF text.
- **N4 and -09 citations** match R608 and R613: 2502.04432v2 sec. V.3; 2611.38373v1 sec. VI.5, seven orders; 1207.2442 secs. 1 and 4.1; Adelberger 2009, PPNP 62, 102, secs. 2.2.3 and 2.4, Sun named; 1007.2792 footnote 16. The note claims no priority.
- **N12 and -10 numbers** match P190 and R611; check.py passes: 1.00 %, 1.70, 68.17 to 69.87, 73.17 ± 0.86, 1.25, 1.09 at 2.05 MeV, 2.9 to 4.8 %, slopes 1.50 / 1.83 / 2.48, 3.18 and 2.19, 0.08 of an error, eleven changes (5 + 6).
- **Ceiling conditions.** N12 carries all three (LBT helium, central response, input at least 1.71 MeV), says it has no limit in the other cases and that nothing is excluded beyond the scan.
- **STO-CORR-10** is clearly labelled as transferred, not native and not a replication.
- **Consistency.** Notes and entries state the same numbers. IDs -08, -09, -10 exist. The base in all three is the parent commit. All cited EUREKA files exist at b79467bc.
- **Tables.** N4 and N12 rows keep 4 unescaped pipes each, as before; the change only inserts text. The decision-o5 change is also a pure insertion (a bullet, not a table).
- **Register form.** All three entries have every field asked for.

## Not checked

- No outside source other than the 2504.15190 PDF was opened; other citations were checked against EUREKA notes only.
- Links were not fetched. R609 and R610 check scripts were not run.
- Whether "A scan to 5 % is planned" goes beyond the "Next action" in EUREKA HANDOFF.md (which proposes a plan commit): it is consistent with it.
- No physics was rederived.
