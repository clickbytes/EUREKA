# R174/F02 · Closed lower endpoint

Use the [plan](PLAN.md) with 0 < a ≤ b, K = |k|, m = min(b_A,b_C) and f(t) = ln cosh t. The F01 log differences at u = v = a vanish except on D. Thus a shared record exists there precisely when

$$
Ka\le b_D+\min(m,b_B).
$$

Equality counts as overlap. If Ka > b_D + m, then D against the better of A,C separates every pair since K(u+v) ≥ 2Ka. It remains to check when B provides the only separating comparison.

For K ≥ 1, use 0 ≤ f′(t) = tanh t < 1 and |u−v| ≤ u+v−2a. Both signs of k satisfy

$$
|k(u+v)-f(u)+f(v)|
\ge K(u+v)-|f(u)-f(v)|
\ge 2Ka.
$$

Consequently **uniform separation holds exactly when** Ka > b_D + min(m,b_B) for K ≥ 1. This includes k = ±1 and zero bounds. For b_B = 0 the threshold reduces to b_D. If all channels are noiseless, D against C separates for every K > 0. For k = 0 equal magnitudes always coincide.

## Range of the rule

For any K the rule also holds if b_B ≥ m or a = b. For a < b it suffices that K ≥ [f(b)−f(a)]/(b−a). Indeed f is increasing and convex, so with t = max(u,v), the difference in f has magnitude at most f(t)−f(a), bounded by the endpoint chord slope times t−a ≤ u+v−2a times that slope. This recovers the same lower bound.

The chord threshold is sharp if the rule must work for **all** budgets and K > 0. Below it, choose t in (a,b] such that

$$
0 < f(t)-f(a)-K(t-a) < 2Ka.
$$

Such a value exists by continuity from zero at a to a positive value at b. Take (u,v) = (t,a) for k > 0 and reverse for k < 0. The B,D difference now has magnitude strictly below 2Ka. Set b_D = 0, choose twice b_B strictly between that magnitude and 2Ka, and take b_A,b_C large enough to admit all remaining pairs. The endpoint separates while this pair overlaps.

Under [STO proportional rates](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py) all ratios depend only on x, so equal x gives indistinguishable states for every permitted magnitude. The folded B law and the D response are separate hypotheses.
