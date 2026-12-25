# Roadmap 9 · Answer what we had left to the author

2026-12-25. State: finished. The four protocols were frozen in commit 93432cd. The first attempt was cut off when the session ended and left no results; the second one finished. [Session 54](../../FINDINGS/session-54.md)

**Gates.** K1: yes, under an assumed premise. K2: yes, after corrections. K3: no relation found, under stated premises. K4: yes in principle, but not with thorium alone.

**Question.** Some points of the [decision list](../../experiments/R347/LIST.md) wait for the author because we had not tried to answer them. Which can we answer by derivation, from the record, or from published measurements?

```mermaid
flowchart TD
    S(["START · four frozen plans"]):::start
    S --> A1["R349 · Which closure rule<br/>survives a bounce? (Q1)"]:::core
    S --> A2["R350 · Text for C1 to C11,<br/>C5 from the record"]:::core
    S --> A3["R351 · Can any set of<br/>postulates fix a number?"]:::core
    S --> A4["R352 · Which measurement<br/>tests the mass model first?"]:::core

    A1 --> B1["Two reviews"]:::hard
    A2 --> B2["One review and<br/>the tests of STO"]:::hard
    A3 --> B3["Two reviews"]:::hard
    A4 --> B4["One review, two if it<br/>changes a claim of STO"]:::hard

    B1 --> K1{"K1 · Is one rule<br/>derived, the other not?"}:::gate
    B2 --> K2{"K2 · Do the patches apply<br/>without contradictions?"}:::gate
    B3 --> K3{"K3 · Is there a relation<br/>of STO's own?"}:::gate
    B4 --> K4{"K4 · Can a detected drift<br/>contradict the model?"}:::gate

    K1 -->|"yes"| P1["Proposed wording for Q1"]:::core
    K1 -->|"no"| Q["Stays a choice<br/>of the author"]:::stop
    K2 -->|"yes"| P2["Patch ready, not applied"]:::core
    K2 -->|"no"| R["Correct once,<br/>else list the conflict"]:::stop
    K3 -->|"yes"| P3["Roadmap 10:<br/>compare it with data"]:::core
    K3 -->|"no"| N["Record the argument<br/>and close this search"]:::stop
    K4 -->|"yes"| P4["Text for C10 and one<br/>question for a clock physicist"]:::core
    K4 -->|"no"| M["Say that no test<br/>exists today"]:::stop

    P1 --> D["D · One updated decision list,<br/>English and Polish"]:::core
    Q --> D
    P2 --> D
    R --> D
    P3 --> D
    N --> D
    P4 --> D
    M --> D

    D --> E["E · Lay reader, then records,<br/>checks, push and merge in EUREKA"]:::hard
    E --> F{"F · Decision of the author"}:::author
    F -->|"accepted"| G["Separate branch in STO,<br/>not merged"]:::author
    F -->|"no answer yet"| H["Choose roadmap 10<br/>in EUREKA"]:::start

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

Green: start or next roadmap. Yellow: work. Red: review and checks. White: gate. Blue: the author. Grey: an answer of "no", which is also recorded.

## Order of work

| Step | Work | Workers at the same time |
|---|---|---|
| 1 | R349, R350, R351, R352 | 4 authors |
| 2 | Reviews, each started when its run is finished | up to 5 |
| 3 | Corrections, then gates K1 to K4 | the coordinator |
| 4 | Updated list, then a lay reader | 1 |
| 5 | Records E-304 to E-307, checks, merge in EUREKA | the coordinator |

## Rules

- The four runs do not depend on each other. If one is blocked, the others go on.
- An author never reviews their own run. A conclusion about STO needs two reviews.
- STO is not edited before the author agrees. A proposal is always marked as a proposal.
- At most five workers at once.

Plans: [R349](../../experiments/R349/PLAN.md) · [R350](../../experiments/R350/PLAN.md) · [R351](../../experiments/R351/PLAN.md) · [R352](../../experiments/R352/PLAN.md). Reasons: [decision log](DECISIONS.md).
