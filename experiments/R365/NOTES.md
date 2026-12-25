# R365 · Which invariant distinguishes three spectral lines?

[Plan](PLAN.md) · [Exact checks](check.py) · E-320 · conditional. E1 for the orbit calculation. E0 for the claim that any invariant suffices to reconstruct the spectrum. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. [Input principle](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md#the-principle) · [detector precedent](../R362/NOTES.md) · [journal](../ORR/JOURNAL.md).

2026-12-25 UTC, 02:36. Selected tagged lines to distinguish an invariant statement from a complete classification. The question concerns the information in ideal records. It requires no field equation.

## F01 · Admissible action

One calibrated spectrometer at a specified event resolves three positive finite line frequencies x=(a,b,d), in Hz. Independent channel tags distinguish carriers even at coincident frequencies. The three beams propagate together in one direction in vacuum. Ignore intensities, phases, detector bandwidth and propagation history. A change of frequency unit rescales every numerical reading by the same λ>0. These maps compose by multiplication, include identity and have inverse 1/λ.

A passive Lorentz transformation of the *whole apparatus description* preserves each frequency −p·W/h for detector four-velocity W with W²=−c² and photon four-momentum p in signature −+++. Replacing the receiver by one moving along the ray at speed βc changes each reading by D=√[(1−β)/(1+β)] from the same contraction. The numerical effect happens to be a common multiplier in this restricted geometry. The records alone do not identify its cause. Replacing the receiver changes the experiment. No physical boost symmetry is inferred from a choice of units.

## F02 · Orbit invariant

Define I(x)=(b/a,d/a). Both entries are dimensionless. For every λ>0, I(λx)=I(x). Conversely every pair (s,t) of positive real numbers occurs at (ν,νs,νt) for any frequency ν>0. The orbit is the ray through that representative. At coincident lines s=t the two readings tie, with both tags retained.

## F03 · Separation

Let x′=(a′,b′,d′) have the same I. Cross multiplication yields ab′=a′b and ad′=a′d. Taking λ=a′/a fixes both b′=λb and d′=λd. Thus equality of I implies membership of the same orbit. As a positive control (1,2,3) GHz and (1000,2000,3000) MHz give identical ratios. The numerical rescaling is invertible even at a=b=d>0. If the reference channel disappears, division by a fails. On the enlarged nonnegative domain one may normalize by the sum except at the zero triple, which forms its own orbit.

## F04 · Triviality and loss

The constant report 1 is invariant under every action. Even a variable invariant can merge inequivalent records. Remove the second ratio and compare (1,2,3) and (1,2,4) in GHz. The surviving ratio is 2 in both cases. The first entry forces λ=1, contradicted by the last entries. Another failed extension is to allow separate unknown channel gains. The gain vector (1,1,4/3) maps the first record to the second, changing I. Common calibration is essential.

## F05 · Completeness for the stated data

For every report F unchanged by common positive rescaling, define f(s,t)=F(1,s,t) on numerical records in a common unit. Applying the rescaling 1/a proves F(x)=f(I(x)). Conversely, if a proposed invariant J collapses two distinct ratios, the corresponding component of I cannot be a function of J. This proves completeness precisely for the declared equivalence. Adding a local clock frequency as a fourth reading creates the additional ratio a/ν_clock. The original two ratios then lose absolute spectral scale relative to that clock.

[Next branch](../R366/NOTES.md). When a detector reports a sum over several ray directions, which independent channels recover the populations? A further protocol can remove collinearity and test the rank of the resulting direction-dependent Doppler factors. No conclusion here forces a dynamical symmetry of the source.

2026-12-25 UTC, 02:37. The common-gain proof closes the three-line question. Retained the missing-channel and independent-gain failures as controls.
