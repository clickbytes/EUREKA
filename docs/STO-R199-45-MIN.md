# Chapter 30 · A 45-minute plan for R199

[Outcome · Session 19](../FINDINGS/session-19.md) · [Next schedule](STO-R200-45-MIN.md)

[Frozen plan](../experiments/R199/PLAN.md) · [Atlas part VI](../atlas/sto.html#part-inference) · [Previous session](../FINDINGS/session-18.md)

**Decision to reach.** Can a single pair of stable positive calibration factors explain all three clock rows across independent windows within a common log-error budget? If the best bound forces one coefficient to zero, decide whether any physical fit attains it.

The timer starts when the research session begins. Plan ac57612 is unchanged. This schedule adds no evidence. Use the same STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. Read [R197/F03–04](../experiments/R197/RUN-001.md) for the composition law and [R198/F02–04](../experiments/R198/RUN-001.md) for the error convention.

## Flow

~~~mermaid
flowchart TD
 A["00–06 · F01 · eliminate window factors"]
 A --> B["06–16 · F02 · reconstruct one window"]
 A --> C["06–16 · F03 · challenge a joint fit"]
 B --> D["16–21 · reconcile the two proofs"]
 C --> D
 D --> E["21–30 · F04 · exact threshold and equality"]
 E --> F["30–36 · F05 · change the calibration premise"]
 F --> G["36–41 · independent review"]
 G --> H["41–45 · record the result or obstruction"]
~~~

| Minutes | Lead | Deliverable and decision gate |
|---|---|---|
| 00–06 | Coordinator and source reviewer | Fix the pure rows, mixed row, common events, units and positive factors. Eliminate the two actions and window gains at zero error. Identify what one window and proportional pure rows leave unknown. |
| 06–16 | Construction worker | F02. At fixed global factors, eliminate each window’s latent positive counts. Give a reconstruction for every accepted case. Include closed interval endpoints. |
| 06–16 | Independent challenger | F03. Derive a finite test across windows separately. Look for an apparently feasible solution that needs a zero coefficient. Keep this argument independent of F02. |
| 16–21 | Coordinator | Reconcile necessity and sufficiency. Verify both arguments use the same calibration across windows. If the proofs diverge, preserve the counterexample and identify the unresolved direction. |
| 21–30 | Coordinator and construction worker | F04. Use pure rows (1,1), (1,2) and mixed row (2,5). Find the least log half-width or a precise obstruction. Check below, at and above the boundary. Repeat with (2,3) as the positive control. |
| 30–36 | Source reviewer | F05. Compare known relative calibration with an independently varying mixed-channel gain. Explain what fails for overlapping windows. |
| 36–41 | Independent challenger | Reconstruct the critical step from the frozen premises. Check signs, units, strict positivity, tied windows, equality and any rejected proof. |
| 41–45 | Coordinator | Record each adjudicated target, exact commands, failures and next action. Run the checks below. Keep unfinished targets explicit. |

## Publication gate

Start the exact controls as soon as the construction is ready. Allow verification to finish even if the time box ends. Do not mark an unreviewed candidate as evidence. A precise obstruction is a valid outcome.

For a reviewed chapter, add R199/F01–F05 to **Part VI · Clock models and inference** in the HTML, update the header range, part contents and nested index together, and retain every existing anchor. Update the findings ledger, chapter tree, priorities and handoff. Commit the priority rationale before regenerating the board. Follow the [publication workflow](STO-WORKFLOW.md#close-a-chapter).

~~~sh
.venv/bin/python experiments/R199/check.py
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff --check
~~~

The [exact check](../experiments/R199/check.py) was created during execution. The [completed run](../experiments/R199/RUN-001.md) uses constructed counts and records the calibration comparisons.
