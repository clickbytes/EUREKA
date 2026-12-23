# R69 · T03 common-share norm and T05 finite-transfer inversion

**Status:** conditional mathematical consequences only. Neither result promotes a clock interpretation, a norm postulate, or a calorimeter transfer law to established physics.

## T03 · Transforming the norm

Assume `H=U f(z)`, `z=pc/U>=0`, `f(0)=1`, `f'(0)=0`, `f''>0`. Let `g=f-zf'` and `R=b+(1-b)g`, with `0<=b<1`. Impose the new conditional postulate `f'^2+R^2=1`. Put `k=1-b>0`. Differentiating gives `f''[f'-k z R]=0`; strict convexity yields `f'=kzR`. Together with the norm and positive branch fixed by `R(0)=1`,

`R=1/sqrt(1+k²z²)`, `f'=kz/sqrt(1+k²z²)`,

`f(z)=1+[sqrt(1+k²z²)-1]/k`, and

`g(z)=[1/sqrt(1+k²z²)-b]/k`.

Checks: `f(0)=1`, `f'(0)=0`, `f''=k/(1+k²z²)^(3/2)>0` for all finite z, `R>0`, and `f'->1`. But nonnegative `g` requires, for b>0,

`0<=z<=sqrt(1-b²)/(b(1-b))`.

For b=0, g=1/sqrt(1+z²)>=0 globally and f is the SEED square-root solution. For any b>0, g eventually becomes negative and tends to `-b/(1-b)`. Thus global nonnegative g over all z>=0 restricts b to 0 under these hypotheses. If g is merely a signed response, the conditional solution remains mathematically defined globally, but its physical interpretation needs justification.

At b=1 the equation is degenerate: R=1, so the proposed norm forces f'=0 and hence f=1, contradicting strict convexity. There is no strictly convex b=1 solution. As b→1− (k→0) at fixed z, the displayed solution tends to f=1 with f''→0; strict convexity is lost. This limit does not give a strictly convex b=1 extension.

**Source comparison.** SEED `docs/dispersion-control.md` postulates `f'^2+g²=1`, not `f'^2+R²=1`; with the rest normalization it obtains `f=sqrt(1+z²)`, `g=1/sqrt(1+z²)`. The common-share replacement R is a new postulate. The two dispersion solutions coincide as functions only at b=0. At rest both give the same response. On the transformed solution the squared norms can also coincide at an isolated moving point where g=−R, equivalently R=b/(2−b) for 0<b<1. That point lies outside g≥0. See the [R204/F03 sign check](../R204/F03.md). Time-matters D1-065/D1-068 use `R=b+(1-b)D` for an assumed rate/share model, but do not derive a homogeneous Hamiltonian f, strict convexity, or this norm. A source-domain discrepancy is explicit: the conditional common-share solution has negative g at sufficiently large z for every b>0, whereas the norm response R remains positive. No claim that g must be nonnegative is imported from those rate papers.

## T05 · Inverting a finite transfer

Under the pinned time-matters review's conditional model let `q=|pc|>0`, `F(x)=sqrt(x²+q²)`, `U>0`, and `x=U-delta>0`. The signal is

`y=DeltaH=delta+F(U-delta)-F(U)=U-F(U)+F(x)-x`.

Set `S=y-U+F(U)`. Then `S=F(x)-x`, so rationalizing gives the unique inverse

`x=(q²-S²)/(2S)`, `delta=U-(q²-S²)/(2S)`.

The full mathematical domain for finite `x>0` is `0<S<q`, equivalently `y in (U-F(U), U-F(U)+q)`. If the transfer is constrained to `delta>=0` (so `0<x<=U`), the signal domain narrows to `0<=y<U+q-F(U)`, with y=0 corresponding to delta=0; the upper endpoint is excluded because x=0 violates the source's `U-delta>0`. The map is strictly increasing in delta since `dy/ddelta=1-x/F(x)>0`. For p=0, F(x)=x and y=0 for every allowed delta; inversion is impossible. Near p=0 the derivative is approximately `q²/(2x²)`, so inversion is poorly conditioned even when unique.

The source review writes `y=delta[1-(2U-delta)/(F(U-delta)+F(U))]`. This is algebraically identical by the difference-of-squares identity. Its stated requirement `U-delta>0` is necessary; the review does not give the signal range or explicit inverse. The additional nonnegative-transfer restriction `delta>=0` is an explicit protocol assumption, not forced by its algebra.

## Verification

`coupling_check.py` checks exact algebraic residuals, numerical forward/inverse round trips at 50 digits, endpoint/domain exclusions, the b=0 and b=1 cases, positivity of f'', and the exact threshold where g changes sign. It also checks the p=0 degeneracy and small-p conditioning. Tolerance for normalized numerical residuals is 1e-8; high-precision residuals are printed/passed separately.

## Pinned provenance

SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322, `docs/dispersion-control.md`; time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1, `proofs/D1-065.md`, `proofs/D1-068.md`, and `reviews/moving-calorimeter.md`. Their claims retain their original proposal/control status. No empirical source was used.
