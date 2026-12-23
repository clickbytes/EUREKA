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
