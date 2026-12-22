# D extension · What changes on a tilted slice?

Frozen in c1a9c9d. Use R155 signed surfaces and the stationary note's boost orientation. Let x denote the coordinate along n. At lab time zero the rest-frame cut is t=h(x)=−βx/c. The selected rest volume V has a fixed boundary. Its symmetric tensor obeys ∂ₜu+div S=s, with S energy flux, s energy supplied per volume and time. The stress convention is momentum flux Π. On the tilted cap define

    A(β)=∫_V [u+β S_n/c](h,x) dV
    G(β)=∫_V [S_n/c+β Π_nn](h,x) dV.

These are the signed rest-frame cap energy and longitudinal cp, in J. Boosting gives E'=γ(A+βG), cp'=γ(G+βA). Hence Y=E'−vp'=rA exactly, even for time-dependent stresses. Integrate the energy equation from 0 to h at each position. The moving upper limit contributes S(h)·∇h=−β S_n(h)/c when differentiating the spatial flux integral. Thus

    A(β)−U = ∫_V ∫₀ʰ s dt dV − ∮_∂V ∫₀ʰ S·n_out dt dA = W(β).

Intervals with negative h are oriented. Similarly G changes by momentum supply minus outward traction integrated over the wedge. The same derivation for transverse indices retains the cross stress Π_perp,n. A zero total source and closed side for the isolated whole leave A and G constant. An open part needs the actual power record in the wedge.

## Reversal and bounds

For paired preparations identical in the rest coordinates let W_e=[W(β)+W(−β)]/2. The even readout is r(U+W_e). For h₀=|βx|/c the even inner integral of a local power density f is

    (1/2) ∫₀^{h₀} [f(t)−f(−t)] dt.

Thus time-even power cancels, including constant power. The time-odd part survives. If |∂ₜ f|≤L(x) over each wedge, its magnitude contributes at most L(x)h₀²/2, attained locally by f(t)=L(x)t. Include the same bound on boundary normal power density with surface measure. For a transfer subtract the initial cap from the final cap, using bounds on the difference if known.

Write |ΔW_e(β_i)|≤w_i J. On three distinct r_i the absolute false j in R159 is at most

    2 Σ_i r_i w_i / |∏_{k≠i}(r_i−r_k)|.

The triangle bound need not be sharp across velocities because the wedges share histories. A separate measurement of the even power integral per setting suffices to subtract it. For curvature alone only the corresponding weighted sum is needed. A single bound on unweighted total power does not in general control the spatially resolved signed terms.

## Exact adversarial construction for the scalar channel

Choose a smooth nonnegative normalized spatial density ρ supported inside V away from x=0. Let ξ=−ct/x on its support. In a finite range |β|≤b<1 choose a smooth cutoff χ equal to one there and vanishing by |ξ|=b' with b<b'<1. Set the selected stress and flux to zero and

    u=ρ[U+χ(ξ) d(ξ)],     d(ξ)=j(1−√(1−ξ²))²/(2√(1−ξ²)).

Use zero extension outside the cutoff. The selected source is ∂ₜu. Add a co-located complement of density ρ[C−χd], also pressureless and at rest. Choose positive U,C larger than the maximum absolute change. Both tensors satisfy the dominant energy condition and sum to stationary conserved dust. At t=0 the selected energy is U. At the tilted cap ξ=β identically, giving Y=rU+j(1−r)²/2 at every tested speed, even after reversal. Taking the initial state with no modulation reproduces the scalar compensated signal of R159 exactly. A decrease of complement baseline by the retained gap can keep total rest energy identical in both preparations.

This example uses explicit opposite local energy exchange. It models a partition and leaves a microscopic transfer implementation open. It does not reproduce the individual energy and momentum of the proposed law: here G=0. Without a cutoff the compensated cap energy diverges as r→0 for j≠0. Dominant energy for both parts bounds A between zero and the total cap energy on every spacelike slice. A finite isolated whole of this kind therefore cannot mimic a nonzero compensated curvature all the way to c.
