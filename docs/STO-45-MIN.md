# Atlas 21 · 45-minute work graph

**Decision to reach** — Can two calibrated count ratios exclude a constant temperature over a known proper-time interval? Start the timer at kickoff. This schedules [R190](../experiments/R190/PLAN.md) under commits 0ec5882 and cc6fe3f. All five nodes were subsequently reviewed in [R190](../experiments/R190/RUN-001.md). See the [outcome](../FINDINGS/session-17.md) and [next plan](../experiments/R191/PLAN.md). The windows below record the original schedule. The coordinator owns integration and publication. Three workers cover sources, algebra and independent review.

~~~mermaid
flowchart TD
    T["R189 · endpoint states"] --> A["00–08 · F01 · compare clock laws"]
    P["R178 · phase conventions"] --> B
    A --> B["08–16 · F02 · counts and reference weighting"]
    A --> C["08–16 · F03 · same endpoints, different paths"]
    B --> D["16–23 · F04 · sharp bounds and attainment"]
    C --> D
    D --> E["23–30 · F05 · third transition test"]
    E --> R{"30–35 · independent review passed?"}
    R -->|Yes| H["35–42 · integrate and check chapter 21"]
    R -->|No| X["Record disputed step and last verified equation"]
    H --> V{"All checks passed?"}
    V -->|Yes| M["42–45 · verify PR head and merge"]
    V -->|No| X
    X --> L["By 45 · handoff with first open node"]
    M --> L
~~~

## Work assignments

| Minutes | Coordinator | Source worker | Algebra worker | Independent reviewer |
|---|---|---|---|---|
| 00–04 | Verify plan, pins and baseline on a fresh branch | Extract [R189](../experiments/R189/RUN-001.md) endpoint assumptions | Define positive reference rates and units | List forbidden substitutions from [R178](../experiments/R178/RUN-001.md) |
| 04–08 | F01 compare independent gaps with a common energy | Check the domain of the common energy law | Change reference transition | Recompute frozen and equal-exponent cases |
| 08–16 | F02 integrate real cycles over proper time | Separate whole cycles, unwrapped phase and wrapped phase | F03 construct a smooth pair with fixed endpoints and duration | Check the pair and weighting independently |
| 16–23 | F04 separate extrema from limiting values | Distinguish monotone ordering from known timing | Test dwell limits and constant bands | Challenge attainment under continuity |
| 23–30 | F05 eliminate temperature where invertible | Check calibration and arbitrary gap assumptions | Test repeated exponents and equality | Independently reconstruct the proposed criterion |
| 30–35 | Resolve disagreements and log failures | Audit links and units | Replay exact controls | Sign off each node or name the failed step |
| 35–42 | Integrate reviewed work using the [closing checklist](STO-WORKFLOW.md#close-a-chapter) | Check ledger and source pins | Run chapter, B02 and analytical checks | Test offline links and navigation at two widths |
| 42–45 | Verify remote state and update handoff | Confirm citations | Archive commands and output | Check final diff against reviewed conclusions |

**Handoff at minute 8.** Share the same positive temperature band, compatible endpoints, duration T > 0 in seconds and calibrated power laws. Only F01 may use the R189 common-energy comparison. The downstream temperature profile is prescribed separately. F03 can start from the definition of real cycles without waiting for the F02 ratio derivation.

**Handoff at minute 16.** Compare counts and ratios separately. Pass F04 the positive reference weight, the witness pair and any exceptional exponents. A failed witness alone cannot establish uniqueness.

**Time limit.** Stop a target at a proof, counterexample or explicit obstruction. At minute 35 freeze scope. If any dependency is unresolved, save partial work and record the first blocked ID instead of publishing a complete chapter. If remote checks are pending at minute 45, record the PR and head for resumption. Count only reviewed targets and record elapsed time.

## Choose one follow-up after review

~~~mermaid
flowchart LR
    Q{"F05 outcome under stated assumptions"}
    Q -->|Constant excluded| A["Can the ratios bound the temperature range?"]
    Q -->|Constant compatible| B["Which histories share the equality case?"]
    Q -->|Degenerate calibration| C["Which extra transition restores discrimination?"]
    Q -->|Unresolved| D["Resume the first missing proof"]
~~~

For the constant-profile test, first check whether the prescribed endpoints already exclude it. Report what the ratios alone can decide separately. Freeze a new plan before pursuing any follow-up.
