# R423 review (independent)

Identity rederived (c = 1): momentum conservation gives G' = ∫ΣT^ii − V·P, so ∫(−T)d³x = E − V·P − G' = M/γ − G'.
Integrated, this is MΔτ + G(start) − G(end). Correct. With ρ ≥ 0 and causal flux, |G| ≤ E R (MR in the rest frame).

**Verdict: the identity is right; the short O2 sentence is not. It dropped "bounded".**

## Cases against the short sentence

| Case | Result |
|---|---|
| Static, periodic, bounded non-periodic | true (static: end term zero) |
| Two crossing pulses (M > 0) | trace 0, duration Δτ; the "end term" is all of MΔτ and grows without limit. The sentence is empty here |
| Free particles flying apart | ∫(−T) = Σmτ, less than MΔτ, deficit grows linearly. Same failure |
| Moving body | true: Δτ = Δt/γ, V = P/M; a change of slicing goes into the bounded end term |
| Self-gravity, radiating body | excluded in Standing (radiation: unbounded size) |

## Findings, ranked

1. **MUST** (theory.md, O2 sentence; edits.json[0]). Without boundedness any mismatch counts as an "end term".
   "Duration carried by ... is" also hides the content: agreement with the centre-of-energy time. Replace with:
   "Time is broken scale: for an isolated body of bounded size, the scale breaking accumulated by the whole body, ∫(−T) d⁴x / Mc², is the proper time of its centre of energy, up to a bounded term at the two ends of the history. A place where T = 0 adds nothing to this sum, but that alone does not rule out counting there."
2. **MUST** (theory.md, O2 Standing). "size bounded" alone does not bound G. Write:
   "static or periodic, or of bounded size with non-negative energy density and causal energy flux".
3. **MUST** (theory.md, O5 row, not edited). "with O2 it becomes C3" contradicts the theory-space edit.
   Write "with P1 and P2 it becomes C3".
4. **MUST** (theory.md, open item "O2 for quantum fields..."). "P1 to P3 prove it for classical point matter in any motion"
   is false for the new O2 (flying-apart gas). Write: "O2 is proved for classical isolated bodies of bounded size (finite-time E6); P1 to P3 give the particle-by-particle statement; E6b for ... and E6d for ...".
5. **MUST** (bridges.md (e), not edited). "O2 ('duration is accumulated scale breaking') is the statement that would link them, and it is unproved beyond dust."
   Write: "A statement that duration in general is accumulated scale breaking would link them; O2 is narrower (whole isolated bodies) and does not."
6. **MUST** (proofs/duration.py docstring). P3 still says "light carries no duration".
   Write "a massless particle adds nothing to the trace". Title line: drop "(postulate O2)" or say "particle by particle (see postulate O2)".
7. **MUST** (NOTES.md). F02 quotes the long sentence; F03 "no equality is claimed" for pulses does not hold for the short one. Quote the final text.
8. **SHOULD** (theory-space.md, O2 row). "whole isolated classical bodies" -> "isolated classical bodies of bounded size".
9. **SHOULD** (tools/figures.py, then regenerate hypothesis-map). The edge ("O2","O5") now contradicts theory-space: remove it.
   Label "(P1 to P3)" -> "(finite-time E6)". The O2 "proved" colour rests on a note outside the proof register.
10. **SHOULD** (theory-space.md, O6 row). O2 no longer covers laboratory clocks (parts). "O2, O3" -> "E6, O3".
11. **SHOULD** (summary.md). "whose size stays bounded" -> add "(with non-negative energy and causal energy flow)".
12. **SHOULD** leftovers of the old reading:
    theory.md intro "Proper time is accumulated scale breaking" -> "A particle's proper time is ...";
    theory.md L5 and theory_space.py "light carries no time" -> "a massless particle has no proper time";
    theory.md "With v = 0 the classical clock stops" -> "the classical particle trace vanishes";
    correspondence.md bound clocks "By P1 the clock's accumulated scale breaking is Mτ" -> "By E6 ...";
    CONTRIBUTORS.md row 12 quotes the old O2.
13. **SHOULD** (check.py). Part 1 tests only a body at rest (V·P never enters); part 2 is nearly tautological. NOTES should say so.

## Consequences checked

E5, E8-E11, G1-G3 rows, README: no new contradiction found (C3 rests on P1; its O5-row wording is finding 3).
"Carried by" for the rate N (README, E9) is a different statement and is unaffected.
Not checked: proofs were not run, figures were read from their source only, history and archive files skipped.
