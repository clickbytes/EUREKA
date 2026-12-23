# R197 · Which two-scale tests survive unknown calibration?

2026-12-23 · Chapter 28 · Coordinator and three workers. EUREKA base ed50fc7b0b25ad516925b4e1cb6a8d1714b5cf76. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls. One bounded analytical question under A03/A04/A08/A12. Review [the queue](../../docs/NEXT-FIVE.md) and [comparison method](../../docs/RESEARCH.md).

## Question and controls

Which tests of a two-scale response survive integration and calibration? Start from S1, S2 and S4 of STO docs/theory.md and proofs/scale.py. Impose, as an extra law, rates κᵢ(aᵢΛ+bᵢv), positive on the same proper-time windows, Λ and v positive energies in J, known nonnegative dimensionless coefficient rows with no zero row, κᵢ in Hz/J. Allow positive unknown row and column gains on total counts, including proper-duration differences in the integrated scales. At least two species and two windows. No measured couplings or physical identification of a transition.

1. F01. Derive a two-column representation and interpret the integrated ratio v/Λ, including the weighting from R196.
2. F02. Factor all two-by-two minors, derive the exact rank-one branches and a gain-independent cross ratio. Establish a necessary three-by-three test.
3. F03. For known relative row calibration give a necessary and sufficient reconstruction with a nondegenerate pair, all extra rows and strict positivity. Include proportional composition and denominator branches.
4. F04. Resolve the example rows (1,0),(0,1),(1,1) and integrated ratios 1 and 2. Compare equal integrated ratios from varying paths. Show why rank at most two alone does not ensure the known composition law, even with arbitrary positive row and column gains.
5. F05. Replace the affine transition law by a nonlinear response. Give a rank-three witness. Separate tests of clock response from inference about the underlying scales.

## Execution contract

One five-target batch. F01 → (F02 and F03 independently) → F04 → F05. The source worker checks meanings and substitutions. The constructive worker and coordinator derive separately. A reviewer outside the derivation challenges signs, units, branches and witnesses. Stop per target at proof, counterexample or a precise obstruction. Record failures and amendments. No simulation, fit, measurement, experimental confirmation or novelty claim. Exact symbolic tolerance zero. A new physical claim requires a separate protocol. Archive commands, versions and full output.

~~~sh
.venv/bin/python experiments/R197/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~
