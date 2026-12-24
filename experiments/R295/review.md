# R295 · independent review (case FR70)

**Order of work.** Derived from PLAN.md alone, before the notes: the flow and that composition follows from one universal map; that beta = 0 is allowed, so no change is forced; monotonic Q^2 D from a positive spectral weight, with no finite pole only as a consequence of that representation; no positive weight for charged carriers in a covariant gauge; free light and fixed points; that running brings in a scale. Not derived beforehand: the countermodels, the matrix, the experiment. Short notes only, not a full second derivation.

## Findings

1. **ERROR** · FLS is already a register key ("Space-time is flat", also at a276b31). The new premise "differentiable dependence" needs another key.
2. **ERROR** · F01, FLS countermodel. h(g) = g for g < 1 gives beta = 1 near g = 0. So it does not keep WCS or NZB, and "not the small-g logarithm" is false. The row "each keeps the other premises" fails for the logarithm set. Repair (checked): h = -1/g below g = 1 and -2/g + 1 above. It composes, has beta = g^2 below and g^2/2 above.
3. **ERROR** (repairable) · F02, BOO countermodel as written. The oscillator couples directly to rho_ext, so it is a second carrier. Its V = e^2/k^2 - (e^2 c)/(k^2 + M^2) is exactly photon minus a massive scalar, which is boost invariant, has positive norm and bounded energy. As written, dropping boosts is not what makes the strength fall. It also is not alpha_t Q^2 D with D the transverse propagator (SCD): the response is longitudinal. Repair: oscillators are medium polarization coupled to the Coulomb field, V = 1/(k^2 (1 + chi)), chi = c k^2/((1-c) k^2 + M^2) >= 0 (checked). Then state SCD as "static interaction", with the D formula as a consequence of relativity.
4. **GAP** · NEU. The countermodel is an imported one-loop, weak-coupling result, not a model checked against the other premises. SCD as written uses a transverse propagator that is gauge dependent for gluons; VPL speaks of a field strength that is not observable; GAU's "conserved current" is not the colour current. The program rule asks for a countermodel keeping all the others. Mark UNRESOLVED, or "NEEDED, conditional on the imported result, other premises not checked".
5. **GAP** · SCD "NEEDED". "A strength read only at Q = 0" does not break a conclusion while keeping the rest: ONG, NOM and the differentiability premise become empty. SCD is a definition. Mark it as such or UNRESOLVED.
6. **GAP** · BND countermodel. A positive-weight state at s = -M^2 is a tachyon. It puts a pole at Q^2 = M^2 and there is no stable invariant vacuum (and no Euclidean theory). It is a formula; it is not shown to keep QM and the invariant vacuum used by the theorem. PSN is different: the formula is realised by a free Gaussian theory with a ghost. FAL is a contact term on a consistent theory. F02 should say which countermodels are realised theories.
7. **GAP** · FAL. The theorem states integral of rho/(1+s) finite "under these premises". Positivity alone allows growth that needs subtractions, and then Q^2 D need not be monotonic. "No added polynomial" does not give the convergence. Put the unsubtracted form (D -> 0) into FAL explicitly.
8. **GAP** · What forces a change. NZB does not: beta = g^2 (1 - g) at g = 1. It needs NZB and a small nonzero g (F03 says this). The F05 row "logarithm, forced change | NZB NEEDED" and the case page should say it. For a neutral carrier VPL plus the F02 set forces strict change; for charged carriers nothing here does, except the imported result.
9. **GAP** · F04, SCL. The register premise is "The theory of light contains no fixed scale". F04 first rereads it as a statement about alpha_eff, then derives a contradiction with that reading. No case FR06, FR20, FR24 is contradicted, as F04 says. Call it a missing domain statement, not a failure of SCL. "Far below the charged mass" is an approximation, not exact scale freedom. The page sentence "cannot hold for the measured strength" should carry "read as a statement about the measured strength".
10. **WORDING** · WCS "starts at order g^2" already implies a nonzero coefficient, so NZB cannot be dropped alone. Merge them ("beta = b g^2 + O(g^3), b != 0"), or define WCS as "no constant or linear term, twice differentiable".
11. **WORDING** · Keys. ONG with NOM is the flow itself (autonomy), so "composition is redundant" is a restatement, though the proof is complete. They could be one key, but separate countermodels exist, so two is acceptable. NOM is close to SCL ("no fixed scale"): state the difference (all matter, momentum window, against light alone). No other duplicate seen. NZB and WCS should merge.
12. **WORDING** · F01 error term "O(g ln(mu/mu0), ln(1 - b g0 s))" is garbled. The next term is (c/b) ln(1 - b g0 s).
13. **WORDING** · F04 price lists boosts "with K > 0"; K > 0 is the separate key FIN. F02 glosses HOM as "invariant vacuum", which is not the register text.
14. **WORDING** · Case page. The first sentence is a metaphor and names nothing. The page does not say that the strength is alpha_t Q^2 D, so the second display is unexplained. SCL, FR06, ONG-type codes, GAU, QM, HOM are unreadable without the project. "Falls for up to 16 quark kinds" needs "at weak coupling, leading order". Section 5 should say that the strong values are extracted with QCD theory. The short answer is otherwise correct and names the NEEDED premises. No claim of novelty or confirmation found.
15. **WORDING** · Checks. F03.py `diff(3, Q) == 0` and the F05 "negative control" test nothing. F04.py tests an author-made snapshot against itself.

## The points pressed

- Composition: redundant, proof complete.
- Sign: the derivative and dF/dlnQ^2 <= F - c0 are correct. "No Landau pole" is a property of any model with that representation at all Q^2. It is not a statement about QED, whose existence to all scales is not established. F02 should say so.
- Experiment: all four values and their errors agree with the abstracts (opened through a summarizing fetch, not PDFs). OPAL 440 with errors 58, 43, 30 (x 10^-5), above 5 sigma; L3 0.78 ± 0.26 at -2.1 and -6.25 GeV^2; alpha_s(m_tau^2) = 0.328 ± 0.013; alpha_s(m_Z) = 0.1203 ± 0.0028 (Z data). L3's difference times alpha (the shift Delta alpha) is about 0.0057, compatible with OPAL in size and sign.

## Verdict per premise row

| premise | author | review |
|---|---|---|
| composition | REDUNDANT | agree |
| SCD (flow and direction) | NEEDED | definition; UNRESOLVED as NEEDED |
| ONG | NEEDED | agree |
| NOM | NEEDED | agree |
| differentiability ("FLS") | NEEDED | agree for the flow; rename; repair model |
| WCS | NEEDED | agree (power law) |
| NZB | NEEDED | agree only after merging or redefining WCS; not sufficient for change |
| PSN | NEEDED | agree (realised ghost model) |
| BND | NEEDED | UNRESOLVED until the vacuum premise is checked |
| BOO | NEEDED | agree only with the repaired medium model |
| FAL | NEEDED | agree, with convergence included |
| VPL | NEEDED | agree (strict growth) |
| NEU | NEEDED | UNRESOLVED or explicitly conditional |
| GAU, QM, HOM | UNRESOLVED | agree |

## Not checked

PDFs of the four papers. Reeh-Schlieder step for VPL. The one-Dirac-charge coefficient a = alpha/3 pi and alpha/15 pi (from memory they look right). Beta-function coefficient beyond its sign. ledger-snapshot.json against the register beyond its first lines. Pages FR06, FR10, FR11, FR20, FR24, FR36. Links.

## Weakest step

The direction table: the NEU row rests on an imported computation with the other premises unchecked, and the BOO and BND models as written do not isolate their premise.

Own checks: `review_independent.py` (PASS). Author's `check.py` passes.

## Second round, 2026-12-24

Read: the corrected notes, their checks, RUN-001.md, reconstruction/FR70.md, P184 (paper.tex, README, registry, final-equations.tex), and the register at a276b31. New own checks are in `review_independent.py` (PASS). `check.py` passes. PDF, PNG and SVG pages were not inspected.

### New findings

16. **ERROR** · The test charges are not said to be point-like. Take one photon, a relativistic theory, positive norm, a conserved static charge and no other force, but test charges of finite size with form factor f = M^2/(Q^2 + M^2). Then V = e^2 f^2 D and Q^2 V falls (checked). It keeps NOF, BOO, GAU, PSN, FAL (D is unchanged) and VPL, and it satisfies SCD as written. So "V = e^2 D" and the short answer are false as stated. Fix: add point-like test charges with simplest coupling (registered PNT, "The charge in question is point-like"; see also MCP), name it in the short answer and the matrix, and use this model for its NEEDED verdict. Places: F02.md:7-9 and its table; F05.md matrix; FR70.md:7 and table; paper.tex:18, :53, :83-91, :142; registry.json A02; README.md:5; final-equations.tex:83.
17. **GAP** · BOO and FIN. They are two register keys, and FIN is not "a clause of BOO" there (F02.md:38, paper.tex:96). The medium model drops both, so it does not satisfy "keeps all the other premises" for BOO alone. It is allowed only for one combined premise, "relativity (BOO with K > 0)". Give the verdict to that pair (F05.md matrix, FR70.md:29 and :35, paper.tex:142 and :144) and do not list FIN alone beside a BOO verdict that depends on it, unless the row says the two are not separated.
18. **GAP** · FR70.md:3, first sentence. "It changes when the response to two test charges depends on the momentum passed between them" restates what a change is. It gives no reason. A usable answer: the charges polarize the states the light can create, and at shorter distance less of that screening lies between them; then the premises.
19. **WORDING** · FR70.md:7 does not say that conserved charge, quantum theory and homogeneity are also assumed (FR70.md:57 and the table do). "The fall rests on a computed number" does not say that the strong carriers are charged.
20. **WORDING** · F05.md:17 and FR70.md:30 give NOF the origin "registered". The plan allows STO, imported or new. The register says new.
21. **WORDING** · paper.tex:12 (abstract): the logarithm needs a nonzero coefficient; growth also needs relativity, no other force, no subtraction, and massive states for strictness.
22. **WORDING** · RUN-001.md:10 still says "SCL is exact only without charged quantum matter". It should carry the reading "for the measured strength".
23. **WORDING** · "no running is excluded by more than 5 sigma" (F05.md, FR70.md:51, paper.tex:153) can be read two ways. Say "a constant coupling is excluded".
24. **WORDING** · F02.py still has `diff(Integer(1), Q) == 0`, which tests nothing. paper.tex:18 and F02 gloss GAU as a conserved current; the register text is "Gauge symmetry of light" (CHG is "A charge is conserved").

### Points asked

- **NOF.** Rederived: a scalar of mass M coupled to the test charges gives V = e^2 D - g^2/(Q^2 + M^2), so Q^2 V/e^2 = 1 + a Q^2/(Q^2+m^2) - c Q^2/(Q^2+M^2). At large Q the derivative is (a m^2 - c M^2)/Q^4, so it falls for cM^2 > am^2; it stays positive for c < 1. The model is relativistic, positive and keeps the photon's D. It holds. NOF is a separate premise, not part of the definition: Q^2 V is still defined with two exchanges.
- **DRS model.** Holds. h is continuous at g = 1, the map composes, beta = g^2 below and g^2/2 above.
- **Medium model.** V = 1/(k^2(1+chi)) and the energy minimum are right; norm and energy are positive. Verdict limited by item 17.
- **FAL, Landau pole, BND, NEU, SCD.** Convergence is in FAL. The pole statement is correctly scoped. BND, NEU and SCD are unresolved or a definition in every file.
- **ONG, NOM, WCS.** Two keys is acceptable. WCS carries b != 0. The need for a small nonzero strength is said in F01, F05 and the paper, not in the short answer of FR70 (which mentions fixed points only in section 4).
- **Keys.** SCD, ONG, DRS, FAL, VPL, NOM, WCS, NEU are not registered at a276b31. DFS is about stress, not a duplicate. NOM against SCL is stated. PNT should be reused (item 16).
- **Claims.** No claim of novelty or confirmation. The page is otherwise readable and agrees with the notes. It names every premise the matrix marks NEEDED; point-like charges are missing from both.

### First-round findings

| no. | state |
|---|---|
| 1 FLS key | resolved (DRS) |
| 2 kinked model | resolved |
| 3 BOO model | resolved; see 17 |
| 4 NEU | resolved |
| 5 SCD | resolved |
| 6 BND | resolved |
| 7 FAL convergence | resolved |
| 8 nonzero rate | resolved in notes and paper; short answer silent |
| 9 SCL reading | resolved except RUN-001.md:10 |
| 10 WCS and NZB | resolved |
| 11 NOM and SCL | resolved |
| 12 error term | resolved |
| 13 FIN, HOM gloss | resolved; see 17 |
| 14 case page | resolved; see 18, 19 |
| 15 empty checks | resolved except the VPL line in F02.py |

### Verdict per row and weakest step

Composition redundant: agree. ONG, NOM, DRS, WCS, PSN, NOF, FAL, VPL needed: agree. BOO: needed only as "BOO with FIN". Point-like test charges: missing, needed. BND, NEU, GAU, QM, HOM unresolved and SCD a definition: agree. Weakest step: V = e^2 D, which needs point-like charges that the premise list does not contain.
