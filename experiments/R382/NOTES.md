# R382 · Finite gates in the two-clock test

[Plan](PLAN.md) · [Check](check.py) · E-337 · parent [R377](../R377/NOTES.md) with the calibration caution in [R200](../R200/PLAN.md). 2026-12-25 UTC. The R377 interpolant uses instantaneous rates. Here the primitive datum is an interval between two tagged echoes, with an unwrapped B reading at each turnaround.

## F01 · What one gate integrates

Use the same symmetric radar chart as R370. A reads seconds without drift. Both returns are immediate and the two tag events on B delimit a gate centered at A radar time t with positive half-width h in s. Their radar times are the averages of their A emission and reception stamps. Let B move on the right at constant signed b in (−1,1) throughout that gate. Then Δt_send=2h(1−b), Δt_receive=2h(1+b). The signed speed b follows by taking their difference divided by their sum. Assume the R377 response h_B′(t)=√(1−b²) exp[F(b)+g(t)] in A seconds. The finite interval gives

    z(t,h)=ln[Δh_B / √(Δt_send Δt_receive)] = F(b)+G_h(t),
    G_h(t)=ln[(1/2h) ∫_{−h}^h exp(g(t+u)) du].

The log acts on a dimensionless ratio. This derivation needs a strictly increasing unwrapped reading. A zero count, cycle alias, varying speed or asymmetric delay requires a separate channel model. A constant position-independent delay can cancel in differences if all tags refer to the same event convention. A delayed turnaround on a moving, drifting clock cannot generally be treated as simultaneous. Gate widths must be matched in radar seconds. Equal B counts or equal emission widths at different b do not ensure this.

## F02 · Equal widths and affine log drift

Let g(t)=a+ct with c in s⁻¹ (a drift slope, not a velocity). Direct integration yields

    G_h(t)=a+ct+S(ch),    S(x)=ln[sinh(x)/x],   S(0)=0.

The factor is even and positive before taking its log. S(x)≥0 because exp is convex. It starts as x²/6. Equal h makes the extra term common. For three gates at t₋,t₀,t₊ with b₋=b₊=b_A and b₀=b_B and R377 weights w₋,w₊, the measured Z=z₀−w₋z₋−w₊z₊ equals Δ=F(b_B)−F(b_A) exactly. No small-width approximation is used. This requires the gain law to hold through the gaps, even if the speed changes between gates.

## F03 · Unequal widths need a second inversion

A naive use of the equal-width formula gives bias S(ch₀)−w₋S(ch₋)−w₊S(ch₊). Take centers (−4,0,4) s, half-widths (1,2,1) s, c=ln 2 per second. The apparent shift is ln cosh(ln 2)=ln(5/4), exactly the R377 example, even for Δ=0. This witness survives perfect counts.

With exact data one can recover c from the two outer readings because F agrees there. Set D=t₊−t₋ and

    B(c)=cD+S(ch₊)−S(ch₋)=z₊−z₋.

Differentiate G_h directly in c. The derivative is a weighted mean of time in the gate with positive density proportional to exp(ct). Therefore B′ lies between D−h₊−h₋ and D+h₊+h₋. For d=D−h₊−h₋>0 the map is strictly increasing onto the real line by the uniform lower derivative bound. Solve one scalar equation, subtract each S correction, then apply R377. For equal outer widths this reduces to c=(z₊−z₋)/D. No claim of necessity for d>0. With identical coincident outer gates the difference contains no drift information.

## F04 · Bounded curvature with equal finite widths

Suppose g is C² throughout the span of the gates and |g″|≤M. Use a sliding width h and let brackets denote the positive normalized weight exp(g(t+u)). Differentiating under the finite integral gives

    G_h′=⟨g′⟩,    G_h″=⟨g″⟩+Var(g′).

Over one gate g′ ranges over at most 2Mh. Subtract the midpoint of that range before taking mean square to bound the variance by M²h². Hence −M≤G_h″≤M+M²h². By the R377 interpolation formula at spacings L,R,

    −(M+M²h²)LR/2 ≤ Z−Δ ≤ MLR/2.

Here M²h² has the same units as M. The bounds return to the point result as h tends to zero and vanish at M=0. This is a conservative envelope. The variance term can be strictly positive. For g(t)=Mt²/2, M>0, the weighted g′ varies on every nonempty gate, so G_h″>M. The original symmetric point bound then fails on the negative side. This refutes the attempted transfer of the sharp point bound to a finite gate.

## F05 · Robustness and obstruction

If log data errors are bounded independently by εᵢ and timing is exact, enlarge both ends by ε₀+w₋ε₋+w₊ε₊. Under the affine assumption and unequal widths, the c estimate has absolute error at most (ε₊+ε₋)/d. Since |∂_c S(ch)|≤h by the same weighted mean argument, a conservative additional error in the corrected contrast is (h₀+w₋h₋+w₊h₊)(ε₊+ε₋)/d. These are deterministic bounds. Shared timing uncertainty and count losses fall outside them.

For disjoint gates separated by positive gaps, any prescribed finite z values can be matched at any F by setting g equal to zᵢ−F(bᵢ) on each closed gate and smoothly joining the plateaus in the gaps. Smoothness alone buys no exclusion. A stricter hypothesis is experimental input.

**Outgoing branch.** A physical clock experiment must distinguish a drift bound in radar time from one in the instrument's own time. Under a nonlinear reparametrization the curvature picks up the product of drift slope and the second derivative of the time map. A separate sensor could supply that missing bound.

## Record

02:44–02:45 UTC. Began by attempting to substitute finite gate means into the point bound. Differentiating their logarithm exposed the variance term. The quadratic example rejects symmetry of that old bound. The unequal-width example motivated the monotonic inversion.
