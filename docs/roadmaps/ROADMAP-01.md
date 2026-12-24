# Roadmap 1 · Order and duration

2026-12-24 · State: **finished, stopped at K1** · [All roadmaps](README.md)

## How it ended

Added on 2026-12-24 after the run. The rest of this page is the original plan.

```mermaid
flowchart LR
    A["A · words, earlier authors,<br/>failure conditions ✓"]:::done --> B["B · four hard cases ✓"]:::done
    B --> K1{"K1<br/>strong claim fails"}:::gate
    K1 --> N["one narrower claim ✓"]:::done
    N --> T{"retest:<br/>fails as written"}:::gate
    T --> X["STOP"]:::stop
    X --> R["Author chooses roadmap 2"]:::author
    C["C to G<br/>not started"]:::skip
    classDef done fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef skip fill:#f5f5f5,stroke:#999,color:#777,stroke-dasharray:4 3
```

If duration means proper time where Newton's constant is constant, empty space around a black hole has durations without matter. The narrower claim compared clocks of matter with clocks of gravity. As frozen, it broke on constant masses with a changing α. One reviewer says it only lacked a premise. [Session 47](../../FINDINGS/session-47.md) has the results, [T01](../STO-T01-DURATION.md) the note to the author of STO.

## Question

**Is duration carried by matter, and order by space and light?**

*Order* says which event can influence which. *Duration* says how much time passed. STO claims the split in O1 and O2. For classical point matter it proves that mass times proper time, summed over particles, equals the integral of minus the trace of the stress tensor. Beyond that case the claim is open.

The aim is to test the claim. The hardest cases come first. A failure is a result: it narrows the claim or ends the roadmap.

## Flow chart

```mermaid
flowchart TD
    S(["START<br/>claim O1 and O2 of STO"]):::start

    S --> A1["A1 · Fix the words<br/>order, duration, clock, matter"]:::prep
    S --> A2["A2 · Search the literature<br/>who said this before?"]:::prep
    A1 --> A3["A3 · Write down in advance<br/>what would count as failure"]:::prep
    A2 --> A3

    A3 --> B1["B1 · Black hole<br/>a period without matter"]:::hard
    A3 --> B2["B2 · Gravitational wave<br/>a frequency in empty space"]:::hard
    A3 --> B3["B3 · Light in a box<br/>who is the clock:<br/>light or walls?"]:::hard
    A3 --> B4["B4 · Early universe<br/>no rest masses yet"]:::hard

    B1 --> K1{"K1<br/>Does the claim survive?"}:::gate
    B2 --> K1
    B3 --> K1
    B4 --> K1

    K1 -->|"no"| X1["STOP<br/>record the counterexample"]:::stop
    K1 -->|"only when narrowed"| N1["Rewrite the claim<br/>and test it once more"]:::prep
    N1 -->|"second and last try"| K1
    K1 -->|"yes"| C1["C1 · What order alone fixes<br/>and what it leaves open"]:::core

    C1 --> C2["C2 · What one clock adds<br/>is one kind of matter enough?"]:::core
    C1 --> C3["C3 · Rivals<br/>can duration come<br/>without matter?"]:::core
    C2 --> C4["C4 · Quantum matter<br/>does the point-particle proof extend?"]:::core
    C3 --> K2{"K2<br/>Is matter needed,<br/>or only sufficient?"}:::gate
    C4 --> K2

    K2 -->|"only sufficient"| N2["Weaker claim:<br/>matter is one possible carrier"]:::prep
    K2 -->|"needed"| D0["D · Sweep the 45 cards<br/>four questions for each law"]:::sweep
    N2 --> D0

    D0 --> D1["D1 · Mechanics, gravity,<br/>electromagnetism"]:::sweep
    D0 --> D2["D2 · Heat, quantum,<br/>nuclei"]:::sweep
    D0 --> D3["D3 · Stars, cosmos,<br/>solids"]:::sweep
    D1 --> K3{"K3<br/>Which laws do not fit?"}:::gate
    D2 --> K3
    D3 --> K3

    K3 -->|"some do not"| N3["Each misfit is studied<br/>as a possible counterexample"]:::hard
    K3 -->|"all fit"| E1["E1 · Look for a difference<br/>from ordinary physics"]:::meas
    N3 -->|"claim broken"| X1
    N3 -->|"explained"| E1

    E1 --> E2["E2 · Existing measurements<br/>clocks, muons, unstable nuclei,<br/>ringing black holes"]:::meas
    E2 --> K4{"K4<br/>Is there a number<br/>only this view gives?"}:::gate

    K4 -->|"yes"| F1["F1 · Freeze the number<br/>before any comparison"]:::meas
    K4 -->|"no"| F2["F2 · State it plainly:<br/>a reading of known physics"]:::prep
    F1 --> G1["G1 · Short paper<br/>claim, proof, failures"]:::author
    F2 --> G1
    G1 --> G2["G2 · Outside physicist<br/>reads it"]:::author

    G2 --> R{"Which roadmap 2?"}:::gate
    X1 --> R
    R -->|"a number exists"| R1(["2A · Test it"]):::start
    R -->|"quantum case open"| R2(["2B · Time in<br/>quantum matter"]):::start
    R -->|"order is richer"| R3(["2C · Space<br/>from order"]):::start
    R -->|"claim broken"| R4(["2D · New claim, or back<br/>to v/Λ and the closure"]):::start

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef prep fill:#f5f5f5,stroke:#777,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef sweep fill:#e1d5e7,stroke:#7a5a91,color:#111
    classDef meas fill:#fde3c8,stroke:#b8651b,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

Green: start and next roadmaps. Red: attempts to break the claim. Yellow: the core. Purple: the sweep. Orange: measurements. Blue: needs a person outside the project. Diamonds: gates.

## Stages

| Stage | Work | Done when |
|---|---|---|
| **A** Preparation | fix the words, find earlier authors, write the failure conditions | the conditions are committed before stage B starts |
| **B** Hard cases | four attempts to break the claim | each case has a proof, a counterexample or a named gap, and two reviews |
| **C** Core | what order gives, what a clock adds, rivals, quantum matter | K2 is answered with a model for each premise |
| **D** Sweep | the four questions below for all 45 cards | every card has a reviewed answer and the README panel shows it |
| **E** Measurements | compare with published data | every row has an opened source |
| **F, G** Result | one short paper, then an outside reader | the reader's objections are recorded and answered |

## The four questions of the sweep

1. Does the law need only order, or also duration?
2. If duration, which matter is the clock?
3. Does the law still make sense without that matter?
4. What would have to happen for this description to fail?

## What each hard case could show

These are expectations before the work, not results.

| Case | The problem | A way out to test |
|---|---|---|
| **B1** Black hole | an empty solution has a time scale set by its mass | empty general relativity without Λ has no preferred size, so one hole can only be compared with another; a unit may still need matter |
| **B2** Gravitational wave | a frequency exists in empty space | the frequency depends on the observer, and an observer is a material clock |
| **B3** Light in a box | light alone has no proper time, but the full box has extra mass | the walls carry stress; count light and walls together |
| **B4** Early universe | rest masses vanish, yet the universe expands | STO already says the trace does not vanish there; ask whether that is a duration or only a number |

If B1 or B2 has no way out, the sentence "duration is carried by matter" is false as it stands.

## Known rivals for C3

To be opened in A2; named here from memory.

- Causal sets: duration comes from counting events, without matter.
- A fixed space-time volume element: duration comes from volume.
- Constructions of geometry from light rays and freely falling bodies.
- Cosmologies in which a universe without mass forgets its size.

## Order of work

| Round | Boxes | Can run in parallel |
|---|---|---|
| 1 | A1, A2, then A3 | A1 and A2 |
| 2 | B1 to B4, K1 | all four |
| 3 | C1, then C2 and C3, then C4, K2 | C2 and C3 |
| 4 | D1 to D3, K3 | all three |
| 5 | E1, E2, K4 | no |
| 6 | F, G and the choice of roadmap 2 | no |

## Rules

- Every box starts with a frozen plan and ends with a separate review. A conclusion about STO needs two.
- A gate is answered from the failure conditions of A3, not from the wish to continue.
- The claim may be narrowed once at K1. A second failure stops the roadmap.
- STO stays read-only. Results reach its author through a transfer note.
- Work on v/Λ and the global closure waits. Their open points stay in the [work graph](../WORK-GRAPH.md).
