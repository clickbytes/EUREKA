# R289 · Independent review

2026-12-24. Internal review by a separate worker, not peer review. Check: [review_independent.py](review_independent.py) (own retyped graph; reads only the list at commit a276b31). The author's `check.py` passes; the snapshot hash matches the commit. Analytical only.

**Verdict: CONDITIONAL. The counts reproduce as arithmetic. One new derivation runs against the case that uses the entry (ERROR 1), one of the three "could shorten" exchanges breaks the run's own counting rule (ERROR 2), and one reason given for a refusal is false (ERROR 3).**

## Derived before opening the author's files

Read first: the R289 plan, R272 F01, `subs.py`, its review, the list at a276b31, SYNTHESIS-3, and the price notes R280 F04, R281 F04, R286 F04 with search hits from other notes.

- 62 cases, 327 used entries (132 law, 26 symmetry, 144 domain, 25 definition). R272's derivations give **289 entries, 127 laws and symmetries**. Against 50 cases (278, 240, 103): R273 takes the old cases to 272 used entries.
- CTX and CTV are now used by no case but still stand in parent lists.
- Candidates seen: ISE from ISO, HOM; ISV from REL, ISO, HOM (both invert FR51). I did not derive FWK or LOW beforehand.
- R272's low steps alone give 103 (100 with three further derivations). The new reclassifications behind 87 I did **not** derive; I only replayed them.
- Owner choices seen: restate FR34 (−2 entries, −1 law); restate FR41 (−1 law); merge CWT/CSB (−1 domain); merge ADE/ADC (−1 domain); ROT/TRA (nothing after derivations). I did **not** derive D4, D5 or D7 beforehand.

With the author's three derivations my figures agree: 286 and 124. The range ends 87 and 154 reproduce.

## Findings

1. **ERROR · LOW ← OSP, BND, QNT is a loop with FR57.** FR57 marks OSP REDUNDANT because OSP follows from LOW, NTP, ABL and the step premises (R280 F02, F04). F01 now derives LOW from OSP. F02 even says LOW "returns if OSP leaves". The loop test passes only because case derivations are not edges of the graph; with OSP ← LOW added it fails. The parent list also lacks EGN: QNT speaks of action, and a floor on energy gives a lowest step only if energy rises with the step. FR57 lists neither BND nor QNT. Take LOW back: **287 entries, 125**. The low end then reads 88.
2. **ERROR · FR49's net −2 (F02, F04 D7, the page).** R272 refused this substitution: CPS is worded for one state, and each bath and each pair of modes needs its own instance, which no entry states. R270 F04 uses the premise in exactly this way (CPS on each bath alone; JNT for each pair of modes). F02 says "a sentence with no entry counts one", but counts no instance. D7 names the condition and still counts it as free. With one clause for the baths and one for the mode pairs the net is 0. Then "three of them could shorten the list" is two, and the 280 entries of D1–D7 is not established. The law count (120) does not move.
3. **ERROR · the reason for refusing ISE is false.** F01 says HOM, ISO and FLT "cover flat space only". HOM with ISO at one point gives isotropy at every point of any homogeneous space: conjugate the rotations by a translation. No flatness is used. So ISE is derivable at the same standard as ISV. Either refuse both (both invert FR51) or accept both (123, or 122 without LOW). State one rule.
4. **GAP · all three new derivations invert a case.** FR51: ISV gives HOM. FR54: FWK gives a floor (BND). FR57: LOW with others gives OSP. F01 and F05 admit this for FWK and ISV, not for LOW. A count over a union allows it, because the parent stays as an assumption. R272's rule asks that the derivation cover the case; here it covers it only by assuming the case's conclusion. Show **127 beside 124** wherever 124 is quoted. The page gives 127 once and does not say why one might prefer it.
5. **GAP · FR56 net 0 is wrong by the table's own rule.** The table says "a clause on momentum" would enter. R279 F04 says it is not in any entry. `F02.py` gives FR56 an empty `nokey`. FR48 gets +2 for clauses when nothing leaves; FR56 should get +1.
6. **GAP · F04 misses a merge.** The plan names "merging entries". ADE and ADC are both "energies add" (R272 F01 section D; FR49's page calls its ADC row ADE). Merging them takes one domain entry: all together would be one entry lower. F04 speaks of "a fourth near-duplicate" without naming a second or third.
7. **GAP · D5 is not a choice of the owner in the sense of the others.** R272 refused FLO and R278 leaves it UNRESOLVED. It needs a decision on what "importing p = λk" imports, which is closer to an open proof than to wording. The page lists it beside the rewordings, and "the momentum step" is in "all five" (121).
8. **GAP · the page omits that the premises cannot all be true together.** F05 gives this as a reason why the count is no number of laws. The page only says the estimate "was not redone". Add one sentence: the list still holds pairs that clash in one world (R272 F02).
9. **WORDING · the gravity example.** "The premises of Einstein's gravity equation give ten other entries": SRC is derived with the flux law (FLX), and two of the ten (SRE, DIV) are statements of the gravity equation itself. Say "a set of 22 premises, most of them about gravity, gives ten entries". The recount is right: ten law entries, cases FR08, FR09, FR16, FR26, FR27, FR58, 22 kept roots. These are R257's derivations, not a new exchange, and not "one premise for two or more".
10. **WORDING · F03, P3.** "N can take the place of s" should require R ∪ {N} to be consistent; otherwise any sentence that contradicts R qualifies. The sentence "the closer a new premise is to the weakest possible, the more it repeats the result" is a remark, not part of the proof.
11. **WORDING · page readability.** "The gauge case without the moving-observer premises in its row" and "the older premises on energy and momentum steps" cannot be read without the project. The row with zero effect (D4) can go. "Three new premises follow from older ones" should say that each assumes what one case had concluded.
12. **WORDING · ranking.** R290 to R293 are now frozen on ranks 1, 8, 2 and 6 (CANDIDATES, seventh wave; commit 37a317e, made after F05). Say so in F05 and on the page. "For new physics" overstates: these are reconstructions of known physics.

## Points pressed that held

- **Derived uses in FR51–FR62:** the 13 derived entries listed are complete. EAF in FR53 rests on BOO, which has K > 0, while FR53 also treats K = 0; this follows R257's earlier use for a fluid and was not changed.
- **R273's verdict changes:** ten, as tabled; dropping CTX and CTV from parent lists is right.
- **Exchange table:** for FR47, FR49, FR55, FR57, FR58 and FR62 every quoted sentence is on the page or note named, word for word (the FR57 one is a fragment of a longer sentence). FR58's net agrees with its page. FR55 and FR62 differ from the numbers on their pages only because the entering entries are counted now. FR47's +3 depends on finding 1 (+2 without LOW's return).
- **F03 P1, P2:** correct. **P3:** correct with finding 10.
- **F04 D1–D3:** counts agree with mine. D6 agrees. D1 to D5 do not interact beyond what is stated.
- **The smallest number:** the answer is honest. No count is used as a number of laws of nature. No novelty is claimed. The 22 and 13 are quoted with their wording condition.
- **Ranking:** no ranked question is already answered by a finished case. FR64 derived a dispersion relation from causality; rank 4 asks a different thing (local equations).

## Not checked

The pages of FR48, FR52, FR54, FR56, FR59 to FR61 beyond their openings, price lines and search hits; FR51 and FR53 only in part. The physics of the R257 and R272 derivations. The low-end reclassifications of the new entries (NJS, RTL, EXE, FLS to POL, MVL): replayed, not judged one by one. The experiments recalled in F05 and its calibre and difficulty ratings. The domain entries were not searched for further derivations. R282's 13 of 22.

## Weakest step

The choice of which converses count as derivations. The step from 127 to 124 rests on three premises that each turn a case around, one of them (LOW) against the register's own verdict, while a fourth of the same kind (ISE) is refused for a wrong reason. The exchange table is the next weakest: read by hand, with clauses counted in some rows and not in others.

## Second round

2026-12-24. Read after the corrections: F01 to F05, `common.py`, the scripts, RUN-001, SYNTHESIS-4 and P178 (source, registry, final equations, all eight PDF pages at low resolution). The first round above is unchanged and refers to the first version (286, 124, 87, 282/121, 280/120). [review_independent.py](review_independent.py) keeps those figures as marked and adds section 9 for the corrected ones.

**Verdict: CONDITIONAL. The corrected numbers reproduce and agree across page, notes, registry, final equations and paper. One stale passage in F05 should be removed before release.**

### Checks

1. **The rule on turned-around derivations.** Applied evenly to what the register records. I scanned every derived entry, using case and parent marked REDUNDANT in that case. Besides GBO from GAL (FR14) there are DEN from GAL (FR14), DIV and SRE from ACT (FR09) and BOO from REL (FR04). In none is the parent the case's conclusion; each is an unneeded or duplicate premise. So the reason for keeping GBO from GAL is sound: FR14 concludes the free wave equation, not GAL, and GAL stays counted (for FR53). The one case the verdicts do not show is EAF from ACT in FR53, where the parent's wording holds the case's conclusion. F01 discloses it. Refusing it would give 128. The loop test has hand-chosen edges for FR51, FR54 and FR57 only.
2. **Counts.** 327, 289 entries, 109 laws, 18 symmetries, 127, 89 used by one case, 38 by more: all reproduce. Low end 86: the reading-as-clause steps give 89 (LOW among them), then FWK, ISV and ISE give 86. High end 154: contested derivations refused 147, UNQ 148, CEL, KER, STR, REG 152, CBF, NIW 154. With all four turned-around derivations: 285 and 123.
3. **Exchange table.** FR49 at 0 and FR56 at +1 follow the table's rule. FR47 and FR57 fall to +2, rightly, since LOW is now counted. Only FR58 and FR62 are negative.
4. **Choices.** C1 287/126, C2 288/127, C3 288/127, C4 289/126, C5 288/126, all five 284/124. FLO alone 288/126, with the five 283/123. All reproduce. C4 and C5 do not count one removal twice.
5. **Page and paper.** The short answer is right. No count is presented as a number of laws of nature. No novelty is claimed. The final equations match the notes. The PDF shows no visible overflow.

### First-round findings

| finding | state |
|---|---|
| 1 LOW loop, missing EGN | resolved |
| 2 FR49 net | resolved |
| 3 reason against ISE | resolved |
| 4 inverted derivations | resolved; none counted |
| 5 FR56 clause | resolved |
| 6 ADE/ADC | resolved |
| 7 FLO | resolved |
| 8 premises clash | resolved on page and paper |
| 9 gravity example | resolved |
| 10 consistency in P3 | resolved; new wording item W1 |
| 11 readability | partly; see W3 |
| 12 ranking and frozen runs | resolved; see W5 |

### Remaining

**ERROR**

- E1. F05, "Weakest steps", still describes the first version: it says LOW follows from OSP and that FWK and ISV are derived. F01 now refuses all of them. Replace the two bullets.

**GAP**

- G1. "Each entry aimed at was needed somewhere" (F03, step 1 of the last section; repeated in P178, F03) is false for BLK. It is UNRESOLVED in FR17 and NEEDED nowhere. Say "each was needed or not shown removable".
- G2. P178: "This is why an economical new premise comes close to repeating the result." P3 does not show this; F03 rightly calls it a remark. Soften it in the paper.
- G3. Registry F05 has status CONDITIONAL. F05.md says UNRESOLVED, and P161 used UNRESOLVED for the same target.

**WORDING**

- W1. F03, P3: "The second condition holds exactly when [A iff B]" is garbled. The boxed equivalence always holds. Say "By the deduction theorem".
- W2. P178 range table: "the four derivations above taken, 86". At that step only three are removed, because LOW is already read as a clause.
- W3. SYNTHESIS-4 names cases only by code (FR49, FR58, FR62). Add a few words for each. "Each belongs to its own case" is inexact, since 38 are used by several.
- W4. F01 says one older derivation also meets a case verdict. Five do (check 1). Say "one meets a verdict of this kind that needed a decision", or list them.
- W5. SYNTHESIS-4 calls the four further studies "planned". Case pages FR65 to FR68 now exist in the tree. State the status at the time of the commit.
- W6. F02 table and P178 say a clause for each bath; the count of 2 takes one clause for all baths. The net of 0 is then a lower figure, as F02 says.
- W7. RUN-001 says two added loops are caught (now four) and that the reviewer's script tests only the first version (it now tests both). Re-record `verification.txt` after these edits.
- W8. "With them the number would be 123": for LOW only one of the parents, OSP, is what the case concluded.

### Not checked

As in the first round. In addition: the registry against a schema; the paper's references beyond their run numbers; R290 to R293.

### Weakest step

The exchange table. It is read by hand and counts a clause only where somebody named it, so its zero and positive rows are lower figures and its two negative rows depend on readings (FR62 takes Newton's law to cover a piece of fluid). The count of 127 also leaves out clauses that case pages name but the list does not hold.
