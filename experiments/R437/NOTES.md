# R437: joint verdict on the leftover-potential lead

[Plan](PLAN.md), [check](check.py). 2026-12-25. Written by the coordinator from [R433](../R433/NOTES.md), [R434](../R434/NOTES.md), [R435](../R435/NOTES.md) and [R436](../R436/NOTES.md) and their reviews. Reviewed once as a whole ([R442](../R442/review.md)); six corrections applied on 2026-12-25 and listed at the end, not read again. No novelty claim. **Some sentences in the body are superseded: see the reader's note at the end.**

## Verdict

**The lead of [R432](../R432/review.md) is narrowed, not confirmed.** The mechanism works on paper. It does not give a drift near today's clock limit unless a starting value is finely tuned, and it rests on conditions about gravity that nobody has shown to hold.

| Question | Answer | From |
|---|---|---|
| Is the leftover potential right? | Yes. Sign, power and coefficient confirmed by two independent routes. | R433 |
| Does the field move as R432 said? | Yes, also with its own energy counted. Exactly, θ′ = H₀ √(3 Ω_DE (1 + w₀)). | R434 |
| How large can the drift be? | Without a turn of the field: at most about 2 to 4 × 10⁻¹⁸ per year (up to 10⁻¹⁷ on the second Oklo solution). With the amplitude of R432 (N·A equal to the dark energy) the field does not turn. A turn needs a larger ε² (N·A two to ten times the dark energy) and a starting phase Nθ inside a window 0.002 to 0.014 wide; then about 3 to 8 × 10⁻¹⁷ is possible. The largest case has w₀ near −0.75 and was not compared with data. | R434 and review |
| Why so small? | The Oklo reactor limits the change of v/Λ_QCD over 1.8 billion years. R426 and R432 left it out. | R434, [R317](../R317/NOTES.md) |
| Is the equality of the copies a tuning? | No, if Z_N is exact. Then it is exact, and a hot copy is a state, not a parameter. | R435 |
| What is the real weak point? | Gravity. The model's own coupling needs a coefficient of 10⁻³⁸ in Planck units, and a direct cos Nθ term must be below e^(−277). | R435 review |
| Is it in print? | This exact case was not found. A 2026 paper on dark QCD copies makes a related remark in a different setting (its field is first held by the dark matter density). | R436 |
| Do the limits we use hold? | The clock limit 1.04 × 10⁻¹⁶ per year was recomputed from the published numbers. The thorium coefficient is still not established. | R436 |

## What this means

1. **For a clock test.** Without a turn, and on the main Oklo solution, the drift is at least 25 times below the present clock limit (about 10 times on the second solution). Only a finely tuned turn brings it close (8 × 10⁻¹⁷ against 1.04 × 10⁻¹⁶). A thorium nuclear clock could reach it only if its sensitivity (about 10⁴, not established) is confirmed: for the case without a turn it would then need a fractional frequency drift of about 5 × 10⁻¹⁴ per year ([R440](../R440/NOTES.md) gives the times).
2. **For the dark energy hint.** The drift is at most 2.0 × 10⁻¹⁶ √(1 + w₀) per year, and the ten vacua reach only about 0.6 of that. Without a turn Oklo stops the drift at about 4 × 10⁻¹⁸, long before any value of 1 + w₀ that data could see. The cases with 1 + w₀ near 0.1, the size of the reported hint, break the Oklo limit unless tuned.
3. **What it would not explain.** The size of dark energy: the constant part and ε² are still chosen by hand. The model would only supply the slow motion.
4. **For STO.** Nothing changes in STO: the model is outside it. One point carries over to any steady drift of v/Λ_QCD: Oklo is stricter than clocks by a factor of about 45, with a nuclear model that covers the u and d quarks only. STO gives the Oklo limit in `docs/bridges.md` but not in its main table (corrected after [R444](../R444/NOTES.md); this line first said STO does not mention it).

## Conditions under which the lead stands

1. Z_N is exact, also for gravity.
2. The coupling ε² is small for a reason that gravity respects (e^(−S), S ≈ 87), and no separate cos Nθ term appears above e^(−277).
3. All lasting choices (vacuum, inflaton minimum) are the same in every copy; the other copies stay cold.
4. Either the drift is at most a few 10⁻¹⁸ per year, or ε² is larger and the starting phase is tuned as above, or the strange quark weakens the Oklo limit (unknown, either way; [R438](../R438/NOTES.md)).

## What would end it

A proof that gravity must generate the charge-1 term at a size above 10⁻³⁸. A nuclear calculation showing that the strange quark strengthens Oklo. A treatment in print that we missed.

## Not checked

The published papers were read in part only. No fit to dark energy data. No explicit model in which Z_N is a gauge symmetry. The origin of ε². Inflation with ten inflatons. The corrections made after the reviews were not read again.

## Corrections after the hostile reading (2026-12-25)

[R442](../R442/review.md) recomputed the numbers ([its check](../R442/check.py)); the arithmetic held. Six statements were corrected above: the tuned turn does not belong to the amplitude of R432 and its window is narrower than "0.01 rad"; "10⁻¹⁷ needs only 1 + w₀ = 0.0025" was wrong; "25 to 50 times" contradicted the table; the 2026 paper was quoted out of its setting; the text did not say what stays unexplained. Also from that reading: known estimates of gravity effects point against the model rather than leaving it open, and one newer Oklo analysis (2 × 10⁻⁹) would halve the caps.

Later notes of the same day: [R438](../R438/NOTES.md) (the Oklo limit with every quark, a range of 10⁻¹⁰ to 10⁻⁸), [R440](../R440/NOTES.md) (thorium clock), [R441](../R441/NOTES.md) (where the small coupling could come from).

## Reader's note from the ledger (coordinator, 2026-12-25)

Three body values are superseded. (1) The coefficient 2.0 × 10⁻¹⁶ uses the Earth's charge 0.048; with 0.081 it is 1.91 × 10⁻¹⁶. (2) The ratio of the clock bound to the Oklo rate is 47, not about 45. (3) The tuned-turn range 3 to 8 × 10⁻¹⁷ does not cover the whole stated range of N·A: at twice ρ_DE the [R434 review](../R434/review.md) gives 1.2 × 10⁻¹⁷. See [the ledger](../R453/NOTES.md) for the values in force.
