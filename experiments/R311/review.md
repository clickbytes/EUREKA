# R311 · Independent review

2026-12-24. I sorted the 45 cards from `silent_on`, `formula` and `objective` before opening NOTES.md (I had read PLAN.md and `premises.json`). Then I compared, ran `check.py` (`PASS R311`) and reran the minimal-set search with my sorting. STO was opened at theory.md (changes, O6, S1 to S4, E1 to E8, F1 to F3), bridges.md (changes 3 to 5, B7) and correspondence.md. No outside source was opened.

## Sorting

The three cards without a gap agree (D1-03, D8-02, D8-05). The other cards agree except:

| Card | Notes | Mine | Reason |
|---|---|---|---|
| D7-01 | GRAV QM | + MOT | "gravitational support" is a force balance. D2-04 and D7-04 get MOT for the same kind of need. |
| D7-02 | GRAV STAT QM EM QCD WEAK | + MOT | the text names "hydrostatic support". |
| D7-05 | GRAV QM QCD | + MOT | a maximum mass is a result of the same balance. |
| D5-05 | QM EM | QM | formula and objective need only the rest-mass frequency. EM enters only through "Compton scattering" in the text. A judgement. |
| D9-05 | QM EM PHASE | maybe + STAT | the card contains kT_c. A judgement, not counted below. |

With my sorting the best count for each size is unchanged: 4, 8, 14, 20, 27, 33, 38, 41, 42. The coarse cut is unchanged: 19, 27, 36. The following do change: MOT is needed by 10 cards (not 7), EM by 21 (not 22), QM unblocks 1 card alone (not 0), and at size four only MOT EM GRAV QM is best (the tie with EM GRAV QM STAT goes). Adding STAT to D9-05 changes no best count.

## Findings

**E1 · ERROR · the gravity clash (F03 clash 2, table row, F04, P3, P4).** Einstein's equations with constant M_Pl do not make mass/M_Pl constant. STO's own L16 and T5 use Friedmann's equations with constant G and a mass ratio that depends on a field. correspondence.md (free-fall row) says the case with point-dependent masses is a scalar-tensor theory whose Jordan and Einstein frames are two descriptions of one theory: "In the Einstein frame the units run with position: that is change 2 made local." So a unit gauge with constant M is allowed. There v/M and Λ_QCD/M are fields that appear as matter-sector sources. The term 6M²(∂Ω/Ω)² shows only that M must transform, with a gradient term, when one goes to the other frame. It is the same theory, not "a different theory". What conflicts with the STO rule is the premise MTO (metric is the only gravitational field): FR09 records it as "denied by the STO rule". That holds if a field that sets masses counts as gravitational.
Fix:
- Table row: "Constant Ω is harmless. Point-dependent Ω moves to a frame where M_Pl is a field with a gradient term; constant M_Pl is one choice of units (correspondence.md). Clash only with MTO, when the ratio fields count as gravitational (FR09)."
- Clash 2: "MTO, not Einstein's equations, clashes: the rule wants further fields. With those fields as sources, Einstein's equations with constant M_Pl stand (L16, T5)."
- P3: "Accept Einstein's equations with the ratio fields as sources. Metric-only gravity holds only in the frozen sector (E7)."
- P4: drop "If GRAV is wanted in the full theory" and "a different theory". The testable content is E8b as written.
- F04: replace "Leaving out GRAV (because of clash 2)..." by "Clash 2 removes MTO from GRAV, not the field equation. No card is lost."

**E2 · ERROR · a clash is missed (F03).** The QM group contains GBO (Galilean boosts). This conflicts with change 1, which keeps intervals and causal order, and with LGT and EM in the same need-sets (D3-05, D5, D9).
Fix: add a row: "GBO holds only as the slow limit; exact agreement with change 1 needs a relativistic wave equation, which the group does not list." Also note that GRP (no dependence on date), read against a reference clock, holds only while the ratios do not drift.

**E3 · ERROR (overclaim) · universal free fall (clash 1, P9).** "β = 0" is the slope per unit potential (card D2-05). It removes the composition-dependent fall in the field of bodies. It does not stop v/Λ drifting in time, which O6 also covers through clocks (N2 and N5, theory.md "O6 has a refutable form"). The group keys do include RAT (constant ratios of rest energies), and RAT removes both. So the claim is right for RAT and too strong for "universal free fall" or PFF. Also, "STO's one testable difference" omits that the global form adds Λ = κ⟨T⟩/4 and a closed universe.
Fix: "Adding constant mass ratios (RAT) removes STO's one local observable, O6. Universal free fall alone (β = 0) removes only its free-fall half; clock drift remains." Change P9 to match, and rename the group "UFF / constant ratios".

**G1 · GAP · what "compatible" leaves.** The plan asks for extensions that respect the principle. The F04 table counts UFF, which the note says clashes. Fix: add "Without UFF the largest count is 41 of 42 (D2-05 stays, and STO is not silent in the usual sense there: S3 and L12 predict a departure)."

**G2 · GAP · numbers.** The note says numbers are not premises and that no addition supplies them. D6-01's only gap is "the value of fp", yet it counts as closed by QCD QM. The same holds partly for D6-03 (k_d). Fix: say that "closed" means the law is imported, not that the number is obtained, and name D6-01 as a card whose stated gap stays open.

**G3 · GAP · compatibility of field terms.** The QCD/WEAK row says "Survives with REG". A scalar (Higgs) gradient term is not invariant under point-dependent units unless ξ = 1/6 or the term is added (FR10, premise "Higgs gradient term"). Fix: add HGG to the row, and say that only mass terms and m dτ were checked.

**G4 · GAP (minor) · check.py.** `left != 0` does not show that 6M²(ȧ/a)² is not a total derivative. It is not one (in s = ln a it is ṡ²), but the script only asserts non-zero. Fix: assert that its Euler-Lagrange expression in a is non-zero, or say so in a comment.

**W1 · WORDING · "No group explains a silent law from STO's principle."** No systematic search for such a derivation was made. FR09 F04 supports it for gravity only. Fix: "None of the listed routes uses STO's principle to derive a silent law; no further search was made."

**W2 · WORDING · sensitivity to the cut.** It is stated honestly in F04, in Limits and in RUN-001, so F04 is not invalid. But it comes after the table, and it changes the headline: one coarse addition closes 19 cards against 4 for the best single addition of nine, and three close 36. Fix: put one sentence above the table: "These counts depend on how the additions are cut; only the separation into field theory, gravity and a rule for states is meant, and that separation is itself this sorter's choice." Do not quote "nine" or "five give 27" without it.

**W3 · WORDING.** "Cards no longer silent (of 42)" reads as card status. Only 13 cards are SILENT. Use "cards whose silent_on gap is closed". In the thermal row, a choice of coarse cells is not change 4 (labelling of a history); drop "4:".

**OK.** Partition and premise-key bookkeeping; the exhaustive search and all quoted counts; Maxwell weight 0 in four dimensions; m dτ and the mass term when the mass transforms, with its control; E/kT, d³x d³p/h³, u/T⁴; "tension, not proved" for Schrödinger's external time; "every addition is an import"; no novelty claim.

## Verdicts

| Target | Verdict |
|---|---|
| F01 sorting | accept after G2 and the MOT additions (or a stated reason against them) |
| F02 needs | accept after W1 |
| F03 compatibility | accept only after E1, E2, E3 and G3; as written, reject clash 2 |
| F04 smallest set | accept after E1, G1, W2, W3; counts confirmed |
| F05 proposals | accept after E1 (P3, P4) and E3 (P9) |

**Weakest step:** clash 2. It takes a choice of units (constant M_Pl) for a physical premise, against STO's own correspondence.md, L16 and T5.
