# Roadmap 5 · Does STO itself fix any number?

2026-12-24 · State: **finished: no relation found** · [All roadmaps](README.md) · [Why this one](DECISIONS.md)

## Question

**Do the postulates of STO, taken together, give a relation that none of its sources gives alone?**

If yes, the missing number is a prediction that data can contradict. If no, STO stays an arrangement of known physics, and the texts say so.

The author has not yet chosen between the global and the local closure. This roadmap does not choose. It answers the question for both.

## Flow chart

```mermaid
flowchart TD
    S(["START · postulates of STO<br/>and P186"]):::start
    S --> A0["A0 · Review of the<br/>failure conditions"]:::hard
    A0 --> A1["A1 · Count: free numbers<br/>before and after<br/>each postulate"]:::core
    A0 --> A2["A2 · Higgs postulate:<br/>what it fixes, and<br/>what data say"]:::core
    A1 --> B1["B1 · All together,<br/>global and local form"]:::core
    A2 --> B1
    B1 --> C1["C1 · Two independent<br/>reviews"]:::hard
    C1 --> K1{"K1 · Is any number fixed<br/>by STO and not already<br/>by one of its sources?"}:::gate
    K1 -->|"yes"| D1["D1 · Compare with data"]:::core
    K1 -->|"no"| X["Say so in P186<br/>and in the decisions"]:::stop
    D1 --> E1["E1 · Note T04 for the author"]:::author
    X --> E1

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

## Rules

- The counting rule is in the [protocol](../../experiments/R345/PLAN.md).
- An inequality counts separately from an equality.
- Adding a new field to rescue a postulate adds its free numbers to the count.
- No new postulate may be added to get a result.

## Shortened before the start, 2026-12-24

The [review before freezing](../../experiments/R345/pre-review.md) showed that the gate is nearly answered: STO's own text says that its Higgs postulate predicts no observable and that its closure is imported. The roadmap is therefore one run, [R345](../../experiments/R345/PLAN.md). It checks the pairs of postulates, and it lists which single extra premise would make STO testable. The expected answer to K1 is no.

## How it ended

K1: no relation found in the four pairs, for either form of the closure. The Higgs postulate turned out to depend on its reading. [Session 51](../../FINDINGS/session-51.md) · [T04](../STO-T04-NUMBERS.md)
