# R257 · Independent review

2026-12-24. Internal review by a separate worker, not peer review. Check: [review_independent.py](review_independent.py) (own graph and counts from the snapshot). The author's `check.py` passes. Analytical only.

**Verdict: the run stands as CONDITIONAL, but the headline does not.** I accept 172 → **180** entries and 75 → **80** laws and symmetries (67 + 13), range **62 to 102**. Domain 83, definitions 17. The eleven-case figures (67 and 31) are reproduced.

## Own derivation (made before reading the author's files)

Read first: the plan, the snapshot, R231 (F01, RUN-001, review) and the case pages. FR02, FR05, FR10 and FR11 were seen only in part and used through their rows and R231.

- **R231 derivations.** All survive except that MES now also serves finite quantum models, where ACT and CLS give nothing; LIN and a preserved norm are needed there. The added clause WSF is now covered by rows.
- **Clean new steps.** TEQ from DIV and SRE. EIV, AMS, EBL from Einstein's equation. DGE2, DGE3 from DIM. TRA, ROT, GRP from HOM and ISO. CNH from the common cone. EJO from FR04's E = Jω. LKS is the rank condition of LNK.
- **Priced.** CON (FR12 rows are now all present). QKE from FR05. KRE from FR01 plus the wave rules. XCL from FR21's field route. CHS from FR23 with step e/3. NOS as a special case of parameter independence. GSM.
- **Not valid.** DIM from FR16: the atom is a quantum problem, its wave rules have no row in FR16, the continuation of the two laws to other D is a clause without a row, and WAV itself uses DIM or DGE2. BOR from FR15: finite dimensions only. EQW: nothing gives equal weight without a preparation. REW: needs a wave–body identification.
- **Candidate not taken up by the author.** GIT (a massless symmetric tensor with gauge symmetry) is the linear limit of the FR09 set with ZLA.

## Findings

1. **ERROR · DIM (B4).** The parent list is incomplete and, completed, circular. [R236/F05](../R236/F05.md) defines KRE as the wave generator √(−∇²+κ²) and uses expectation values in ψ. That is p = λk with λ > 0, not the classical relation that B3 derives from FR01. WAV is derived with DIM as a parent (FR04 needs DGE2, which B4 derives from DIM). So DIM → KRE as a generator → WAV → DIM. `dim_loop` shows the cycle once WAV is listed under KRE. Second, B4 says "FFX and TEQ are how the two laws look in every D" as a price. R236 calls this "itself a choice". It has no row, so by the run's own rule it must be added and counted, which cancels the removal. **Reject.** DIM stays; DGE2 and DGE3 still follow from it.
2. **ERROR · IEO from COS (B8).** "The converse is immediate" is false for the ledger text. COS says homogeneous and isotropic *on large scales*. A clumped universe that is uniform on average satisfies it, while an observer beside a clump sees a preferred direction (`cos_does_not_give_ieo`). [FR27](../../reconstruction/FR27.md) needs IEO exactly for this reason (the averaging row). **Reject.** IEO is a symmetry, so the headline rises by one. EBL must take IEO, not COS, as its parent; EBL is then still accepted.
3. **ERROR · EQW from CEL (B9).** CEL with energy shells as cells *is* EQW at one time. That is a new instance of a preparation clause, not a consequence of the clause listed for FR11. It cannot be FR11's instance: a measure uniform on an invariant shell stays uniform, which contradicts SPR for those cells (`cel_is_not_eqw`). F01 C refuses to merge CLD with TZE because the samples differ; the same rule applies here. **Reject.** If EQW is to leave the headline, reclass it as domain and say so.
4. **GAP · CAN, CWT, CSB (B9).** The parents describe a new system for each use: a larger isolated bath with shell weight, additive energies and a straight ln Ω (SLP, which [FR18](../../reconstruction/FR18.md) calls equivalent to the result). Two baths at two temperatures need two such superbaths. FR18 covers classical and finite models without coherences, while FR19 and FR30 use CAN in quantum models and FR31 uses CSB with a density operator. **Reject** (domain entries; the headline is unaffected).
5. **ERROR · REW (B3).** REW speaks of every free wave. The argument covers the wave of one point body, "price: FR22's wave is the wave of that body". That identification has no row and is not added. **Reject** (a law).
6. **ERROR · NRM from NDF (B8).** NDF is FR22's premise about a massive relativistic equation in three dimensions, and it presupposes a conserved density. NRM is FR14's premise about the free wave at K = 0, whose countermodel is a decaying component with no conserved density. Nothing on the list gives NDF for that wave. The graph then makes unitarity in FR19 and FR30 rest on NDF. **Reject** (a law). MES survives with LIN and NRM.
7. **ERROR · inconsistent range.** CNH from REL is the ONE argument (two cones under one boost). The high end refuses ONE but keeps CNH removed. Refusing both gives one more. CNH also needs ISO, HOM, UNQ and FIN, as ONE does: REL alone does not give one K.
8. **GAP · low end.** "WHL folded into ACT" and "TRV folded into REV" join two sentences under one name, which the run's rule says removes nothing (F01 says REV is *stronger* than TRV). Without these two the low end is 64. "BOR folded, the missing clause read as a definition" contradicts F01 C, which calls that clause a law. State the low end as a range of readings, not of derivations.
9. **GAP · parent lists.** EIV, AMS, GSM omit LOC (Lovelock needs it; ALG lists it). XCL says "relativity" through FIN only; it needs the boosts and HOM. EJO needs HOM (time translation) and does not need STR; FR04 proves E = Jω for any translation-invariant linear action, not only the "standard" one. KRE as used in FR16 and FR34 needs WAV, QNT, SPC. No count changes.
10. **GAP · missed steps.** GIT from the FR09 set is not examined. It would go through MET, which FR17 is meant to derive, so I do not count it; but F01 should say why. CUR (negligible Higgs–curvature coupling) is a special case of MIN (minimal coupling); it is a domain entry and may also apply to the eleven cases. Neither is counted here.
11. **WORDING · ACT contains CON.** The ACT text already says "with energy and momentum as its conserved charges". As worded, deriving CON from ACT is partly rewording, the same defect R231 found in BOR. Propose an ACT text without that clause. The time-independent event term that B1 names as a price is not needed once STR sets B = 0 and boosts and space translation act on the whole action ([R232/F05](../R232/F05.md)); otherwise it would have to be added as a clause.
12. **GAP · ledger consistency.** Besides K > 0 against K = 0, the list holds the Bell premises (OIN, PIN, SET, POS) that bound S by 2 and the FR15 and FR14 premises whose quantum theory reaches 2√2. F02 should say so. NOS uses only PIN, SET, POS, which quantum theory with λ = ψ satisfies, so NOS is not affected. The key EVN names two different statements (FR11, FR36), like MCP.
13. **GAP · F04.** "Name every bridge" is not met. The table has three of ten pairs. Missing are quantum–fields (ACT BND BOO DIM FIN LOC), quantum–matter (DIM MCP), thermal–fields (CLS DIM SCL), spacetime–fields (eight), spacetime–matter (ATT DIM FLX ISO KRE NOF), and two pairs with DIM only.
14. **WORDING · F03, F04 and load.** After merging, "cases lose a route" means "rest on it under these derivations". With my set the leading loads are ACT 19, HOM 17, ISO 16, REL 15, FIN 15, LOC 14, DIM 14, not REL, ISO, HOM at 26. 40 entries serve one case (author: 32). With DIM kept, all five clusters share ACT, CLS, DIM, HOM.
15. **ERROR · SYNTHESIS-2, "laws or symmetries of nature".** The plan requires that this not be read as a number of laws of nature, and the next paragraph says so. The 75 contain clauses about particular materials and models (LFE, DFS, SGV, GFL), K > 0 next to K = 0, and Bell premises beside quantum ones. Write "75 entries that we class as laws or symmetries".
16. **GAP · SYNTHESIS-2, "Next".** It says the field mode result would use "only premises already listed" and remove "up to four laws". [F05](F05.md) says that "field amplitudes are quantum systems" may have to be added. The momentum rule on an amplitude with the *same* λ presupposes QNT and SPC, so these two cannot both come out of it. F05.py checks a textbook oscillator; CNT only at first order. Say "might remove one to four, and it is not clear that listed premises suffice".
17. **WORDING · SYNTHESIS-2, short answer and table.** "Cases" and "FR12" are not explained for an outside reader; say that a case is one law taken apart. The table hides the prices: "three dimensions" needs a choice of how two laws look in other dimensions (and is rejected above); "thermal state" needs an assumption equivalent to the result. The sentence on what shares nothing omits friction and the third law, which join only through CSB.

## Verdicts

| substitution | verdict | condition or reason |
|---|---|---|
| BOO, PFF, LGT, DIV, SRE, TOR, MUL | accept | as in R231 |
| WAV | accept | DIM kept |
| ONE | accept | only use is separate sectors (FR24) |
| MES | accept, conditional | ACT and CLS classical; LIN and NRM finite quantum |
| ALG, SRC | accept, conditional | FLT read as weak field, STA, ZLA |
| FLX kept | agree | FR34 uses it at all radii |
| CON | accept, conditional | one local action, separation, strictness for general interactions open; finding 11 |
| EAF | accept, conditional | local microscopic action; low-speed limit |
| MET, LKS | accept, conditional | linked species only; close to a restatement of BLK |
| KRE | accept, conditional | with WAV, QNT, SPC, DIM kept |
| EJO | accept | parents LIN, ACT, HOM |
| QKE | accept, conditional | FR05 rules; DIM kept |
| REW | **reject** | finding 5 |
| DIM | **reject** | finding 1 |
| DGE2, DGE3 | accept | from DIM |
| XCL | accept, conditional | free fields, FRF and FNC open, finding 9 |
| CHS | accept, conditional | step e/3, one-generation matter; FR32 only. F01.py also assumes quark mass terms, which FR23 calls redundant |
| TEQ | accept | exact |
| EIV, AMS | accept | add LOC |
| EBL | accept | parent IEO, not COS |
| GSM | accept, conditional | non-spinning holes; Birkhoff not opened |
| GRP, TRA, ROT | accept | instances of HOM, ISO |
| CNH | accept | same parents and status as ONE |
| GBO, GIL, DEN | accept, conditional | low-speed regime; FIN and GAL are read per route |
| NOS | accept, conditional | every distant operation counts as a setting |
| OMG, ADD, MON | accept | definition on equally weighted states |
| IEO | **reject** | finding 2 |
| NRM | **reject** | finding 6 |
| EQW | **reject** | finding 3 |
| CAN, CWT, CSB | **reject** | finding 4 |

**Refusals in F01 C.** I agree with: ACT from local laws, CLN from LIN, LIN into CLN, BOR from FR15 not counted, SHW, MET for all matter, EQW from MES, IND, SLL, SRM, ATT, RSA from BND, FFX, MCP from IDN, IDN with GIT, LBC from LOC, INS from LOC, MIS and MIR from ISO, TRV not counted, PHM and PRJ unresolved, ONF not merged, OVF, CLD with TZE and AMB with NXF not merged. MIN refuted: accepted for the FR17 spin-2 route; the countermodel was not checked against the FR09 rows. The MCP ledger defect is real.

## Counts

| reading | entries | laws + symmetries |
|---|---|---|
| author | 172 | 75 (63 + 12), range 62–100 |
| reviewer | **180** | **80 (67 + 13)**, range 62–102 |
| difference | DIM, REW, NRM, EQW, IEO, CAN, CWT, CSB kept | +5 |

The low end 62 takes all of the author's substitutions and all folds; it is the most generous reading, not one I would defend. GIT, if accepted, would lower 80 to 79.

**Weakest step:** DIM from FR16. It is also the source of much of the merged load and of F04's statement that the one shared premise is derived.

## Second round · 2026-12-24

Read: the corrected F01–F05, F02.py, F03.py, F04.py, subs.py, RUN-001, sources, SYNTHESIS-2 and [P146](../../papers/P146/paper.tex) with its registry and final equations (sources; the rendered pages were not inspected). `check.py` passes. [review_independent.py](review_independent.py) has a new `second_round`, so `verification.txt` predates it.

**Verdict: 180 and 80 are accepted. No first-round finding remains open. One new ERROR of consistency and one stale statement should be fixed; neither changes the 80.**

### 1. Range

69 and 106 are recomputed. The structural rule (change accepted derivations or classes; never join, add or weaken) holds at both ends, and CEL, KER, STR, REG and the seven material clauses are applied as stated.

The class readings are not exhaustive, although F02 says the high end takes "every class reading that moves an entry into the laws". Readings of the same kind that are not taken: at the low end GDC (a choice of material makes it true, like its domain neighbour UGS), ONF (the twin of NOF) and QFD; at the high end NMM (the solid twin of INS), LIN (the twin of CLN) and GAL (the twin of FIN). These are judgements. With them the ends would be 66 and 109. So 69–106 is a range over the readings examined, not over all reasonable ones.

### 2. Parent lists and graph

The new lists are acceptable and the graph has no loop. Adding SHW and BOR to KRE is right; I had missed them. Two points follow.

- **S1 · ERROR · FR16 now assumes its conclusion.** KRE is derived from WAV, and WAV has DIM as a parent. FR16 uses KRE to derive D = 3. There is no loop between entries only because DIM stays a premise; this is exactly the defect for which GIT is refused. Rest WAV on DGE2 (R223 needs only two or more dimensions) and keep DGE2: **181 entries, still 80**. DGE3 still follows from DIM. Otherwise leave FR16's KRE a premise.
- **S2 · GAP · MES and the new transfer rule.** F01 now says that a premise about one system is not carried to another without a row. MES for FR19 and FR30 carries LIN and NRM, rows of the wave cases, to finite engines. "As they are worded" would also carry CEL, which is refused. Either say what makes the two cases differ (CEL names a chosen division; LIN and NRM are worded as general), or refuse the quantum part and keep MES: 81. I accepted this step in the first round without raising the point.
- **S3 · WORDING.** ONE, CNH, GBO, GIL and DEN use the FR02 result without its continuity rows CTX and CTV, which BOO lists. No count changes.
- **S4 · WORDING.** B3 says the momentum wave number is "read as the generator". Expectation values over the momentum statistics suffice; otherwise that reading is a clause and must be counted.

### 3. GIT and CUR

Both claims are sound and correctly not counted. GIT through SRE would use one metric for what FR17 derives. CUR follows classically from minimal coupling; the quantum generation of ξ is marked as a standard result not opened. The 179 is right as an entry count before S1.

### 4. Loads and clusters

Recomputed and confirmed: ACT 19, HOM 17, ISO 16, REL and FIN 15, LOC and DIM 14; 40 single-case entries; five clusters share DIM by rows and ACT, CLS, DIM, HOM after derivations. S1 moves DIM's load slightly.

### 5. SYNTHESIS-2 and P146

The short answer is correct, readable without the project, and says twice over that 180 is neither the number of laws of nature nor a minimum. The paper does not go beyond the run except as follows.

- **S5 · ERROR (stale).** F01 C (row ATT) and the paper's table ("loops with three dimensions") still say ATT would loop because B4 derives DIM from ATT. B4 no longer derives DIM. The only remaining reason is that BND would have to be widened.
- **S6 · WORDING.** "Give between 69 and 106" should read "the alternatives we examined give" (item 1), in the synthesis, the paper and the registry.
- **S7 · WORDING.** The synthesis table "What one case supplies to another" shows a few of the 39 derivations; call them examples. "All five groups share one assumption" means that each group has some case using it, not that every case does.
- **S8 · WORDING.** The final equations say joint consistency is "unresolved" and that no common model exists. The paper shows conflicts, so say: the list read as exact statements has no common model; consistency within cases is not checked.

### 6. F05

The range zero to four is right as a statement of what is known. CNT only at first order is stated.

- **S9 · WORDING.** "No other target can remove more" should be "none of the targets listed". The oscillator energy is not supplied by FR14, which leaves interactions unresolved; say that the mode's potential is taken from its classical energy. If the amplitude rule is taken over from WAV it is still a new statement and must be counted, so that branch gains at most one net.

### First-round findings

| finding | state |
|---|---|
| 1 DIM | resolved; see S1 |
| 2 IEO, 3 EQW, 4 CAN CWT CSB, 5 REW | resolved |
| 6 NRM | resolved; see S2 |
| 7 CNH, 8 low end | resolved |
| 9 parent lists | resolved; S3 |
| 10 GIT, CUR | resolved |
| 11 ACT, 12 conflicts and EVN | resolved |
| 13 bridges, 14 loads | resolved |
| 15 "laws of nature", 16 "Next", 17 short answer | resolved; S7, S9 |

The wider range (69–106 against my 62–102) is accepted: the old low end counted steps that are not allowed, and the high end had omitted CEL, KER, STR, REG.

**Signed:** 80 laws and symmetries (67 + 13); 180 entries, 181 after S1; range 69 to 106 over the readings examined. On this list only, conditional.

**Remaining:** ERROR S1, S5 · GAP S2 (and the non-exhaustive range, item 1) · WORDING S3, S4, S6–S9.

## Third check · 2026-12-24

The author keeps DGE2 (S1) and MES (S2). I checked the combined result only. Not peer review.

**Numbers.** `third_round` in [review_independent.py](review_independent.py) builds the combined graph and asserts it. It agrees with mine:

- 219 used, 37 derived, **182** kept: 68 laws, 13 symmetries, 84 domain, 17 definitions.
- **81** laws and symmetries; **70 to 106** over the alternatives examined.
- 66 with the four joined, added or weakened steps; 67 to 109 with the readings named but not taken; 80 without OIN.
- Merged load: HOM 17; ISO, ACT 16; REL, FIN, CTX, CTV 15; LOC 14; DIM 11. 41 of the 81 serve one case.
- F04 cluster counts (57/26, 41/33, 69/40, 27/5, 72/36) and the shared ACT, CLS, DIM, HOM agree.

The earlier results (180 and 80; 181 with S1; 81 with MES kept) stay in the script as dated earlier versions.

**Loops.** The graph is acyclic. Every parent is a used entry, and every derived entry ends in kept entries. FR16 no longer rests on DIM. I did not find a remaining loop. This covers the listed parents and the FR16 case. It does not prove that no premise hides another. S1, S2 and S5 are closed.

**Old numbers.** I searched SYNTHESIS-2.md, F01 to F05, RUN-001.md, sources.md, papers/P146 (paper.tex, registry.json, README.md, final-equations.tex) and the text of paper.pdf. Older figures appear only where they are marked as earlier or withdrawn, or where they are a different current figure (80 without OIN, 181 in the CUR variant). I did not inspect the rendered figures or pages.

Two notes are now out of date:

18. **WORDING.** RUN-001.md, "Checks" under the second round, says that review_independent.py is unchanged and that 182 and 81 are asserted only in F02.py. My script now asserts them too.
19. **WORDING.** verification.txt holds the output of the earlier script (180, 80, marked as such in its header). Rerun check.py and record the new output.

**Verdict.** The combined result holds as CONDITIONAL. Signed: 182 entries, 81 laws and symmetries, 70 to 106 over the alternatives examined. This is not a number of laws of nature.
