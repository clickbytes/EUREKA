# R376 · Reconstructing radiation stress with moving energy probes

[Plan](PLAN.md) · [Exact controls](check.py) · [Journal](../ORR/JOURNAL.md) · E-331 · conditional E1. Pinned inputs in the plan. [Six-channel precedent](../R366/NOTES.md) · [Energy-frame theorem](../R371/NOTES.md). The measured state is local stress, with the angular distribution left unknown.

2026-12-25 UTC, 02:42. Chose pointwise energy readings with a common calibration. Testing the usual component count requires showing that positivity still admits the hidden perturbations.

## F01 · Detector and nine-dimensional linear space

At a fixed event use signature −+++, x⁰=ct, future timelike unit u=(Γ,Γb), b=v/c, |b|<1. Data are energy densities Y(u)=T(u,u) measured in J/m³ by ideal co-located test instruments. Each returns one scalar with known gain and velocity. Ignore backreaction, measurement noise and transport through the cell. Sequential readings require a repeatable field or a verified stationary region. Integrating a one-sided incident flux without angular correction is a different instrument. No source, cavity stress or detector matter enters the radiation tensor.

Write the symmetric contravariant array in one marked tetrad as

    T = [ e   jᵀ ],    tr P=e,     j=energy flux/c.
        [ j    P ]

Trace zero is an explicit input from null radiation. Energy, the three components of j and the six symmetric stresses less one trace constraint give nine independent real coordinates. For the linear inverse allow all such tensors. Test physical ambiguity separately on sums A(1,d)⊗(1,d) with A>0 and |d|=1. The covector dual to u is (−Γ,Γb), hence

    F(b)=Y(u)/Γ²=e−2b·j+bᵀPb.

All terms are energy densities. Rewriting the coordinates of the same receiver preserves Y. Probing a different velocity at fixed field changes the contraction.

## F02 · Why eight scalar readings can fail

Each reading is one linear functional. Fewer than nine fixed probes leave a nonzero traceless symmetric kernel H. For instance, arbitrarily many velocities restricted to the three coordinate axes see only diagonal stresses, missing every off-diagonal entry. Recovering a general tensor therefore needs at least nine. A dimension count on an unconstrained space by itself could fail on the physical cone. F04 supplies a positive interior witness, where small steps along every kernel remain physical.

## F03 · An exact minimum construction

Fix 0<h<1. Let a₁,a₂,a₃ be orthonormal spatial axes. Use the nine velocities in units of c

    0, ±h a₁, ±h a₂, h a₃,
    h(a₁+a₂)/√2, h(a₁+a₃)/√2, h(a₂+a₃)/√2.

Write Fᵢ±=F(±h aᵢ), Fᵢⱼ for the three tilted readings. Recover e=F(0). For i=1,2 take sums and differences:

    jᵢ=(Fᵢ− − Fᵢ+)/(4h),
    Pᵢᵢ=(Fᵢ− + Fᵢ+ − 2e)/(2h²).

Then P₃₃=e−P₁₁−P₂₂ and j₃=(e+h²P₃₃−F₃+)/(2h). Finally 2bᵢbⱼ=h² in each tilted reading. Thus

    Pᵢⱼ=[Fᵢⱼ−e+√2 h(jᵢ+jⱼ)−h²(Pᵢᵢ+Pⱼⱼ)/2]/h².

These operations recover every input entry. Without the trace premise this design loses one dimension. For example changing P₃₃ by Δ, j₃ by hΔ/2 and each Pᵢ₃ by (1/√2−1/2)Δ for i=1,2 leaves every reading fixed. At h=0 all rows collapse to the same observation. At h=1 the moving observers become null. At small h pressure recovery subtracts nearby numbers and amplifies fixed absolute reading errors as h⁻². The design establishes exact identifiability with known gains and finite subluminal speeds.

## F04 · Can positive radiation realize the obstruction?

Consider the six signed coordinate rays and three rays (aᵢ+aⱼ)/√2 for i<j. Their nine dyads are independent. In a vanishing linear combination each off-diagonal stress kills the corresponding tilted coefficient. The remaining three flux entries kill the differences of each opposite pair and the three diagonal pressures kill their sums. Since there are nine generators, they span the traceless space.

Take all nine weights equal to 1 J/m³. Write a nonzero invisible perturbation H as the sum of those dyads with coefficients cᵢ in the same units. Choose ε>0 dimensionless so ε max|cᵢ|<1 J/m³. Both weight lists 1 J/m³ ± εcᵢ remain positive, give identical detector data and yield different stresses. The construction also defeats a deterministic adaptive scheme with fewer than nine readings. Run it at the strictly positive reference first. Perturb in the kernel of those actual rows. Identical replies force the same subsequent probes by induction.

For a concrete failed design omit the last tilted probe in F03. Put two equal opposite beams of 1 J/m³ per beam along (a₂+a₃)/√2 or along (a₂−a₃)/√2. Both states have e=2, j=0 and P=diag(0,1,1) on the diagonal in these units. Only P₂₃ changes sign between ±1. The eight retained readings match. The ninth reduced reading is 2+2h² for the first and 2 for the second.

## F05 · Do fewer readings determine the energy frame?

From recovered T solve T·u=−e(u)u with metric lowering on the contracted index, u²=−1 and u future. [R371](../R371/NOTES.md) proves existence and uniqueness for a finite nonnegative sum with two distinct populated directions. A single ray admits no such observer and vacuum admits every one. Degenerate spatial pressures can leave rotations unconstrained even with a unique time direction.

The eight-probe example in F04 fails to distinguish stresses while both frames happen to coincide. This first witness cannot settle the rest-direction question. Change it by adding a common beam along +a₂ of density 1 J/m³ to each preparation. The new j=a₂ in the chosen units. Reflection of axis 3 exchanges the two tensors. If they shared a unique rest velocity b, this reflection would force b₃=0. The mixed time-eigenvector equation is

    j−Pb=(e−j·b)b.

Its third row then forces b₂=0 since P₃₂=±1. Its second row would require 1=0. Therefore the measured frames really differ.

For any fixed set of fewer than nine probes a related universal obstruction holds. Choose nonzero H in their kernel. If H with one index lowered sent every timelike vector to its span in an open cone, all minors of [v,H·v] would vanish there. They are polynomials, so they would vanish for every v. Taking basis vectors and then pairwise sums forces H· to be a scalar identity. Its trace is zero, forcing H=0. Thus there are future unit vectors arbitrarily near any given one which are not eigenvectors of H.

Take the interior positive reference of F04. Boost the entire radiation state slightly so that its unique rest direction is one of those non-eigenvectors. This is possible by transitivity of proper future boosts on the timelike shell. The boost maps positive beam sums to positive beam sums and is invertible, hence preserves the open interior in stress space. A sufficiently small addition of εH stays inside the boosted nine-ray positive cone. Its original time vector cannot be an eigenvector now, since subtracting the two eigen-equations would give an eigenvector of H. The observations still coincide. Thus nine are also necessary for a universal rest-direction guarantee with a **fixed** design and the stated beams. Adaptive recovery of just the direction is a separate question.

**Next branch.** At a trial velocity several signed perturbations can detect stationarity of e on the unit shell. Can an adaptive energy-only design recover an exact rest velocity with fewer than nine scalar readings? Keep the positive cone and contrast exact reconstruction with a bound on rest-frame uncertainty near a single beam.

2026-12-25 UTC, 02:43:28. Exact check passed. The reduced-design determinant is 32h¹³ in the stated row and parameter order. The physical cone and variable-rest-direction arguments use the independent hand proof.
