# Roadmap 4 · One short text about STO

2026-12-24 · State: **finished inside the project; box D2 waits for the author** · [All roadmaps](README.md) · [Why this one](DECISIONS.md)

## Question

**What does STO say, in a few pages that a physicist from outside can check line by line?**

The text is written in EUREKA. The STO repository is not edited.

## Flow chart

```mermaid
flowchart TD
    S(["START · STO, T00 to T03"]):::start
    S --> A1["A1 · Table of claims<br/>at most 12 rows, quoted"]:::prep
    A1 --> B1["B1 · Cold reader<br/>sees only the table and STO,<br/>tries to break each row"]:::hard
    A1 --> B2["B2 · Second cold reader<br/>looks for earlier authors<br/>of each row"]:::hard
    B1 --> K1{"K1 · Which rows can be<br/>checked from their sources?"}:::gate
    B2 --> K1
    K1 -->|"none is refutable"| X["Say so: STO is<br/>an interpretation"]:::stop
    K1 -->|"some are"| C1["C1 · Text of 4 to 6 pages<br/>known, ours, open"]:::core
    X --> C1
    C1 --> C2["C2 · Referee inside<br/>the project"]:::hard
    C2 --> D1["D1 · List of decisions<br/>for the author"]:::author
    D1 --> D2["D2 · Outside physicist"]:::author
    D2 --> R{"Which roadmap 5?"}:::gate

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef prep fill:#f5f5f5,stroke:#777,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

## Rules

- Each row has the quoted sentence, its line, its kind (definition, premise, known theorem, own proof, limit, test), its premises, and the observation that would contradict it, or "none".
- A row that a cold reader cannot check from its sources fails and leaves the text.
- No new calculation.
- Open decisions are shown as open. The text does not choose for the author.

## Expected ending

This is a guess before the work. Two rows can probably be refuted by a measurement: the ratios between clock drifts, once any drift is seen, and closed space in the global form. The rest is known physics in a new arrangement.

## How it ended

The guess was nearly right. Three rows can be contradicted by a measurement, each under a condition: the ratios of clock drifts, the same rule for what clocks and bodies can show, and closed space in the global form. The rest is known physics in a new arrangement. The [text](../../papers/P186/README.md) and the [decisions](../../experiments/R344/decisions.md) are ready. Nothing was sent to anyone.
