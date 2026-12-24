# Work graph

2026-12-24, after [session 46](../FINDINGS/session-46.md). It orders the next work on STO. It replaces no protocol: each box still needs a frozen plan before it runs. The author of STO decides at the blue boxes.

**Current plan:** [Roadmap 1 · Order and duration](roadmaps/ROADMAP-01.md). The work below waits for the author of STO.

## Where it stands

| Gate | Answer | Source |
|---|---|---|
| **G1** Does a 1 % early shift of v survive? | Disfavoured, not excluded. Helium allows −0.35 % to +0.7 % if the deuteron response is negative. | [R315](../experiments/R315/NOTES.md) |
| **G2** Does a rule for heat fit STO by itself? | No. The missing premise is the independence of separate systems. | [R318](../experiments/R318/NOTES.md) |
| **G3** Does STO supply a law for v/Λ? | No. Four functions stay free, and no tested premise selects a moving law. | [R319](../experiments/R319/NOTES.md) |
| **G5** Is the global closure allowed, and does it risk anything? | Present data allow it. The one model-independent claim that data could contradict is positive curvature of space, on average over all of space and time. In an uneven universe the link to the curvature measured today is missing ([R324](../experiments/R324/NOTES.md)). The closure also demands a very long future ([R325](../experiments/R325/NOTES.md)), and the simplest fading field does not seem to fit ([R326](../experiments/R326/NOTES.md)). Next question: does any potential fit? | [R321](../experiments/R321/NOTES.md) |

Boxes W1 to W6 and W8 are done. **The graph now waits for the author of STO.** Four decisions are open:

1. Accept or refuse the corrections to N4, N5, E7 and S2 ([note](STO-T00-TRANSFER.md)).
2. Keep v and Λ free, or link them. The link caps today's drift for a wide class of laws ([R320](../experiments/R320/NOTES.md)).
3. Add independence as a premise. It gives STO a temperature, but it is equivalent to the thermal law it brings in ([R322](../experiments/R322/NOTES.md)), and it gives no new testable number.
4. Add a law of motion for v/Λ, or adopt the global closure, or leave both open.

W7 starts only if decision 4 gives a law.

## The one question that decides

STO says that only ratios such as v/Λ can be seen. It does not say how such a ratio changes, so it predicts no number of its own. More translated formulas will not fix that ([R307](../experiments/R307/NOTES.md)). The graph therefore leads to one gate: **can STO supply a law for v/Λ with fewer free numbers than the measurements it explains?**

## Graph

```mermaid
flowchart TD
    S0["DONE<br/>45 formulas, 28 with a measurement<br/>note to the author"]:::done

    S0 --> W1["W1 · Helium<br/>second review, newer nuclear data,<br/>strange quark"]:::done
    S0 --> W2["W2 · Repair the numbers<br/>recompute N4 and N5<br/>and all that use them"]:::done
    S0 --> W3["W3 · Heat, first half<br/>finish R296:<br/>why systems become thermal"]:::done

    W1 --> G1{"G1<br/>Does a 1 % early<br/>shift of v survive?"}:::gate
    W2 --> A1["A1 · Author decides<br/>corrections to N4, N5, E7, S2"]:::author

    G1 -->|"conditionally ✓"| W4["W4 · One map of limits<br/>v/Λ from the first minutes<br/>until today"]:::done
    G1 -.->|no| X1["Record: N12 at 1 % is dropped<br/>or needs a second field"]:::stop
    X1 --> W4
    W2 --> W4

    S0 --> A2["A2 · Author decides<br/>v and Λ free, or linked<br/>with the power 2/9"]:::author

    W4 --> W6["W6 · A law for v/Λ<br/>which laws does the STO principle allow,<br/>and how many free numbers remain?"]:::done
    A2 --> W6

    W3 --> W5["W5 · Heat, second half<br/>test each rule for states<br/>against the five changes of description"]:::done
    W5 --> G2{"G2<br/>Does a rule fit STO<br/>without being put in by hand?"}:::gate
    G2 -.->|yes| P4["Pass 4 for heat:<br/>temperature and entropy in STO"]:::next
    G2 ==>|"no ✓"| X2["Record the obstruction:<br/>heat is imported"]:::stop

    W6 --> G3{"G3<br/>Fewer free numbers<br/>than measurements?"}:::gate
    G3 -.->|yes| W7["W7 · Prediction<br/>one number, written down<br/>before the comparison"]:::key
    G3 ==>|"no ✓"| X3["Conclusion: STO adds<br/>no law for v/Λ"]:::stop

    S0 --> W8["W8 · The global closure<br/>closed space, future recollapse,<br/>dark energy that fades"]:::done
    W8 --> G5{"G5<br/>Do the data allow it,<br/>and does it risk anything?"}:::gate
    G5 --> V

    W7 --> G4{"G4<br/>Different from ordinary physics<br/>and measurable?"}:::gate
    G4 -->|yes| T["Frozen test<br/>against published data"]:::key
    G4 -->|no| X3

    P4 --> V["A3 · Author decides<br/>next version of STO"]:::author
    X2 --> V
    X3 --> V
    T --> V
    A1 --> V

    classDef done fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef now fill:#ffe08a,stroke:#a67c00,color:#111
    classDef next fill:#f5f5f5,stroke:#777,color:#111
    classDef key fill:#f8cecc,stroke:#a33,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#e6e6e6,stroke:#999,color:#111
```

Green: done. Thick arrows with ✓: the answer found. Dotted arrows: not taken. Red: the decisive path. Blue: the author's decision. Dark grey: an ending that is recorded as a result. Diamonds are gates.

## Boxes

| Box | Done when | Stop when |
|---|---|---|
| **W1** Helium | the limit is rederived by a second worker, with a newer value of the deuteron response and an estimate for the strange quark | no source gives the deuteron response; then the limit stays conditional |
| **W2** Repair | N4 and N5 and the numbers built on them (N6 to N10, N12) are recomputed here with 0.89–0.91 and the recombined clock bound, old and new side by side | the clock source does not give enough data to recombine; then ask only for the factor |
| **W3** Heat, first half | targets F04 and F05 of [R296](../experiments/R296/PLAN.md) are closed | every route puts equal weight of states in by hand; that is a result |
| **W4** Map | one table and one figure: allowed shift of v/Λ against time, with the conditions of each limit | not applicable |
| **W5** Heat, second half | each candidate rule is proved compatible, or a clash is shown | all candidates only restate a thermal weight |
| **W6** Law for v/Λ | the allowed laws are listed with their free functions and numbers, and each is run against the map | the principle leaves a free function; then G3 is "no" unless a further premise is accepted |
| **W8** Global closure | its claims are listed with premises, refuters and published data | the claims cannot be refuted |
| **W7** Prediction | one number with uncertainty is committed before any comparison | the number depends on a choice made after seeing data |

## Order

| Round | Work | Needs the author? |
|---|---|---|
| 1 | W1, W2, W3 in parallel | no |
| 2 | W4 and W5 | A1 and A2 are useful here |
| 3 | W6, then gate G3 | A2 |
| 4 | W7 and G4, or the conclusion at G3 | A3 |

Rounds 1 to 3 are done. W6 was run for both answers to A2.

## Not on the path

- **More basic formulas.** They add no new direction. Take one only if a box needs it.
- **The 17 cards without a measurement.** Fill them when a source turns up. [R323](../experiments/R323/NOTES.md) says which were searched.
- **The five choices in [SYNTHESIS-4](../reconstruction/SYNTHESIS-4.md).** They belong to the reconstruction program and block nothing here. Local equations ([FR72](../reconstruction/FR72.md)) are done.

## Inside every box

```mermaid
flowchart LR
    A["Frozen plan"] --> B["Derivation<br/>and check"] --> C["Separate<br/>review"]
    C -->|error| B
    C -->|accepted| D["Cards, evidence,<br/>panel"] --> E["Clean-copy check<br/>and merge"] --> F["Update this graph"]
```

A result that carries a conclusion for STO needs a second review. G3 and G5 have two. The helium limit was derived twice, in R313 and R315.
