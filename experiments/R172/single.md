# R172/F02 · One event with a bounded gain

At a matched event with s > 2, order H(x,Y) and H(x,1/Y) as A ≤ B, retaining the state labels. All ratios and gains are positive and dimensionless. Put G = g_max/g_min. Under the [plan](PLAN.md), either model value h ∈ {A,B} permits precisely

$$
I(h)=[h g_{\min}\exp(-\eta),\ h g_{\max}\exp(\eta)].
$$

Indeed ln(z/h) ranges over the sum of the closed log-gain and error intervals. For any point in that sum, clamp ln(z/h) to the log-gain interval and take the remainder as the error. This gives an admissible witness throughout.

The larger lower endpoint exceeds the smaller upper endpoint exactly when

$$
B/A > G\exp(2\eta).
$$

This is necessary and sufficient for **every admissible observation** to identify the state. At equality the common reading is A g_max exp(η) = B g_min exp(−η). Each explanation uses a different allowed calibration or error unless the intervals are singletons and A = B. For an actual reading, membership in exactly one interval selects its state, membership in both leaves ambiguity and membership in neither rejects the joint assumptions. If A = B the sets coincide. At s = 2 there is just one state to check.

For H = y and Y = 2,3, set g_min = 1 and exp(η) = 2. At g_max = Y²/4, the smaller response 1/Y gives z = Y/2 at its upper endpoint and Y gives the same lower endpoint. For Y = 3, changing g_max to 2 or 5/2 gives smaller-response upper endpoints 4/3 or 5/3, straddling 3/2. For Y = 2 the equality gain interval is a singleton. Reducing exp(η) to 3/2 separates the two sets, while increasing it to 5/2 produces overlap.

## F05 · Source comparison

The [STO assumption A-S1](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/scale.py) uses clock rates proportional to mass. In the [R171 convention](../R171/singular.md), fixed positive multipliers give

$$
H=\frac{k_D(a_D+b_D x)}{k_C(a_C+b_C x)}.
$$

This extra ratio remains identical under each reciprocal swap, even at known gain and zero error. Applying this law to D/C alone retains the hypothetical R171 readings for A/C and B/C. Applying the source arm to **all** clocks removes y altogether, so the upstream model does not itself supply s = y + 1/y. A new transition must distinguish the two roots at the relevant x and clear the calibration ambiguity, or another independent constraint must select a branch.
