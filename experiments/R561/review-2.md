# R561 independent adversarial review 2

Scope: the uniform relative-density tolerance and the claims about all positive phases, unknown amplitude, time drift, and closed error budgets. The exact checker is a set of local identities and rational inequalities; passing it does not verify the interval proof.

## Positive phases and amplitude

For `h>0`, the reference response `d0*` is positive for every `p>0` and every positive amplitude `F`: a nonzero sine cannot vanish on an interval of positive length. The small-phase proof correctly cancels the common `p^4` scale before taking `p -> 0`, so unknown amplitude alone does not break that bound. The high-phase argument also has the right phase-independent starting point: for interval length `L=2ph`, the minimum unweighted mean of `sin²` over arbitrary starting phase is `(1-|sin L|/L)/2`, which is positive for `L>0`. Thus nodes and phase wraps are not a pointwise counterexample at fixed positive h.

But the requested uniformity is conditional and its quantitative chain needs an explicit audit. The `u_j` are separately normalized, zero-mean density perturbations, not arbitrary gain or timing changes. BF2/BF3 bound each raw reading error by a multiple of `F`; converting that to the three contrast errors requires the actual absolute coefficient sums of each R554 contrast. In particular, a per-reading bound `d0*/500` does not itself imply the same bound on `d0`, `d1`, or `d2`. Show the coefficient propagation and verify that the later constants (including `1-2/500`) dominate the relevant contrast perturbations for every p, including the small-p limit. The current checker only checks rational inequalities and a local Taylor derivative; it does not check those estimates or their uniform quantifiers.

The BF4 conclusion is about a specified arithmetic square-response record and a common reference density with independently perturbed, normalized profiles satisfying `|u_j|<=10^-9`. It is not a tolerance theorem for arbitrary positive phases of the true two-mode record, arbitrary amplitudes relative to it, fractional/log responses, or independent time drift. The coefficient `A` sets the scale and the true witness is fixed; a theorem uniform over all positive true amplitudes would need budgets and profile errors to scale homogeneously with that amplitude. If the true contrast tends to zero through a node, a fixed absolute error budget can cover the signal. State the needed amplitude-relative normalization explicitly.

## Drift, cancellation, and closed errors

The separate normalization `integral u_j dw0=0` removes a gate's common multiplicative density change; it does not cover timestamp displacement, support movement, clock-rate drift, frequency uncertainty, or a changing exposure coordinate. The R561 notes correctly give a node/timing witness for independently movable supports with unbounded candidate amplitude, but the check only proves a second derivative and positivity at one selected shift. It does not prove the simultaneous four-row interpolation claimed in the notes; that requires a continuity/IVT argument with a shared finite amplitude and nonzero derivative or monotonic segment for all four rows. Treat this as a written conditional witness until that argument is made explicit.

Closed budgets include equality. The exclusion therefore needs a strict separation margin after propagating all profile errors through the contrast map and intersecting the same joint error set for both hypotheses. Merely having strict ideal signs is insufficient if an allowed closed error set reaches either boundary. The argument's use of two per-hypothesis budgets must preserve their sum and any common-zero quotient; no independent sign test may discard correlations. The finite rational assertions do not establish this feasibility separation by themselves.

## Mandatory scope and review disposition

I find no simple phase-node counterexample to the stated fixed-h, common-reference, normalized-density bound. The central claim remains plausible but is not fully established by the displayed reproduction controls. Required before upgrading the robustness claim: (1) publish the complete raw-reading-to-contrast constants with their p-uniform bounds, (2) state amplitude-scaled closed budgets and distinguish them from absolute budgets, and (3) either complete or narrow the independent timing-drift witness. Until then, retain BF2–BF4 as conditional derivations with unresolved verification of the quantitative propagation, and BF5 as an asserted but incompletely checked obstruction.

## Reproduction

Run only `.venv/bin/python -B experiments/R561/check.py`. It checks contrast coefficients, a kernel identity, one positive moment determinant, rational bound fragments, and local node derivatives. It does not certify the all-p uniform theorem, arbitrary error-set intersection, or the four-row timing construction. Record full output and failures in the session run log.
