# R403 · Are equally possible branches equally probable after a boost?

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-358 · conditional E1. Pinned dependencies in the plan. [Complete candidate action](../R384/NOTES.md) · [report separation](../R393/NOTES.md) · [tagged collision](../R395/NOTES.md). Use finite classical conditional probabilities. No wave amplitudes, empirical count samples or quantum measurement law are required.

2026-12-25 UTC, 02:56. A first argument transported both outgoing branches and stopped. The same two labels can carry infinitely many different normalized weights. The test therefore needs a law for the weights as well as a space of histories.

## F01 · Mark the branches and carry the inputs

Take a class of preparations d with a fixed set B of physical inputs, candidate outcome labels y and one measured run per preparation. In the collision control use the two tagged species A,B with equal positive mass m in a 1+1 flat chart and incoming timelike momenta p_A,p_B in kg m/s. They meet at a marked event. Assume two distinct physical branches when p_A≠p_B. Branch T transmits p_A and p_B on their own labels. Branch E exchanges the momenta carried by the two species. Each preserves the future shells and the four-momentum sum. The tags allow discrimination by a prepared receiver. At equal incoming momenta both outgoing configurations agree, so a separate tag would be needed to retain a two-outcome detector. Exclude that case from the two-branch inverse.

Transport all momenta, vertex data, preparation tags and the readout tetrad by an active boost g on the blank plane. For this geometry each allowed outgoing branch has the corresponding boosted continuation. Its T or E tag remains the same. In the notation of [R384](../R384/NOTES.md), the sets of allowed outputs S obey

    S(gd)=g S(d).

Assume these finite sets are nonempty and each element in S(d) has strictly positive probability. Thus the support of a conditional experiment is exactly its set of allowed branches. Without positivity an allowed zero-weight outcome may never appear. The membership statement above concerns histories, regardless of which weights they have.

## F02 · Support alone leaves a missing rule

Compare two preparations d₀,d₁ where d₁ is obtained by the candidate boost from d₀. Take the positive rational distributions over (T,E)

    K(d₀)=(3/4,1/4),      K(d₁)=(1/4,3/4).

Both have identical support and total probability one. A transport preserving T and E fails to carry these weights because the probability of T differs by 1/2. If the detector measures unordered outgoing momentum only, both give the same total four-momentum as the input and the texture of the outcome selection is lost. A passive renaming of T and E in only the second experiment would spuriously restore equality. Proper comparison must transport tags and their specified physical meaning.

For a concrete family extending the witness to a continuum add the fixed timelike unit n of [R395 F04](../R395/NOTES.md) to a trial probability law. Let U=(p_A+p_B)/√[−(p_A+p_B)²] and set

    K_n(T|d)=3/4 for −U·n≤11/10,    K_n(T|d)=1/4 otherwise,
    K_n(E|d)=1−K_n(T|d).

For U=n and the boosted U′=(5/4,3/4) at n=(1,0) the witness is realized. Both outcomes remain possible at both velocities. Moving n as part of the full history would keep −U·n fixed. Holding it in a universal law adds fixed structure beyond the cone and violates the [STO structure rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule). This toy law is an implication test on support data. It supplies no proposed STO coupling. The preferred input can enter a probability assignment even when it is absent from the allowed branch list. A bath with independently variable n can also generate a state-dependent rate contrast. Its equation, data and preparation must be transformed in a law comparison.

## F03 · The required probability assumption

For an explicitly stated experiment class take K_B(y|d)≥0 with Σ_y K_B(y|d)=1 at each admissible input. Include a recorded failure outcome if the device can fail. The finite statistical naturality condition is

    K_{gB}(gy|gd)=K_B(y|d)

for all transported backgrounds, inputs and outputs, with a bijection of labels. It implies equality of the probabilities for every transformed subset of outcomes by summation. Conversely applying subset agreement to every singleton gives this kernel law. At fixed B it applies to the stabilizer of B. The argument needs an action on candidate conditioning inputs, including outcomes assigned zero weight, with a declared rule defining the preparation domain. Unavailable inputs outside that domain need a transported admissibility premise as in R384.

An equivalent test in a finite positive class uses any unnormalized weights W_B(y,d)>0 on each allowed support. Put Z_B(d)=Σ_{y∈S_B(d)} W_B(y,d). If the supports transport correctly, normalization gives probability transport precisely when

    W_{gB}(gy,gd)=a(g,B,d) W_B(y,d),     a(g,B,d)>0 independent of y.

Necessity follows with a=Z_{gB}(gd)/Z_B(d). Sufficiency follows by cancellation. A common positive multiplicative factor may depend on the preparation. A branch-dependent factor generally changes odds. With a zero weight the same test still requires mapped zeros and finite nonzero total. If every weight vanishes the conditional law is undefined. A scale representative normalization cannot determine the missing relative odds.

As a constructive sufficient law on the two tags choose W_T=1 and W_E=−p_A·p_B/(m²c²), a dimensionless Lorentz scalar at least one for future unit massive momenta. Timelike interior and finite energies ensure a positive finite sum. Contracting both boosted momenta gives the same weights and normalizer. This verifies naturality for this stipulated kernel by direct contraction. Nothing about support alone selects this weight instead of another positive scalar function.

Multiple stages require the condition at every transition given its complete conditioning history. Multiplying conditional factors along a finite path then proves that the path probabilities transport. If earlier outcomes are ignored but actually influence the next step, checking only one-step marginal frequencies would miss that memory.

## F04 · Which detector records test those weights?

Let M(o|d,y)≥0 be a detector response with Σ_o M(o|d,y)=1, including losses, and O the resulting report kernel

    O(o|d)=Σ_y M(o|d,y) K(y|d).

Specify how reports transform. If M(go|gd,gy)=M(o|d,y) and K transports, substitution of y′=gy gives O(go|gd)=O(o|d). The converse requires separation of probabilities, a premise beyond [separation of individual histories](../R393/NOTES.md) with a deterministic detector. For a known response matrix at fixed d, let v_y=K(gy|gd)−K(y|d). Its components sum to zero. Then the report discrepancy, in the same tags, is Mv. On an unrestricted finite probability simplex with positive interior, Mv=0 implies v=0 for all such perturbations exactly when the columns are linearly independent. In fact column sums equal one, so any kernel vector already has zero sum. A nonzero such vector can be added and subtracted at small amplitude to an interior distribution. Distinct individual response columns alone do not ensure linear independence. A three-state response with third column the average of the first two has three distinct columns yet cannot distinguish those two mixture descriptions.

For two branches suppose M records a bit with correct tag probability 1−r and flip probability r, 0≤r≤1. Then

    P_record(T|d)=r+(1−2r)K(T|d).

The observed difference in F02 has magnitude |1−2r|/2. For r=1/2 the detector erases all contrast, even at complete coverage. For r=1 a known inverted channel is perfectly informative. With distinct known r near 1/2 inversion amplifies error by 1/|1−2r|. A constant detector returning only the unordered marked-pair total for one fixed input also erases the entire branch contrast. Calibration tied to the apparatus must be transported. A detector gain change between preparations can produce a false kernel shift.

## F05 · How do preparations and finite counts enter?

Let π(d) be a normalized preparation distribution. The joint probability is π(d)K(y|d), and an untagged outcome has marginal Σ_d π(d)K(y|d). Given a covariant law for K, carrying the preparation weights to π′(gd)=π(d) makes the full joint weights transform. Conversely a symmetry of the joint distribution implies the preparation weights transport by summing over y. Division by π(d)>0 then gives the kernel test only on occupied preparations. A zero-weight preparation leaves its conditional law untested. If π is kept fixed in lab axes while its physical image differs, the marginal comparison can change even with a fully covariant conditional law.

For instance, take two preparation labels + and − exchanged by reflection, with signed reports + and − also exchanged. A deterministic matching report has a covariant kernel. Preparation weights (3/4,1/4) held fixed favor the plus channel, so the lab marginal fails reflection. Reflecting the actual ensemble as well restores the transported distribution. Conversely, for the hidden F02 law with equal preparation weights the combined T probability is 1/2 and equals the constant model with K(T|d)=1/2. Counting without preparation labels hides the discrepancy. Identical supports and a symmetric ensemble average fail together.

For finite samples take N≥1 independent, identically prepared tagged trials at each of d₀,d₁, independent across the two groups. Let the observed fractions be p̂₀,p̂₁ and D=p̂₀−p̂₁. For the bit detector with stable r and no unknown gain,

    E[D]=(1−2r)[K(T|d₀)−K(T|d₁)],
    Var(D)=[p₀(1−p₀)+p₁(1−p₁)]/N ≤ 1/(2N),

where pᵢ are the actual bit probabilities. The variance follows from a zero-one indicator squared equalling itself and independence. Since E[(D−E[D])²] bounds q² times the probability of a deviation at least q>0,

    Pr(|D−E[D]|≥q) ≤ min(1,1/(2Nq²)).

For an ideal detector r=0 and the constructed 1/2 contrast, take an illustrative test rejecting the equal-weights null at |D|≥1/4. The false rejection probability is at most 8/N, and the missed detection probability for the stated alternative is at most 8/N since any accepted value would differ from its true mean by at least 1/4. With N=160 per arm these conservative bounds are 1/20 each. The two error probabilities concern different possible preparations of the statistical law. They do not assign posterior odds or describe actual measurements. At N=0 there is no frequency estimate. Correlated trials, rejected pulses, unknown r, background variation and run selection can all change the bound. For r=1/2 the proposed contrast is zero at every N.

2026-12-25 UTC, 02:57. The equal-support proof failed at F02. Revised the physical countercontrol to distinguish a fixed law ray, disallowed by the structural rule, from the transported state of a bath. Kept the pairing ambiguity when labels are discarded.

**Disposition.** A statistical law must assign weights to complete transported preparations and outcomes. Covariance of complete admissible sets [R384](../R384/NOTES.md) and coverage of the accessible reports [R393](../R393/NOTES.md) give no numerical weights by themselves. If the objectivity requirement is extended to the full conditional probability predicate, the probability symmetry follows for its fixed-input automorphisms. That extension adds an explicit statement about physical chances.

**Next branch.** Under bounded detector asymmetry and imperfect preparation transfer, what quantitative probability discrepancy survives a known channel? Vary the bath independently, then drop direct access to unsuccessful trials and test selection bias in an actual tagged protocol.

2026-12-25 UTC, 02:57:39. The first run failed direct equality on an unexpanded two-entry vector with common symbolic weight a. Compared the simplified zero difference instead. The unchanged scale-cancellation control and all other exact fixtures then passed. Statistical confidence bounds are hand calculations, with independent trials as an additional hypothesis.

2026-12-25 UTC, 02:59. The check of probability normalization uses a positive finite sum before and after each rescaling. An unnormalized zero measure would violate the model.
