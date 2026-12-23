# Atlas coverage and research priorities

Track the registered equations of EUREKA by the primary subject of each paper. Count HTML steps independently. Track mathematical review at the level recorded in FINDINGS/REVIEW.md. A chapter can contain multiple claims and a paper can span fields. Never infer formula-level proof from a reviewed study. Rebuild the offline view from these sources and fail on unassigned papers or atlas chapters. Baseline 2072189, version 0.4.0.

This is an editorial plan. R212–R215 are complete. R216 is the next planned experiment. Changes to scope and priorities require a new protocol before execution.

## Five directions in priority order

This editorial ranking favours a decision between competing models, then reuse across subject areas and a short path to a decisive counterexample. It complements the [scored queue](NEXT-FIVE.md). Only the first item has a frozen plan.

1. **Which events overlap?** [R212](../experiments/R212/RUN-001.md) and [R213](../experiments/R213/RUN-001.md) solve one common intersection under their stated conditions. [R214](../experiments/R214/RUN-001.md) gives a one-way distinction with free gains. [R216](../experiments/R216/PLAN.md) asks how accurately relative gains must be known to distinguish the two patterns in either direction.
2. **Photon recoil and phase.** Start with [R169 phase anchors](../experiments/R169/anchor.md) and the [R168 speed budget](../experiments/R168/speed.md). [R202/F03](../experiments/R202/F03.md) reviews the matched transfer with a separate calibration. Use [P098/F08](../papers/P098/registry.json) and [R188](../experiments/R188/RUN-001.md) for context. Test two speeds with a common timing and impulse error model, specify the beam aperture and include donor recoil. A shared feasible pair for both hypotheses gives an explicit limit on inference.
3. **Global clock spectroscopy.** Start with the [R169 fold](../experiments/R169/anchor.md). At fixed momentum, does a third calibrated beat separate the two branches globally? Seek a positive separation margin on a stated compact domain or two distinct states with identical readings. Compare [P071/F03](../papers/P071/registry.json) and [R171](../experiments/R171/RUN-001.md) after checking which parameters and errors are shared.
4. **Finite-range fields and gravity controls.** Use [R207/F04](../experiments/R207/F04.md) and [F05](../experiments/R207/F05.md) to compare exterior readings at two known radii for the same static spherical source. Bound interaction range with common gain, uncertain background and finite errors. Retain the zero-charge branch. Check which source ambiguities persist even if the range is identified. Keep a hypothetical mediator separate from the metric prediction.
5. **Energy exchange in a moving cavity.** Join [P097/F04](../papers/P097/registry.json), [R180](../experiments/R180/RUN-001.md) and [R189](../experiments/R189/RUN-001.md). Under an explicit causal material law, determine the interval of unobserved energy transfer compatible with endpoint temperatures and measured side power. Two admissible histories with identical readings and different exchanges would establish a physical ambiguity.

## Reading the release

Open **Coverage** under the six chapter links. The ten shelves are a proposed classification of the current repository. Each paper contributes its registry entries to one primary shelf. Each chapter contributes its steps to its navigation subject. Cross-disciplinary papers can therefore contribute to a different shelf from their linked chapters. Run links count entries whose check ID matches any published chapter run, divided by entries on that shelf. They indicate shared provenance. A line-by-line formula crosswalk remains open.

The initial snapshot has 431 entries, 23 run links, 155 HTML steps and 5 of 31 chapters with at least one scoped adjudication. Version 0.5.0 has 86 papers, 441 entries, 33 run links, 165 HTML steps and 7 of 33 chapters with a scoped adjudication. Version 0.6.0 has 87 papers, 446 entries, 38 run links, 170 HTML steps and 9 of 34 chapters with a scoped adjudication. The latter counts CONDITIONAL, REFUTED or PROVEN in the [review index](../FINDINGS/REVIEW.md). A counterexample counts as review. These counts measure the project's own corpus. Scientific confirmation and completeness across physics require other evidence.

## Release gate

- Before execution, commit a protocol with prior IDs, the target observable, allowed assumptions, rival alternatives and stopping rule.
- Keep the proof or obstruction, dimensions, frame, units, branches, source revisions, failed attempts, executable witnesses and independent review together. Add the ledger ID, reader summary and scoped review status. Use the existing [workflow](STO-WORKFLOW.md).
- Assign each new registry once in [the coverage generator](../tools/atlas_coverage.py). Add a new shelf for a new subject. Record the change against the previous release in the handoff. Run `python tools/atlas_coverage.py --write`, inspect the HTML diff and run `python tools/check.py --analytical --pins`. The latter checks that the published panel matches its inputs.
