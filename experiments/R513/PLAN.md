# R513 · How accurate must three clock readings be?

E-470 · EUREKA · 2026-12-26. Analytical follow-up to R511 and R512 at 81a66e6. Same source pins, proper-time units and calibration as R511. Undamped constant known frequency only. U positive and fixed independently for a benchmark. No simulation. Candidate projection method known before calculations.

K1 eliminate constant offset by distance in maximum norm → K2 minimize over phase using three unit-circle points → K3 derive the sharp disjointness threshold for two bounded-error hypotheses and find optimal spacing → K4 evaluate both R511 endpoints for a 10-year spacing → K5 challenge with unknown linear clock drift and a fourth sample. Exact closed intervals, same absolute error bound per reading under each hypothesis. Test equalities, aliases, lower bounds, attainable phase and zero amplitude. Distinguish zero exact differences from indistinguishability under errors. No claim about actual instrument performance. Fail uniform discrimination if two closed sets touch.

Stop after these five goals. Python -B experiments/R513/check.py with SymPy and direct stable evaluations. Independent review before publication. No novelty assessment.
