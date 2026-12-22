# R166 · Arm 5: finite instantaneous caps admit a local alias

## Result and domain

For any finite set of distinct tilt-center pairs with subluminal signed boost vectors, a sufficiently small nonzero compensated `B=J` signal can be matched exactly by a smooth dominant split of one static dust total, including the full energy and three momentum channels. The same history works for all records; intersecting or overlapping cap planes do not obstruct the construction. The amplitude threshold depends on the finite geometry, the spatial baseline margin, the total energy, and the specified baseline. This is finite-record nonidentifiability, not the continuum obstruction of R165.

Let the static total have smooth density `w(x)>0` on neighborhoods inside `|x|<R`, with integral `W`. Fix the selected rest baseline `U₀=M+J` with `0<U₀<W`; for a known baseline take `M=U₀−J` and choose `|J|` small enough that the R159 branch remains regular (`M/r³+J>0` at all sampled speeds). Start from selected and complementary pressureless shares `U₀ρ(x)` and `(W−U₀)ρ(x)`, where `ρ=w/W` is normalized and positive on all patch neighborhoods. Both shares have strict DEC margin.

## Required cap increments

For each sampled boost vector `b=β n`, set `r=√(1−|b|²)`. In R160 cap coordinates, the desired compensated R159 fields are

    A_target=M+J(1−|b|²/2)/r,
    G_target=−J |b|² b/(2r),

with `Y=rA`, lab energy `E′=γ(A+b·G)`, and `c p′=G_perp+γ(G_parallel+bA)` in vector notation, with G_parallel the longitudinal projection. The static baseline gives `A₀=U₀`, `G₀=0`. Thus the exact increments to prescribe on this cap are

    δA=J(1−r)²/(2r),
    δG=−J |b|² b/(2r).

The transverse increment is zero, as required by the target model. At rest both increments vanish, so an exact baseline/rest record is automatically matched.

## Isolating a finite set of cap planes

Each observation samples one spacelike plane `t=s_j−b_j·x/c` through the interior of the world tube. Distinct planes intersect only on lower-dimensional sets. For each distinct plane choose a point in its interior portion that lies on none of the other finitely many planes. Choose a smooth spacetime bump `ψ_j≥0` supported in a sufficiently small neighborhood of that point, disjoint from every other observation plane, and normalize its integral with rest-coordinate measure d³x over plane `j` to one. If observations repeat the same plane, they demand the same target and are one constraint. This construction is valid however the planes overlap or intersect elsewhere.

In `x⁰=ct` coordinates add to the selected tensor, on patch `j`, the constant symmetric component matrix times the bump

    C_j^{00}=δA_j−b_j·δG_j,
    C_j^{0i}=C_j^{i0}=δG_{j,i},
    C_j^{ik}=0.

The cap formulas are `A=∫(T^{00}+b_i T^{0i})d³x` and `G_i=∫(T^{0i}+b_k T^{ki})d³x`. Hence this bump contributes exactly `(δA_j,δG_j)` on its own plane and zero to every other sampled plane. The complementary tensor receives the negative perturbation, so the complete total remains the same static dust everywhere. Since the sample family is finite and each baseline share has strict DEC margin on the patch supports, all sufficiently small `|J|>0` preserve DEC pointwise. The perturbations are smooth and compactly supported; unrestricted opposite local exchange supplies their divergences. The bound is geometry-dependent and can become very small for nearly coincident planes.

## Arbitrary total budget and exact obstruction

For any fixed `W>0`, one may choose `U₀=W/2`, giving a positive margin and a nonzero amplitude interval around zero. If a selected baseline `U₀` is independently known, the same statement holds whenever `0<U₀<W`. The integrated cap vector of each dominant part must be future causal because the slice normal is timelike. Since those vectors sum to (W,0), a necessary constraint is

    |G_target| ≤ min(A_target, W−A_target).

The draft incorrectly added W/4 by transferring the local flux cone in R162. Tilted G also contains pressure. For example take u=w/2, f=0, p=w/2 with opposite complement pressure. Then G=βW/2 can exceed W/4. At baseline endpoints `U₀=0` or `U₀=W`, a strictly positive two-share perturbation margin is absent; the theorem makes no small-amplitude alias claim there. If `W=0`, only the zero record is possible.

## Exact multi-tilt control

With `c=R=1`, use boosts `(+3/5,0,0)`, `(−3/5,0,0)`, and `(0,4/5,0)`, all at center time zero. Their planes intersect but are distinct. Their cap increments are respectively

    (δA, δG) = (J/40, (−27J/200,0,0)),
                    (J/40, (+27J/200,0,0)),
                    (2J/15, (0,−32J/75,0)).

Choose points `(1/5,1/10,0)`, `(1/5,1/10,1/10)`, `(1/5,1/10,3/20)` on the respective planes; none lies on either other plane. Bumps around these points isolate all three records. For `W=1 J`, `U₀=1/2 J` and sufficiently small positive `J`, each cap pair lies strictly inside the projected cone; the code checks these exact increments and point exclusions. This example includes both signs and a transverse boost.

Reproduce the exact controls with `.venv/bin/python experiments/R166/samples.py`. They check the cap increments, vector signs, baseline cone margin at zero amplitude, and isolating plane locations. No sampling or grids are used.

## Stronger uniform statement after 28a42f7

Let J=1/10 J in the notation of weights.md, U₀=1/2 J, W=1 J and |β|≤24/25. For each distinct plane remove narrow neighborhoods of all intersections with other sampled planes. Their union on this plane has spatial measure zero before thickening. Choose a smooth mask in [0,1] leaving ρ-integral m_j>3/4. The retained compact sets in the device on the different planes are pairwise disjoint, hence admit disjoint spacetime neighborhoods. Extend each mask smoothly with values in [0,1] in its neighborhood, equal to the mask on its own plane and zero on every other plane. One may first discard a small outer mass to ensure compactness.

Add to the selected part the mask divided by m_j times ρ times the following coefficients on that neighborhood, and subtract from the complement,

    energy δA=J(1−r)²/(2r),   flux zero,   isotropic pressure δZ=−Jβ²/(2r).

The cap changes are exactly δA and b δZ in energy and vector momentum times c. Both magnitudes of the coefficients increase with |β|. The largest sum |δA|+|δZ| is J(1−r)/r=9/35 J. Even after multiplying by 4/3 it is less than 1/2 J. Thus both diagonal tensors are dominant everywhere at this **fixed amplitude**, independently of the size and spacing of any finite sample list. At zero speed the correction vanishes. The total stays static. The common baseline is matched on every requested rest plane. No constraint is imposed on unrecorded horizontal slices. The construction extends to any compact speed interval with a suitable smaller amplitude.

In particular the four speeds of weights.md can fool every finite instantaneous sampling scheme in this class. The neighborhoods may have to become arbitrarily thin. A genuine weighted time integral cannot in general be replaced by a fixed quadrature on this unrestricted class. This comparison uses the very same W, M, J, R and time interval.
