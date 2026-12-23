# R196 · When does a shared multiplier bias an integrated clock ratio?

2026-12-23 · Chapter 27 · Coordinator and three workers. EUREKA base 25eaa4275da1a4e78bbbaccb4b8bcc8852930fab. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

When does common scaling cancel in integrated clock ratios? Compare the instantaneous S1/S2 identities in pinned STO docs/theory.md and R191–R195. One proper window T > 0 s, state x in [a,b] with 0 < a ≤ b, common dimensionless multiplier λ in [l,u], 0 < l ≤ u finite. Piecewise continuous profiles with jumps allowed. Hypothetical normalized rates λ times 1, x, x². Ratios only. No dynamics, closed budget, displacement or external time profile supplied.

1. F01. Distinguish instantaneous and integrated cancellation. Derive the covariance criterion for an unbiased mean.
2. F02. Identify the proper-time relabeling ambiguity including the case of constant scaling, and decide whether the zero-variance test survives.
3. F03. Prove a sharp global bound on the difference of the inferred and unweighted means given only both bands. Give equality conditions and zero branches.
4. F04. Resolve x in [1/2,3/2], λ in [1,4]. Construct indistinguishable histories, compare opposite signs, and test whether a small common drift can be ignored without a bound.
5. F05. Replace the shared multiplier by independent positive channel factors. Test whether the constancy criterion survives. Clarify what a calibrated independent proper-time record or a measured multiplier would add.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R196/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
