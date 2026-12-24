# R327 · Independent review

2026-12-24. I derived (a) to (c) before opening NOTES.md. I had read PLAN.md and the roadmap, which state expectations, so this was not fully blind.

## Own derivations

**(a)** g and u⁻²g, both Ricci flat, four dimensions, Λ = 0. The trace-free Ricci rule gives ∇a∇b u = λ g_ab. Integrability and contraction give ∂λ = 0 and R_abcd ∇^d u = 0. The trace condition gives (∂u)² = 2λu. If du is not zero and not null, the Riemann tensor lives on a three-space. Three-dimensional Ricci flat means flat. If du is null, then λ = 0 and du is a parallel null vector (pp-wave). **So the factor must be constant unless the space is flat or a pp-wave.** The exception list is complete, which is stronger than the notes say.

**(b)** Flat space, conserved total T, fall-off: d²/dt² ∫x²ρ = 2∫ΣT_ii. Traceless means ΣT_ii = ρ, so I″ = 2E. With ρ ≥ 0 and E > 0 the system cannot stay bounded. It also follows that I(t) = I_min + E (t - t0)² in the zero-momentum frame. **This spreading is itself an exact count of time** (finding 1).

**(c)** The three do not pick the same systems. Two opposite light pulses have invariant mass and stress but T = 0. A vacuum black hole has mass M but T_mn = 0. Vacuum energy has T ≠ 0 and no rest mass. For an isolated stationary system ∫(-T) = M, so trace and rest energy agree as integrals, not point by point.

## Findings

### 1. ERROR · W1: "There is no clock made of light alone"

The proof shows there is no bounded, stationary or periodic system. F01's clock needs none of these. It needs a worldline and a count N linear in τ. Take any finite source-free Maxwell field with nonzero invariant mass, in given flat space. Set L² = I_min/E and N = √(I/I_min - 1). After t0, N = (t - t0)/L exactly. The worldline is the centre of energy, T = 0 everywhere, and the unit L comes from initial data. An outgoing light shell shows the same: radius divided by thickness.

So reading M ("fails if one matter-free system counts proper time within a stated error, by its own dynamics") and row B3 Failed ("a finite system with zero trace everywhere is a clock") **appear already met**, before B3 starts. W1's own formula does it.

Limits: the flat metric must be given. Under g → Ω²g the count is unchanged and τ is not (W0). Reading N needs a description of the whole field, not a local reader.

Replacement title and text: "W1 · No bounded or periodic clock of light alone. [same premises] ... It cannot be stationary or periodic. It is not excluded as a monotone clock: √(I/I_min - 1) grows linearly with time in the zero-momentum frame."

The summary's "cannot stay together as a clock" should become "cannot stay together". F04 must decide, openly and before B3, whether a spreading system counts. If a clock must be bounded or periodic, add that to F01 and say that it was added after this finding and why.

### 2. ERROR · F04: the conditions are largely met already

- **D** fails if one matter-free solution fixes ratios. F02 (W3b, W4) already claims Schwarzschild does.
- **M** meets its failure condition by finding 1, and probably by a ringing vacuum hole within a stated error (standard result, source not opened).
- **U** fails if a matter-free system can serve as reference. F02 U says one hole's M can. F02 then leaves U "open" because of collapse history, while F04 forbids calling a hole matter after the fact. These conflict.
- So gate **Yes** and the B1 column "Survives: D, M and U all hold" cannot occur. The notes admit only that B1 is not blind.

Replacement text under F04: "These conditions were written after F02 and after its evidence. D is already decided (conditionally on P-met) and is not tested again. Gate Yes is not reachable for D. Boxes B1 to B4 test M and U only." Then state for U whether collapse history counts, now.

### 3. GAP · F04: not all rows are decidable

- **B4 survives / narrowed.** "The trace gives a duration" has no rule. ∫(-T) must be divided by a mass or scale, and none is named. **Failed** ("duration has a fact while the trace vanishes") is automatic under P-met whenever T = 0, since FRW has τ. A3 says T is not zero above the electroweak scale, so the premise of that row may be empty. Suggested: "Survives: a named material process gives a count linear in cosmic τ through the period. Failed: cosmic τ is fixed by the equations in a period with no such process."
- **B3 survives** ("count equals the trace integral, walls included") is E6, already in STO. It is nearly passed in advance. It should also say what the light in the box counts.
- **B2 narrowed** ("ratios fixed only for some waves"). By (a) this is already known: pp-waves are not fixed, other non-flat vacuum solutions are. Also "no fact about duration" contradicts P-met.
- **Gate Narrowed / No.** A theorem such as W1 (bounded form) is a sentence no box contradicts, but nothing can refute a theorem under its premises. Say whether "could refute it" means an observation, a model or a failed premise. Without that, the choice between Narrowed and No is a judgement.

### 4. GAP · Conclusion about reading D

The mathematics of W3b is right. The refutation of D is **conditional, and partly by premise**.

- P-met alone already gives every vacuum metric a τ. That half of W4 assumes what D denies. A defender of D says the vacuum metric's τ is not duration until something counts it. No argument here or observation removes that.
- The non-trivial part is different: order plus Λ = 0 vacuum equations fix the metric up to one constant, except flat space and pp-waves. This uses dynamics, not order alone.
- A second premise is unnamed: **which metric**. With a dilaton, the same theory can be written Weyl invariantly. The vacuum then fixes φ²g, not g. That this combination is duration is tested only by material clocks.

Replacement for W4 verdict: "Under P-met (duration is proper time of the metric in which Newton's constant is constant), D is false for vacuum solutions of general relativity. P-met is a premise about meaning, not a tested fact for empty space." The summary sentence "does not hold among the solutions of general relativity" should add "if duration means the metric's proper time".

### 5. OK with small fixes · Definition of matter

M-trace is stated openly, follows O1 and O2, and lists its cost. It is not tuned to make the claim win: light in a box and glueballs count differently under it, and both cases are shown. Setting the vacuum term apart makes the claim easier to lose (de Sitter is then matter-free). Two notes:

- The choice is partly forced by the claim (M-stress would empty it). The notes say so.
- Add a table row: "vacuum black hole: M-rest no, M-trace no, M-stress no, mass M". It is the sharpest case where mass and trace differ.

### 6. WORDING

- W3b: "every component R_abab is nonzero" add "and all other components vanish in that frame".
- W3b exception: "For a plane-fronted wave ... Flat space is another exception." Add "For Λ = 0 these are the only exceptions."
- check.py item 5 comment "a timelike-type factor": the factor 1/X is spacelike. Replace with "a spacelike-gradient factor". The script does not test W1, the integrability step or Schwarzschild.

## Literature (five links checked)

| Link | How | Result |
|---|---|---|
| arXiv 2102.02701 (Tod) | PDF text, searched | supports: "can be no clocks, and proper time disappears" |
| arXiv 2112.14063 (Linnemann, Read) | PDF text, searched | supports: Lorentzian metric in simply connected domains iff no second clock effect |
| arXiv 0805.1947 (Rugh, Zinkernagel) | abstract, condensed by fetch tool | supports |
| arXiv 1012.1194 (Wolf and others) | abstract, condensed | supports |
| arXiv 2311.09249 (Matsas and others) | abstract, condensed | supports "one unit"; "caesium" not checked |

The other rows were not checked.

## Verdicts

| Target | Verdict |
|---|---|
| F01 words | accept with fixes; the clock definition must face finding 1 |
| F02 claims | S0, W0, W2a-b, W3a accept; W1 title false as worded; W3b accept; W4 and D only conditional |
| F03 earlier authors | accept for the rows checked |
| F04 failure conditions | **not accepted as written**: partly already met, partly not decidable |
| F05 rivals | accept as a short list; links not checked here |

Weakest step: P-met for the D conclusion; the undefined requirement on a clock for M.

Not checked: STO proofs P1 to P3 and E6 to E10, the Schwarzschild ringing claim, the A3 plasma premise beyond check.py. `check.py` runs and ends with PASS R327.
