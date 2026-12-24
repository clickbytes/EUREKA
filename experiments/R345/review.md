# R345 review

2026-12-24. Reviewed: NOTES.md, check.py, sources.md, RUN-001.md against [PLAN.md](PLAN.md). I derived the four pairs and the one-loop condition from PLAN.md and STO `theory.md` before opening NOTES.md (the derivation was done in working, not saved as a separate file). `check.py` run: `PASS R345`. External papers and the pinned STO commit were not checked.

## Verdict

**K1: "No" stands**, for the four pairs, under their premises. One exclusion (rule + O5) is argued on a ground that is not in the frozen rule. It must be replaced (E1). The verdict does not change.

| Target | Verdict |
|---|---|
| F01 | OK after G1 |
| F02 | OK (cited) |
| F03 O4 + O5 | OK: none, both forms |
| F03 rule + O5 | verdict OK, reason wrong (E1) |
| F03 O3 + O5 | OK: O5 alone |
| F03 rule + O4 | OK: does not count; wording of which part is joint (E2) |
| F04 | OK after E1 |
| F05 | OK, menu only; literature claims not checked |

## Own derivation (short)

- O4 + O5: O4 constrains couplings at M_Pl (L = ln(M_Pl/v) through running). O5 constrains Λ and the history. Each equation holds without the other.
- O3 + O5: O3 only names pieces of T that the background already has.
- Rule + O5: a field equation for the ratio field, and Λ = κ⟨T⟩/4 with the field inside T. Each needs one postulate only.
- Rule + O4: with ratios only, no new equation. With couplings as fields and O4 everywhere (extra premise), the variation below follows.
- One loop, λ = 0: 16 y⁴ = 2g⁴ + (g² + g'²)²; δln y = [g²(3g² + g'²) δln g + g'²(g² + g'²) δln g'] / [2g⁴ + (g² + g'²)²]. This agrees with NOTES. Only the top Yukawa is kept.

## Findings

### E1 · ERROR · "restricts nothing measured" is not a clause of the frozen rule

The rule asks for a relation among quantities that **can in principle** be measured. β, ⟨V⟩, ⟨φ̇²⟩ and J are such quantities. So the pair may not be excluded because no present value is restricted. The plan's "added to the count" clause tells us to count new unknowns. It does not say that an equation with many of them is not a relation.

The pair is excluded anyway, by clauses that are in the plan:

- "Count independent relations." The combined formula is (2) with ⟨βρ⟩ removed by (1). (1) needs the rule and not O5. (2) is O5's relation and holds without the rule, which only adds entries to T. The pair has no independent relation beyond these two.
- The action for φ (one canonical field, V, m(φ)) is not given by any postulate. Constant β and V' = ξV are set by hand. By the plan these are assumptions, so the combined formula does not count.

Replace in F03, from "This equation does use both postulates." to the end of that subsection, with:

> This formula is not a new relation. It is (2) with one term removed by (1). (1) follows from the rule with a chosen action and does not use O5. (2) is O5's relation and holds without the rule, which only adds entries to T. The count of independent relations for the pair equals the count for the two halves. The formula also needs a one-field action, constant β and V' = sV, which are chosen by hand and are not postulates.
> **Global and local: fails** the independence clause and the hand-set clause. Separately, as information: it holds unmeasured β, s, J and history averages, and ΔΛ in the local form. The drift today depends on initial data, which are free.

Replace the F04 table row with:

> | rule + O5 | no independent joint relation | same, with ΔΛ free | independence; hand-set action, β and V' |

Replace "Where I differ" item 1 with:

> 1. **Rule + O5.** An explicit combined formula can be written. It is not an independent relation: it is the closure relation with one term removed by the field equation.

Replace the "Weakest step" paragraph with:

> **Weakest step.** The verdict on rule + O5 rests on reading a combination of a one-postulate field equation and a one-postulate closure relation as no new relation. Without that reading, any two equations that share a term would count.

Replace the second summary sentence with:

> In one pair (selection rule with closure) the two equations can be combined, but the result is not an independent relation and needs choices made by hand.

In RUN-001 replace "rule + O5 gives a non-restricting equation" with "rule + O5 gives only a combination of two one-postulate equations".

### E2 · ERROR · summary and rule + O4: wrong premise is said to fail, and the static equation is not joint

"The Standard Model values already fail that premise" is wrong. They fail O4 itself (D3). The new premise (couplings are fields) is not tested by those values. Also, 16 y⁴ = 2g⁴ + (g² + g'²)² at one point is O4 plus background: it fails the drop-one clause. Only the variation uses the extended rule.

Replace the third summary sentence with:

> A joint equation between variations (selection rule with Higgs postulate) appears only with a new premise, and the Higgs postulate itself already fails for Standard Model values (D3).

In F03 replace "This is a real joint equation." with "The first line is O4 alone. The second, the variation, is a real joint equation."

### E3 · ERROR (small) · "for any Λ some β satisfies it"

Not for Λ = κ(⟨φ̇²⟩ - 4⟨V⟩)/4 (+ ΔΛ), unless s⟨V⟩ + J = 0: no finite β gives it. The check solves generically and does not see this. If the sentence is kept, write "for any Λ but one value some β satisfies it", and change the check comment the same way.

### G1 · GAP · F01 says the rule gives no relation, F03 then uses its field equation

In the F01 rule row replace "none; O6 needs the further two-origin premise" with "none until an action for the field is chosen (then its field equation); O6 needs the further two-origin premise".

### W1 · WORDING · symbol ξ is used twice

ξ is the curvature coupling in F01 and the potential slope in F03 and `check.py`. Use s for the slope.

### W2 · WORDING · summary on F05

Replace "Of the extra premises in F05, only" with "Of the four premises in F05, apart from the static O4 part of number 1, only".

## Triple tried: rule + O4 + O5 (outside the plan)

Equations: λ = β_λ = 0 at M_Pl (O4); the field equation for φ = ratio (rule, chosen action); Λ = κ⟨T⟩/4 (+ ΔΛ) (O5). The only shared quantity is L(φ) = ln(M_Pl/v). If the couplings at M_Pl are constants, O4 fixes them and the low-energy couplings follow L by ordinary running, which happens with or without O4. O5 does not enter that. If the rule's field is also identified with D4's scalar, O4 can fix a portal coupling, but this identification is a new premise, D4 also needs a heavy neutrino, and M_S, λ_s and the history stay free. **No relation found.** This is one short attempt, not a proof.

Suggested addition to F04: "One triple (rule + O4 + O5) was tried briefly in review: none found."

## Not checked

The literature rows of F05 and their numbers, the R341 limits, D3 and D4 numerics, the pre-review comparison items 2 to 4.
