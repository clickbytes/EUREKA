# R370 · Recovering a clock scale from two slopes

[Plan](PLAN.md) · [Check](check.py) · E-325. Development parents [R221 F03](../R221/F03.md) and [R369](../R369/NOTES.md). No universal clock law is assumed. The construction below is a one-dimensional, affine version of radar ranging. All predictions are conditional.

## F01 · Label the events before assigning an interval

Assume one flat operational diagram (t,x) with t in A seconds and x in metres, established with identical outgoing and incoming signal speeds s in this chart. This ideal signal family supplies a cone and a synchronization convention. No property of all interactions is assumed. A rests at x=0. B has x=L+bst with 0≤b<1, L≥0, and a raw reading h=at+h₀, a>0. Use only a window where B is on the right, with a unique free ray to each receiver and negligible or constant delays. We use observed intervals between tagged pulses, not phase or absolute offsets. The clocks can be rate standards of different types. There is no need to identify s with a particle speed bound.

1. For A sending at t₁ and B receiving at t₂ solve s(t₂−t₁)=L+bst₂. Hence X=Δh₂/Δt₁=a/(1−b).
2. For B sending at t₃ and A receiving at t₄ solve s(t₄−t₃)=L+bst₃. Hence Y=Δt₄/Δh₃=(1+b)/a.
3. Pairing an instantaneous turnaround at B gives XY=Δt₄/Δt₁. The constant L and the two time origins drop out. These ratios are dimensionless with readings expressed in seconds. Interchanging frequency ratios and interval ratios in just one channel would change the result.

## F02 · Invert before interpreting the readings

Put D=√(XY), d=√(X/Y), both positive. Then

    b=(XY−1)/(XY+1),    a=2X/(1+XY),    X=Dd,    Y=D/d.

The Jacobian determinant of (X,Y) with respect to (b,a) is −2/[a(1−b)²]. Thus a and b are locally identified, and the explicit inverse gives global uniqueness on X,Y>0 with XY≥1. For XY<1 an approaching segment is possible if it stays on the right, outside the stated receding branch. X=0 or Y=0 fails the finite positive-rate model. The same echo alone leaves a arbitrary. At b=0 one finds X=a,Y=1/a. For b→1, XY diverges regardless of the choice of a(b)>0. No continuation of these two-way data to b=1 is justified.

The inferred raw a includes any gain κ of B relative to A. Writing a=κ f(b), the physical response f is unidentifiable without κ. A common change of units cancels. An independent change h→λh sends X→λX, Y→Y/λ, d→λd. Calibrating identical standards at rest supplies κ only if the instrument gain then stays fixed. Ratios d(b)/d(0) cancel constant κ if f(0)=1. This is the substantive extra input in a physical reciprocity test.

## F03 · Exactly which equality selects a clock law?

Use a reading corrected for the fixed gain, so a now denotes f and X,Y now denote X_raw/κ and κY_raw. Direct substitution yields

    d² = a²/(1−b²).
    X=Y   ⇔   d=1   ⇔   a=√(1−b²).

This is equality of interval stretch for the two directions with the same receding pair. Y=1/X would instead imply b=0. At b=3/5 a metric clock gives X=Y=2, a=4/5. A universal-time countermodel h=t gives X=5/2, Y=8/5 and the same echo XY=4. Both models support passive changes of variables. Motion of the receiver alone is enough to produce an echo shift.

A single equality at b₀ does not impose a continuum of laws. Multiplying the metric rate by 1+λ b²(b²−b₀²)², λ>0, preserves the rest calibration, reflection evenness and the named test while changing every other interior speed magnitude. A universal premise of pairwise reciprocity in this diagram would already carry the full clock-rate information.

## F04 · Reconstruct the chart and vary its labels

Translate the origin to the event on B at t=0. In this paragraph use x for x_original−L and h for h_original−h₀, leaving A at −L. This also covers b=0 when distinct parallel tracks never intersect. For an event (t,x) to B's right, the B readings of emission and reception obey

    h₋ = a(t−x/s)/(1−b),   h₊ = a(t+x/s)/(1+b).

To the left these expressions exchange temporal roles. Define signed radar distance with the corresponding orientation. With t′=(h₊+h₋)/2 and x′=s(h₊−h₋)/2 for the right branch, the same signed linear extension applies on either side. Its matrix in (t,x/s) is

    L_b = a/(1−b²) [[1,−b],[−b,1]].
    t′²−x′²/s² = d² (t²−x²/s²).

The quadratic form follows here by multiplying the two null labels. Only d=1 preserves the scale in calibrated units. The chart uses the same assigned two-way s as a distance convention. Clocks away from B have not been independently tested. A resynchronization t̃=t+εx/s with |ε|<1 changes coordinate velocities to bs/(1+εb) and ±s/(1±ε), and the B rate per new coordinate time to a/(1+εb). Along A the time is unchanged. For example outbound propagation gives X=[a/(1+εb)]/[1−b(1+ε)/(1+εb)], unchanged. The inverted b refers to the original symmetric radar convention.

## F05 · From two charts to a claim about physics

For b=tanh η, L_b=d(η)B(η), where B is the unit-scale matrix. Direct matrix multiplication gives B(η)B(ξ)=B(η+ξ). Closure with the same scale function would require d(η+ξ)=d(η)d(ξ), an extra condition. Even if imposed, a positive exponential exp(kη) passes. If one also imposes reflection d(−η)=d(η), then d(η)²=1 by the inverse, and positivity fixes d=1. This recovers the price already found by R221. Local clock reciprocity offers a different premise with an explicit readout.

A second field could still propagate at speed s/2 in A's diagram. Even with d=1, a B chart assigns its forward ray speed s(1/2−b)/(1−b/2). At b=3/5 the signed speed is −s/7. If this field has a fixed background rest direction, identical local laws under an active boost of the apparatus alone have not followed. A material medium is a separate possibility. A velocity observation in a medium alone cannot demonstrate a preferred fundamental law.

**Open edge.** Which multi-clock signal combinations cancel unknown individual gains, and which scale laws can they never distinguish? Compare echo products, ratios along loops, and an independent physical calibration.

**Review correction.** The original translation to an intersection fails for b=0, L>0. The local translation above and gain-corrected X,Y address both review points.
