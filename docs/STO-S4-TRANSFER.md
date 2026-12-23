# What EUREKA can offer STO after chapter 34

2026-12-24 · Editorial comparison for the author. EUREKA [R215 review](../experiments/R215/RUN-001.md) at 8e1e664. STO public main and the EUREKA gitlink both resolved to 27f8d868ed16cc121bd908dd641cb5859611d6a4. This note proposes a reading guide and a review path. It changes no upstream proposition or evidence status.

## First choice · A measurement note next to S4

[STO S1–S4](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/theory.md#L67-L70) compares **rates**. The [symbolic check](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/proofs/scale.py#L83-L89) factors a two-by-two determinant. An instrument may instead report accumulated cycles. The following example from [R197/F04](../experiments/R197/RUN-001.md#f04--rank-is-not-the-whole-law) explains why that distinction matters.

> At constant positive Λ, compare a window with v/Λ fixed at 1 to an equally long window with equal dwell times at 1/2 and 3/2. Both give the same integrated ratio. Even clocks of different compositions can produce proportional count columns while the local ratio varies inside one window. A rank-one count table alone cannot establish pointwise constancy.

This caveat could accompany S4 now as a **linked example under added assumptions**. Keep the S4 rate statement intact. The direct source is [R197](../experiments/R197/RUN-001.md), with an [independent hand review](../experiments/R197/review.md). The [R215 review](../experiments/R215/RUN-001.md) now supports a scoped CONDITIONAL classification of E-154 in the [index](../FINDINGS/REVIEW.md). A native proposition requires a separate review.

## Formula to reconstruct before adoption

Use the [R197/F01–F02 derivation](../experiments/R197/RUN-001.md#f02--factors-that-cancel). Each species samples the same events within a column on a common proper-time history. Assume positive energies $\Lambda,v$ in joules, fixed nonnegative dimensionless response rows $(a_i,b_i)\ne(0,0)$, stable factors $\rho_i>0$ in Hz/J, unwrapped cycle counts and one positive dimensionless gain $g_j$ per column after integration. The second energy $v$ is unrelated to speed. A mass law alone does not determine an arbitrary transition frequency.

$$
L_j=\int_{W_j}\Lambda\,d\tau,\qquad V_j=\int_{W_j}v\,d\tau,\qquad s_j=V_j/L_j,\qquad
C_{ij}=\rho_i g_j(a_iL_j+b_iV_j).
$$

Both actions are finite and positive in J s. In the dimensionless cross ratio, every row and column factor occurs once above and once below. Expanding the difference of products gives

$$
\frac{C_{ij}C_{k\ell}}{C_{i\ell}C_{kj}}-1
=\frac{(a_i b_k-a_k b_i)(s_\ell-s_j)}
{(a_i+b_i s_\ell)(a_k+b_k s_j)}.
$$

With a known nonproportional row pair, unit cross ratio means equality of the two **weighted window ratios**. Proportional rows lose that test. Zero counts, arbitrary cell-specific gains or unmatched sampling invalidate the cancellation argument. A common time-dependent multiplier inside an integral can change its weighting, as [R196/F01](../experiments/R196/RUN-001.md) illustrates. The expression does not recover durations.

## What stays conditional

| Candidate | Possible use in STO | Limit |
|---|---|---|
| [R198/F02–F05](../experiments/R198/RUN-001.md) | Explain when a measured table can still fit rank one within specified log errors. | E-155 awaits scoped review. The one-rectangle threshold cannot replace the full table test. |
| [P103](../papers/P103/README.md) and [P104](../papers/P104/README.md) | Worked inverse problems for repeated observations. Cite [E-168 and E-169](../FINDINGS/EVIDENCE.md#session-22--overlapping-records). | The particular three response rows, positive disjoint pieces and incidence pattern are additional inputs. The recovered share concerns integrated action. The quadratic tolerance needs a nominal common line. |
| [P105](../papers/P105/README.md) | Show why the union can rule out pair-only sharing with free gains. | Both schedules need at least one interruption. The model requires positive exclusive pieces and a fixed calibration line. |

STO already discusses calibration in [MG10](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/material-time/clock-volume-tomography-readout.md) and [MG2-08](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/docs/material-time/mg-next/MG2-08/READOUT.md). MG10 studies the Jacobian of a specified tomography design. S4 concerns a rate matrix. Comparing their numerical ranks directly would mix different observables and parameter spaces. This review covers the cited scope and makes no priority claim.

## Proposed handoff after the EUREKA review

1. The [standalone candidate](../experiments/R215/s4_windows.py) and [independent review](../experiments/R215/review.md) have passed in EUREKA. Replay EUREKA with `.venv/bin/python experiments/R197/check.py` and compare the nonunit, equal-mean, incompatible-row and nonlinear controls against the [source assumptions](../experiments/R197/sources.md).
2. In a separate STO session, reconstruct the determinant from the integral definitions. Include the equal-mean control and a cell-specific gain that breaks the implication. A candidate check could follow the existing [scale.ALL test registration](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/27f8d868ed16cc121bd908dd641cb5859611d6a4/tests/test_proofs.py#L24-L26). Keep the tests independent of EUREKA code.
3. If the author accepts the scope, link the note beside S4 and record the source revision, assumptions, tests and remaining limitations in STO's native findings register. No change to O6, clock bounds or the experimental status follows from the count identity.
