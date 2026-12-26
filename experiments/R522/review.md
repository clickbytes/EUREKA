# R522 independent review

Reviewed the frozen plan, T1–T5 derivations, exact checker and outputs. No source material or other files were changed.

## Verdict

**No mandatory correction found.** Nuisance cancellation, the finite positive counterexample, the coercive proportional-transfer bound, and the bounded-mismatch root are valid within the displayed finite-dimensional effective model.

## Checks

- For symmetric Pᵢ, the common nuisance coefficient in a weighted sum is (c₁P₁+c₂P₂)g. At fixed g, cancellation for every h is exactly its vanishing. In two source channels, a nonzero two-weight cancellation exists when P₁g and P₂g are nonzero and collinear, or when both are zero. If exactly one is zero, the only cancellation assigns zero weight to the other source, so no two-source comparison remains. The ordinary difference requires P₁g=P₂g. The proportional-transfer contrast has the stated sign and quadratic form.
- The T3 witness checks directly: with g=t(1,1), h=3t(1,−1), P₁=I, P₂=diag(1,2), f₁=0, f₂=1, both readings vanish for all t while ‖g‖ grows. Both matrices are positive definite. The notes correctly separate this algebraic unbounded family from physical admissibility outside an unstated weak-field domain.
- In T4, P⪰pI with p>0 gives gᵀPg≥p‖g‖²; the signed contrast then yields the stated bound. Equal source weights, a zero transfer factor, a semidefinite nullspace, and a zero gradient are correctly identified as lost-information branches.
- In T5, the difference is gᵀQg+gᵀΔPh. If symmetric Q is uniformly positive or negative with gap q, then q r²≤E+H‖ΔP‖op r. The displayed positive root is correct, including E=0. A null or indefinite Q supplies no such coercive norm bound.
- The kinetic implication uses ‖φ̇‖/M≤H₀√(3Ωφ(1+wφ)), consistent with the canonical scalar energy identity under the added R448 cosmology premises. The notes state that the source and clock must constrain the same gradient and that locality, homogeneity and no screening are additional assumptions.

`.venv/bin/python -B experiments/R522/check.py` passed all five controls. It checks identities and witnesses, not the physical validity domain of Pᵢ.
