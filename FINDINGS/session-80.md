# Session 80 · A ceiling from the first minutes, and what could end the global closure

**Decision for STO.** Four notes for the author; STO is not edited from here.

1. **N12, the quadratic field.** A frozen shift of the Higgs value raises the inferred Hubble constant by at most 1.70 km/s/Mpc in the case that has a ceiling: the 2026 helium value, the central lattice response and a neutron-proton input not below 1.71 MeV ([P190](../papers/P190/paper.pdf), E-567). In other cases the scan ends before a limit. A scan to 5 % would settle them; it is the next direction ([decision 31](../docs/roadmaps/DECISIONS.md)) and gets its own plan.
2. **Pull request 127.** The lattice conversion it rests on was derived a second time without the first answer and agrees to 0.08 of an error (E-565). The helium slope was reproduced without a network (E-566).
3. **N4.** Cite arXiv:2502.04432 for the exclusion of an untuned linear field (E-564), and Wagner et al. 2012 and Adelberger et al. 2009 for the idea that a second source removes a blind direction. For dilaton-type couplings the tuned case and its numbers were not found in the papers listed (E-569). "Ours" should carry those words.
4. **`decision-o5.md`, line 46.** The source prints 10⁶ Ω_Ki = 7.3 +3.0/−3.4, not +3.9. The converted value is 3.3 (+1.35/−1.5) × 10⁻³, not 3.4 (+1.8/−1.6). The distance, about 2 standard errors toward open space, does not change (E-568).

[All reviews](REVIEW.md) · [Evidence ledger](EVIDENCE.md) · [Decision 31](../docs/roadmaps/DECISIONS.md) · [State of STO in Polish](../docs/STAN-STO-PL.md) · [Previous session](session-79.md)

27 December 2026. Roadmap 24. One coordinator, six AI workers and five AI referees. Plans were committed before any number was read (f71b2b4); the coordinator was not blind and each plan says so. No fit and no new network run. No human physics review. STO read at `main` 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b.

## The ceiling

The **Hubble tension** is the disagreement between a local measurement of today's expansion rate (73.17 ± 0.86 km/s/Mpc) and the value inferred from the microwave background with galaxy distances (68.17 ± 0.28). A heavier electron at recombination raises the inferred value. A larger Higgs value v makes the electron heavier. If that shift was already there in the first minutes, helium and deuterium limit it.

ΔH0 = H_b · [(1 + f·d_max)^s − 1]

| Quantity | Value | Evidence |
|---|---|---|
| d_max, largest allowed constant shift | 1.00 % with LBT helium at the central lattice response, set by the lowest neutron-proton input, 1.71 MeV (0.64 % at 2.05 MeV); no ceiling inside the scan for KSW within one response error or for three of four entries with PDG helium | [R509](../experiments/R509/NOTES.md), [R507](../experiments/R507/NOTES.md) |
| lattice response behind it | K_D = −1.74 ± 0.30, −0.77 ± 0.58; second derivation agrees with the first | [E-565 · R609](../experiments/R609/NOTES.md) |
| helium slope behind it | −1.76 + 0.70 K_D from the network; −1.67 + 0.60 K_D and −1.80 + 0.68 K_D without it | [E-566 · R610](../experiments/R610/NOTES.md) |
| s, slope of H0 against the electron mass | 1.50 derived for a fixed galaxy distance scale; 1.53 to 2.48 in published fits with DESI; 3.18 for the microwave background alone, which galaxy distances do not allow | [E-567 · R611](../experiments/R611/NOTES.md) |
| f, recombination shift over frozen shift | at most 1 for a positive coupling | R611 review |
| result | at most 1.70 km/s/Mpc (68.17 to 69.87) at the largest slope published with DESI data; 1.25 at the median slope | [P190](../papers/P190/paper.pdf) |

The share of the gap depends on which local value is used: 34 % for 73.17, 32 % for 73.50, 77 % for 70.39. The rise in km/s/Mpc does not. The whole gap to 73.17 needs a shift of 2.90 to 4.83 % at the three slopes (2.65 % at the largest slope ever published), more than twice the edge of the scan. That was never run, so it is not excluded here.

## The global closure

[Card](../experiments/R612/CARD.md) · [E-568 · R612](../experiments/R612/NOTES.md). The closure needs closed space, a dark energy that fades, and a later collapse. Nobody has published a fit of that universe. In neighbouring models the curvature leans to open space by less than 1 standard error (a flexible dark-energy formula) and by about 2 (one fading field that never collapses). The line fixed in the plan was 3. The full DESI survey could reach it, only against the closure, and only under three conditions listed on the card. A dark energy that is exactly constant, the later collapse and the residual constant cannot be decided by observation.

## Attribution, sibling numbers, method

- [E-569 · R613](../experiments/R613/NOTES.md): the wording for N4, above.
- [E-570 · R614](../experiments/R614/NOTES.md): over 11 measured quantities the sealed numbers of the sibling labs lie 5, 3, 3, 0 (within 1, 1 to 2, 2 to 3, beyond 3 standard errors) by the first-sealed row and 4, 3, 1, 2 by the furthest row, with one not resolved. The one row beyond 3 that stands by itself is AVED's spectral index against the combination with DESI DR2 (3.30). These are inputs, not evidence of this lab.
- [E-571 · R615](../experiments/R615/NOTES.md): the method benchmark of H1 needs 31 to 61 tasks and is retired as not performed. That says nothing about the method.

## Evidence map

Each study is retrospective and conditional. Review is by AI referees only. Corrections are appended in each note; first versions are in commit e68dea3.

| Evidence | Decision | What the review changed | Next question |
|---|---|---|---|
| [E-565 · R609](../experiments/R609/NOTES.md) | The lattice conversion is reproduced. | Nothing required. Leakage from the first conversion cannot be ruled out. | A second lattice determination. |
| [E-566 · R610](../experiments/R610/NOTES.md) | The helium slope is reproduced without a network. | Deuterium: the singlet channel was left out; only the sign of its binding term is robust. | None planned. |
| [E-567 · R611](../experiments/R611/NOTES.md) | A ceiling of 1.70 km/s/Mpc in one stated case. | "Every case has a ceiling" and "5 to 34 %" withdrawn; slope 1.0 replaced by 1.50; f bounded by 1. The paper's referee added the condition on the neutron-proton input and the range 2.90 to 4.83 %. | The scan to 5 %. |
| [E-568 · R612](../experiments/R612/NOTES.md) | One requirement has a dated, conditional test. | Converted curvature corrected; the model is a proxy; floor 10⁻⁴; a departure from the plan recorded. | A fit of the closure's own universe does not exist. |
| [E-569 · R613](../experiments/R613/NOTES.md) | The idea is printed for other charges; the dilaton case was not found. | One figure reading corrected. | None. |
| [E-570 · R614](../experiments/R614/NOTES.md) | A dated score sheet of sibling numbers. | One row is not a count of standard errors. | None in this lab. |
| [E-571 · R615](../experiments/R615/NOTES.md) | Benchmark retired, not performed. | No second reader. | The owner can reopen it. |

## Housekeeping

The local STO-Atlas work was pushed without changing its content: `research/shared-composition` (two commits) and a backup branch `preserve/unregistered-L-O-2026-12-27` holding the eight files that had been left untracked. The parent pin is unchanged. Thirteen old STO and coordinator worktrees were listed and not removed ([handoff](../HANDOFF.md)).

## Not done

- No fit of a frozen shift of v to the microwave background and galaxy distances.
- No scan beyond 1.20 %.
- No evaluation of the EMPRESS helium value.
- Nothing was sent to anyone. STO pull request 127 is still open.

## After the owner's decisions (27 December 2026, evening)

The owner answered four questions. Details and commands are in the [handoff](../HANDOFF.md) and in [decision 32](../docs/roadmaps/DECISIONS.md).

1. **STO pull request 127 is merged** (STO `main` 2bc1e7a2). Its head had passed STO's local tests on 25 December; `main` passed them again after the merge.
2. **The notes for STO are merged as STO-CORR-08 to 10** (pull request 128, STO `main` 5220b139): the misquoted error in `decision-o5.md`, the attribution at N4, and a note at N12 on the Hubble constant, marked as a result transferred from this lab. A [separate referee](session-80-sto-notes-review.md) required six changes to the first draft, among them twelve links that did not resolve and a missing slope condition; all were made before the merge. The printed value 7.3 (+3.0/−3.4) was read a second time, from the text layer of the source PDF.
3. **No physicist is contacted for now.** The [README](../README.md) carries a standing invitation with the one document worth reading and its known gap. Nothing was sent.
4. **The old working copies are removed.** Two statements in this session's handoff were wrong: they held about 40 GB, not 54, and neither held unsaved work (one empty lock file; one nested copy, itself clean).
