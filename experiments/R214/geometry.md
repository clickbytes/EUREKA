# R214 F05 · Connected intervals versus gated event sets

## Scope and notation

This note treats only the set geometry of the two frozen arms. The axis is one observer's local proper time, and each reading is a measurable subset of that axis. A *piece* has strictly positive finite duration. A connected reading is an interval (changing open/closed endpoint conventions does not affect positive-duration intersections). Gated readings may be finite unions of separated intervals. Count ratios, actions, and unknown post-integration gains do not change these incidence facts.

## Connected intervals obstruct both frozen arms

**Common arm.** Suppose three positive-length intervals have a positive common intersection and have no pair-only event pieces. Each interval's exclusive portion can only lie to the left of the common core (for an interval with a strictly earlier left endpoint) or to its right (for an interval with a strictly later right endpoint). At most one interval can own a positive left-only portion and at most one can own a positive right-only portion. Endpoint ties only remove such portions. Thus at most two of the three intervals can have positive exclusive pieces; the frozen arm requires all three. It is impossible.

**Pair arm.** A positive piece in each of I12, I13, I23 means all three pairs of intervals intersect in positive length. Intervals on a line obey the Helly property: pairwise intersection implies a common triple intersection. This contradicts the arm's required absence of a triple piece. If any pair only touches at an endpoint, that pair intersection has zero duration and cannot serve as its required positive piece. It is impossible as well.

These are strict endpoint conclusions: zero-length exclusive or pair intersections do not rescue either arm, because the plan explicitly requires every piece to have positive duration. Allowing arbitrary finite unions removes these obstructions.

## Exact gated realizations

Use consecutive half-open slots [j,j+1) in seconds, starting at j=0. Take six disjoint unit-duration slots, ordered as masks

`1, 12, 2, 23, 3, 13`.

Here a mask names exactly which readings are open in that slot. For each i, define Wi as the union of slots whose mask contains i. The three singleton slots realize E1,E2,E3 and the three pair slots realize I12,I23,I13, with no triple slot. Here W1=[0,2) ∪ [5,6), W2=[1,4) and W3=[3,6).

For the common arm, use four disjoint unit-duration slots ordered `1, 123, 2, 3`. Define Wi by the same membership rule. This realizes E1,E2,E3 and one positive shared I. Here W1=[0,2), W2=[1,3) and W3=[1,2) ∪ [3,4). In both constructions every slot has duration 1, but the result is purely incidence based; any positive finite durations work.

**Correction and sharpness.** The draft counted occupied slots as separate components. Adjacent slots merge. For contiguous slots the component counts are (2,1,1) and (1,1,2), respectively. Thus one interrupted recording with two connected components suffices in each arm. The interval obstructions show that fewer than four components in total cannot realize either arm. This is a minimum over possible schedules, with gate times freely placed.

The exact incidence equations make clear what an extra common-piece reading can decide. In the common arm, channel by channel, `W1 + W2 + W3 = U + 2I`; in the pair arm, `W1 + W2 + W3 = U + I12 + I13 + I23`. Consequently a separately identified triple-common event set has positive duration in the common arm and zero duration in the pair-only arm. A positive/zero common-piece observation separates these set hypotheses if its event identity and zero threshold are independently available. Raw counts alone with unrelated unknown gains do not implement these additive equations; gains must be known or the readings must share the same calibrated column gain before count additivity can be used.

## What counts and gains can decide

A common-part measurement adds information about the incidence decomposition, while the connected-interval obstruction is already decisive without counts. Under the frozen count model, an unknown gain applied after integration preserves each column's B/A ratio but prevents comparing absolute sums across different columns. Thus a ratio witness can reject a specified count model while saying nothing about interval realizability; conversely, equal known column gains allow the channelwise incidence identities above to be tested directly.

For example, assign a common-arm gated history four one-unit pieces with channel actions `(A,B)=(1,1)` on each exclusive piece and `(A,B)=(1,4)` on the common piece. Then each window has `(A,B)=(2,5)`, so its ratio is `5/2`, and the union has `(4,7)`, ratio `7/4`. The common-piece reading has ratio 4. With known equal gains, the exact vector identity holds: three window vectors sum to `(6,15)`, while union plus twice common equals `(6,15)`. If the gain on the common reading is unknown, the measured ratio 4 still identifies its channel composition but its absolute vector cannot be inserted into that identity.

More generally, knowing gains can make a proposed additive decomposition identifiable or falsifiable; it cannot turn disconnected gated sets into connected intervals. Measuring the common part can distinguish the two frozen incidence descriptions when the reading genuinely isolates the triple intersection. Neither operation changes the interval proofs above.

## Reproduction

Run `python experiments/R214/geometry.py`. It checks the exact rational slot-duration constructions and the two channelwise incidence identities for the gated examples. The impossibility arguments are the endpoint and Helly proofs above, not numerical searches.
