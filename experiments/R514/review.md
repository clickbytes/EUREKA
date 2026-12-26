# Independent review · R514

Scope: `NOTES.md`, checked against the R513 minimax derivation and the stated two-channel model. I recomputed the projection and phase branches algebraically; no simulation was used.

## Mandatory corrections

1. **Narrow the last L4 sentence about second differences.** For three readings at `-T,0,T`, the single symmetric second difference vanishes at `psi=pi/2`, and at that phase the three harmonic samples are exactly affine in time. Thus a three-reading temporal affine-fit test genuinely has an indistinguishable branch. But the pair of adjacent second differences for four readings does not erase that branch: R513 has `q1=t`, `q2=-t` at `psi=pi/2`, with `t=2 U |sin z|^3` (up to the phase/sign convention). The sentence “Temporal second differences alone do not attain either threshold, because they erase the psi=pi/2 branch” is false when it refers to the four-reading `epsilon_4,2` threshold. Limit this obstruction to the three-reading symmetric statistic, or state separately what four-reading statistic is being considered.

## Confirmed derivations

- For `b != 0`, `q=(-b2,b1)/||b||2` is unit, `q·b=0`, `|q·k|/||q||1 = |b1 k2-b2 k1|/(|b1|+|b2|)`. The parallel and zero-response branches are genuine obstructions: an arbitrary nuisance amplitude absorbs a signal parallel to `b` pointwise.
- The projected per-time error interval is exactly `[-epsilon ||q||1, epsilon ||q||1]`, since the two channel errors are independently bounded. Arbitrary nuisance can absorb the component along `b`, so importing R513's scalar minimax threshold after projection is sharp for this stated unrestricted-nuisance model, not just sufficient.
- With affine `d(t)`, channel projection removes both its constant and slope while retaining `q·k` times the signal; the three-reading R513 offset threshold therefore applies. The `psi=pi/2` witness does show why a temporal second difference by itself is insufficient in the three-reading case.
- The uncertain-direction residual is bounded by `BD|sin(alpha)|`; adding this to the projected readout bound is valid under the stated independent worst-case bounds. The stated small-`z` powers and zero branches agree with R513.

## Optional clarification

State explicitly that the four-reading threshold is for four readings with a free affine trend in each hypothesis, and that its two adjacent second differences retain complementary phase quadratures. This will prevent “second differences” from being read as the one symmetric three-reading statistic.
