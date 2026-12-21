# R152 · Independent review

## Decision: major correction required before acceptance

The piecewise formulas and the derivative on a fixed branch look algebraically consistent on the stated positive domain. The central finite-reading conclusion is overstated, however, and the current checker does not verify its advertised witness.

### Three readings and the quantifiers

The proof says that *no finite number* of exact readings can force a unique global contact. Its construction takes an arbitrary finite setting set, lets (Q) be its maximum, and chooses two contacts above all tested scaled momenta. This constructs a pair of different-contact models with identical readings **for the particular root-branch dataset**. It proves that the model class is not globally identifiable from every possible finite design, or that there exist finite datasets with nonunique contacts. It does not show that an arbitrary observed dataset, including readings made after one or both contacts, cannot identify a contact. The sentence “No finite number ... can force” reads as the stronger universal claim and should be restricted to the exhibited all-root data (or supported by a stronger theorem).

The needed contact conditions should be written per level: for all sampled (q_j), (a_i>q_j/M_i), (i=1,2). Given (M_2>M_1), requiring both common candidate contacts (a,\tilde a>Q/M_1) is sufficient, but say that the competing worlds set their contacts accordingly. These worlds match a chosen common root-branch dataset; they do not prove that every possible three-reading dataset has a second explanation.

The alleged “three arbitrary finite settings” check is tautological: each assertion subtracts an expression from itself. It proves neither equal readings across different-contact worlds nor that the branches remain root. A useful exact witness would define two distinct contact pairs, impose explicit inequalities for three selected (q_j), evaluate the root branches in both worlds, and check equal (B(q_j)) while checking different eventual plateau slopes or contacts. The same issue affects the plan's phrase “Test equal readings for two vs three distinct settings via derivative signs”: the current code contains no two-vs-three minimality argument.

### Other review notes

- The explicit 13/15 and 4/5 control is internally branch-labelled, but the code does not establish its branch inequalities. Add (q\ge a_iM_i) for each tangent branch and (q\le a_iM_i) for each root branch at each setting; equality is allowed because the pieces join with matching first derivative.
- The text's “below both contacts it is negative since (M_2>M_1)” is correct only when both levels are on root branches: (q/M_2<q/M_1) and (s/\sqrt{1+s^2}) is increasing. Make that branch qualification explicit. Above both contacts the derivative sign is indeed the sign of the plateau-slope difference.
- The variable-contact chain rule is correctly conditional on (a(U)) differentiable. In the displayed bump, (a'(U_1)=a'(U_2)=0), so it shows endpoint contacts and derivatives agreeing while the interior varies; it does not itself demonstrate a nonzero endpoint response correction. Keep that distinction clear.
- Please run the stated checker when recording the review result; its success only validates the coded identities, not the corrected identifiability theorem or physical interpretation.

Suggested bounded conclusion: “There exist finite exact reading sets, including three distinct all-root settings, that leave distinct finite contacts observationally equivalent; therefore no fixed finite reading count guarantees global contact identification over this model class.” This is directly supported by the construction. Whether a particular non-root dataset identifies one or both contacts remains unresolved and should not be decided by the present proof.

## Adjudication of revised three-reading proof

The revision now poses a different, narrower theorem: with (M_2>M_1>0), δ fixed, and independent positive finite contacts, three equal values of (B) at distinct positive (q) force (a_1=a_2), with all three readings on the common plateau. The derivative formula supports this claim. Writing (s_i(q)=\min(q/M_i,a_i)), δ(B'=v(s_2)-v(s_1)), and (v) is strictly increasing. If (a_2<a_1), then (s_2<s_1) for every (q>0), so B is strictly decreasing. If (a_2>a_1), then B decreases for (0<q<M_2a_1), is strictly increasing for (q>M_2a_1), and has at most two intersections with any horizontal line. Therefore three distinct equal readings exclude both strict contact orderings. If contacts are equal, B decreases before (M_2a_1) and is constant from that point onward, so three equal values require the smallest sampled (q\ge M_2a_1). This establishes the revised theorem under its fixed-parameter, exact-readout assumptions.

The two-reading minimality example is valid as a counterexample to “two equal readings imply common contact” with the fixed supplied values: for (M_1=2,M_2=4,δ=2), contacts (a_1=3/4,a_2=4/3), the two distinct readings (q=5/3,55/12) both give (13/15), with level 1 tangent and level 2 on its root branch at both settings. The additional common-contact/half-scale plateau example is an alias only when masses and gap are allowed to change; label it as such. It is not needed for minimality under fixed masses.

The revised checker passes:

```text
.venv/bin/python experiments/R152/check.py
PASS R152 exact secant, derivative, supplied values, finite-reading obstruction, variable-contact response and boundaries
```

It now evaluates the supplied unequal-contact data by branch inequalities and checks the common-contact plateau alias. It still does not verify the central three-reading theorem or its minimality proof: there are no symbolic checks of the (a_2<a_1) strict-order case, the (a_2>a_1) decrease-then-increase case, or the statement that a horizontal line meets that curve at most twice. The code check `level(2,3,X)-level(2,4,X)` is unrelated to the plateau alias and is equal simply because both branches are root over the tested range; it should be removed or replaced with a named, relevant assertion. The theorem is analytically justified in the proof, but the run's “finite-reading obstruction” label overstates the coded coverage. The earlier finite-root-set nonidentifiability statement remains correct with its existential-data quantifier, and is distinct from this revised three-equal-readings result.

Review disposition: revised analytical argument accepted as a sound conditional proof on the stated domain; checker coverage is partial, and the purported plateau-alias test includes an irrelevant equality. Keep these limits explicit in the run record and checker output.
