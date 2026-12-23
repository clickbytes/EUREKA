# R174 · Independent derivation and controls · 2026-12-23

[Plan](PLAN.md) b56b736. At a single matched local event, compare ideal shape logs up to one additive shift. All quantities below are dimensionless.

## F01 and F04 · Eliminate scale and x

Put f(t) = ln cosh t and K = |k|. The plus-minus differences for B,C,D are f(u)−f(v), 0 and k(u+v). The common factor 2 cancels in B. For fixed shared x, A supplies another zero. Write m = min(b_A,b_C) in that case. For independent unrestricted positive x use m = b_C. Indeed, any shift c admitted by B,C,D can then be matched by x₊/x₋ = exp(c), even for b_A = 0. Dropping A would be unjustified for a prescribed common x.

A shared reading needs one c within 2bᵢ of every candidate log difference Δᵢ. Conversely the opposite errors ±(Δᵢ−c)/2, positive sign on the minus branch, construct such a reading with minus-branch scale exp(c) times the plus scale. The shift intervals intersect exactly when every pair intersects. For a particular observed record test each candidate against that record with single bounds bᵢ, allowing both, neither or just one branch. Uniform separation requires excluding *every* cross-pair.

Let t ≥ s be the ordered magnitudes, d = f(t)−f(s), S = K(t+s), and

    P = 2(b_B+m),  Q = 2(b_D+m),  R = 2(b_B+b_D).

Swapping magnitudes leaves S fixed and lets the signed B difference align with D, minimizing their distance to |S−d|. This choice is available for either sign of k because both domains coincide. For a given unswapped pair the actual signed differences must be used. Existence of overlap reduces to d ≤ P, S ≤ Q and |S−d| ≤ R. A clock law independent of y admits identical readings at fixed x on both sides.

## F02–F03 · Endpoint challenge

At k = 0 equal magnitudes coincide. For K ≥ 1, d ≤ t−s since f′ = tanh, so S−d ≥ 2Ks. The equal pair at a minimizes both S and S−d on the closed interval, covering k = ±1. The equal-pair criterion also suffices at any K if Q ≤ R, including equal raw bounds.

For a strict counterexample set a = ln 2, b = ln 8, k = 1/2, b_A = b_C = ln 4, b_B = 0 and b_D = (ln 2)/2. At (a,a), S = ln 2 = R, so this initial choice gives contact and fails to show separation. Tighten b_D to (ln(4/3))/2. Now every equal pair fails the B,D comparison, yet (u,v) = (ln 8, ln 2) gives d = ln(13/4), S = ln 4 and S−d = ln(16/13) < ln(4/3). Choose c = d. The minus errors are (−d/2,0,−d/2,ln(16/13)/2), with opposite plus errors. With plus common scale 1 Hz the shared readings in Hz are

    (x√(13/4), 65/8, √(13/4), √8 √(13/16)).

The minus B reading is (13/4)(5/2) = 65/8. Its D reading is (13/4)√(1/2)√(16/13) = √(13/2), the same as the plus reading. Interchange u,v and reverse c and errors for negative k.

## F04 · Two endpoints suffice

For K > 0 fix s with 2Ks ≤ Q. The admissible t before imposing the last comparison form [s,T(s)] where

    T(s) = min(b, f⁻¹(f(s)+P), Q/K−s).

Here f⁻¹(z) = arcosh(exp z) on z ≥ 0. The function H(s,t) = K(s+t)−f(t)+f(s) is concave in t because its second derivative is −sech² t. Its minimum is M(s) = min(2Ks,H(s,T(s))). Since H(s,s) ≥ 0, even an endpoint below −R gives a permitted intermediate value. Thus M(s) ≤ R is exact, including R = 0. Testing only the absolute values at the endpoints could miss an interior zero.

For every admissible t at s ≥ a hold d fixed and take t₀ = f⁻¹(f(a)+d) ≤ t. Then t₀ is admissible at a and H(s,t) ≥ H(a,t₀)+K(s−a). Consequently the entire closed-domain overlap test is 2Ka ≤ Q and M(a) ≤ R. This argument also handles ties between caps, b = a and P = 0. If every channel is noiseless then Q = 0 excludes all positive pairs for K > 0.

## F05 · Open lower edge

For (a,b], overlap requires 2Ka < Q and M(a) < R by the strict shift above. Conversely both strict inequalities persist at some s > a by continuity of T and M, even when a = 0. The intermediate-value argument gives an actual pair. No differentiability of the inverse at zero is required. If 2Ka > Q, stop before evaluating M(a).

The maximum of d−P, S−Q and |S−d|−R is continuous on the compact closed triangle. Its infimum on the open-edge domain equals the closed minimum by density. Failure of closed overlap gives a positive margin. Closed overlap without open overlap gives zero margin with no shared reading. For example take a = ln 2, b = ln 4, K = 1 and all bᵢ = a/2. Then Q = R = 2a. Equal magnitudes s ↓ a give S−Q = 2(s−a) ↓ 0 but every admissible pair has S > Q. With a = 0 and noiseless channels the same limiting behavior holds for any K > 0.
