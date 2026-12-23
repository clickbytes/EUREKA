# R213 · Many windows with one common part

2026-12-23 · Chapter 33 · P104 proposed. Coordinator and the same five Luna High workers in waves. Follow-up to the owner's request to iterate on the overlap question and generalize it, within the current hour. EUREKA R212 execution 4efbc8a, P102 22f17e2, STO source comparison 27f8d868ed16cc121bd908dd641cb5859611d6a4. Use [P103](../../papers/P103/paper.tex) as the two-window control. Inputs and proposed examples are visible during design.

## One bounded question

For n≥2 local windows Wᵢ=Eᵢ∪I sharing exactly the same common part I, all Eᵢ and I pairwise disjoint with positive finite proper durations and positive actions in both energy channels, measure the union U and optionally I. Can the P103 hull, log tolerance and inverse action bounds be made exact for arbitrary n? Use the same three response laws, independent positive species factors stable across all windows, free positive gains acting on each entire column after integration, positive unwrapped counts and product boxes. Energies Λ and v are in J. Neither a fixed signal history nor any correlation law is allowed. No additional pairwise overlaps, numerical simulation, data fit, novelty claim or inference of proper duration.

1. F01. Derive the corrected count constraint and vertex construction. Verify n=2, signs, dimensions, equal ratios and free durations.
2. F02. Eliminate the positive exclusive weights, determine interval endpoints for fixed calibration, and challenge the naive replacement of two ratios by n in the sum bound. Include differing ratios above and below h.
3. F03. Assume a nominal common positive calibration line and one natural-log half-width ε for all counts. Seek a piecewise algebraic threshold in K=exp(4ε), including open and tied contacts. Independently challenge the degree and tied breakpoints.
4. F04. Derive simultaneous constraints on the common first-channel action fraction r. With no intersection reading, find the sharp union interval at fixed r and exact constituent ratios or give a bounded obstruction. Test whether varying an uncertain ratio can reverse a monotonicity used for n=2.
5. F05. Compare measured versus hidden I, recovery of r, reciprocal channel exchange and what is identifiable with any finite number of recordings. Exhibit exact witnesses or an obstruction and state information still missing.

## Controls and stop rule

Visible candidates include x=(1,4,4), u=6, h=2 and a possible quadratic root (1+√97)/8, all-equal constituent ratios with distinct h, and a filling rule for the unmeasured intersection at fixed r. These are development hypotheses. Independent review must inspect the mixed-order vertex and whether both upper and lower extrema are feasible, including strict positivity. Preserve any rejected shortcuts or failed controls. Reproduce with `.venv/bin/python experiments/R213/check.py`, `.venv/bin/python experiments/B02/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. Stop with a conditional proof, explicit counterexample or a precise open boundary. Record execution separately.

~~~mermaid
flowchart LR
 P103 --> F01 --> F02 --> F03
 F01 --> F04
 F02 --> F04
 F03 --> F05
 F04 --> F05
~~~

## Supplemental verification amendment · 2026-12-23

After 6498ee3, before the additional box comparison, the coordinator adds a bounded cross-check of F04–F05. Existing exact and mixed-box results are visible. This changes neither the physical assumptions nor the analytical claims. Compare the returned **whole interval** against direct positive disjoint actions for every three-window multiset of closed boxes with endpoints from {1,2,4}, every such union box, and an absent or similarly bounded common reading. This gives 56×6×7=2352 cases. Check emptiness, existence at a midpoint, absence beyond the reported bounds, existence at the bounds in the nonnegative relaxation, and exact endpoint flags with strict positivity. Convex interpolation justifies the interior check. Use exact linear rational arithmetic with local Z3 as an optional audit, with no simulation or upstream scripts. Preserve any discrepancy and reopen the affected claim before publication.

The {1,2,4} check at 4b04d9b returned only empty or doubly open ranges. Before expanding, add a second deterministic grid {1,2,3,4} to include the known equal-ratio singleton x=2, h=1, u=3 and one-sided contacts. Same test, 220×10×11=24200 cases including the original grid. Report both counts without double counting. No change to the model.
