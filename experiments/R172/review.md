# R172 · Independent hand controls · 2026-12-23

[Plan](PLAN.md) b4c669d. Conditional algebra only. Both readings refer to matched local events with fixed gap laws and exact positive x. All logarithms act on dimensionless positive numbers. Feasibility below permits different nuisance parameters under competing branch assignments, with the specified bounds enforced inside each assignment.

## F01 · Roots

Multiplying s = y + 1/y by positive y gives y² − sy + 1 = 0. Since s − 2 = (y − 1)²/y, s below 2 is impossible and s = 2 gives the sole root 1. Above 2 the larger root Y = (s + √(s² − 4))/2 exceeds 1 and the other equals 1/Y. Known positive gain and zero error separate the two precisely when H(x,Y) ≠ H(x,1/Y). Taking H = y + 1/y fails. For H = yᵏ, the log distance is 2|k| ln Y. Negative k reverses order and k = 0 erases the difference. At Y = 2,3 the respective s values are 5/2,10/3.

## F02 · Bounded gain

For one branch H the attainable log reading spans [ln H + ln g_min − η, ln H + ln g_max + η]. Every intermediate point follows by interpolating log gain and error jointly. Write H_hi ≥ H_lo. The sets intersect exactly when

    ln(H_hi/H_lo) ≤ ln(g_max/g_min) + 2η.

At equality the high response with minimum gain and −η coincides with the low response with maximum gain and +η. For Y = 2, k = 1, η = 0 and minimum gain 1, maximum gains 3, 4, 5 give disjoint, touching at z = 2, and overlapping intervals. In the last case z = 3 selects the high response, z = 2 permits both, and z = 1/4 permits neither. Overlap rules out a uniform guarantee only.

## F03 · Reference

For any positive z and H, g = z/H and e = 0 work without a gain bound. With known H₀ and common gain, ln(zH₀/z₀) = ln H + e − e₀. Every offset in [−2η,2η] is possible by splitting it equally with opposite signs, then setting g from the reference. Thus the log distance must exceed 4η for uniform separation. At Y = 2, k = 1 and H₀ = 1, set η = (ln 2)/2. Both readings can equal 1. For H = 2 take (e,e₀) = (−η,+η) and g = exp(−η). For H = 1/2 negate both errors and invert g. Strictly smaller η removes this contact and larger η retains it. If e = e₀ is enforced, exact cancellation restores F01.

## F04 · Projection and collisions

Write a = ln Y₁ ≥ 0, b = ln Y₂ ≥ 0. The log ratio t = ln(z₂/z₁) has centers k(σ₂b − σ₁a), with signs ordered by event. For ++, +−, −+, −− the centers are k times b−a, −b−a, b+a, a−b. Under common gain each radius is 2η. Given an admissible residual δ = t − center, take e₂ = δ/2, e₁ = −δ/2, then g = z₁ exp(−e₁)/H₁. This reproduces the second reading exactly, so the projection loses no further consistency constraint.

For a,b positive the six pairwise distances are 2|k| times b, a, |b−a|, a+b, a, b respectively in lexicographic pair order. The minimum is 2|k| min(a,b,|b−a|). All assignments are uniformly distinguishable precisely when the minimum exceeds 4η. Equal positive a,b force ++ and −− to coincide even at zero error. With just one merged root, remove duplicate labels first. The remaining distance is 2|k| max(a,b). Two merged roots leave a single assignment. Zero k makes every distinct assignment indistinguishable.

At Y₁ = 2, Y₂ = 3, k = 1 the ideal ratios are 3/2, 1/6, 6, 2/3. Put d = ln(3/2). The closest centers are ±d. For η = d/2 the ++ and −− assignments touch at t = 0. For η = d/4 all intervals are disjoint, whereas η = 3d/4 gives a nontrivial overlap.

## F05 · Gain drift

Allow |ln(g₂/g₁)| ≤ ρ. The new radius is R = ρ + 2η. For any |δ| ≤ R choose the drift h by clipping δ to [−ρ,ρ], set e₂ = (δ−h)/2 and e₁ = −e₂, recover g₁ as in F04 and take g₂ = g₁ exp(h). This construction includes zero bounds. Hence strict minimum distance greater than 2R is necessary and sufficient for uniform classification of distinct assignments whenever at least two exist.

For the same 2,3 control take z₁ = z₂ = 1 and R = d. For ++ choose e₁ = η, e₂ = −η, g₁ = exp(−η)/2 and g₂ = exp(η)/3. The log gain drift is −d + 2η = −ρ. For −− invert both gains and negate both errors. The drift is +ρ and the same two readings result. This proves sharp contact for every split of the budget, including drift alone at ρ = d and errors alone at η = d/2. At fixed η = d/4, taking ρ = d/4, d/2, 3d/4 yields strict separation, touching, overlap respectively.

An STO arm H(x) at fixed measured x cannot see a reciprocal swap even if gains are known perfectly. A further comparison must distinguish the swapped states after accounting for its own nuisance parameters. Calibration alone cannot create a missing y dependence.

All five hand checks agree with the conditional criteria above. No physical or statistical conclusion follows from the bounds alone.
