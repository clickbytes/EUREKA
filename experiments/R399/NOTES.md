# R399 · Which way should the boosted radiation detector move?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-354 · conditional E1. Pinned dependencies in the plan. [Contraction design](../R376/NOTES.md) · [near-null ambiguity](../R388/NOTES.md). The minimax criterion below is explicitly a worst compatible interval under bounded **absolute** detector error. Gain, velocity and support model are detector inputs.

2026-12-25 UTC, 02:54. Compared the signed probe responses with and without independent energy calibration. The magnified faint contribution and the contamination from the main beam are different design objectives.

## F01 · Detector and admissible preparations

Use a local laboratory tetrad with x⁰=ct, signature −+++, and two stationary incoherent beams of known directions +x and −x, densities A and B in J/m³. E=A+B>0 is a **laboratory energy density**. If supplied as total energy U_lab in joules, an independently known lab sample volume V_lab in m³ and verified uniformity give E=U_lab/V_lab. Energy of walls and receivers is excluded. Fitting a coordinate speed from crossing counts does not automatically calibrate this volume or the density channels.

For the known-total design take exact E and a preparation interval B∈[l,r]⊆[0,E/2] so B denotes the counterbeam. In F05 require l>0 for bounded rapidity. Each probe moves at known dimensionless velocity b=v/c, |b|≤h<1, with calibrated, independent **admissible** absolute errors in its energy density reading bounded by ε in J/m³. This is a rectangular deterministic error set. No probabilistic independence or cancellation by repetition is assumed. The field seen by all receivers is identical at the sampling event or independently shown stationary over their measurements. Acceleration-dependent biases, unknown gains, angular spread and intensity saturation are excluded. Both sign and direction are controlled physical choices at fixed radiation state.

## F02 · Does reversing the boost help?

Let x=b_x and Γ=(1−|b|²)^(−1/2). Squaring the null contractions as in [R388](../R388/NOTES.md) gives

    Y_b=Γ²[(1−x)² A+(1+x)² B]=q_b E+k_b B,
    q_b=Γ²(1−x)²,     k_b=4Γ² x.

For a signed collinear speed x, q_b=(1−x)/(1+x) and q_b+k_b=1/q_b. Positive x follows the strong beam and meets the weak one head-on. At fixed E the absolute slope |k_b| is maximal at b=±h along x. Indeed |x|≤|b| and 4v/(1−v²) increases on 0≤v<1 in dimensionless speed v. Thus

    K=4h/(1−h²),       q₊=(1−h)/(1+h),       q₋=1/q₊.

Both signs have identical worst absolute resolution when E is exact and the absolute tolerance is the same. Their baseline readings can differ sharply. At h=3/5 the forward probe reports E/4+(15/4)B, the backward probe 4E−(15/4)B. At fixed h a transverse receiver x=0 measures Γ²E independently of B. A zero boost is also blind. No finite material receiver attains h=1.

As a sign-sensitive alternative let E have a separately measured value E_obs with error ≤d_E and use one reading y with tolerance ε. The estimator (y−q_b E_obs)/k_b has worst unconstrained B error

    (ε+q_b d_E)/|k_b|     for x≠0.

With independent signed endpoint errors the numerator can be attained before positivity truncation. For fixed |b|=v the orientation x=v minimizes this bound when d_E>0. To check it, decompose the expression as ε(1−v²)/(4|x|)+d_E(1−x)²/(4|x|). The second factor decreases for positive x<1 and is larger at negative x of the same magnitude. At x=v both pieces are nonincreasing with v, strictly for nonzero tolerance. A known nonzero E error breaks the sign tie in this **untruncated** error criterion. An unknown E with no error limit is a different problem in F04.

## F03 · Exact worst uncertainty in B for known E

For k_b≠0 set B_c=(y−q_b E)/k_b and w_b=ε/|k_b|. The exact compatible interval is

    [l,r] ∩ [B_c−w_b, B_c+w_b].

Reject an empty intersection. For k_b=0 reject |y−q_b E|>ε and otherwise retain the full prior. With a fixed collection of readings intersect all their intervals. For one receiver, the greatest attainable width among records compatible with some preparation is

    W_b=min(r−l,2ε/|k_b|)

for nonblind rows. The intersection cannot exceed either constituent width. Centering the untruncated interval at (l+r)/2 gives equality, with no error required for a preparation at the midpoint. For blind rows set W_b=r−l including ε=0. With 0<h<1 the smallest guaranteed worst width among the allowed single probes is therefore

    W*=min(r−l,2ε/K).

A prior point l=r needs no readings. With exact data ε=0 any one nonblind row determines B. If 2ε≥K(r−l), even the best single probe can leave the entire prior. Multiple probes with the same ceiling and the same absolute-error budget cannot improve the minimax width. For any two endpoints separated by W*, give the response at their midpoint on every row. Each endpoint can generate that entire data set since the required error is at most |k_b|W*/2≤ε. A deterministic adaptive protocol can be forced down precisely this midpoint transcript. The same lower bound survives for arbitrarily many bounded boosts with no statistical independence assumption.

For a desired density diameter d satisfying 0<d<r−l and ε>0, the condition 2ε/K≤d is equivalent to

    h≥ε/[√(d²+ε²)+d].

This expression is dimensionless and avoids subtracting two nearly equal positive quantities. For ε=0 and d=0 any strictly positive h with a nonblind measurement suffices. For ε>0 and d=0 no subluminal design in the stated class guarantees an exact point.

## F04 · When the total density is absent

Drop E entirely and measure one collinear reading at h>0. Its form Y=q₊A+B/q₊ supplies one equation for two positive populations. For q₊=1/4 and Y=4 J/m³ the preparations (A,B)=(16,0),(12,1/4),(8,1/2) in J/m³ all fit exactly. They include a pure beam and two distinct energy rest frames. A high boost and zero instrumental error cannot separate them using this scalar alone. If E is constrained to an interval, intersect the corresponding strip with the physical cone and the actual preparation bounds instead of replacing E by its midpoint as an exact number.

Two calibrated channels with distinct coefficient ratios suffice for the populations. For the opposed velocities ±h write q=q₊<1 and y₊,y₋ the readings. The determinant q²−q⁻²≠0 gives

    B=(y₊/q−q y₋)/(q⁻²−q²),     A=(y₋/q−q y₊)/(q⁻²−q²).

At equal absolute tolerance ε the independent worst excursions before imposing positivity are ε(q⁻¹+q)/(q⁻²−q²)=ε/K for **each** population. Opposite-signed raw errors maximize the shift in B and induce the opposite shift in A. The endpoints are attainable at a sufficiently interior preparation. Equal common errors change the inferred E instead. Positivity or additional density priors can truncate the estimate and correlate the endpoints.

An exact minimax cross-check without a calibrated total uses the unknown nuisance A itself. Every allowed receiver has coefficient difference 4Γ² b_x of magnitude ≤K between its two beam responses. For any interior (A,B), the pair (A±ε/K,B∓ε/K) has indistinguishable central readings, provided both remain in the permitted cone. Even with many detectors, the B half-width cannot be uniformly smaller than ε/K in the unrestricted positive class. The signed pair above attains this bound. This is an absolute concentration test. The sharp interval in F05 uses the fixed-total branch only.

## F05 · Which rest directions are truly resolved?

At exact E and 0<l≤B≤r≤E/2 the unique boost has signed rapidity η(B)=ln[(E−B)/B]/4. It decreases with B, and

    |η′(B)|=E/[4B(E−B)]

is nonincreasing up to E/2. For any feasible interval [B_low,B_high] inside the prior the exact rapidity interval is [η(B_high),η(B_low)]. Its greatest possible width with the best bounded probes is reached by the leftmost admissible interval [l,l+W*], since the magnitude of the derivative is largest there. That interval can actually be hidden by reporting the values at l+W*/2. Consequently the sharp worst width is

    W_η=(1/4) ln[(E−l)(l+W*)/(l(E−l−W*))].

The optimal minimax error in collinear **relative rapidity** is W_η/2 using the midpoint of the recovered rapidity interval. For the pair of endpoints their relative speed fraction is tanh W_η, and the maximum relative speed fraction against that midpoint is tanh(W_η/2). The minimax estimator for additive laboratory velocity error would use the midpoint in β instead. If l=0 and r>0 with ε>0 the compatible interval can include a pure beam with no timelike rest direction and positive beams with arbitrarily large rapidity. If l=r=0 there is only the pure beam. At exact ε=0 and a nonblind receiver one can classify each pair exactly, including the zero edge. At h=0 only the prior remains. Allowing B>E/2 would require testing both ends for the widest rapidity interval.

For a dimensioned witness choose E=17 J/m³, h=3/5, ε=15/128 J/m³, l=1/16 J/m³ and r=1 J/m³. Then K=15/4, W*=1/16 J/m³. A forward report y=589/128 J/m³ has center B_c=3/32 J/m³ and endpoints 1/16 and 1/8 J/m³. The corresponding rapidities are ln 271/4 and ln 135/4, meaning (ln 271)/4 and (ln 135)/4. Thus W_η=ln(271/135)/4. This is a synthetic exact design check without empirical performance claims. For a strict finite calibration step, the forward coefficient of E at h=3/5 is 1/4 versus 4 on the backward arm. An independent uncertainty of 1/16 J/m³ would contribute 1/240 J/m³ in the forward inversion and 1/15 J/m³ in the backward one. These contributions require a calibrated uncertainty budget. They do not enter the fixed-E width.

2026-12-25 UTC, 02:55. A tentative claim that the forward sign is always preferable failed at fixed E, where the slopes differ only by a sign. Retained the radiation pair with an unmeasured E as the single-channel failure. The sharp worst-width proof uses adversarial bounded errors and one common stationary state.

**Next branch.** Under an independently calibrated fractional error plus a density-dependent saturation limit, which signed speed balances faint-beam amplification against sensor range? Add unequal errors on the two receivers and compare with a separately measured stationary density. Unknown beam opening angles would introduce a distinct angular inverse.

2026-12-25 UTC, 02:56:09. The signed contraction, exact speed threshold, missing-total witness, calibrated pair and rational rapidity-ratio control passed. The minimax proof uses the hand comparison of indistinguishable endpoint records.
