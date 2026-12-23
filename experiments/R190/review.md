# R190 · Independent review and corrections

[Protocol](PLAN.md) · [Sources](sources.md) · [Run record](RUN-001.md)

An independent reviewer first reconstructed the criteria from the plan, then checked the drafts. Separate workers audited the sources and prepared algebra controls. The coordinator wrote the synthesis. All examples were visible. Review concerns the mathematical implications of assumed laws only.

## F01 · Endpoint ratios

The reviewer independently checked the dimensions, response slopes, temperature standard change and α = 1 example. The first HTML wording said that equal exponents hide every temperature change. This is too broad. Equal nonzero exponents can change both rates by the same factor. Only the ratio loses that sensitivity. The correction restricts the claim to the ratio.

## Build order · first control replay

The [first replay](early-check.txt) passed the new exact controls, then B02 stopped with a missing registry. I had created the draft P099 directory under papers before its registry was ready. The loader expects every paper there to be complete. I moved the draft to the staging directory and kept the loader unchanged. The [staged replay](controls-replay.txt) passed B02 and the analytical checks through R190. Recheck B02 again with the complete paper and regenerated board before publication.

## F02 · Integrated cycles

The independent phase audit and hand reviewer recovered the B-weighted mean. The polynomial pulse separates a mean of ratios from a ratio of counts by 1/210. A separate starting-phase control distinguishes one complete revolution of each oscillator from two crossings versus one. Fractional counts require unwrapped phase increments.

## F03 · Smooth profiles

The algebra worker derived the [smooth pair](smooth.md) independently of the count-ratio derivation. The hand reviewer confirmed both signs of the derivative, zero-amplitude joins and arbitrary endpoints. For the laboratory example the source audit checked Δt = 5T/2 on a path with γ = 2+s. A varying lapse must remain inside the integral. The incorrect 23/15 uses lab time with a proper rate. The corrected value is 3/2.

The source audit also checked the paper's first three sections. F01 compares A02 and A03 as alternatives. Both appear as inputs to the comparison. The registry now says this explicitly and F02 and F03 use only A01, A02 and A04. Each calibrated ratio has its own instantaneous limit.

## F04 · Sharp range

The coordinator used a continuity argument and the algebra worker independently solved for the lower wait. The reviewer verified the inverse, ε bound, both derivative signs, units, endpoint restrictions and the smooth monotone family. An early monotone paragraph omitted a ≠ 0 on the open interval claim. The text now excludes a = 0 there. That branch gives the singleton {1} even for distinct endpoints. The reviewer's negative-exponent witness hits 2/3 with waits T/3 and 5T/12. Its exact replay is in check.py.

## F05 · Distinguishing a constant

Before the synthesis the reviewer derived the weighted curvature test from the plan and checked the pulse. The algebra worker separately permuted the three readings. The coordinator used a symmetric divided difference to remove the dependence of the sign convention on the reference. The reviewer confirmed that a change in temperature standard cancels. Coincident exponents make the expression undefined. Taking a formal limit there would require a derivative that duplicate readings do not supply.

The first equal-endpoint example proposed for (2,1,1) was [5+2 cos(2πs)+4 sin(2πs)]/7 on [1/2,3/2]. Its minimum (5−2√5)/7 is below 1/2. Reject it for this band. The worker replaced the profile by [13+cos(2πs)+5 sin(2πs)]/14. Its extrema are (13±√26)/14, both inside the band. The exact check and independent reviewer verified M(1) = M(2) = 13/14. This example preserves the ratios but changes the counts.

The reviewer checked the sign and equality branches, the ratio-only versus endpoint tests, the incompatible pair with product 8/9 and the arbitrary-law controls. The source worker independently checked the variance identity and the time reversal ambiguity. The slider parameter is supplied by the reader. Nothing in the two measured ratios by themselves establishes a sine wave or its peak.

## Manuscript and offline chapter review

All three workers compared the staged chapter or paper with the run record. The independent reviewer signed off F01–F05 and the alternate log-moment proof. The source audit confirmed that no later formula inherits the common receiver assumption. The registry now scopes edge rigidity to a ≠ 0 and the diagram includes the direct F02 to F05 dependence. The monotone exception is explicit.

Early HTML mentioned two clocks before defining the third count, and an example swapped A and C without actually changing the reference. The text now names all three clocks and includes the A and B exchange. The first graph verdict said a constant gives Y = 1 without stating the observation X = 1. In general a constant x = z gives Y = z for the quadratic demonstration. The corrected verdict first uses X = 1 to fix z = 1. The print view now includes both the amplitude and response instead of hiding those settings.

## Integrating P099

The [PDF build](render.txt) used Tectonic and Poppler with the existing EUREKA paper style. All seven rendered pages were inspected. The first [registry check](registry-failure.txt) failed because R190 was still registered as a study without a paper. Register it in the paper check map and analytical set instead. The [next replay](stale-atlas.txt) found a real ordering problem. With a changed registry B05 validates the graph before the old write step could update it. Move the explicit write after registry and check coverage validation, before B05. Keep the final consistency check and all B05 assertions. The [regeneration](regenerate.txt) passed and added only the thirteen P099 edges and its registry section. The ordinary analytical replay runs without writing.

[Post-regeneration replay](paper-check.txt) at df201e4 passed without a write flag. The command `.venv/bin/python tools/research.py graph P099/F05` returns the three premises A01, A02 and A04 through the calibrated-count and attainable-range branches. The F01 alternative A03 does not enter F05.
