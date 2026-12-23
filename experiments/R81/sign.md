# R81 · T05 Sign condition for history-average closure

**Status:** conditional algebra under the global closure constraint. No cosmological prediction or source promotion is made.

## Trace and positive-closure requirement

Use signature `(-,+,+,+)`, `kappa=8πG/c⁴>0`, and a perfect fluid with local energy density `eps>=0` and isotropic pressure `P>=0`. Its trace is

`T=T^mu_mu=-eps+3P=eps(3w-1)`, `w=P/eps` where eps>0.

The global closure assumption in STO T4/C1 is `<R>_4=0`, yielding `Lambda=kappa<T>_4/4`, where `< >_4` is a finite, positive-four-volume-weighted average over the declared whole history. Consequently

`Lambda>0 iff integral (3P-eps) sqrt(-g) d^4x >0`.

This is not a local sign rule. If a spacetime-wide cap `0<=w<=wmax<=1/3` holds wherever eps>0, then `T<=0` pointwise and necessarily `Lambda<=0`; strict negativity follows if a positive four-volume region has `w<1/3`. More generally, if `wmin<=w<=wmax` globally, then

`(3wmin-1)<eps>_4 <= <T>_4 <= (3wmax-1)<eps>_4`.

For a history split into low- and high-w portions with four-volume energy integrals `E_L=integral_L eps dV4`, `E_H=integral_H eps dV4`, and constant w_L<1/3<w_H, the exact condition for E_L>0 is

`Lambda>0 iff E_H/E_L > (1-3w_L)/(3w_H-1)`.

For dust plus a stiff component (w_L=0,w_H=1), the stiff component must carry more than one third of the combined integrated energy-density × four-volume weight, equivalently 2E_H>E_L. The undivided inequality includes E_L=0. If w_H=1/3, no finite fraction suffices: the high component has zero trace and dust remains negative.

Examples (all conditional perfect-fluid records): dust gives `T=-eps<0` and Lambda<0; radiation w=1/3 gives T=0; stiff fluid w=1 gives T=2eps>0 and Lambda>0. A dust/stiff mixture has zero trace precisely at E_H=E_L/2. These countermodels show why collapse is not implied by closure alone without a history-wide equation-of-state/sign premise.

## Comparison with pinned claims and static-star result

STO `proofs/trace.py` T4 explicitly makes `<R>=0` an “IF” premise imported from the global sequestering constraint; T5 checks the Friedmann trace identity. Objectivity `proofs/closure.py` C1 states the average-curvature condition follows from the global sequestering equation, while C3 infers nonpositive Lambda only for sources satisfying `P<=eps/3` throughout the history. C5 records the later local theory's `DeltaLambda` term as an independent flux-fixed quantity; its presence removes the C1-only sign conclusion unless separately constrained. These are conditional source propositions, not an accepted empirical cosmology.

Mass-confusion C-0010 is `reported`, novelty `known`, statement check “found in part.” Its evidence says the sequestering mechanism and claimed collapse were read in a partial primary-source check; its own “Against the source” notes radiation's zero trace was added as standard physics rather than seen in the inspected portion. The source claim's collapse conclusion therefore requires assumptions about the full history and matter trace sign in addition to the closure equation. It is not asserted here as established.

P025/F05 concerns a static Tolman-weighted mass identity with weight `(eps+3P)N dV`; it writes the mass/trace ratio using `(eps-3P)/(eps+3P)`. This is a different weight, spatial domain and observable from a cosmological four-volume average of `T=-eps+3P`. A static star's sign or integral cannot be substituted for `<T>_4` over a cosmological history. Nor is either trace ratio itself an individual clock reading.

## Units and boundaries

`T`, eps and P are energy densities (Pa=J/m³); `<T>_4` has the same units; κ has units m/J, so κ<T> is m⁻² as required for Lambda. The integration domain must have finite nonzero four-volume for the stated average. Empty histories, zero four-volume, divergent averages, or changing the weighting/domain invalidate the closure inference. The inequality assumes nonnegative eps and P; exotic negative-energy sources require a separate treatment. A local positive trace is insufficient: the total signed integral must be positive.

## Verification

`sign_check.py` checks the trace/closure dimensions and inequalities symbolically, verifies dust/radiation/stiff and mixture thresholds exactly, and checks positive/nonpositive examples at 50 digits. No empirical inputs are used.

## R206/F04 correction

The [earlier version](https://github.com/clickbytes/EUREKA/blob/f852b4d/experiments/R81/sign.md) misstated the stiff share. The historical control used −1+2r, with r=E_H/E_L, and correctly checked the zero at r=1/2 despite a comment claiming r=1. The share E_H/(E_L+E_H) at contact is 1/3. See [R206/F04](../R206/F04.md).
