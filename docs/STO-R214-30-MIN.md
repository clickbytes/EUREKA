# Next 30 minutes · Can three recordings reveal which events were shared?

[STO comparison and proposed S4 note](STO-S4-TRANSFER.md) · [Frozen R214 protocol d9307c3](../experiments/R214/PLAN.md) · [P104](../papers/P104/README.md) · [Chapter 33](../atlas/sto.html#R213-F01) · [Separate R211 audit](../experiments/R211/PLAN.md)

**Decision for the next session.** Can the same three local count triples and their union rule out pairwise sharing while allowing one common piece? Use the same positive calibration in both arms. No separate intersection reading is available. The [S4 measurement note](STO-S4-TRANSFER.md) depends on R197 and can proceed to review independently of this question.

~~~mermaid
flowchart TD
 A["00–03 · Coordinator · Fix observable, gain law and event masks"] --> B["03–09 · F01 · Normalize the two action channels"]
 A --> C["03–09 · F05 · Check connected intervals separately"]
 A --> D["03–09 · F03 · Try the proposed witness independently"]
 B --> E["09–15 · F02 · Eliminate shares and check both endpoints"]
 D --> F{"15–18 · Does the witness agree with the general bound?"}
 E --> F
 F -->|Yes| G["18–23 · F04 · Project boxes and test first contact"]
 F -->|No| H["18–23 · Isolate the failed implication and save a counterexample"]
 C --> I["23–27 · Independent review · Separate geometry from count constraints"]
 G --> I
 H --> I
 I --> J{"27–30 · Is a scoped result reproducible?"}
 J -->|Yes| K["Record reviewed result and queue the publication checks"]
 J -->|No| L["Preserve obstruction and name the first unresolved equation"]
~~~

## Work sheet

**00–03 · Fix inputs.** Start the pinned baseline and record HEAD. Reuse P104's model only for the common arm. For the pair arm label six disjoint positive pieces E1, E2, E3, I12, I13 and I23. Record unwrapped counts, proper time in seconds, actions in J s and gains applied after integration. Hold C=A+B for the nominal test. Never add raw counts from columns with free independent gains.

**03–09 · Split the work.** One worker writes the incidence matrix and proves which normalized shares can be realized. A second constructs or rejects the proposed example from the original action equations without seeing the elimination. A third checks the one-dimensional interval geometry. The coordinator keeps an independent derivation for review. No worker approves their own calculation.

| Target | Required check | What would stop the claim? |
|---|---|---|
| F01 | Normalize corrected A and B separately by their union totals. Reconstruct strictly positive pieces in each arm. | A list of necessary inequalities lacks a positive inverse. |
| F02 | Test the conjectured sum of the two largest ratios as the pair-arm upper limit. Exchange channels, sort again, and test ties. | A boundary requires a vanishing piece or the inequalities omit a compatibility constraint. |
| F03 | Try x=(1,1,1), u=5/2. Compare u=1, u=2 and reciprocal inputs. For each admission exhibit actions and column gains reproducing the same data. | A witness matches the ratios but fails the specified counts or changes calibration. |
| F04 | Project closed count boxes at fixed calibration. For nominal columns (1,x,1+x), determine whether the first feasible log half-width is attained. | Derived ratios were varied independently despite sharing a count, or equality is only a limit. |
| F05 | For three connected intervals, order their starts and ends. Test for a common point, positive common length and **a positive exclusive part in every window** in each arm. | A proposed mask needs a disconnected set. Keep such a result confined to gated event sets. |

**09–23 · Reconcile the two derivations.** Compare F02 and F03 before F04. Resolve a disagreement first. If the geometry check excludes an arm, label the reason explicitly. The algebra for finite unions of event sets may still be useful even when continuous recording intervals cannot realize a mask.

**23–30 · Close the session.** Reconstruct the critical inequality independently, check dimensions and strict endpoints, then store the exact witness or first failure in the R214 run record. For any accepted result follow the [publication workflow](STO-WORKFLOW.md#close-a-chapter) through verification. If review is incomplete, leave P105 and chapter 34 reserved. No STO edits, physical claim or evidence ID are implied by this schedule.

**First action.** Write the three window rows and the union row against the six pair-arm pieces, then repeat for the four common-arm pieces. Compare the columns before eliminating any gains.
