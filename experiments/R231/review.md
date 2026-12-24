# R231 · Independent review

2026-12-24. Reviewed: working tree of branch `research/FR-reconstruction`, HEAD `3e6f570` plus uncommitted run files; `premises.json` with 11 cases. The plan, the ledger and FR01–FR11 were read, and a classification was made, before F01–F05, RUN-001 and SYNTHESIS were opened. Checks: the author's `check.py` passes; [review_independent.py](review_independent.py) passes. `tools/check.py` was not run.

**Summary.** The counts 70, 65, 62 and 49 are reproduced. F03 is correct. Three things do not stand as written: MET is removed although one of its two uses is not derived; "one law is already false" is incomplete; "no model" is not proven by the two arguments given. I would sign **26 laws and symmetries (52 entries), defensible range 21 to 35**, on the ledger only, none shown minimal.

## Errors

**E1. MET cannot leave the list.** MET is used in FR07 (point bodies) and FR09 (all matter, UNRESOLVED). F01 item 4 derives it for point bodies only and says so. Items 9 and 10 then use it for general matter. By F01's own rule the FR09 use stays.

**E2. FLX, ALG, SRC need clauses that are not listed.** The derivation needs a weak static field and negligible Λ. The second is nowhere on the ledger, and the rule of F01 allows only a domain clause "that costs nothing new". Add one domain entry, or reword FLT openly. The parents also omit LOC. The laws-and-symmetries count does not change.

**E3. SHW is reworded, not removed.** FR05 states the two outcome rules and, separately, that one wave serves both (M0, NEEDED). Reading ψ̂ in BOR as the transform of the same ψ puts M0 inside BOR. That is two entries under one name. The plan and F01 both say this removes nothing.

**E4. "One law is already false as stated" is wrong in number.** Taken as exact universal statements, at least these also fail: NOF (classed LAW; electromagnetic forces act), ISO as worded ("reflection symmetry"; parity is violated, which F01 itself notes), VEC ("no other field present"), and HOM in an expanding universe. ATT fails at large radius if Λ>0: in the weak field the radial acceleration is −GM/r² + Λc²r/3 (check `repulsion`). Say instead: several premises hold only in a domain; list the domain for each.

**E5. "No model" is not proven by the arguments given.** Universal premises hold in an empty world. Zero fields in Minkowski space with Λ=0 satisfy the gravity equation. Proof 1 only shows that there is no model *with gravity or an exchange event*. Proof 2 ends "there is no body; with ATT and SRC this is a contradiction", but ATT and SRC do not assert a body. Repair: use an existence premise. PER (a periodic clock at rest) with flat global frames and E=κT, κ≠0, forces ρ=0 (check `literal_model`). This also needs the global reading; "FLT: space is flat" does not say that spacetime is flat. F02 and SYNTHESIS should state which premises and readings the contradiction uses.

## Gaps

**G1. F05 on light-by-light.** The source was opened (abstract page, [arXiv:1904.03536](https://arxiv.org/abs/1904.03536)): 59 events, 12±3 background, 8.2σ, diphoton mass above 6 GeV. It shows that light scatters light. It does not isolate SCL. SCL does not imply linear light (ModMax is scale free and nonlinear). The scattering comes from charged fields, which VEC excludes; massless charged fields would also give it. What it refutes is the conjunction used for FR06. That SCL fails in quantum electrodynamics follows from the electron mass and running coupling, which is theory, not this measurement.

**G2. The 49 do not give all eleven results alone.** F01 lists the unledgered premises; SYNTHESIS does not. Among them: FR02 continuity, FR04 phase matching, FR10 growth of the Planck mass (NEEDED on the page for the headline "same theory"; RAT is about rest energies). Say in the top paragraph that the count is a count of ledger entries.

**G3. Remove-one.** NBG, LOC and RAY have no NEEDED verdict anywhere (check `counts`). Removing one of them names no failing result. Every other entry of the 49 has a case countermodel, but that countermodel was built against the old list. F01 applied the "does it break another premise" test to GLO, ONE, MET and SHW only. Parents introduced by a substitution are sufficient for it, not shown necessary.

**G4. CON.** F01 reads ACT as one action for all laws to remove MES, DIV and SRE, but keeps CON because ACT is scoped differently. The FR08 countermodel to CON (non-reciprocal forces) has no such action. With that reading, CON may trade for strictness and separation, which are definition and domain entries. Then laws and symmetries fall by one. Keep it UNRESOLVED and put it in the sensitivity table.

**G5. Independence.** Each of the 13 models is checked against 19 other premises, not against the 29 definition, domain and quantum entries the plan's "all the others" includes. Two depend on a convention: RAT (the scalar σ exerts a force; it keeps NOF only because σ is called matter) and MTO (Brans–Dicke makes Gm²/ħc drift; it keeps ALP only if ALP excludes gravity). FST keeps BND only if BND is about light, which F02 states. My table: 11 independent as stated, RAT and MTO conditional, 7 unresolved as the author says.

**G6. Route B.** It assumes the Lorentzian signature and the quadratic cone, so it assumes what FR02 reconstructs. F01 says this; SYNTHESIS says it too. Three more points. "M implies local REL, ISO, HOM, UNQ, ONE" is asserted, not proven, and needs minimal coupling. ISO also carries "bodies without an axis" (FR08), a condition on sources that a metric does not imply. FIN is contained in M if M says Lorentzian, so 22 against 21 is wording. Explicit dependence on position is excluded by NBG, not by M.

**G7. F05 missing results.** Add: composite systems and entanglement (tensor product; FR05 itself uses a Bell test); Hilbert space and outcomes of observables other than x and p; state update; antimatter, pair creation, quantum field theory and running couplings; charge quantization and conservation; thermal radiation; baryon asymmetry; neutrino masses; Higgs mechanism and origin of mass. F05 gives experiments for 24 entries; the plan asked for each premise.

## Wording

- W1. "After honest substitutions": drop "honest".
- W2. The top paragraph is readable but too firm. Suggested: "We cannot name a smallest number of laws. In our list of premises, 26 are laws or symmetries under our reading. Others say which systems are meant or fix words. We have not shown that they are independent, and we know no single model of all of them." Explain "ledger" and "Lorentzian" or drop them.
- W3. F01 item 3 says REL is read for all processes "as it is worded". The text is "All inertial frames are equivalent and their changes form one group". It does not say "processes". Reword REL in the ledger if ONE is removed.
- W4. F01 item 2: "one group" in REL already states closure. GLO follows from the wording of REL once FIN excludes K<0.
- W5. F01.py parent lists differ from the text: WAV omits HOM; LGT omits ACT and FIN. The class-count assertions restate the author's lists; they test bookkeeping only.
- W6. SCL is classed SYMMETRY, then said to hold only for classical free light. FLT is classed DOMAIN for that reason. Apply one rule. UNQ "names a property of that group" and so is a SYMMETRY by the stated criterion.

## Verdict per substitution

| # | removed | verdict | condition |
|---|---|---|---|
| 1 | BOO | ACCEPT | continuity (unledgered) |
| 2 | GLO | ACCEPT | FIN excludes K<0; not circular: "a finite invariant speed exists" does not use GLO, and GLO is used nowhere else in the ledger |
| 3 | ONE | ACCEPT | REL covers all processes |
| 4 | MET | REJECT | point bodies only; FR09 use remains |
| 5 | WAV | ACCEPT | parents also HOM, CON |
| 6 | LGT | ACCEPT | parents also ACT, FIN; classical light |
| 7 | MES | ACCEPT, conditional | Liouville for a regular action; in FR11's finite models it is reversibility, not ACT |
| 8 | DIV | ACCEPT | ACT covers gravity; NBG |
| 9 | SRE | ACCEPT, conditional | ACT, metric only, matter action defines T; MET stays listed |
| 10 | TOR | ACCEPT, weak | a reading of "metric only": torsion is rewritten as a matter contact term |
| 11 | PFF | ACCEPT | weak self-gravity |
| 12–14 | FLX, ALG, SRC | ACCEPT, conditional | add the weak-field, small-Λ clause; LOC |
| 15 | SHW | REJECT | rewording |
| 16 | MUL | ACCEPT | independent means product state space |

## (e) F03

The conjunction step and the splitting step are correct. Grouping the 2^k pieces gives every number from 1 to 2^k (check `splitting`). "Invariant under rewording" for the set of worlds is true up to a translation of vocabulary. The rank statement is correct at generic points of a smooth map, but F04 does not compute such a rank; n+1+k is a count of dimensionless combinations.

## Count

| reading | laws and symmetries | entries |
|---|---|---|
| author | 24 (route B 22) | 49 |
| author's classes, E1–E3 applied (**signed**) | **26** | **52** |
| also one rule for classes (UNQ in; SCL, NOF out) | 25 | 52 |
| low: CON traded, SCL and NOF as domain, all substitutions accepted | 21 | — |
| high: refuse the eight contested derivations as well, UNQ in | 35 | — |

Moving CEL, KER, STR or REG to LAW is arguable and would raise the high end further. Merging RAT, ALP and REG, or FIN into the metric of route B, changes wording only.

## Second round · 2026-12-24

Read: the corrected F01, F02, F05, RUN-001, SYNTHESIS, `papers/P120` (text, registry, final equations, README), `ledger-changes.json`, `F01.py`. The snapshot is byte-identical to `premises.json` at 0d718c1. `check.py` passes. [review_independent.py](review_independent.py) has a new function `second_round`. The changes were applied in memory to the snapshot and to the live ledger (FR01–FR13): `tools/premises.py` checks pass, and the tool count goes 62→77 and 66→81. No file of the author was edited.

**Summary.** The first-round errors are repaired. I sign 70, 65, 52 and 26 (20 laws, 6 symmetries, 18 domain, 8 definitions). The low end of the range is not sound, and four ledger proposals should not be applied as written.

### 1. Counts and range

70, 65, 52 and 26 are correct. The moves 25 (class rule), 25 (CON), 23 (route B) and 35 are correct arithmetic on the stated choices.

**S-E1 (ERROR). 21 is not reached "by convention".** It needs MET and SHW to be counted as removed. The run's own rule says that folding SHW is rewording, and F01 says that the FR09 use of MET is not derived. Those are not conventions. Without them the low end is 26 − CON − SCL − NOF = **23**. The 21 in my first-round table had the same defect; I withdraw it. Say "23 to 35" in SYNTHESIS, the paper, the final equations, the registry, F01, `F01.py`, RUN-001 and the README.

### 2. The two rejected points

**CON as parent of WAV: the rejection is correct.** WAV needs the covector property of (E, p). With ACT and HOM the needed conservation is Noether's, so CON is not an extra parent. Better wording than "from covariance alone": it is covariance plus the covector from FR01. **S-W1:** that covector also needs STR, since R223/F01 finds p = λk + q for a shifted energy zero. Add STR to the parents of WAV. No count changes.

**Class of SCL: the reasoning is not sound (S-W2).** "False for every state, so no choice of system makes it true" skips the word "approximation" in the DOMAIN criterion. SCL is approximately true for weak fields at frequencies far below the electron mass, as FLT is approximately true for weak gravity, and FLT is classed DOMAIN. This is a judgement call and the 25 row covers it. Change the reason or the class; 26 can stay as the listed count.

### 3. No single model, and the table

Argument 2 is now correct: global flat frames, the gravity equation with κ ≠ 0 and a clock at rest force ρ = 0. It states its reading.

**S-W3.** Argument 1 cites "PER or LNK". LNK is not an existence premise: with one species, "linked by events" holds vacuously. Use PER alone, and say that the clock is localized with finite energy, which free light in open space does not give.

The table 11 + 2 + 8 = 21 is consistent, and its limits are stated. It matches my first-round table.

### 4. `ledger-changes.json`

Evidence files all exist. Old texts match both ledgers. Classes agree with `F01.py` for all kept entries.

**Do not apply:**

| entry | reason |
|---|---|
| verdict MET / FR07 → REDUNDANT (**S-E2, ERROR**) | Under the ledger texts there is a countermodel. Take g_X = Ω_X² η with constant A_X: one cone (so one local symmetry), constant ratios A_X/A_Y, no other force, and relative acceleration −c²∇ln(Ω_A/Ω_B) ≠ 0 (`second_round`). The derivation needs RAT read as ratios of local rest energies Ω_X A_X, and ONE, neither of which FR07 lists. F01 itself calls MET "not a removal" and F02 marks it unresolved. The FR07 page says NEEDED. |
| new entry IMS (**S-E3, ERROR**) | "The measure is invariant" is MES ("the motion preserves the count of states") in measure form. MES is already NEEDED in FR11 and is counted as derived. A second key counts one premise twice. |
| text BOR (**S-E4, ERROR**) | "each follow the squared modulus of a wave" drops the Fourier transform. Momentum follows the transform. Use: "Position outcomes follow \|ψ\|² of a wave ψ, and momentum outcomes follow \|χ̂\|², the transform of a wave χ". |
| text ISO, as written (**S-G1**) | FR02 is in one space dimension, where there are no rotations. Use: "No preferred direction (rotations; reflection in one space dimension)". |

**Apply with a change:**

- DGE2: the text "or parity holds" is too weak. In 1+1, parity suffices only with p parallel to k (FR05 page; R223/F01).
- CTX, CTV: class `symmetry`, not `domain`. Continuity of a frame change is not a choice of system or state; by the stated criterion it names a property of the group. As classed, two premises would leave the laws-and-symmetries count if they were ever counted.
- STA: better evidence is `experiments/R227/F02.md` (premise M1). Verdict UNRESOLVED is right.
- ONE (FR03, FR06): apply only together with the REL text, and note on both case pages, which still say NEEDED.
- GLO (FR02): apply, and note on the page that the separate FR02 statement K ≥ 0 still uses closure.
- REV: it is close to TRS (REDUNDANT for the rise). Keep it, and say in its note that it is the same symmetry used for the no-go.

**Apply as written:** REL text; FIN and BOO in FR04; FIN in FR07; PHM, NSG, MIN, PLG, LAG, GRG, HGG, ALLS, EVN, FMS, MSB; the classes of existing entries. WSF only with a substitution, as the file says.

**S-G2.** The missing-premise lists are not complete. FR11 also marks "start below equilibrium" NEEDED (T2 under C3). FR07 marks "A depends on position through N" NEEDED for a scalar passive mass. MES in FR11's finite models rests on reversibility, which has no entry.

### 5. SYNTHESIS and P120

The first paragraph of SYNTHESIS is understandable and does not overclaim, except for the range (S-E1). Suggested addition for a non-specialist, after the first sentence: what the eleven results are, in one line (mass and energy, relativity, moving clocks, quantum waves, uncertainty, light, falling bodies, gravity, redshift, entropy).

- **S-G3.** The P120 abstract lacks the sentence that SYNTHESIS has: these entries alone do not give all eleven results. Add it.
- **S-W4.** P120: "NBG, LOC and RAY are needed in no case" says more than the evidence. They are *not shown needed*; LOC is unresolved. F01 and SYNTHESIS say it correctly.
- **S-W5.** R233 has closed its second round. Update "second review open" in SYNTHESIS, P120 (text and reference 5), F01 and the ACT row of F05.
- **S-W6.** The definition class holds REG (a statement about cut-off scales). "Fix the meaning of words" is narrow; say "fix words or the choice of description".
- **S-W7.** "With domains, the 21 classical premises have a model" rests on standard field theory, source not opened. SYNTHESIS should say "standard theory, not checked here".

The paper has eight pages; the page breaks match the sections. I did not inspect the rendered images.

### First-round findings

| finding | state |
|---|---|
| E1 MET | resolved in the count; the ledger proposal reintroduces it for FR07 (S-E2) |
| E2 weak-field clause | resolved |
| E3 SHW | resolved |
| E4 false premises | resolved |
| E5 no model | resolved; S-W3 |
| G1 light-by-light | resolved |
| G2 sufficiency | resolved in SYNTHESIS; S-G2, S-G3 |
| G3 remove one | resolved; S-W4 |
| G4 CON | resolved |
| G5 independence | resolved |
| G6 route B | resolved |
| G7 missing results | resolved |
| W1, W3, W4 | resolved |
| W2 top paragraph | resolved |
| W5 parent lists | resolved; CON rejection accepted; S-W1 |
| W6 class rule | open in part (S-W2) |

**Signed:** 26 laws and symmetries, 52 entries, range **23 to 35**, on the snapshot only.
