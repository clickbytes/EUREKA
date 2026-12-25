# R373 · Can a measured rest direction belong to the state?

E-328 · Conditional · [plan](PLAN.md) · [checks](check.py) · [ORR journal](../ORR/JOURNAL.md). Base b9ea2da, EUREKA input cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. A local mathematical control. No identification of this field with physical STO matter is assumed.

**Progress, 2026-12-25 UTC.** 02:39:32 read plan and [R369 correction](../R369/review.md). 02:39:44 rejected a family consisting solely of linear profiles. Their timelike rays can all be rotated into one another by boosts. Chose a second solution with nonzero shear to test the stronger criterion even on the timelike branch. 02:40:44 completed the local pair and detector comparison. 02:41:09 `.venv/bin/python -B experiments/R373/check.py` passed. The conformal connection argument and admissibility interpretation require hand review.

## F01 · What may vary?

The [opening definition](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) asks whether a statement survives the admissible changes of description. The [stronger structural rule](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle-as-a-selection-rule) excludes any fixed structure beyond the causal class. A field also counts as absolute there if all solutions are locally equivalent. [R369](../R369/NOTES.md) used a prescribed ray for its first test. That ray fails the stronger rule. Simply renaming it a field or varying one constant direction among solutions would leave this objection open.

Take a four-dimensional flat conformal patch with metric representative g of signature (−+++), coordinates (t,x,y,z) all in metres, t equal to c times ordinary time. The only prescribed background is the causal class. Time orientation is used for detector motion. There is no prescribed preferred inertial congruence, scale, boundary source or clock field. The timelike ray will be unoriented. Use a dimensionless scalar φ, compactly supported variations within the patch, and

$$
X=-g^{ab}\partial_aφ\partial_bφ,\qquad
I=\int \sqrt{|\det g|}\,X^2\,d^4x.
$$

This trial functional is dimensionless. It chooses a dynamics to test a logical possibility. It is not derived from STO. Since δX=−2∂ᵃφ ∂ₐδφ, integration by parts gives δI=4∫√|det g| ∇ₐ(X∂ᵃφ) δφ d⁴x. The equation is ∂ₐ(√|det g| X∂ᵃφ)=0. Under a pointwise positive rescaling g→Ω²g with φ fixed the current density acquires Ω⁴Ω⁻²Ω⁻²=1. Thus the equation needs no preferred metric representative. Diffeomorphisms transport the fields and the equation. No renormalization parameter enters the classical construction.

On X>0 take the ray of −∂ᵃφ. A unit representative n=−∂ᵃφ/√X has norm −1 and scales as Ω⁻¹. The sign of n will drop out. For X=0 (constant field or null gradient) and X<0 no timelike reading is assigned. These branches solve the equation for affine profiles too. They remain outside the timelike inverse. The argument needs no crossing through the degenerate X=0 surface.

## F02 · Two solutions inequivalent even locally

Use the same open domain t>|x|. Let ρ=√(t²−x²). The common patch makes the derivatives regular, with no assertion about continuation at ρ=0.

1. φ₁=A t, A>0 in m⁻¹, has constant current. The corresponding unit n₁=(1,0,0,0) has zero velocity gradient.
2. Seek φ₂=f(ρ). Then ∂ᵃρ=−(t,x,0,0)/ρ and X=f′². The divergence equation reduces to (f′³)′+f′³/ρ=0. Thus f′=Bρ^(−1/3) with B>0 in m^(−2/3), and φ₂=(3/2)Bρ^(2/3) up to a constant. The unit direction is n₂=(t,x,0,0)/ρ. The parameters A and B label profile data. Neither is fixed by the law.

Nonconstant components alone would be insufficient. For unit n define h_ab=g_ab+n_a n_b and K_ab=h_a^c h_b^d ∇_(c n_d). Its trace-free spatial part is σ_ab=K_ab−h_ab tr(K)/3. In the flat representative, n₂ has a unit orthogonal direction m=(x,t,0,0)/ρ. Direct differentiation gives ∂ₐn₂ᵇ=mₐmᵇ/ρ. The three expansion eigenvalues are (1/ρ,0,0). Thus σ_ab σ^ab=2/(3ρ²)>0 everywhere on this patch. It vanishes identically for n₁.

To test a change of representative, the connection difference is δᶜₐ∂ᵦlnΩ+δᶜᵦ∂ₐlnΩ−g_ab∂ᶜlnΩ. Since n'_a=Ω n_a, projection gives K'_ab=Ω(K_ab+h_ab nᶜ∂ᶜlnΩ). Removing the trace yields σ'_ab=Ωσ_ab. Vanishing shear therefore survives local conformal changes as well as coordinates and ray reversal. The two **rays relative to the causal class** are locally inequivalent. Straightening a vector field by a coordinate choice transports the cones too. No extra preferred metric was used for this distinction.

## F03 · Change only the detector

At one event a test detector carries a timelike unit u and three orthonormal spatial axes eᵢ. Assume it can sample the same scalar channel on nearby marked events and take directional derivatives with equal proper length steps, using c times the proper time step for the temporal direction. Backreaction and finite resolution are excluded. Write Dᵤ=uᵃ∂ₐφ and Dᵢ=eᵢᵃ∂ₐφ, in m⁻¹. The ratio

$$
s=\frac{\sum_i D_i^2}{D_u^2}=1-\frac{X}{D_u^2}
 =1-\frac{1}{[g(u,n)]^2}
$$

is observable under this measurement assumption. A common scalar gain cancels, as does a common change of length unit. One and the same sampler can be used across axes in repeated preparations. Independent unknown axis gains would invalidate the inference. Equal length and time calibration is an explicit detector input, obtainable in the flat representative by round-trip light timing with one clock and an inertial array. The time derivative cannot vanish on X>0. The ordered samples are unchanged by event relabelling and changing the common clock parameter with its conversion to proper steps. Each orthonormal derivative rescales by Ω⁻¹. The comparison needs no universal absolute rate or matter response coefficient. A single ratio s gives a speed magnitude. Retaining Dᵢ/Dᵤ also gives the signed direction of motion relative to the ray, except at rest.

In φ₁, u=(1,0,0,0) gives s=0. At the same event use u′=(5/4,3/4,0,0) with e₁′=(3/4,5/4,0,0). The two derivatives are 5A/4 and 3A/4, so s=9/25. Rotating the apparatus while keeping u fixed preserves the sum. A direction can be measured even when the law prescribes no such direction.

## F04 · Transform the entire solution

For a Lorentz isometry L take φ′(x′)=φ(L⁻¹x′), and u′=Lu, eᵢ′=Leᵢ at x′=Lx. The field derivative transforms as a covector, so the contractions Dᵤ,Dᵢ agree separately. In Cartesian coordinates the current transforms as a vector and its divergence as a scalar. Consequently the transformed field solves the same equation on the transported patch. This derives the symmetry for the selected equation. The same calculation describes passive coordinate rewriting if only the chart changes. Physically transporting both state and detector requires access to the transformed initial data. No controllability follows from the chain rule.

## F05 · Observe or intervene

In the homogeneous solution every local value of s for arbitrary detector motion also fits a prescribed uniform direction from R369. A record of this one response in that state cannot distinguish these origins. Measuring a shear pattern as in F02 would reject a **parallel** prescribed ray. An arbitrary fixed textured background could still be chosen to copy one history.

A sharper comparison uses the same apparatus u=(1,0,0,0) at p=(5L,3L,0,0), L>0 an arbitrary length used to specify the event. In φ₁ it records 0. In φ₂ it records x²/t²=9/25. Choosing B=A(4L)^(1/3) makes X=A² at p in both runs. The difference survives even with this matching. Changing field data while holding u and all other detector inputs fixed would distinguish these two responses from a law depending only on u and a fixed ray at the same event. This is a thought experiment with two preparations, requiring independent control of data. It supplies no operational reset of a spacetime event and no experimental evidence.

**Open branch.** Can one prepare both germs by varying bounded initial data away from the receiver while keeping the local calibration fixed and remaining on X>0? The explicit profiles alone do not prove this. Another issue is whether any actual STO matter observable realizes the derivative detector. The construction tests the absolute-structure criterion on the added field and its ray relative to the causal class. It does not supply the other STO postulates, a material detector theory, or an inference of full relativity from the opening definition.

**Result.** A variable field can select a locally measurable rest ray with σ²=0 or σ²=2/(3ρ²) in the flat representative. Full transformation preserves s, whereas movement through fixed data can change s by 9/25. The structural restriction on absolute directions leaves these state-dependent readings possible.
