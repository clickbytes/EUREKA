# R608: is the free-fall exclusion of a linear field already in print?

E-564, 2026-12-27. A source check. No calculation and no check script. It was not planned in advance: it arose during the top-down review ([decision 30](../../docs/roadmaps/DECISIONS.md)). Retrospective, not blind. No new physics claim. STO read at `main` 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b (rows N4 and N10 of `docs/theory.md`). STO is not edited from here.

A **linear field** is a light scalar field whose value shifts ln(v/Λ_QCD) in proportion to the field. STO N4 and N10 (notes of 2026-12-25) say that such a field cannot have shifted v by a per cent since recombination, because bodies of different composition would fall differently toward the Sun. STO calls this "our combination of published limits" and adds "no printed limit for this case was found, in a search that was not exhaustive".

## Verdict

1. **The general statement is in print.** Baryakhtar, Simon and Weiner, arXiv:2502.04432v2, sec. V.3: "equivalence principle limits already entirely exclude any observable cosmological signatures from linearly coupled scalars", stated for potentials far below eV⁴. Sec. V.2 says the bounds leave "no parameter space with observable cosmological signatures". Sec. III.4 gives the MICROSCOPE limit on a linear coupling to the electron mass, d_me ≲ 6 × 10⁻⁴.
2. **One model with a single field that shifts the electron mass is excluded in print**, Cooray and Melchiorri, arXiv:2611.38373v1, sec. VI.5: η(Ti, Pt) ≃ −6 × 10⁻⁸ for their benchmark against the measured (−1.5 ± 2.7) × 10⁻¹⁵, and "The one-field model is therefore excluded by seven orders of magnitude." Their repair is a second field.
3. **The step that STO adds was not found in either text.** Tuning the Earth's charge to zero silences MICROSCOPE. The Sun is hydrogen and helium, so its charge stays, and free fall toward the Sun closes that loophole. Neither paper names the Sun as a source, lunar laser ranging or a tuning of composition.
4. **Reading for STO.** The sentence "no printed limit for this case was found" still holds for the tuned case only. The untuned exclusion should be cited to arXiv:2502.04432. "Ours" then means the closing of the tuning loophole, with the numbers of N4.

## What was read, and by whom

| Reader | Read | Returned |
|---|---|---|
| Worker 1 (literature pass) | text of both papers | points 1 and 2 |
| Worker 2 (quotation pass, did not see worker 1's answer) | HTML full text of both; the bibliography of 2611.38373 was not read | the quoted sentences with their sections, and "not found" for the Sun, lunar laser ranging and composition tuning |
| Coordinator | abstracts as returned by a third fetch; the papers themselves were not opened | this note |

Quotations are kept short. The sentences around them were not copied.

## Correction to earlier records

[R495](../R495/review.md) opened arXiv:2502.04432 for its sections on quadratic couplings (IV B, IV C, V, app. B1) and did not record the sentence on linear couplings. [R468](../R468/NOTES.md) states "No prior-art search". The free-fall studies R470, R473 and R478 keep their numbers. What changes is the attribution: the exclusion of an untuned linear field is known physics, printed in February 2025.

## Limits

- Two AI readers, no physicist. Journal versions were not compared with the arXiv versions.
- "Not found" covers these two papers only. The older dilaton literature and the analyses of lunar laser ranging were not reopened.
- The first paper states its exclusion for light fields with a small potential. Whether its premises match N4's in every detail (range, screening, which couplings are held fixed) was not checked line by line.
- No number of N4 or N10 was recomputed here.

## Next question

Does any paper on lunar laser ranging or on torsion balances with the Sun as source already state the tuned case? One search, with the result recorded whether or not it finds one.

## After R613 (2026-12-27)

Added by the coordinator. [R613](../R613/NOTES.md) and its [review](../R613/review.md) narrow point 4 above. The idea behind the tuned case, that a second source of different composition removes a blind direction, is printed for charges built from proton and neutron number (Wagner et al. 2012, arXiv:1207.2442; Adelberger et al. 2009). For dilaton-type couplings the tuned case and its numbers were not found in the papers listed. So the reading for STO N4 is: cite arXiv:2502.04432 for the untuned exclusion, cite Wagner et al. and Adelberger et al. for the idea of a second source, and keep "ours" only for the application to dilaton couplings with the Sun's composition, with the words "not found in the papers listed".
