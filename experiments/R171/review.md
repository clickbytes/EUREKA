# R171 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) ff6c51e and [run](RUN-001.md). Exact controls were visible. These substitutions test the proposed ratio model, without physical calibration or empirical claims.

## F01–F02 · Reference and scale

At a matched local event, multiply all three frequencies in Hz by the same positive factor. Each numerator and denominator acquires that factor, leaving the dimensionless ratios r and s unchanged. In each row below, (A/B)(B/C)(C/A) = (r/s)s/r = 1. Referencing A gives (C/A, B/A) = (1/r, s/r).

| Gaps in units of L | (r,s) | A/B | (C/A,B/A) | (p,q) for log inputs (u,w) |
|---|---|---|---|---|
| x, y, 1 | x, y | x/y | 1/x, y/x | u, w |
| xy, (xy)², 1 | xy, (xy)² | 1/(xy) | 1/(xy), xy | u+w, 2(u+w) |
| x, x, x | 1, 1 | 1 | 1, 1 | 0, 0 |

For example, the last control has three raw log derivatives u, including the reference. Subtracting u from each gives zero. A common positive differentiable factor H(x,y) adds d ln H to each log differential and cancels in both differences. Compute each input column with the other input fixed, at fixed preparation, environmental controls and gap laws. Even if L changes, its common differential cancels.

## F03 · Recovery and stability

Write p = au + bw and q = cu + dw. Subtract bq from dp and cp from aq to obtain (ad−bc)u and (ad−bc)w respectively, with d the last matrix entry. For Δ = ad−bc ≠ 0, substitution gives

- a(dp−bq) + b(aq−cp) = Δp,
- c(dp−bq) + d(aq−cp) = Δq.

The reference map (p,q) ↦ (−p,q−p) applied twice returns (p,q), preserving rank even at Δ = 0. For the first control the inverse is exactly (p,q), including zero input.

For rows (1,1) and (1,1+ε), q−p = εw. For ε ≠ 0, w = (q−p)/ε and u = p−w. Substituting gives u+w = p and u+(1+ε)w = q. An additive perturbation δ in q alone changes (u,w) by (−δ/ε,δ/ε). Thus arbitrarily poor stability coexists with full rank. At ε = 0 consistency requires q = p and only u+w is determined.

## F04 · Missing directions

Under (x,y) ↦ (tx,y/t) with t positive, the first row yields (tx,y/t), distinct unless t = 1. The second keeps xy and its square unchanged for every t. Its linear kernel is (u,−u). Data (1,0) contradict q = 2p, while (0,0) admits the entire kernel. The last row admits all inputs for zero output and none for any other output. The zero input always gives zero output, independent of rank.

For Fᵢ = kᵢ(aᵢ+bᵢx) with fixed kᵢ > 0 and positive gaps, the raw log responses are (xbᵢ/(aᵢ+bᵢx),0). Thus the second column vanishes. The first also vanishes exactly when both species match the reference sensitivity. This arm cannot recover y.

## F05 · Local versus finite

For gaps (x,y+1/y,1), take the same positive x at y = 2 and y = 1/2. Both give (r,s) = (x,5/2). The log derivative of s with respect to y in log coordinates is (y²−1)/(y²+1), giving +3/5 and −3/5. These are also the determinants because the first row is (1,0) and the second starts with zero. Both states admit regular local inverses. The proposed inference from regular local response to global uniqueness fails. Indeed y²−sy+1 = 0 has reciprocal roots, separated by the branch choice y ≥ 1 or y ≤ 1. At s = 2 the roots coincide and the differential inverse fails.

Conversely, take s = exp((ln y)³) with r = x. At y = 1 the second log slope is zero but the real cube root gives the unique ln y from ln s. Singular linear recovery alone cannot rule out finite uniqueness.

All five targets pass these hand controls within the frozen model.
