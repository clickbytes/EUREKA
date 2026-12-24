# Roadmap 3 · Do three kinds of clock keep one time?

2026-12-24 · State: **finished early: the answers were known** · [All roadmaps](README.md) · [Why this one](DECISIONS.md)

## Changed on 2026-12-24, before any derivation

The literature and a review of the failure conditions showed that gates K1 and K2 can be answered in a few lines from known results. Boxes B1 to B3, C1 and C2 are therefore one checking run, [R342](../../experiments/R342/PLAN.md). The chart below is the original plan. [Reason](../../experiments/R341/NOTES.md)

## Question

**Do atoms, orbits and black holes keep the same time, and what does STO say if they do not?**

STO O6: time carried by matter can be seen only where scale is broken differently for different kinds of matter. An orbit and a black hole are clocks run by gravity. O6 does not mention them.

## Flow chart

```mermaid
flowchart TD
    S(["START · STO O6"]):::start
    S --> A1["A1 · O6 word for word"]:::prep
    S --> A2["A2 · Literature first<br/>Dirac, Dicke, Shapiro,<br/>modern limits"]:::prep
    A1 --> A3["A3 · Class of models<br/>and failure conditions"]:::prep
    A2 --> A3
    A3 --> B1["B1 · Atom against orbit<br/>all masses free"]:::core
    A3 --> B2["B2 · Atom against<br/>black hole"]:::core
    A3 --> B3["B3 · Hardest case<br/>a drift that hides<br/>in every pair"]:::hard
    B1 --> K1{"K1 · Is there a drift<br/>that two origins of mass<br/>force to be linked?"}:::gate
    B2 --> K1
    B3 --> K1
    K1 -->|"no link"| X["STOP<br/>only separate limits"]:::stop
    K1 -->|"yes"| C1["C1 · Relation between<br/>clock drifts"]:::core
    C1 --> C2["C2 · Existing data<br/>atomic clocks, Moon,<br/>pulsars"]:::meas
    C2 --> K2{"K2 · Does gravity add<br/>a stronger limit?"}:::gate
    K2 --> D1["D1 · Table of limits<br/>and change of O6"]:::prep
    X --> D1
    D1 --> R{"Which roadmap 4?"}:::gate

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef prep fill:#f5f5f5,stroke:#777,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef meas fill:#fde3c8,stroke:#b8651b,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

## Rules

- The literature box ends before any derivation starts.
- A3 is reviewed before the B boxes start, so that no gate is decided in advance.
- Numbers come only from opened sources. Existing measurements only.
- Hard boxes and gates have two reviews.

## Expected ending

This is a guess before the work. In STO masses come from two origins: the Higgs value v and the scale of the strong force, Λ_QCD (not the cosmological constant). The Planck mass adds a third scale. Three clocks then give two independent ratios, so one relation between three drifts may follow. Atomic clocks probably limit one ratio far better than orbits limit the other.
