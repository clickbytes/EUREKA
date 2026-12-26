# R522 independent review

Reviewed the frozen plan, T1–T5 derivations, exact checker and outputs. No source material or other files were changed.

## Verdict

**No mandatory correction found.** The nuisance cancellation, the finite positive counterexample, the coercive proportional-transfer bound, and the bounded-mismatch root are valid within the displayed finite-dimensional effective model.

## Checks

- For symmetric (P_i), the common nuisance coefficient in a weighted sum is ((c_1P_1+c_2P_2)g). At fixed (g), cancellation for every (h) is exactly its vanishing. In two source channels, a nonzero two-weight cancellation exists when the two vectors (P_1g,P_2g) are nonzero and collinear, or when both are zero. If exactly one is zero, the only cancellation assigns zero weight to the other source, so no two-source comparison remains. The ordinary difference requires (P_1g=P_2g). The proportional-transfer contrast has the stated sign and quadratic form.
- The T3 witness checks directly: with (g=t(1,1)), (h=3t(1,-1)), (P_1=I), (P_2=\mathrm{diag}(1,2)), (f_1=0,f_2=1), both readings vanish for all (t), while ‖g‖ grows. Both matrices are positive definite. The notes correctly separate this algebraic unbounded family from physical admissibility outside an unstated weak-field domain.
- In T4, (P\succeq pI) with (p>0) gives (g^TPg\ge p\|g\|^2); the signed contrast then yields the stated bound. Equal source weights, a zero transfer factor, a semidefinite nullspace, and a zero gradient are correctly identified as lost-information branches.
- In T5, the difference is (g^TQg+g^T\Delta P h). If the symmetric (Q) is uniformly positive or negative with gap (q), then (q r^2\le E+H\|\Delta P\|_{op}r). The displayed positive root is correct, including (E=0). A null or indefinite (Q) supplies no such coercive norm bound.
- The kinetic implication uses ‖\dot\phi‖/M\le H_0\sqrt{3\Omega_\phi(1+w_\phi)}), consistent with the canonical scalar energy identity under the added R448 cosmology premises. The notes state that the source and clock must constrain the same gradient and that locality, homogeneity and no screening are additional assumptions.

`.venv/bin/python -B experiments/R522/check.py` passed all five controls. It checks identities and witnesses, not the physical validity domain of (P_i).
