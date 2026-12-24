# R272 · Independent review

2026-12-24. Internal review by a separate worker, not peer review. Check: [review_independent.py](review_independent.py) (own graph and retyped data; no author code). The author's `check.py` passes. The snapshot is byte-equal to `premises.json` at 1394edc. Analytical only.

**Verdict: the run stands as CONDITIONAL after corrections.** The entry counts are reproduced. One substitution should be refused (101, not 100). Of the six "proven" contradictions, two are sound (C1, C2). Four independence claims fail.

## Own derivation (made before reading the author's files)

Read first: the plan, the ledger, R257 F01–F03 and its review, and the answers of FR37–FR50.

- 50 reviewed cases, 278 used entries (110 laws, 24 symmetries, 120 domain, 24 definitions). The 37 R257 derivations leave 241.
- New candidates seen: VEF and OFL from VEC, FSL from LGT and FIN, FLO from QNT and WAV. CBF from CON and CLS fails the "other system" rule.
- Conflicts expected: K > 0 against Galilean covariance; Bell against quantum premises; "no other field / force" (VEC, ONF, NOF) against light acting on charges. SLL against REV looked conditional, not contradictory.

## Findings

### F01

1. **ERROR · VEF from VEC.** The parent is the whole entry, with "no other field present". FR50 has a charge coupled to light (MCP). The run's own C7 says VEC and MCP contradict. So the derivation does not cover the case that uses VEF. F01 itself says the substituted form cannot show FR50's row on other radiated fields. Refuse: **238 entries, 101**. The high end must refuse it too: **129**.
2. **GAP · LGT in FR50.** The same objection reaches LGT ← FR06 (with VEC and SCL) for a world with a charge. R257 refused FFX for this reason. If LGT is also kept for FR50: 102. F01's table says "holds, conditional" and does not discuss the charge. FR48 (free light) is fine.
3. **GAP · FLO.** By the R257 rule a clause that the ledger lacks is added and counted. F01 says QNT's text does not state the floor. Either argue that one fixed nonzero step per species is a floor (then SPC is a parent, as in QKE and KRE), or count the clause. No loop.
4. **GAP · range.** The low end moves ONR, XPO and SPE but not ONF, GDC, QFD (same kind; R257 named them). With these and NMM, LIN, GAL upward the ends are 73 and 131. F01 says they are not taken, so this is disclosed.

### F02

5. **ERROR · C5 is not a contradiction under the stated reading.** SLL has no "all" about systems of MES or REV. It binds the fluid of FR28. MES and REV bind the finite or finite-measure systems of FR11, FR19, FR30. A model with both sectors keeps all of them (check). The proof needs an added clause: one finite system carries both. It also needs some strictly positive production and an entropy that is a function of the state. The answer to "SLL against REV" is: not from the words. List it as two levels of description.
6. **GAP · C3 and C4 add a clause.** INC and XPO speak of one fluid and one pull. "In every inertial frame" is not in their words. A uniform flow is incompressible in every frame, so INC with REL alone is consistent. A pull from a fixed centre depends on position only in the centre's frame, and dp/dt = F(x) there is consistent with relativity. C4 needs NWT exact in all frames and XPO in all frames. Call C3 and C4 conditional, or state the clause as a premise of the reading.
7. **GAP · C6.** REL's words do not say the inertial frames are global (ONE even says "local symmetry"). No listed law says that matter exists. Both clauses must be named. With them the proof holds.
8. **GAP · C1, C2.** C1 proves nothing about DEN (only GBO); it needs a massive free wave. C2 needs more than "Hilbert space": composite systems are tensor products, every local projective test can be performed, probabilities are nonnegative (FR15 route D).
9. **GAP · missing pairs.** (a) EVF ("every starting value is allowed in an equation of first order in time") against a gauge identity (IDN, GIT): first-order Maxwell has div E = 0. It holds only after a choice of reduced variables. (b) ALU ("every reversible operation is allowed") against CON or a charge or parity superselection (CHG, XCL), unless operations come from outside. F03 uses that escape; F02 does not state it. (c) IEO ("no comoving observer...") against any localized body, given that one exists. (d) GEN's friction and noise against MES and REV has the same status as C5 and is not listed.

### F03

10. **GAP · the model breaks three "every" sentences as written.** CRE: sector 1 (free particles) and the Newton–Wigner wave are not created by any charged local field. Repair by reading them as quanta of sector 3. EVF: the Maxwell sector (finding 9). ALU: M1 has charged and fermion fields; "every" operation is placed in one sector only. I keep 88 as repairable, but it is not shown.
11. **GAP · inconsistent entries.** LFE is H in M3 by "a finite sum of exponentials". M1 sector 7 has the same system, but M1 marks LFE S. INS, AGR, MIR, GIL are held by a perfect fluid, which has no gradient fluxes; they are true of nothing.
12. **GAP · strict reading.** M1 keeps ONF only because **light acts on no charge**: MCP is carried by a massive vector. So M1 has no electricity and no radiating charge. If every entry must hold for one matter and one light, the group is not shown. Rough bound: 17 of the 88 are held only by separate medium sectors (DFS FGR CAU INS AGR MIR GIL EAF EBL CSY SYM SHR INR SGV ONZ NBO SPE), leaving at most 71 from this construction; once light acts on matter ONF and SCL go, 69. These are judgements, not a mathematical bound. No interacting model is built here, so the only one-system result shown is M3's 22, without space or light. F03 must say this.

### F04

13. **ERROR · SHW is not shown independent.** With momentum read from exp(ibx²)ψ, the mean momentum of a free packet is λ(⟨k⟩ + 2b⟨x⟩). It changes in time. CON ("conserved in every frame") and translation invariance fail. UNRESOLVED.
14. **ERROR · CHG is not broken.** "A charge is conserved" is a bare existence claim. By F03's rule it binds the whole model, and M1 has other conserved charges (Dirac, Higgs, Mexican hat). Making FR40's field real changes nothing. If all charges are removed, IDN, MCP, SGV go. CHG probably follows from ACT and IDN. UNRESOLVED.
15. **ERROR · RAT variant breaks MET.** A species with mass m(σ) does not follow η: at rest its acceleration is −∇m/m. MET and BLK are in the group. UNRESOLVED.
16. **ERROR · OSP variant breaks nothing.** M1's Maxwell light already has two degenerate polarizations and F03 says OSP holds. UNRESOLVED.
17. **GAP · dependent list.** QNT ← EGN, AEQ, FLO omits IRR (and PSN), and FR47 covers field modes only, not the FR04 use. A floor does not give fixed steps. UNRESOLVED. MET ← ONE needs constant masses (RAT) as a second parent; the variant of finding 15 keeps ONE and breaks MET.
18. **GAP · mutual dependence.** Fourteen of the 28 lie on a cycle (BOO CON CTV CTX FIN FLO FSL HOM ISO MES ONE QNT REL REV). The note omits HOM with CON and CTX, CTV with BOO. At most 22 of the 28 can be removed together with these listed derivations. Say this.
19. **WORDING.** ACT: a second variable gives dq = −q an action (p(q̇ + q)), with energy unbounded. State that no further variable is allowed. CAU is broken by a choice of solution, SPE by a choice of state, CSY and SYM need the FR39 and FR33 fields split into two sectors.

Sample of independent claims: accepted DIM, ACT (19), BND, PSN, BOR, ALP, VEF, ALU, CPS, EQW, IDN, MCP, ONF, CHS, NOO, CSY, CAU, SPE, PIN, RVS. Failed SHW, CHG, RAT, OSP. Sample of dependent: BOO, ISO, HOM, CTX, BLK, MES, TRV, FIN accepted (on cycles as above); QNT not; MET with RAT.

### F05 and the page

20. **ERROR · "upper count".** F05 calls 100 "an upper count for this list of cases", while the same list has readings up to 128 (here 129). Say "the count under the listed reading".
21. **GAP · ranking.** It ignores the fourth wave in [CANDIDATES](../../reconstruction/CANDIDATES.md) (FR51–FR54: HOM, ACT, CON, BND), already frozen before this run and aimed at the premises with most users. The coordinator should name the overlap, and that of R273. Ranks 2–4 agree with the third-wave outcomes. F05 claims no smallest number.
22. **ERROR · page, "laws".** "100 say how nature behaves" repeats a point that the R257 review raised: many are statements about one material or model. Write "100 entries that we class as laws or symmetries".
23. **WORDING · page.** It does not say that the counts depend on the wording and on the chosen 50 laws, or that 34 is not a lower bound. It sets 88 of 134 beside 100 of 237 without saying that 88 includes 67 of the 100. It says "showed" for a check that is an argument. It should say that in the first world light acts on no charge. "A fluid cannot be compressed" and "a force depends only on position" clash with relativity only if said of every moving observer. "The newest four" do not include the FLO step (FR43).

## Verdicts

| target | verdict |
|---|---|
| F01 | CONDITIONAL. Counts reproduced; refuse VEF: 238, **101**; range **76–129** (73–131 with untaken readings) |
| F02 | C1, C2 proven (with named auxiliaries). C3, C4, C6 conditional on added clauses. C5 not a contradiction. C7–C9 accepted as wording clashes |
| F03 | CONDITIONAL. 88 (67) only under the separate-sector reading, with repairs; strict reading not shown (rough bound 69) |
| F04 | **27 dependent, 30 independent, 31 UNRESOLVED** of 88 |
| F05 | UNRESOLVED as stated; fix finding 20 |

## Not checked

The imported countermodels for LFC, CRE, CLN, CND, CRT, POS. The status tables of M2, M3, M4 entry by entry. The 46 entries outside the group, beyond those named. DFS, GDC, SGV, LFC variants beyond reading. F05 experiments. No paper P161 was reviewed.

## Weakest step

That each F04 variant keeps the other 87. Nothing checks it, and four of the sampled claims fail. Behind it is the reading rule, which lets sectors that never touch carry the number 88.

## Second round

2026-12-24. Read: the corrected F01–F05, `subs.py`, `models.py`, `F04.py`, RUN-001, SYNTHESIS-3 and the source of P161. The first round above is unchanged. `review_independent.py` has a new part, `second_round`. The PDF pages were not inspected.

**Verdict: CONDITIONAL. The counts of the 50 cases are signed. One statement about the 36 earlier cases, one sentence on the page, one number in the paper and one intermediate count in F01 are wrong.**

### 1. Counts

Reproduced: 278 → 240 (87, 16, 117, 20), 103; range 79 to 130; 76 and 133 with the readings not taken.

- **S14 · ERROR.** F01 and RUN-001 say that "with the other 36 derivations alone" the 50 cases give 241 and 103. With 36 (LGT out, OFL and FSL not yet taken) they give **242 and 104**. 241 and 103 are the figures for all 37, LGT included.

Refusing LGT and FLO is **not** yet the same rule that R257 applied.

- **S1 · ERROR.** R272 keeps 182 and 81 for the 36 cases because LGT "is still derived" there. But FR10, one of the 36, uses LGT, with a Higgs field, gravity and matter. VEC ("no other field present") does not cover FR10 either. Under the rule used for FR50 the 36 cases give **183 and 82**. The R257 review missed this too. The figures for 50 cases do not change, since LGT is counted there. Correct F01, the page, P161 and add a correction to SYNTHESIS-2.
- **S2 · GAP.** R257 derived KRE and QKE with a momentum step and a floor that had no row. R272 now says that this clause has no words in QNT. It is counted (FLO stays), so list FLO as a parent of KRE and QKE (no loop, checked). On the 36 cases, where FLO has no row, the same rule would add one more, or refuse both.

### 2. Conflicts

C1, C2 and the added clauses of C3, C4, C6 are right.

- **S3 · GAP, C11.** XCL does not forbid a reversible operation. "The fermion sign rule" is not an entry. Drop XCL; CON and CHG carry C11.
- **S4 · GAP, C12.** "A single body" is not an entry, and the target asks for pairs of laws and symmetries. Name the entries that put a body in the world (for example MGE or RSA), or call it a conflict of IEO with a fact.
- **S5 · WORDING, C10 and C7–C8.** IDN speaks of a field "when it interacts"; the proof uses free Maxwell theory. Use Gauss's law with a charge. By the reading rule "no" and "every" bind the world, so C7, C8 and C10 are clashes under that rule; "read beyond its own system" sits oddly with it.

### 3. The group

88 − INS, AGR, MIR, GIL + LFE = 85, with 68 of the 103. Right.

- **S6 · GAP.** SPE is held for "a body moving in vacuum". The sectors do not touch, so the body can make no excitation. This is the same emptiness that removed four flux sentences. By that standard the group is 84.
- "About 70" does have a list: 85 minus the 13 medium entries named in F03 minus ONF and SCL. It is the list of what is left, not an argument that it holds. Other separate sectors (Higgs field, finite devices, the massive wave) are not subtracted. "Judged" is the right word. P161 does not name the 13 (WORDING).
- "22 shown": the M3 list has 22. Its ACT text includes momentum, which M3 cannot express (WORDING).

### 4. Independence

25, 29 and 31 are reproduced as a partition. Sampled: LFC, CRE, GDC, SYM, SGV, DFS, CND, CRT, POS, PIN, ALP, MCP, ACT, BND, ONF, CHS (the first nine were not checked before; ALP, MCP and DFS are new variants). The imported notes R261 F03 and F05, R235 F04 and R240 F01 were read in the parts used. **I downgrade none.** Qualifications:

- **S7 · GAP.** PIN and POS change no observation. They break a sentence only if hidden causes are part of the model. F04 says "argued, and weak"; keep that label wherever 29 is quoted, or give 27 as the figure without them.
- **S8 · WORDING.** MCP: say which vector field F is. It must be the massive one of the charged field; if it is light, ONF fails. SYM: an explicitly broken symmetry is called "broken" only by reading CSY loosely. SPE: the variant needs a coupling of the body to the condensate (see S6). CND holds the others only with at most two measured parts, as stated.

### 5. The dependency graph

Recomputed: 12 of the 25 lie on a loop; the smallest cut has 5; **at most 20**. Right.

### 6. Page and paper

Both say that no number is the smallest number of laws of nature and that the counts depend on wording and choice. Nothing claims a smallest number for physics.

- **S9 · ERROR, page.** "For one single system we have shown that **only 22** … hold together." This reads as a maximum. It is a lower bound: 22 is all we could show. The page also no longer says that 22, 70 and 85 are not maxima. Say both.
- **S10 · ERROR, paper.** F01: the high end "reads five further entries as laws". It reads seven (UNQ, CEL, KER, STR, REG, CBF, NIW): 123 → 130. UNQ is read as a group property.
- **S11 · WORDING, page.** "'Disorder always grows' and 'there is friction and noise' describe one system coarsely; 'motion can be run backwards' describes another finely" is hard to follow and joins two different systems. Say: each pair speaks of two different systems.
- **S12 · WORDING, readability.** The page uses 134 before the reader can see where it comes from (110 + 24, before derivations) and beside 103 (after). The paper's F02 and F04 tables are in three-letter codes without their meanings, so they cannot be read without the project. The heading "What the cases need after derivations" suggests a minimum; say "What remains".
- **S13 · WORDING.** F05 says 29 are "shown, by argument"; the status is "argued". RUN-001 and P161 say the reviewer's script tests only the reviewed version; it now tests the corrected counts too. Rerun `check.py` and record `verification.txt`.

### First-round findings

| finding | state |
|---|---|
| 1 VEF | resolved |
| 2 LGT | resolved for FR48, FR50; the same fault stands for FR10 (S1) |
| 3 FLO | resolved; parents of KRE, QKE (S2) |
| 4 range | resolved |
| 5 C5; 6, 7 clauses; 8 auxiliaries | resolved |
| 9 missing pairs | resolved; S3–S5 |
| 10 three "every" sentences | resolved as stated repairs |
| 11 LFE and empty entries | resolved; SPE remains (S6) |
| 12 strict reading | resolved |
| 13–16 SHW, CHG, RAT, OSP | resolved, withdrawn |
| 17 QNT, MET; 18 loops | resolved |
| 19 provisos | resolved |
| 20 upper count; 21 ranking; 22 "laws" | resolved |
| 23 page wording | resolved; new S9, S11, S12 |

The author's own withdrawal of CLN and the new DFS variant are accepted.

**Signed:** 240 entries, 103 laws and symmetries, 79 to 130 over the readings examined; group 85 argued (84 by S6), about 70 judged, 22 shown; 25 dependent, 29 independent, 31 unresolved. **Remaining:** ERROR S1, S9, S10, S14 · GAP S2, S3, S4, S6, S7 · WORDING S5, S8, S11–S13.

**Weakest step:** unchanged. No machine checks that a variant keeps the other 84, and "about 70" rests on no model.
