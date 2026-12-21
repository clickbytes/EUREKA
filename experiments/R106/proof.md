# R106 proof notes · P059

Let `sigma=P-Q`, with equal mass, first moment and second moment, and
`K(t)=int (x-t)|x-t| d sigma(x)`. Then `K` and `K'` vanish at ±1;
distributionally `K''=-4F_sigma` on the real line and `K'''=-4sigma`.
Endpoint atoms are included in this distributional convention. In one
dimension `W1(P,Q)=int_{-1}^1 |F_sigma(x)|dx=||K''||_1/4`.

## T01–T02 · Upper bound

Let `T_h f` be convolution with the triangular density
`(h-|x|)_+/h^2`. Then `T_h K''= [K(t-h)-2K(t)+K(t+h)]/h^2`; its L1 norm
is bounded by the supremum of K
times the support length and the stencil coefficient: for `0<h<=1`,
`||T_h K''||_1 <= 16 delta/h^2` on `[-1-h,1+h]`.
For `f=K''` with `TV(f)=||K'''||_{TV}=4||sigma||_{TV}<=8`, the BV translation
inequality gives `||f-T_h f||_1<=h TV(f)<=8h`. Therefore
`W1<=4 delta/h^2+2h`; choosing `h=delta^(1/3)` for `0<delta<=1` yields
`W1<=6 delta^(1/3)`. Larger delta is trivial from `W1<=2`.

## T03–T04 · Matching lower rate

Take `d=1/(3n)`, centers `c_i=-1/2+(i-1/2)/n` for `i=1,...,n`, and local
nodes `c_i+(-3d/2,-d/2,d/2,3d/2)`. At each center let
`P_i=(delta[c_i-3d/2]+3 delta[c_i+d/2])/4` and
`Q_i=(3 delta[c_i-d/2]+delta[c_i+3d/2])/4`. Both are positive probability
laws and their difference annihilates quadratics. Their supports are
disjoint across i (neighboring hulls touch only if centers are 3d apart;
here the spacing is exactly 3d, so hull interiors are disjoint). The local
CDF has absolute area `d`, hence for the averages `Pbar,Qbar`,
`W1(Pbar,Qbar)=d` by additivity on the disjoint cells.

The pairwise scan difference is zero outside each local hull. Inside, four
kernel terms of magnitude at most `(3d)^2`, with absolute signed weights
summing to 2, give the conservative bound `18d^2`. For the average, at any
speed at most one local hull contributes, so `||K_Pbar-K_Qbar||inf<=18d^2/n
=54d^3`.

To fix a common global second moment, the symmetric center grid gives
`m=mean(c_i^2)+3d^2/4=1/12` exactly for every n: the midpoint-grid
identity is `mean(c_i^2)=1/12-1/(12n^2)` and `3d^2/4=1/(12n^2)`.
Mix both laws with the same endpoint law
`R=(delta[-1]+delta[1])/2`, using local weight
`lambda=(2/3)/(1-m)`. Then the resulting normalized positive laws have
exactly `m1=0,m2=1/3`, their scan discrepancy is at most
`54 lambda d^3`, and their W1 distance is `lambda d`. Since
`lambda=8/11` exactly, this is a fixed-moment lower witness of order
`delta^(1/3)` along `n->infinity`. Thus no larger uniform power exponent
can hold; the exponent in T02 is optimal up to constants.

## T05 · Finite equally spaced scans

If the scan is only known at grid nodes spaced h, `|K''|=4|F_sigma|<=4`
almost everywhere. The standard linear interpolation remainder is therefore
at most `h^2 ||K''||inf/8 <= h^2/2` on each cell. At a node error epsilon,
the interpolant adds at most epsilon. Applying the same triangular smoothing
argument with `delta_grid=epsilon+h^2/2` gives
`W1<=6(delta_grid)^(1/3)` when delta_grid<=1. This is a conservative
interpolation bound; endpoint extension uses the exact zero values of K
and K'. It does not exploit special support grids or adaptive prior
information. A complete-grid inverse may improve constants or rates under
restricted support assumptions.

## Scope

Dimensionless axial Euclidean transport cost, ideal calibrated P050 kernel,
arbitrary probability measures on [-1,1], and matching first two moments.
No empirical claims. Source inputs P050/F02 and the R102 smooth scan
identity. Numerical checks validate construction and constants, not the
general BV proof.
