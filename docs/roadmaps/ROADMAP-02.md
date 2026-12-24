# Roadmap 2 · Does any universe satisfy the closure?

2026-12-24 · State: **finished: possible, not testable today** · [All roadmaps](README.md) · [Why this one](DECISIONS.md)

## How it ended

Added on 2026-12-24 after the run. The rest of this page is the original plan.

```mermaid
flowchart LR
    A["A · claim, literature,<br/>failure conditions ✓"]:::done --> K0{"K0<br/>within limits"}:::gate
    K0 --> B["B · simplest field fails,<br/>one built history works ✓"]:::done
    B --> K1{"K1<br/>yes, by construction"}:::gate
    K1 --> C["C · price, black holes,<br/>limits on size and life ✓"]:::done
    C --> K2{"K2<br/>nothing measurable today<br/>but the curvature sign"}:::gate
    K2 --> D["D2 · said plainly ✓"]:::done
    D --> E1["E1 · paper P185 ✓"]:::done
    E1 --> E2["E2 · outside cosmologist<br/>waits for the author"]:::author
    classDef done fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
```

B4 was not needed. [Session 48](../../FINDINGS/session-48.md) has the results, [T02](../STO-T02-CLOSURE.md) the note to the author of STO, [P185](../../papers/P185/paper.pdf) the paper.

## Question

**Is there a history of the universe that satisfies the global closure of STO and also looks like ours today?**

The closure (O5, global form) says that the vacuum curvature is fixed by the average of matter over the whole history: Λ = κ⟨T⟩/4. STO has not adopted it. The other choice is the local form, which leaves Λ free. If no history fits, the global form is lost and the choice is made.

## What is known

| Result | Source |
|---|---|
| The average curvature of space must be positive, under stated end conditions | [R324](../../experiments/R324/NOTES.md) |
| If closed curvature today is at most 0.001, a homogeneous universe needs at least about 2900 billion more years | [R325](../../experiments/R325/NOTES.md) |
| A linear fading potential does not fit, under two unproved assumptions | [R326](../../experiments/R326/NOTES.md) |
| Without a cut at the final collapse the average diverges | [R326](../../experiments/R326/NOTES.md), STO H9 to H12 |
| A self-consistent history exists for a simple field, but it was not matched to today's universe | STO H10 |

## Flow chart

```mermaid
flowchart TD
    S(["START<br/>O5, global form"]):::start
    S --> A1["A1 · Copy the claim<br/>word for word from STO"]:::prep
    S --> A2["A2 · Search the literature<br/>has someone built such a history?"]:::prep
    A1 --> A3["A3 · Fix in advance<br/>today's numbers, allowed matter,<br/>what counts as failure"]:::prep
    A2 --> A3

    A3 --> B1["B1 · The end of time<br/>does the average have a meaning<br/>at the final collapse?"]:::hard
    B1 --> K0{"K0<br/>Does the answer depend<br/>on an arbitrary cut?"}:::gate
    K0 -->|"yes, completely"| X["STOP<br/>global form has no definite meaning"]:::stop
    K0 -->|"no, or within limits"| B2["B2 · Finish the simplest field<br/>prove or refute the two<br/>assumptions of R326"]:::hard
    K0 -->|"no, or within limits"| B3["B3 · Work backwards<br/>choose a history that fits,<br/>then find the field it needs"]:::core
    B2 --> K1{"K1<br/>Does at least one<br/>history fit today?"}:::gate
    B3 --> K1

    K1 -->|"proved: none in the class"| X2["STOP<br/>advise the local form"]:::stop
    K1 -->|"yes"| C1["C1 · The price<br/>how many numbers must be<br/>tuned, and how finely?"]:::core
    K1 -->|"open"| B4["B4 · One more try<br/>a limit valid for all fields"]:::hard
    B4 --> K1

    C1 --> C2["C2 · The lumpy universe<br/>black holes, uneven expansion"]:::core
    C1 --> C3["C3 · What it forces on us now<br/>dark energy and curvature<br/>that telescopes can see"]:::meas
    C2 --> K2{"K2<br/>Is anything measurable<br/>in our time?"}:::gate
    C3 --> K2

    K2 -->|"yes"| D1["D1 · Freeze the number,<br/>then compare with data"]:::meas
    K2 -->|"no"| D2["D2 · Say so plainly:<br/>allowed, but not testable"]:::prep
    D1 --> E1["E1 · Short paper"]:::author
    D2 --> E1
    X --> E1
    X2 --> E1
    E1 --> E2["E2 · A cosmologist<br/>from outside reads it"]:::author
    E2 --> R{"Which roadmap 3?"}:::gate
    R --> R1(["3A · Test the number"]):::start
    R --> R2(["3B · Local form<br/>and the law for v/Λ"]):::start
    R --> R3(["3C · Three clocks"]):::start

    classDef start fill:#d5e8d4,stroke:#4d7c4a,color:#111
    classDef prep fill:#f5f5f5,stroke:#777,color:#111
    classDef hard fill:#f8cecc,stroke:#a33,color:#111
    classDef core fill:#ffe08a,stroke:#a67c00,color:#111
    classDef meas fill:#fde3c8,stroke:#b8651b,color:#111
    classDef gate fill:#fff,stroke:#333,color:#111
    classDef author fill:#cfe2ff,stroke:#2f5fa8,color:#111
    classDef stop fill:#bbb,stroke:#555,color:#111
```

Red: attempts to break the closure. Yellow: the core. Orange: measurements. Blue: needs a person outside the project. Diamonds: gates.

## Boxes

| Box | Done when | Stop when |
|---|---|---|
| **A1 to A3** | the claim, the class of matter, today's numbers and the failure conditions are committed | – |
| **B1** End of time | it is shown what part of the answer depends on the cut and what part does not | everything depends on it |
| **B2** Simplest field | both assumptions of R326 are proved, or a history that breaks them is shown | the equations give no exact statement; then the gap is named |
| **B3** Backwards | one history is given with its field, or a proof that none exists in the class | the field needed breaks the class fixed in A3 |
| **B4** All fields | one inequality for the whole class | tried once |
| **C1** Price | the tuned numbers are counted and their precision is given | – |
| **C2** Lumpy universe | the inequality of R324 is applied with black holes, or the missing step is named | – |
| **C3** Now | limits on curvature and dark energy today that follow from the closure | nothing follows; that is an answer |
| **D, E** | paper and outside reader | – |

## Order of work

| Round | Boxes | In parallel |
|---|---|---|
| 1 | A1, A2, then A3 | A1, A2 |
| 2 | B1, gate K0 | – |
| 3 | B2, B3, gate K1, if needed B4 | B2, B3 |
| 4 | C1, then C2 and C3, gate K2 | C2, C3 |
| 5 | D1 or D2, then E1, E2 | – |

## Rules

- The class of allowed matter is fixed in A3 and is not widened later.
- Every hard box and every gate has two separate reviews. Roadmap 1 fell short of this.
- Analytical work. A quadrature or the solution of an ordinary equation is a control, not evidence.
- A stop is a result. It still leads to the paper box, because a proof that no history fits is worth writing down.
- STO stays read-only. Each gate produces a transfer note.

## Expected ending

This is a guess before the work. B3 will probably find some history, because a field can be shaped to fit almost any expansion. The real question will then be the price in C1. If a very fine shelf in the potential is needed, the closure explains less than it assumes.
