# R351 review 1 (method)

2026-12-25. Reviewer 1. Read: ORDER9, PLAN, the postulate rows of `theory.md`, then NOTES, check.py, sources, RUN-001, part of R345 NOTES. check.py: `PASS R351`, 0.4 s. No web. STO proofs not rerun.

## Own view, written before opening NOTES

Let x be measured, p unmeasured, K known physics, and pi(S) the set of x allowed by K with the postulates in S. A set I of two or more postulates has a relation of its own if pi(I) is strictly smaller than the intersection of pi(J) over the proper parts J of I. An elimination lemma can prove the absence of this only in one direction: if every point allowed by one item extends to each other item by choosing quantities that are independent of each other and of everything else, nothing joint exists. A count of equations and unknowns cannot prove it: it sees neither ranges nor special coefficients.

## Verdicts

| Target | Verdict |
|---|---|
| F01 | GAP: one term is missing, and K is used in two ways |
| F02 | Refutation of the plan's sentence holds (case 1). Cases 2 and 3: ERROR as written. Lemma correct after one repair |
| F03 | No joint equation: plausible, argued by hand. The 494-subset run is not evidence for it. Rule with global O5: open |
| F04 | OK as conditional statements (not re-derived) |
| F05 | OK as a test of the circuit search only |
| K3 | "no joint equation found in this formalisation; a joint inequality is not excluded". Not a plain "no" |

## Findings

### R1. ERROR (check.py, F03): the subset run cannot find anything

No unmeasured name occurs in two items that are ever combined. The only shared names are between `O5l` and `O5g`, which are never in the same run. A circuit across two items needs a shared name, so all 494 assertions hold by construction. They test the typing of the table, not the postulates.

The table also drops a shared quantity. F01 writes the field equation as <V'> + <beta rho> + J = 0, but `ITEMS["rule"]` is `{"dV_avg","J"}`: `beta` and `rho_hist` are missing, and `rho_hist` is in O5. I added them: still no circuit, because `J` is counted as private. So the output does not change, but the table is wrong.

`J`, `V_avg`, `dV_avg` and `kin_avg` are all functionals of one history phi(t) and one function V, tied by the equations of K. Treating them as independent names is the whole assumption.

Replacement for the F03 sentence that starts "[check.py](check.py) runs the matching":

> check.py runs the matching on all subsets. In the table no unmeasured quantity is named in two items that are combined, so the run cannot find a joint circuit: it only restates the table. The argument for "no joint equation" is the privacy of each quantity, made by hand above. For the rule with O5 it rests on J being independent of the history averages, which is assumed, not shown.

In check.py use `"rule": [{"dV_avg", "J", "rho_hist", "beta"}]` and say the same in a comment.

### R2. ERROR (F02): counterexamples 2 and 3 do not show what they say

F02 declares z unmeasured and shared.

- Case 2: `exp(p) = x - z` alone, with z unmeasured, restricts nothing. With item A of case 1 (x = z) it has no solution at all.
- Case 3: with x, w, z, y measured, item B alone already gives "x = w implies z = y". By the run's own definition this is not joint. check.py tests `(x - x) p = 1`, which is only "0 = 1".

Replacement:

> 2. Range. A: y = z. B: exp(p) = x - z. Each alone allows any (x, y). Together they give x > y.
> 3. Degenerate coefficient. A: z = 0. B: z p = y. Each alone allows any y. Together they give y = 0, although p is private and the matching succeeds.

Case 1 is correct and by itself refutes the plan's sentence.

### R3. GAP (check.py, F02): what matching misses

"Generic" is stated, and ranges are mentioned. Two blind spots should be named with examples. I ran the first three through `joint()`; all return `[]`.

- Unknowns that enter only in one combination: A: x = p + q, B: y = p + q. Union gives x = y.
- Shared unknown with private ranged ones: A: x = p + s^2, B: z = p - t^2. Union gives x >= z.
- Case 3 above.
- One unknown function under two names (V_avg and dV_avg; for V = V0 exp(s phi) they are one number).

Replacement for "Matching is blind to cases 2 and 3 above":

> The matching counts generic rank only. It misses ranges (also when the shared quantity is matched), special coefficients, unknowns that enter only in a combination, and two names for one function.

### R4. GAP (F02): domain of "neutral"

Neutrality is asked on B1, the solutions of K with item 1. The text then says "the same holds for every subset". A subset without item 1 needs neutrality on all solutions of K. The proof is otherwise correct and elementary. The local form also needs a solution point, p inside P_i, C^1 equations and full row rank.

Replacement:

> Call item i neutral if for every solution of K (in x, z) there is p_i in P_i with G_i = 0, the ranges P_i being independent of each other. Item 1 need not be neutral. Then pi(I) equals pi(item 1) for I containing item 1, and pi(K) otherwise.
> Local form: at a solution (x0, z0, p0) with p0 inside P_i, G_i continuously differentiable and dG_i/dp_i of full row rank, neutrality holds nearby.

Here pi(K) is the projection on x. The same z serves all items, because each p_i is chosen separately for a given (x, z).

### R5. GAP (F01, F03): K allows extra fields, O4 is counted without them

F01 says K "allows extra fields and any matter content". Then the running of lambda to M_Pl depends on unmeasured couplings, and O4 restricts nothing by itself (D4). F01 and F03 count O4 with "no unmeasured quantity", which is the Standard Model only. The joint result survives both readings, but "O4 and N1 have relations of their own" does not.

Replacement in F01: "K is general relativity and the Standard Model with its running. Extra matter content is allowed in the history. New particle fields in the running are not (with them O4 is neutral, D4)."

### R6. The changed definition: OK, with its price stated

It does not define away a restriction on the world. A toy with a real joint relation through a shared unmeasured quantity (A: x = p, B: z = p) is counted and found. What it excludes: A: x = y and B: y = z, all measured, give x = z, and that is not counted. This is right, since testing A and B tests it. The price: the verdict depends on what is labelled measured. A shared quantity that is measurable in principle but not measured must be labelled unmeasured, or a testable consequence is lost. The notes say this for history averages. Add the sentence:

> A relation that follows by substituting one measured relation into another is not counted. A quantity counts as measured only if it has been or can now be measured.

### R7. GAP (F03, check.py): "Lambda" with a rolling field

A constant shift of V cancels in sequestering (C2). With a field, the measured late-time term is Lambda_res + kappa V(now), and only V - V(now) enters it. So "V_avg free of either sign" (`diff(closure, V) == kap`) cannot be used through a constant offset: the freedom must come from the shape of V, partly fixed by the past. This does not show a joint restriction. It does show that the line in check.py is not a solvability proof.

Add to "The gap": "A constant in V drops out, so the needed freedom is in the shape of V over the unmeasured future only."

### R8. The open inequality: "not excluded" is right

I could not settle it. The future part of V is free, and H10 shows that both signs of the residual occur in one family, with a cutoff. A proof needs: for every measured past there is a future V and a cutoff for which a finite closed self-consistent history gives the observed total term. That is an existence statement about a nonlinear system, and no cheap identity decides it. "It cannot, by counting, leave an equation" is a heuristic, not proved: write "is not expected to".

### R9. F05: real, but narrow

The electroweak control has shared unknowns (g, g', v), so unlike ITEMS it can fail, and it finds the relation, confirmed exactly. Four equations in three unknowns make a circuit certain, and the spoiled version loses it for the same counting reason. It tests the search for shared unknowns. It tests neither ranges, nor the definition, nor F01.

Replacement for "This control tests the search": "This control tests the search for shared unknowns only. The postulate table has none, so it does not test the result of F03."

### R10. F01 against theory.md: OK otherwise

Rule (two ratios are fields), O1 to O3, O5 (derived under global sequestering; local adds a constant), O6 and N1 match the rows read. "O1, O2, O3, O6 add no equation" is a reading, and the notes say so. The factor v = factor x v_bare comes from the sequestering text (G1), not from the O5 row.

### R11. WORDING (summary)

Replace the first sentence with:

> In the formalisation of F01 I found no equation that needs two of the postulates. A joint inequality from the selection rule with the global closure is not excluded, so K3 is "no equation; inequality open".

## Weakest step

The privacy of the unmeasured quantities of the rule. It is typed into the table, and both the lemma and the check take it from there.
