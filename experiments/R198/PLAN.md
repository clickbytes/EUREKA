# R198 · Can uncertain counts exclude a fixed relative clock response?

2026-12-23 · Chapter 29 · Coordinator and three workers. EUREKA base 8c0269ffc3584d88e755c78b80fdcb6325e3beac. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

When can a positive array of co-located unwrapped counts exclude fixed intrinsic rates despite unknown calibration? Compare R193, R196 and R197 with the kinematic proper-time premise of R178. A complete finite array with positive row factors and common window factors. Closed Cartesian log error intervals of half-width ε per cell. Do not equate special relativity with a specific transition law. No simulations, measured values or physical discovery claim.

1. F01. Derive a necessary and sufficient test of the constant relative response model without errors. Specify the role of common events, row calibration, unknown common modulation and positive durations.
2. F02. Derive an exact threshold at two species by two windows with free row and column factors. Evaluate [[1,1],[1,2]] and show what changes with known equal intrinsic calibrated rows.
3. F03. Extend the threshold to all finite dimensions via alternating cycles. Give a constructive sufficiency proof, including ties and the one-row or one-column limit. Decide whether checking rectangles alone always suffices.
4. F04. Test the family with log rows (1,−1,0), (0,1,−1), (−1,0,1). Compare the exact rectangle and full thresholds for fixed relative response. Give the zero-error determinant test under the affine law and leave its positive-error extension as a separate question. Analyze at least one case of overlapping predictions and one exact separation.
5. F05. Build an observationally equivalent variable-rate clock law on ordinary proper time and state the resulting obstruction to theory discrimination. Include unmatched windows and uncontrolled cell gain as negative controls. Propose a next analytical question.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R198/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
