# R402 · A moving collision state and two marked products

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-357. Base 42e4c2d. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. Development parents [R373](../R373/NOTES.md), [R379](../R379/NOTES.md), [R395](../R395/NOTES.md), [R401](../R401/NOTES.md). See the separate trial coupling in [R405](../R405/NOTES.md). This is a local conditional test law with a specified measurement. No microscopic scattering amplitude or new experimental result is proposed.

**Question.** Can a state distinguish two incoming speeds while a physical boost of the complete solution still preserves the rule? [R395 F04](../R395/NOTES.md) used a direction imposed universally. Replace it by the timelike gradient of a dynamical scalar and distinguish a labelled two-body outcome from an inclusive measurement.

## F01 · What changes with the conformal representative?

Take a four-dimensional time-oriented conformally flat patch, signature −+++, x⁰=ct,x,y,z in metres. Let φ be dimensionless and smooth and

    X = −g⁻¹(dφ,dφ)>0,    H=√X,    G=Xg,    n=−grad_g φ/H.

Here X has units m⁻². The unit timelike n is taken future pointing, requiring dφ increasing along future timelike paths on this branch. Either sign of the ray can alternatively be assigned by time orientation. Use [R373](../R373/NOTES.md)'s trial field equation ∇ₐ(X∂ᵃφ)=0 and [R401](../R401/NOTES.md)'s candidate G. Assume detector rays are timelike and the labelled probes can meet at a single event. The field extends smoothly over the local region, with no marker backreaction in this control. Physical preparation chooses initial field and probe data. Passive label changes transport their event association and all fields together.

For any Ω>0 smooth, g′=Ω²g gives X′=Ω⁻²X, H′=Ω⁻¹H, n′=Ω⁻¹n and G′=G. At the event let u_i be future g-unit velocities, i=A,B, and require equal strictly positive masses m at this event in a fixed representative. Product labels are observable and do not signify different masses. Define incoming vector momenta p_i=mc u_i and P=p_A+p_B in kg m/s, with p_i²=−m²c². These are local kinematic inputs. Their common positive mass scale cancels from the normalized center direction

    U=P/√[−g(P,P)],      R=−g(U,n)=dφ(U)/H ≥ 1.

The inequality follows by taking the rest basis of n where R is the timelike component of U. Equivalently, if W is any positive representative of the total momentum ray,

    R² = [dφ(W)]² / {X [−g(W,W)]}.

At the same event a change g→Ω²g cancels between X and the norm of W. An independent positive rescaling of W cancels as well. If the momentum channels scale equally under the change of convention then the total ray is unchanged. For example normalizing u_i by G gives u_i/H in units of metres since G describes squared dimensionless phase lengths. Contraction of U/H with n/H under G gives the same R. None of these transformations supplies an absolute mass in kg or a physical oscillator law. Changing only one incoming relative mass changes U physically.

## F02 · Declare the vertex predicate

Consider one isolated test vertex with two incoming and two outgoing timelike legs. The general left and right rays need no prescribed orientation beyond their labels. The incoming total satisfies

    −g(P,P)=2m²c²[1−g(u_A,u_B)] ≥ 4m²c²,

so U exists. Use a stipulated scalar threshold R_c=11/10:

    R ≤ R_c     p_A,out=p_A,in,      p_B,out=p_B,in,
    R > R_c     p_A,out=p_B,in,      p_B,out=p_A,in.

The equality case transmits. The decision depends on relative speed of the **pair center** and the local state. With β_rel in units of c, the second branch requires β_rel²>1−1/R_c²=21/121. This is a response law added to the test model. The scalar field supplies a ray, while the actual value of R_c and the two output options are imported. The rule is a discontinuous labelled map. Both branches keep the pair mass shells, positivity of energies and total incoming four-momentum exactly at the vertex. If p_A=p_B the exchange has no observational effect. If the masses differ, exchanging four-momenta while retaining the two masses generally violates a mass shell. The construction excludes that case.

A detector measures which outgoing tangent continues the incoming A tag, for example by resolving the marked paths immediately before and after the crossing. It needs no extra rod to distinguish identical from different rays, but does need a persistent label, a local incoming direction comparison and distinguishability at the vertex. An unordered calorimeter observes the same multiset of momenta on either branch. No source of work or momentum is measured by that distinction alone.

## F03 · Two admissible backgrounds and one unchanged incoming pair

Work near the origin in one flat representative. Pick H₀>0 in m⁻¹ and two profiles

    φ₁=H₀ x⁰,      φ₂=H₀(5x⁰/4−3x/4).

Both have constant current divergence zero. They agree in value at the origin. Both have X=H₀² throughout, so their proposed G and all geometric interval readings computed from it coincide. Their unit directions in laboratory components are n₁=(1,0,0,0) and n₂=(5/4,3/4,0,0). At the origin arrange

    p_A/(mc)=(5/4,3/4,0,0),    p_B/(mc)=(5/4,−3/4,0,0).

The two speeds are ±3c/5 with the same energy 5mc²/4 each. The total is (5/2,0,0,0)mc and U=n₁. Thus R₁=1 and R₂=5/4. The first preparation keeps A moving along +x. In the second it exits along −x. The marked momentum change in the second run is Δp_A=(0,−3/2,0,0)mc and Δp_B=−Δp_A. Each individual energy change vanishes in this chosen laboratory. A boost of the whole data set can change the energy component of an individual impulse, but the sum remains zero. A parallel detector measuring just the calibrated local energy of A in this laboratory misses the difference. A sign-sensitive tag survives.

For a replay challenge compare the field states at fixed incoming data, then change the motion of the pair at fixed field. In the homogeneous φ₁ state the common boost of the pair alone to U=(5/4,3/4,0,0) gives R=5/4, toggling the branch. If φ₂ and this same boosted pair are used together, U=n₂ and R returns to one. These are preparations on separate, matched patches. Counting different event labels on a single recorded crossing does not realize any of those changes. The example assumes access to both sets of gradient data. Controlled sources preparing these states and kinetic reaction channels are independent physical questions.

## F04 · What if the entire history is carried?

For an orientation-preserving, future-preserving Lorentz map Λ and translation b in the chosen representative, carry each event x to x′=Λx+b and set

    φ′(x′)=φ(x),    n′=Λn,    p_i′=Λp_i,    P′=ΛP.

The inverse transpose acts on dφ and Λ preserves the metric. Hence X′=X at corresponding events and the scalar current transforms as a vector. Its divergence is zero in the transported patch. Both G and its freely parametrized geometric curves carry along as tensors and paths. The normalized total becomes ΛU. Then

    R′=−g(ΛU,Λn)=R,      Λ(p_A+p_B)=Λp_A+Λp_B.

The two outgoing-channel choices are the identity and the transposition on the two tags' momentum list. A simultaneous linear transformation of both entries commutes with either permutation. Thus the transformed labelled outputs pass the same threshold rule whenever the incoming state is transported in full. At a threshold equality the branch convention travels too. This statement concerns the chosen test sector, including the free paths, field equation and vertex. A finite aperture, a fixed external field preparation, a background source or a laboratory time window must be transported, or the transformation must preserve it. Geometric transformation of the inputs alone cannot establish that the laboratory can prepare each transformed event history.

This addresses the distinction between the [STO description principle](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) and [the stronger structure rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule). A timelike gradient is solution data here. Although these two affine rays are related by a Lorentz transformation, [R373 F02](../R373/NOTES.md) supplies a second timelike branch with nonzero shear relative to the causal class. An extra absolute ray cannot be reinstated by constraining the field family to one locally equivalent orbit and calling its coordinates variable. In a boosted coordinate chart matching the same events, the channel ratios and paths describe the same physical records. Altering the detector state relative to the scalar changes the preparations.

## F05 · How far does the conservation check extend?

At the assumed ideal vertex the rule enforces

    Σp_in−Σp_out=0,    p_i²=−m²c²

on the incident and emerging particle legs. In these two uniform preparations the scalar stress obtained by varying the independent test action C∫X² dV is

    T_ab=4CX ∂ₐφ ∂ᵦφ + C X²g_ab

in action units for ℏ=1, with C the same coefficient as [R405](../R405/NOTES.md). If C is dimensionless and x⁰=ct uses metres, the corresponding physical density array is ℏc times this expression in J/m³. Its divergence is 4C∇ₐ(X∂ᵃφ)∂ᵦφ after cancellation of the Hessian terms. Thus the homogeneous control has zero field divergence. This calculation compares two separately prepared scalar backgrounds. Their lab energies need not agree. For n₁ and n₂ they equal 3ℏc C H₀⁴ and (21/4)ℏc C H₀⁴, respectively, in J/m³. The second value is 4×25/16−1=21/4 in these units. Matching X preserves rest density 3ℏc C H₀⁴. It leaves the lab-frame kinetic contribution of the material state free.

A local test limit can keep the prescribed background while the probe contribution tends to zero. For instance scale both equal positive probe masses by a common λ→0⁺ at fixed velocities as formal preparations, retaining the relative labelled response for each λ>0. All momenta and impulses then scale by λ. At exactly zero mass the timelike normalization cannot be inferred from that momentum. A local collision condition on finite test particles does **not** solve an interacting field theory or give a detector with unbounded precision as λ shrinks. The threshold is part of the test specification. In particular physical replacements of probe masses might change the threshold.

If probe masses instead originate from m=ℏ fH/c with fixed identical f>0, the local mass shell in any representative remains common. The material contribution of each trajectory to the action is −ℏ∫fH ds. [R405 F02](../R405/NOTES.md) gives its scalar variation. Even with equal momentum sums at a sharp vertex, the variation contains detector-dependent line terms. In the second preparation A can change its momentum through the field-selected branch with no net impulse to the rest of the pair-plus-unperturbed-state bookkeeping beyond the zero vertex sum. Adding actual coupling and a finite support for the interaction could create field stress exchange and recoil. Those contributions would require the joint balance of field, supports, vertex and particles. A complete calculation would specify a dynamical interaction producing the prescribed two channels, solve the perturbed fields and verify total conservation including boundary fluxes. Phase relabelling and local shell conservation supply no such solution.

This protocol gives no universal physical clock, material rest ether, or distinctive STO number. It tests a possible covariant response consistent with a state-dependent local direction. At X<0 the gradient selects a spacelike direction. At X=0 normalization fails, including a nonzero null gradient. Loss of time orientation prevents choosing future labels canonically. These branches require separate detector laws.

**Next branch.** Can a smooth interaction with local degrees of freedom transmit or swap internal marks while the unmarked stress is unchanged, and how do source terms from the two labelled paths cancel or survive when both species have identical f? In particular identical f and a pure permutation leave the total unlabelled line measure unchanged for this ideal crossing. That observation does not remove the incoming and outgoing stream sources already present in [R405](../R405/NOTES.md).

## UTC record

- 2026-12-25 02:57:22 · Read the frozen R402 and R401 plans while checking the R399–400 assignments. Retained the unsuccessful energy-only output channel. The unordered momentum multiset also fails to distinguish the two branches. Restricting to a labelled pair at one vertex avoids assigning a material clock law to the entire environment.
- 2026-12-25 02:59:24 · Ran `.venv/bin/python -B experiments/R402/check.py` from root. PASS R402 F01-F05: scalar ratio, local shells, marked swap, transported law, state energies. Read completed [R401](../R401/NOTES.md) and checked conversion H⁻¹U to its dimensionless phase parameter. G here denotes R401's h. F05 separates ideal shell balance from the material source in [R405](../R405/NOTES.md).
