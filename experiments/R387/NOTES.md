# R387 · Two overlapping shifts on a finite clock window

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-342. Parent [R378](../R378/NOTES.md) used complete free tracks. [R383](../R383/NOTES.md) distinguished finite windows from finite counts. Base 6ef3cfd. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. This is a conditional inference in an ideal two-direction signal chart with exact input positions.

**Result.** For two gap lengths a,b>0 with irrational ratio, a complete window of width **a+b** suffices to force affinity and every shorter width admits a nonlinear rival within this observation class. At nonzero error a finite number of arithmetic steps bounds maximal displacement from a straight reading. The premise concerns a continuum of overlapping comparisons over bounded time. A finite list of noisy pulse events supplies less information.

## F01 · Detector and limits of the data

Use [R378](../R378/NOTES.md) coordinates u=t−x/s, v=t+x/s in seconds, s>0 a chart speed in m/s. Three stationary tags in that chart occupy x=0, sa/2, sb/2 metres. Their signal labels obey v=u, v=u+a and v=u+b. A second chart attaches increasing labels f(u), h(v) using the same oriented grid. We ask about the departure of h from an affine scale on the closed interval [0,W], W>0 s. Origin offsets cancel in differences. Physical motion, signal paths and marker identities stay fixed. A reshaping of the detector rate as a function of its input is a physical alternative only if it changes corresponding readings at the same events.

Assume continuous strictly increasing h on the window, and a detector supplying the following bounds in its output seconds for constants A,B>0:

    |h(x+a)−h(x)−A| ≤ ε   for 0≤x≤W−a,
    |h(x+b)−h(x)−B| ≤ ε   for 0≤x≤W−b.

An empty interval supplies no constraint. The gains A/a and B/b need not be known equal. No bound on a pointwise derivative or curvature is required. The source gap lengths and all tested argument positions are known exactly. Input timing errors require a further response bound. The error bars here apply to whole differences, including the reference subtraction.

## F02 · Where do these equations come from?

In one apparatus suppose the three complete marked portions obey a common second-chart slope P>0 and separate intercepts Cᵢ. Compare reads at the same first null label x:

    |h(x+dᵢ)−P f(x)−Cᵢ| ≤ ε_line,    dᵢ=0,a,b,

whenever x and x+dᵢ are inside the measured window. Subtraction gives F01 with A=C_a−C₀, B=C_b−C₀ and ε=2ε_line when the increments are positive. Exact readings require positive differences for any measured nonzero gap. The common slope is an input. On a bounded domain two lines of different slopes can stay disjoint, defeating the complete-line argument in R378. The same inequalities can instead be supplied by an independently calibrated shift comparator. In either version importing these controls restricts the allowed charts. Their origin cannot be deduced from signal incidence alone.

Reverse traversal changes the sign of a measured difference and its target, preserving the absolute error. Concatenating k tested steps incurs at most kε. A path whose endpoints are observed may still require an unobserved intermediate step. This domain restriction drives the next result. Measurement order and a common orientation are needed for the noisy bound.

## F03 · The overlap that closes the argument

Let L=a+b. First take W=L. Define m=(A+B)/L, dimensionless for two second scales, and F(x)=h(x)−h(0)−mx. Then F(0)=0. Use the rotation by a modulo L on [0,L), implemented by

    R(x)=x+a   when 0≤x<b,
    R(x)=x−b   when b≤x<L.

Each leg stays inside the record, including the reverse b leg. Linear subtraction gives

    F(Rx)−F(x)=δ+e(x),   |e(x)|≤ε,
    δ=A−ma=−B+mb.

This is why the slope is chosen from the **sum** of the two detector shifts. Equal signed residuals on both allowed legs avoid a separate error for wraparound.

With ε=0, iteration gives F(Rⁿ0)=nδ. Boundedness on the compact window forces δ=0. Hence A/a=B/b=m. If a/L is irrational, equivalently a/b irrational, the subgroup of rotations is dense. An elementary proof places N+1 fractional parts of ja/L in N equal cells. Two distinct parts share a cell and subtraction in one orientation gives a positive rotation step less than 1/N of a turn. Multiples of this step approximate any point. Both forward and inverse iterates are allowed on this circle. Continuity then gives F=0 on the whole window including the endpoint by a limit from below. Equivalently add the two measured increments along 0→a→L to get F(L)=0.

For W>L use every translated subwindow [y,y+L] with 0≤y≤W−L and the same A,B. Each has the same slope m. Overlap identifies a single intercept throughout the record. When testing the original reference equation h(x)=Pf(x)+C₀ this also fixes f up to the corresponding linear gain and offset. No assumption sets the product of the two null-label slopes to one. The independent physical calibration question persists in [R383](../R383/NOTES.md).

## F04 · A finite bound at positive error

Keep W=L first. Bounded F and the accumulated error nε imply |δ|≤ε on taking n→∞. Thus |A/a−B/b|≤ε(1/a+1/b). This is an exact consistency test for the assumed uniform bounds. Also |F(L)|≤2ε via 0→a→L. For the positions xⱼ=L{ja/L} reached from 0, braces denoting fractional part,

    |F(xⱼ)|≤j(|δ|+ε)≤2jε.

One can center on the calibrated first shift instead. Set mₐ=A/a, Fₐ(x)=h(x)−h(0)−mₐx. Then a steps cost at most ε and b steps at most ε+|B−mₐb|. In the following use the sharper directly supplied parameter e=ε+|δ|≤2ε for the symmetric definition F. If the measured targets already obey A/a=B/b then e=ε. The nonzero-tolerance example below fixes both assigned increments independently.

Suppose a supplied coprime pair p,q with q≥3 satisfies |a/L−p/q|≤η. For j=0,…,q−1 the rational grid residues jp modulo q run through all q labels. The actual circular positions differ from those labels by at most (q−1)Lη. Hence the largest gap, after including both 0 and L, is bounded by

    Δ_grid ≤ L[1/q+2(q−1)η].

Indeed any arc longer than this would contain a rational grid point at distance greater than (q−1)Lη from its two edges, and therefore an actual sample. For any x bracketed by grid positions y≤x≤z use h(y)≤h(x)≤h(z) and subtract the target line. This gives the conditional bound in seconds,

    |F(x)| ≤ E = max{(q−1)e, 2ε} + m Δ_grid.

No differentiability or regularity estimate for h was used. This bounds accumulated clock distortion. It does not bound instantaneous rate. With longer W every subwindow of length L satisfies this estimate relative to its own beginning. Decompose a displacement into complete lengths L and a remainder. The complete lengths cost at most 2ε each, the remainder at most E by using its own forward window if available. If only a backward window of length L ending at that remainder's endpoint is available, comparing two readings inside it costs at most 2E. Thus a safe whole-window bound is 2⌊W/L⌋ε+2E. At W=L the sharper E applies.

**One design with nonzero tolerance.** Choose L=1 s, α=a/L=(√5−1)/2, b=L−a, A=a, B=b, ε=10⁻⁶ s. The first chart's two gaps and the target output seconds are independent calibration inputs. Here m=1, δ=0. Take p=987 and q=1597. Since p²+pq−q²=−1,

    |α−p/q|=1/[q²(α+p/q+1)] < 1/(2q²).

Thus Δ_grid<2L/q and |F|≤1596×10⁻⁶ s+2 s/1597 < 2.85 ms. This numerical inequality evaluates a proof. It makes no claim of experimental accuracy. Smaller error bars need adjustment of q to balance the two terms. At ε=0 the full F03 proof takes over. A single rational approximation with fixed nonzero mismatch cannot imply an arbitrarily fine chart bound.

**Negative precision control.** In this same design let

    h(x)=x+δ₀ L sin(2πn x/L)/(2πn),     δ₀=1/2,    n=987.

Its derivative lies in [1/2,3/2]. The same identity with 610 and 987 gives |nα−610|<1/(2n). The b shift has the opposite periodic phase error. By |sin r−sin s|≤|r−s| both increment errors are bounded by δ₀L/(2n²)<10⁻⁶ s. At L/(4n) the departure from the specified unit slope is L/(4πn)>80 μs. Approximate translation evidence admits a real accumulated offset even when both calibrated increments are correct within tolerance. Rapid rate oscillations remain possible. Taking n to larger such convergents leaves order-one derivative deviations at smaller offsets.

## F05 · Under what conditions does the conclusion fail?

**Rational ratio.** If a and b are integer multiples of τ>0, h(x)=x+λτ sin(2πx/τ)/(2π), 0<λ<1, has positive slope and both exact increments for A=a, B=b on every window. The perturbation is periodic and survives unlimited overlap. A zero shift supplies no constraint. One nonzero shift permits its own period.

**Short window, irrational ratio.** Let 0<W<L and identify the observation region with S=[0,W] on the circle of circumference L. The missing arc is J=(W,L). An edge between two observed points differing by +a or −b is precisely a rotation edge x→Rx with x and Rx in S, allowing reversal. Because W<L, no extra lift is possible. We build an exact nonlinear calibration preserving every such edge.

1. Choose a point y in J outside the countably many iterates of the two endpoints 0,W. Choose it sufficiently near W that y+a wraps around into (0,W), if such a point exists there. More generally the intersection of J and R⁻¹(interior S) contains an open interval. Indeed the translated open arc R⁻¹(interior S) has the same length as the interior of S. If it lay entirely in S it would have to be that same arc, impossible for a nonzero rotation shorter than L. This provides a point entering the observed region.
2. Follow y forward to its first return Rᵏy to J. A positive return exists since irrational rotations have dense positive orbits. For completeness, pigeonholing positive-index differences as in F03 gives a positive iterate with step within L/N of either 0 or L. Successive positive multiples of that step cover the circle to within L/N in the corresponding direction. Since Ry is interior to S, k≥2. Every intermediate point is in the open interval (0,W).
3. Around y choose a sufficiently short interval I so that I and RᵏI stay in J and RʲI lie strictly inside (0,W) for 1≤j<k. These finitely many arcs can be made disjoint because the ratio is irrational and no orbit repeats. Put one smooth nonzero bump on I. Copy it onto each intermediate RʲI by translation of its argument and set the perturbation to zero everywhere else in S. Scale all copies together until their derivative magnitudes are less than 1/2. Then h(x)=x+perturbation is increasing and leaves the endpoints unchanged.
4. Any constrained rotation edge entering or leaving one of the copies has both ends in successive copies, since the predecessor and successor at the ends of the chain are unobserved. Every other measured edge has zero deviation at both endpoints. Therefore h exactly preserves both required increments. Affinity fails between the unaffected endpoints because at least one mark is displaced. An identity extension outside [0,W] remains increasing and smooth.

An external homogeneity premise could forbid these copies. Without that premise the threshold L is sharp for this two-shift detector. This statement concerns a guarantee over all preparations, with exact partial increments and no further tracks.

**Disposition.** Complete interval coverage and calibrated parallelism give a finite-domain implication. Finite pulse lists leave gaps for an increasing bump exactly as in [R383 F04](../R383/NOTES.md). Two genuine material clocks with different rate laws would provide extra observations. Replacing a standard and transporting the same coordinate labels are distinct operations.

**Next branch.** Under bounded uncertainty of both supplied offsets a,b, when can a rational near-resonance make a periodic distortion invisible? Add an explicit bandwidth or derivative premise and seek a robust bound on rate itself. A separate detector problem is to infer parallel slopes over a finite experiment without the common-slope input.

## Recording log · UTC

- 2026-12-25 02:48:32 · Read frozen plan in the R382/383/385 review pass. The attempted full-line proof via arbitrary shift composition fails at the window boundary. Kept only the two allowed steps of a circle rotation. A first error estimate that charged just ε per step failed for unknown unequal nominal slopes. Added δ and the long-orbit bound |δ|≤ε.
- 2026-12-25 02:50:41 · Ran `.venv/bin/python -B experiments/R387/check.py` from repository root. PASS R387 F01-F05: wrapped residual, exact gap and tolerance, gain ripple, finite return. The finite return control uses W=0.8 s, y=0.9 s, α=(√5−1)/2 and first return after five rotations. The global short-window proof is separate. The bound assumes all tested intervals are covered, with no sampling or chart-gain inference from noisy data.
