# R163 · Arm 2: parity loss and finite-direction aliases

## Reversal-even null space

For boost vector `β n` and center time `s`, the scalar channel is `Y/r=A`, with

    A(β,n,s)=∫V [u+β S_n/c](s-β n·x/c,x)dV.

Its reversal-even part is

    A_e=(1/2)∫V {u(s-h,x)+u(s+h,x)
                    +(β/c)[S_n(s-h,x)-S_n(s+h,x)]}dV,
    h=β n·x/c.

Thus reversal-even data retain the time-even energy density component and the time-odd longitudinal energy-flux component under reflection about the chosen center time, after spatial integration. They discard the complementary parity components whenever their spatial weights also cancel. In particular, if `δu(t,-x)=-δu(t,x)` on a centrally symmetric device and `δS=0`, then the perturbation contributes zero to `A_e` at every center time, every speed and every direction: inversion swaps the two time arguments and negates `δu`. Its signed channel is generally odd under reversal and can be seen if both signs are retained.

## Exact dominant two-world example

Let the static total dust have smooth density `w(x)>0` on a compact interior region and zero outside a larger ball. Let `q(x)` be smooth compactly supported inside that region and odd under inversion. Choose a bounded smooth temporal profile `a(t)` and `ε` with `|εa(t)q(x)|≤w(x)/2`. Define two selected tensors

    T_±^{00}=w/2 ± ε a(t)q(x),   T_±^{0i}=T_±^{ij}=0,

and complementary tensors with `w/2 ∓ εa(t)q(x)` in their `00` component and other components zero. Every component is a pressureless dust tensor with nonnegative density, hence satisfies DEC. Each selected/complement pair sums pointwise to the same static dust total. Their only local exchange is opposite energy source `±ε a'(t)q`; no boundary flux occurs. For every reversal-even cap reading the worlds agree exactly, although their selected local energy densities differ. A single fixed direction suffices for this parity ambiguity; the all-direction even family does not remove it.

## Stronger alias for a finite set of directions

For the finite direction family `n=e_x,e_y,e_z`, choose an even smooth compact one-dimensional bump `φ` and

    q(x,y,z)=φ'(x)φ'(y)φ'(z).

This is smooth, compact and odd under full inversion. Along the x direction, for any function `F` of the cap time coordinate, its projected integral factors as

    ∫ q(x,y,z) F(s-βx/c) dxdydz
      = [∫φ'(x)F(s-βx/c)dx] [∫φ'(y)dy][∫φ'(z)dz] = 0,

because each full-line derivative integral vanishes by compact support. The y and z directions have the same cancellation. Consequently these two dominant worlds agree even in the full signed channel for every speed and center time along all three measured axes, despite the nonzero local exchange when `a' q≠0`. For a generic direction with all three components nonzero this projection is not identically zero: on any finite observation interval take `a(t)=e^{λt}` there, smoothly bounded outside it. Integration by parts gives `∫φ'(x)e^{-λβ n_x x/c}dx=(λβ n_x/c)∫φ(x)e^{-λβ n_x x/c}dx`, nonzero for positive `φ`, nonzero `λβn_x`, and similarly in the other coordinates. Thus an off-axis signed reading can distinguish the constructed worlds. This is a finite-direction null, not an all-directions invisibility claim.

These are density-and-source examples only. They use no momentum flux, do not claim a causal material mechanism for the exchanges, and do not infer canonical momentum from tensor energy flux. The DEC condition is explicit and joint because selected and complementary nonnegative dust densities sum to the fixed total pointwise.

`parity.py` checks the inversion parity and the finite-axis derivative-cancellation structure with exact symbolic identities. Reproduce using `.venv/bin/python experiments/R163/parity.py`.

## Exactly what survives

For compact departures with the boundary term accounted for, apply recovery.md to the reversal average. In Fourier variables the measured derivative gives [ĝ(ω,k)+ĝ(ω,−k)]/2. This determines exactly the spatially even part of the effective source by analytic continuation from an open boost set. Spatially odd sources give zero derivative and the compact-time baseline fixes the integration constant. A known asymmetric support could restrict the odd ambiguity further.

For any finite list of directions n_j choose one nonzero vector e_j perpendicular to each. In the zero-flux density construction take q=∏_j(e_j·∇)ψ for a smooth compact nonzero seed inside the positive dust margin, with the appropriate length powers in the seed. Each measured cap integral vanishes by integrating the corresponding transverse derivative. The Fourier multiplier is a nonzero polynomial, so q cannot vanish identically. Choose the temporal profile smooth and compact, agreeing with the exponential on the entire enlarged interval of slice times when using the off-axis check above.
