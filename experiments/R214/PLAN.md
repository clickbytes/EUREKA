# R214 · Can the union reveal which events were shared?

Proposed analytical protocol for the next session, 2026-12-23. Coordinator and independent reviewers. P105 and chapter 34 reserved only if the result survives review. Record the frozen hash at the start of the run. [P104](../../papers/P104/paper.tex) at 6498ee3, P103 at 4efbc8a and the [R200 source comparison](../R200/sources.md) against STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Prior examples and the conjectures below were visible during design.

## One question and two arms

Three readings W1,W2,W3 and their union U, each an unwrapped triple of counts on the same local proper-time history. No separate intersection reading. Are there observations compatible with one positive common part but impossible with only pairwise overlaps? Use finite unions of event sets. Do not silently require each window to be a connected time interval.

- Common arm. The three positive exclusive pieces and one shared part of P104, without h.
- Pair arm. Three positive exclusive pieces and three positive pieces I12,I13,I23, each in exactly the indicated pair. No triple intersection. The six pieces are disjoint. The union includes each once.

Each piece has finite positive duration and two strictly positive integrated actions in J s. Use only the stipulated P103 responses in J with stable positive coefficients in Hz/J, followed by one unknown positive gain per whole column. Use B/A ratios and the same positive calibration line in both arms. Never identify count share with duration, post-integration gain with a local rate, or a zero boundary with a measured positive piece. No empirical measurements, numerical simulations, independent resampling of derived ratios, or additional physical laws.

## Five targets

1. F01. Write the incidence equations in each channel separately. After normalizing its union to one, characterize the realizable vector of three window shares and prove sufficiency using strictly positive piece weights.
2. F02. Eliminate the two sets of shares for exact ratios. Challenge the candidate upper limit given by the sum of the two largest ratios in the pair arm. Exchange channels to test the lower endpoint. Record all equality cases.
3. F03. Derive a separating witness or prove observational equivalence. Try x=(1,1,1), u=5/2, plus u=1,2 and reciprocal controls. Give explicit positive actions and gains for every admission. Require an inequality or certificate for rejection.
4. F04. Extend to independent closed positive count boxes at fixed calibration. Ask what log half-width erases separation for nominal columns (1,x,1+x) sharing C=A+B. Treat a limiting fit and an attained fit separately.
5. F05. Compare event-set assumptions with three connected intervals on a single proper-time axis. Which incidence patterns survive? State what an additional common reading or known gain could decide. Keep this conclusion separate from the count-based witness.

## Decision and replay

Thirty-minute budget. Independent exact reconstruction of F01 and F02 before acceptance, separate witness and boundary checks. Use rational and symbolic comparisons with no numerical tolerance. A single proved obstruction suffices if elimination fails. Record unresolved cases and rejected arguments with reasons. A candidate result remains conditional on its arm and response laws. No novelty or experimental claim.

Begin with `.venv/bin/python tools/check.py --analytical --pins`. Capture versions, commits and complete outputs. During execution create the bounded driver `experiments/R214/check.py`, run it and reproduce independently before registration. Follow the [workflow](../../docs/STO-WORKFLOW.md) for registry write, board, B02 and final pins. Record amendments here before expanding scope. Preserve outcomes in a separate run record.

## Verification detail · 2026-12-24

Before running the supplementary comparison, fix a deterministic audit of the two predicted feasibility sets. Compare the projected-box decision against independent strict linear rational constraints directly on all positive A and B pieces. Use all unordered triples of ordered closed constituent boxes and every union box on the endpoint grid {1,2,3,4}. This gives 220 × 10 = 2200 systems per arm. The fixed positive calibration is shared and the boxes are already projected. Keep a separate exact control from raw count boxes. Require an explicit recovery for each accepted exact input in this grid. Use local Z3 only for the optional audit. This is a finite identity check with constructed inputs, outside any empirical or novelty claim.
