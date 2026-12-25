# R393 · Can observed report symmetry be lifted to possible histories?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-348 · conditional E1. Dependencies pinned in the plan. [Orbit separation](../R365/NOTES.md) · [history criterion](../R384/NOTES.md). The input here is a **joint** record map, which may include the control setting, an apparatus status and several measured outputs from the same run.

2026-12-25 UTC, 02:51. The first proposed sufficiency test separated reports only on accepted preparations. Testing a transported candidate can leave that set. Retained this failed premise as an explicit control.

## F01 · Fix the inputs before selecting an action

Let B include all fixed inputs, domains, assigned external devices, orientations, boundary data and calibration laws. Let H be a class of **candidate** complete histories on that domain, including candidates the law rejects. If mere representation changes are gauge, first take their quotient and require the detector and proposed transports to descend to it. Then points of H represent the physical distinctions at stake. Let S⊆H be the allowed histories and P⊆S the histories accessible to the stated preparation and observation protocol. They need not be equal.

Specify in advance an action of a group G of physical candidate transformations that preserve B. Each g acts invertibly on H and on the report space Y, by a rule denoted ρ_g for reports. A detector O:H→Y is defined on **all candidates**, so O(gx) is meaningful even when gx fails the law. This requires an independently argued measurement model or controls outside the accepted preparations. The covariance premise is

    O(gx)=ρ_g O(x)     for every x∈H.

Here the action need not be a law symmetry to be tested. For example take ideal planar trajectories of marked bodies with one calibrated clock and rotate their initial positions and velocities around a common origin. A calibrated camera in fixed axes should report the rotated vectors under that preparation change if no aperture or unseen selection interferes. This claim about the measurement map is separate from the statement that each rotated trajectory is physically allowed. A hardware obstruction to rotation belongs in the apparatus specification. A passive change of basis moves the labels and axes together. A physical preparation change concerns another candidate with the same fixed protocol. A record-only convention chosen after inspecting S could trivially make every displayed output invariant and would evade this test.

## F02 · Which separation is needed?

For A⊆H define its report saturation

    Sat(A)={x∈H : O(x)∈O(A)}.

This is the union of complete inverse fibers touching A. It contains A. The target property S=Sat(S) says membership in the law is fully decided by the report. Equivalently no allowed and rejected candidate have identical records. Injectivity on **all** candidates implies this property for every S. It can be more than necessary. A coarse detector distinguishing negative and nonnegative signed positions could decide a sign-based acceptance rule without reconstructing the exact position. The symmetry test additionally requires the detector action to respect the proposed group. One can instead use a coarse speed magnitude with spatial rotations and a speed cutoff when equivariance is required.

An independent example is the [R365 spectrum](../R365/NOTES.md) with three tagged positive frequencies in one beam. Identify numerical triples modulo one common unit rescaling. With the two measured ratios r=ν₂/ν₁ and s=ν₃/ν₁, every candidate on this quotient is uniquely identified by (r,s). The assertion depends on the specified target. Adding a separately calibrated reference frequency makes the old quotient inadequate for separating the enriched records. Suppressing one of the two ratios merges triples with distinct third lines. A claim of separation must say what it treats as the same history.

## F03 · Exact range theorem

For any A⊆H equivariance gives

    Sat(gA)=g Sat(A).

Indeed, O(x)∈O(gA) is equivalent by equivariance and invertibility to O(g⁻¹x)∈O(A). The observed-by-all-lawful-histories range obeys O(gS)=ρ_g O(S). Thus invariance of O(S) under every ρ_g is equivalent to invariance of Sat(S) under every g. If S=Sat(S), equality of the report ranges is equivalent to actual symmetry gS=S. Directly, for x∈S and invariant report range choose y∈S with O(y)=ρ_g O(x). Then O(y)=O(gx). The separation premise places gx in S. Repeating for g⁻¹ supplies the other inclusion. No inverse of the apparatus needs to be computed.

For calibrated positive ratios in the spectrum class, take the operation physically exchanging lines 2 and 3 while the receiver's channel tags stay fixed and B permits this candidate transformation. The report action swaps r and s. Suppose the only allowed positive triples have r+s≤5. Then reports are exchange symmetric. Separation on the quotient proves closure under this swap. This illustrative law was stipulated to test the implication. A common relabelling of both lines and receiver tags would instead represent a single run.

**Failed inverse.** Let H={L,R}×{0,1}, where L,R label two physical preparations and j=0,1 an unreported internal record. The action exchanges L and R, leaving j unchanged. The detector returns the preparation alone with the exchange action. Take S={(L,0),(R,1)}. Reports are equivariant on the full candidate family. Their observed range is {L,R}. O is even injective on S. But (L,0) transports to (R,0), a rejected candidate whose report is already represented by (R,1). Thus injectivity on the accepted set alone fails. An identity law on the hidden mark would be an extra structure to audit under [STO](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule). This example tests an inference from reports, with no claim of admissibility under that independent restriction.

## F04 · Missing preparations and missing joint records

Suppose only P is reached. If the calibration is equivariant and O(P) invariant, the guaranteed conclusion is g Sat(P)=Sat(P). Under injectivity on H this yields gP=P. To infer gS=S from the same range evidence one sufficient pair is O(P)=O(S) and S=Sat(S). Then S=Sat(P). The first equality concerns coverage of all allowed reports. A missing allowed history sharing an accessible report need not matter when the saturation premise is justified. Conversely an unobserved, distinct report can conceal failure even with a perfect camera.

For instance let H contain four distinct tagged runs (L,0),(R,0),(L,1),(R,1), and take O the identity. The apparatus can produce P={(L,0),(R,0)}. Consider the two candidate laws

    S₁=H,    S₂=P∪{(L,1)}.

The measured outputs of P agree and are closed under exchange. The second law rejects the partner (R,1) of its unobserved run while the first accepts it. Here the preparation limit is in access. Turning an inaccessible run into a permanent law prohibition would be a change of hypothesis. Conversely take the symmetric S₁ but P={(L,0)}. Its observed asymmetry alone does not reject the law. State preparation and detector failure channels must be included if one wants symmetry predictions for actual experiments.

Even complete coverage of each separate channel's range may lose the required correlations. For the joint identity records in S={(L,0),(R,1)}, both marginals coincide with those of H. The joint record range fails exchange closure. An image listing the two marginal sets loses the pairing information. A law can be tested only on the joint records actually compared, including control tags and all recorded failures.

A separate failed premise keeps the full report bijection but assigns the wrong transformation law. Let H={a,b,c}, g exchange a,b and fix c. Let O be the identity while ρ_g exchanges b,c and fixes a. For S={a}, apparent report symmetry holds under the proposed ρ, but O(ga)=b differs from ρ_g O(a)=a. Correct calibration of how the report transforms is necessary before using a range test.

## F05 · How close is finite resolution?

Assume dimensionless normalized metrics d_H,d_Y with independently specified scale divisors, nonempty S, and a fixed transformation g. Use the directed excess e(A,B)=sup_{x∈A} inf_{y∈B} d(x,y). The Hausdorff discrepancy is the larger of e(A,B) and e(B,A). Assume for all x,y∈H an inverse stability estimate and a bounded equivariance defect

    d_H(x,y) ≤ K d_Y(O(x),O(y)),     K>0,
    d_Y(O(gx),ρ_g O(x)) ≤ δ_g.

Here d_H must see the distinctions in the chosen target. If a pair collapses, the inverse bound is inadmissible on that domain. Let D be the nonempty set of reported readings, with d_Haus(D,O(S))≤ε in the Y metric. This includes both acquisition error and coverage of the entire allowed range. Let ρ_g be L_g-Lipschitz and let d_Haus(ρ_g D,D)≤ζ_g. By chaining four comparisons,

    d_Haus(O(gS),O(S)) ≤ δ_g + L_g ε + ζ_g + ε,
    d_Haus(gS,S) ≤ K [δ_g + (1+L_g)ε + ζ_g].

The first step pairs O(gx) and ρ_g O(x) for each x∈S in both directions. The second transports the range error through the known report action. The third uses the measured discrepancy, and the last returns to the full allowed range. Pulling back both directed distances through K gives the second line. Nonattained infima are handled by arbitrarily close approximants. For isometric ρ_g with perfect equivariance and a symmetric recorded set the bound simplifies to 2Kε. Closedness of the compared sets is needed to infer exact equality from zero Hausdorff discrepancy. An exact set equality in F03 had no such requirement.

Here is a sharp finite check. In dimensionless history coordinates x∈ℝ use g x=−x, O(x)=x/K and the matching report reflection. For S={Kε} and D={0}, the measurement and coverage discrepancy equals ε. The true two singletons differ by 2Kε. The measured set is exactly symmetric. If the inverse condition is dropped, even a smooth bijection x↦x³ near zero gives singleton histories at ±ε^(1/3) producing reports ±ε. The distances scale as 2ε^(1/3), much larger than 2ε for small ε. A known inverse modulus could replace K. On unbounded domains an injective detector x↦x/(1+|x|) can also merge near-saturated preparations within arbitrary finite error.

If the physical histories are known to have a minimal nonzero mutual distance m>0 on the candidate set, a strict upper bound below m forces exact equality of the two sets. The equality threshold can leave two distinct candidates as in the singleton example. If the finite data represent only O(P), apply the bound to P instead unless O(P) is itself a verified net for O(S). Without a coverage bound on inaccessible records, no such extension is licensed.

2026-12-25 UTC, 02:52. The finite estimate required coverage in both directions and a bound on the candidate inverse. A first range-only argument had incorrectly omitted both hypotheses. Exact finite controls retain the hidden-mark and inaccessible-run witnesses.

**Scope and next branch.** [R384](../R384/NOTES.md) derives action on histories from naturality of the whole candidate predicate over transported inputs. The present argument instead starts at one fixed B and imports covariant readout, sufficient resolution and coverage. None of these supplies the naturality premise on other background orbits. STO's [definition of objective records](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) and [stronger structure restriction](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) must be assessed separately. Test next whether finite pulse records plus an independently derived equation give a quantitative inverse modulus on *reachable* states. Then ask which outcomes remain missing even with all those preparations.

2026-12-25 UTC, 02:52:44. The four-candidate saturation check, inaccessible preparation witness, incorrectly assigned transformation and finite-resolution example passed. The error bound uses the separate hand argument on complete candidate fibers.
