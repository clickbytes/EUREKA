# R423 · O2 narrowed to whole isolated bodies

E-378 · conditional · [plan](PLAN.md) · [edits](edits.json) · [check](check.py). Not blind. Reviewed once ([review](review.md)); corrected; the corrected text was not read again. STO tree read locally without its data directory.

**Verdict.** A narrowed O2 can be written that no tested case contradicts and that is not true of everything. It is essentially the known finite-time form of E6, so it adds no physics. It says much less than the old O2.

## F01 · Where STO uses "T = 0 means no duration"

"Survives" assumes that counting swings counts as duration. If duration is defined as accumulated trace, every line is true by definition.

| Statement | Places | After R421 |
|---|---|---|
| A massless particle adds nothing to the trace and has no proper time | P3, L5, theory-space | survives |
| "Where T = 0 there is no duration", "matter with T = 0 carries no duration" | theory O2; correspondence (three rows); README | conditional counterexample |
| "Light has T = 0 and carries no duration" | summary; correspondence; proofs docstrings | survives only for a massless particle |
| "A vacuum hole has zero trace, so O2 supplies no tick" | theory E5 | argument is about a place; replaced |
| "What keeps time" or "a clock reads" the trace integral of a self-gravitating body | theory E10 and summary text; correspondence; summary; README; proofs | not touched by R421, but outside the narrowed O2 |
| Redshift as "O2 on the largest scale" | theory E11 | same: the universe is not an isolated body |
| Lambda as "how much all matter has ticked" | bridges, closure, selfconsistency, theory-space O5 | rests on P1 and P2, not on the narrowed O2 |

## F02 · New O2

> Time is broken scale: for an isolated body of bounded size, the scale breaking accumulated by the whole body, ∫(−T) d⁴x / Mc², is the proper time of its centre of energy, up to a bounded term at the two ends of the history. A place where T = 0 adds nothing to this sum, but that alone does not rule out counting there.

Scope: flat spacetime, conserved symmetric stress, M > 0, nothing entering at infinity, and a body that is static or periodic, or of bounded size with non-negative energy density and causal energy flow. The exact identity is ∫(−T) d⁴x = Mc² Δτ + G(start) − G(end), with G = ∫(x − X)·g d³x and g the momentum density. A first short version left out "bounded" and was rejected in review: without it the end term can absorb any mismatch.

Here "size" is the energy-weighted rms radius R. The endpoint term is then at most (R₁ + R₂)/c in time (STO `moving-calorimeter.md`). `edits.json` holds the first 25 replacements; the later ones are in [round2.py](../R427/round2.py). Python edits touch docstrings only.

## F03 · Cases

| Case | Under the new O2 |
|---|---|
| P1, P2 free particles | holds with G = 0 for one free particle. An accelerated particle or a part of a gas is not the whole body; P1 and P2 stay as their own theorems |
| P3, one massless particle or one light pulse | M = 0, not covered |
| E6, static bound system | holds, G = 0 |
| E6c, periodic box of light | not covered: no surface at infinity |
| Photon box with walls | holds; the walls carry the whole trace |
| Two crossing pulses | not covered: the size grows without bound (trace 0 = Mc²Δτ − ΔG, with G = Et) |
| E10, star; black hole | not covered: self-gravity |
| R421 device | holds; the membrane carries the trace, and O2 is silent about the oscillator inside |

It is not empty: without the boundedness condition the equality of trace and proper time fails (crossing pulses), and with self-gravity it fails (E10). A bounded isolated body with M > 0 and zero trace everywhere would contradict it; R421 F02 shows none exists under its premises.

## F04 · What is no longer said

- Nothing about regions, parts or open systems. A real clock in a laboratory is such a part.
- Nothing about self-gravitating bodies, or the universe. So O2 no longer supports E11's remark or the reading of Lambda as total ticking. Those keep only the point-matter results P1 and P2.
- The dependency O2 → O5 in theory-space is replaced by P1, P2. O6 compares local clocks and uses mass ratios (S1 to S4); I found no step there that needs the old place clause, but I did not audit its proofs.
- The status line no longer says the early universe "has the quantum clock"; A3 itself is unchanged.

**Limits.** The general identity is a hand argument taken from the STO note; `check.py` tests it on examples only, for bodies at rest, and its crossing-pulse part is close to a tautology. A body with net charge has infinite R; the static case then follows from E6 directly. STO's proofs and analysis scripts were not run. History files (plan, review, FINDINGS) were left. No literature search beyond what STO cites; no novelty claimed.

**Weakest step.** The equality is only informative over times much longer than R/c, and only for an ideal isolated body. Whether this still deserves the name "objective duration" is a choice for the author, not a result.
