# R179 · Independent hand checks · 2026-12-23

[Plan](PLAN.md) 14953b2. Use normalized lab-time averaging on the specified point term. All moments, speeds divided by c and displacements divided by cT below are dimensionless.

## F01–F02 · Time and trace

[R178](../R178/RUN-001.md) gives dτ = X dt and dI = EX² dt. Hence r = ⟨X⟩ and q = ⟨X²⟩. The necessary range is a² ≤ q ≤ b². Nonnegative variance and ⟨(X−a)(b−X)⟩ ≥ 0 give

    (q+ab)/(a+b) ≤ r ≤ √q.

Upper equality forces constant mass. Lower equality forces endpoint masses only. If a = b or q is an endpoint, the only admissible mass is E√q/c² and the speed fraction is √(1−q). An independently specified constant mass must equal this value.

For interior q put F = q−a² > 0. For every listed r use a second mass coordinate t = F/(r−a)−a, ranging from b down to √q. Place time fraction w = F/(t²−a²) at t and the rest at a. Then 0 < w ≤ 1, the second moment is a²+F and the first is a+F/(a+t). Thus neither the interval nor its endpoints require limiting sequences.

## F03 · The maximum mean speed

Write f(x) = √(1−x²), A = f(a) and B = f(t). For a < t < 1 let P be the quadratic through f(a), f(t), tangent at t. On x < 1 the Hermite remainder has the sign of f‴(ξ)(x−a)(x−t)², nonpositive since f‴(ξ) = −3ξ/(1−ξ²)^(5/2). At b = 1 continuity gives P(1) ≥ 0. In fact P(1) > 0 since a polynomial vanishing at 1 cannot dominate √(1−x²) just to its left. This proves strict inequality away from the contact set. Averaging P depends only on the two moments, so evaluating on the two-atom witness gives the sharp bound

    ⟨f(X)⟩ ≤ (1−w)A+wB = A−F/(A+B) = U(t).

At t = b = 1 one must not differentiate f at rest. The lower r equality has already forced support on {a,1}, so the same expression with B = 0 follows directly. If a = b = 1 the entire path rests and no denominator is needed. The q-only Jensen bound √(1−q) is attained only for X constant. For interior q, U strictly increases with r since t decreases and B increases.

## F04 · Inverting the displacement cap

The triangle inequality gives d ≤ U. For U > 0, split each occupied moving mass fraction into two legs along the desired displacement axis with proportions (1+d/U)/2 and (1−d/U)/2. Rest needs no direction. The normalized net is exactly d. At d = 0 any axis works. With U = 0 only zero displacement is possible. At d = U all nonzero velocities align. Instantaneous reversals use only the permitted kinematic assumptions.

For interior q reject d > √(1−q). At d ≤ U(b) the original interval survives. Otherwise U(b) < d ≤ √(1−q) < A implies

    0 ≤ f(b) < Y = F/(A−d)−A ≤ √(1−q).

The inequality U(t) ≥ d is then equivalent to f(t) ≥ Y and t ≤ √(1−Y²). Hence the sharp lower endpoint is a+F/(a+√(1−Y²)). No squaring of a negative requirement is allowed. At the maximum d the lower endpoint becomes √q. For an endpoint q, simply check d ≤ √(1−q) with the singleton r.

## F05 · Exact common readings and a strict cutoff

Take [a,b] = [1/7,1]. Constant X = 5/7 gives q = 25/49, r = 5/7 and speed 2√6/7. Half-time each at 1/7 and 1 gives the same q, r = 4/7 and mean speed 2√3/7. In the latter history go forward then rest. In the former take forward fraction (1+1/√2)/2 and reverse for the rest. Both give the same displacement vector of magnitude 2√3 cT/7, energy E throughout, lab time T and I = 25ET/49. No equality of momenta is implied.

Now prescribe d = 8√3/21. Here A = 4√3/7, F = A²/2 and d = 2A/3 lies strictly between A/2 and A/√2. Inversion gives Y = A/2, t = √37/7 and

    (1+2√37)/21 ≤ r ≤ 5/7.

The lower endpoint is strictly above 4/7. Directly, use time 1/3 at 1/7 and 2/3 at √37/7, both forward. Their second moment is (1+74)/147 = 25/49 and mean speed A/3 + 2(A/2)/3 = d. This independently verifies the cutoff and its attainment.
