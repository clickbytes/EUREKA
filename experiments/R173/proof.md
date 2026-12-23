# R173/F02 · One record

Under the [raw-channel assumptions](PLAN.md), set d_C = 0 and dᵢ = ln[(νᵢ/ν_C)/(Fᵢ/F_C)] for measured frequencies ν. With t = e_C, all errors must be eᵢ = t + dᵢ. Thus **every** feasible t lies in

$$
\left[\max_i(-b_i-d_i),\ \min_i(b_i-d_i)\right].
$$

Conversely every t in this interval reconstructs the whole error vector. The common frequency scale is unconstrained and cancels. The interval is nonempty exactly when every lower endpoint is at most every upper endpoint. Exchanging i and j gives

$$
|d_i-d_j|\le b_i+b_j \quad\text{for all pairs}.
$$

Zero bounds fix t = −dᵢ and any two noiseless channels must agree. Changing reference to R subtracts d_R from each residual and adds d_R to t, preserving the errors. With all bounds 1, (d_A,d_B,d_C) = (2,2,0) forces t = −1, while (2,−2,0) violates the A,B bound. These tests decide one record. Two models are uniformly distinguishable only if **no** record passes both tests.

# R173/F05 · Which comparison resolves the branch?

At fixed x and Y > 1, the shapes (x,Y + 1/Y,1,Yᵏ) and (x,Y + 1/Y,1,Y⁻ᵏ) differ in log shape by δ = 2k ln Y on D alone. Let m = min(b_A,b_B,b_C). The D-to-best-channel log ratios have half-width b_D + m per state. Thus disjointness holds when

$$
|k|\ln Y>b_D+m.
$$

For necessity, if |δ| ≤ 2(b_D + m), choose u by clamping δ/2 to [−m,m]. For the first shape use raw log errors u on A,B,C and u − δ/2 on D. For the second use their negatives. The two measured log shapes differ by the same 2u on every channel, so all ratios coincide, including at equality. All quantities here are dimensionless.

Any reference retains the best pair when all ratios are available. For k = 0, or at the merged root Y = 1, the shapes coincide. With uncertain candidates, fixed-pair separation alone cannot exclude overlaps with other allowed states.

In the [STO proportional-rate arm](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py), Fᵢ = cᵢ(aᵢ + bᵢ' x) with fixed positive multipliers and nonnegative composition coefficients (distinct from the error bounds). Every ratio is independent of y. Even a single added D/C of this type gives no branch information at fixed x. The full source arm supplies no reciprocal B/C law.
