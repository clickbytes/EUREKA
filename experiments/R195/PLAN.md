# R195 · How tightly do mass-sensitive ratios bound elapsed proper time?

2026-12-23 · Chapter 26 · Coordinator and three workers. EUREKA base ecf4bc9d71fb3f0d95c6e8586553d5005c53f180. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

Can two calibrated ratios bound elapsed proper time as a fraction of lab time at fixed energy? Use R178–R179 point-only kinematics E = γmc² fixed on each segment in one lab, m_ref = E/c² as a fixed mass standard, z = m/m_ref ∈ [a,b] ⊂ (0,1]. R191-style local transition powers now refer to mass, not temperature. Data are ratios alone, with no absolute normalized count. Allow finite piecewise-constant segments and external exchanges. No displacement constraint or closed-system claim. Compare proper-time moments with the lab-time trace action I, without assuming its measurement.

1. F01. Derive mean and variance of z under proper-time weighting from ratios for powers 0,1,2. Relate the reciprocal mean to r = τ_total/T_lab and the trace to q = I/(E T_lab).
2. F02. Identify every feasible moment branch including a singleton band and zero or maximal variance.
3. F03. Prove sharp upper and lower bounds on the reciprocal moment. Give attaining laws, all intermediate r and the change to lab dwell fractions.
4. F04. Resolve the exact case a = 1/4, b = 1, μ = 5/8, V = 1/16. Compare an exponent −1 channel or a measured trace with the ratio-only interval.
5. F05. Replace the mass standard by an unrelated temperature ratio, or remove fixed E. Decide which duration conclusions survive. Keep dimensionless response separate from trace and physical mass dynamics.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R195/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
