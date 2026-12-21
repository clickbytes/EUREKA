# R66/T05 · Gradient-constrained peak pressure

## Scope and provenance

This is the bounded T05 result from `experiments/R66/PLAN.md` (frozen baseline `6272712ba954c89f4e0382c1f8d0868c37df7fd3`). The target is a stationary rectangular plate of length `L>0`, width `b>0`, pressure `p:[0,L]->[0,infinity)` uniform across width, total compressive force `F=b integral_0^L p(x) dx`, and a global Lipschitz bound `|p(x)-p(y)| <= G|x-y|`, where `G>=0`. Endpoint values are free. This concerns an ideal scalar pressure field and a fixed plate frame; it is not a material or measured-load claim.

Relevant source review: P018/F04 (P018 revision 1, source `papers/P018/paper.tex`, heading 06) defines peak pressure as a maximum/area concept and establishes that a mean force alone has no finite peak bound when arbitrarily concentrated patches are allowed. The R63 two-cell result is likewise a cell-model result, not a gradient bound. P016/F01 is an inverse-problem framing input; it does not supply the inequality used here. The present derivation adds a pointwise regularity premise and allows freely chosen endpoints. No external empirical data or prior-art search was used; novelty is unassessed.

## Derivation

Let `M=max_[0,L] p`, attained at `x0` by continuity. For every `x`, Lipschitz continuity gives `p(x)>=max(0,M-G|x-x0|)`. The integral of this lower envelope is minimized by placing `x0` at an endpoint: moving a peak inward can only add the nonnegative cone contribution on the other side. Thus

`F/b = integral p dx >= J_G,L(M) := integral_0^L max(0,M-Gx) dx`.

For `G>0`, direct integration gives the piecewise expression

`J(M) = M^2/(2G)` for `0<=M<=GL`, and `J(M)=ML-GL^2/2` for `M>=GL`.

Both pieces meet at `M=GL`, with value `GL^2/2`; `J` is continuous, strictly increasing for `M>0`, and unbounded. Writing `S=F/b`, inversion yields the sharp peak bound

`M <= sqrt(2 G S)` if `0<=S<=GL^2/2`,

`M <= S/L + GL/2` if `S>=GL^2/2`.

Equivalently replace `S` by `F/b`. Dimensions: `S` is N/m, `G` is Pa/m = N/m^3, so `GS` has Pa^2; both inverse branches have Pa. The crossover is dimensionally `GL^2/2` in N/m.

Sharpness: for any `S>=0`, choose `M=J^{-1}(S)` and `p(x)=max(0,M-Gx)`. This is nonnegative, G-Lipschitz, has its peak M at the free endpoint, and integrates to exactly S. Therefore the upper bound is attained, including the crossover and zero-force case. It is not merely a supremum. For `G=0`, the only admissible fields are constant, so `M=S/L=F/(bL)` exactly.

The lower peak bound at fixed total force is the mean `S/L`, attained by the uniform field. No finite universal peak upper bound follows from total force if the gradient cap is removed: a triangular/constant patch can narrow while preserving integral and its height grows without bound. If endpoints were required to vanish, the sharp envelope would generally change; that boundary condition is excluded by the frozen plan.

## Controls and independent route

`pressure_check.py` checks the antiderivative and inverse branches as exact SymPy identities, then independently computes the lower-envelope area by splitting at its zero (a direct geometric integration routine), tests the edge-cone construction against the prescribed force, samples arbitrary peak locations and confirms that the two-sided cone area is no smaller than the edge cone. It also checks the uniform `G=0` case, the crossover, zero force, dimensions by SI unit bookkeeping in this record, and rejects `b=0`. These controls verify the stated formulas, not the physical truth of the premises or global claims beyond the analytic argument.

## Conditional final equations

For `L,b>0`, `F>=0`, and a nonnegative pressure field uniform across width with Lipschitz constant at most `G` along the length and free endpoint pressures:

- If `G=0`, `p_peak=F/(bL)`.
- If `G>0` and `F/b <= GL^2/2`, then `p_peak <= sqrt(2GF/b)`; equality is attained by `p(x)=max(0,p_peak-Gx)`.
- If `G>0` and `F/b >= GL^2/2`, then `p_peak <= F/(bL)+GL/2`; equality is attained by the same edge cone, whose support may span the full plate.

The result is a mathematical sharp bound conditional on the declared geometry and gradient premise. It does not infer a gradient cap from total force.
