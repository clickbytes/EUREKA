# R293 internal review

2026-12-24. Internal review by a separate worker, not peer review. Exact checks: [review_independent.py](review_independent.py).

## What was derived before reading the author's notes

Read first: the brief and [PLAN.md](PLAN.md). The review instructions also named points to press (thick last scattering, a claimed gap in FR10, the Compton model, E∝p^β, tired light, torsion), so these were not blind.

Derived beforehand: occupation constant along rays by Liouville; any f(ω/T) is carried; each direction stays thermal in any metric with a colour-blind redshift; massive particles lose thermal form; no field equation, balance on the way or Planck formula is used; a thick starting layer needs T/(1+z) equal across it; countermodels by absorption, added light, Compton heating, mass, two cones, tired light (grey factor (1+z)³). These agree with F01–F03.

Not derived beforehand: the torsion, Kasner and five-dimension models, the FR10 and price analysis, the data values. Findings 1 to 10 were formed after reading.

## Findings

**1. ERROR. The FR10 gap is misdescribed, and it reaches further** (F04 "The gap in FR10"; RUN-001).
- [F05 of R229](../R229/F05.md) row E10 says "photon number conserved". Read literally, the list E1–E13 does allow scattering. That part is right.
- But the derivation is in [R229/F02](../R229/F02.md). Its premise O reads "Geometric optics. Photon number conserved (**transparent medium**). Massless photon.", and its §5 speaks of "free rays". So FR10's derivation does not allow scattering. The short form in F05, on the FR10 row and in the register lost "transparent". The defect is in the premise listing, not in the result.
- The casualty is not only the spectrum. FR10's target has no spectrum item; it has D_L, brightness (1+z)⁻⁴ and Θ∝1+z. A half-transparent screen at rest keeps the number of quanta, each ray segment, E1–E9 and E11–E13. It absorbs nothing, yet D_L grows by √2 for the image (check 3). So the literal list fails for D_L and brightness too.
- Affected statement: the sufficiency of E1–E13 (with PHN read as number only) for D_L, brightness, spectrum and Θ. The verdict "PHN NEEDED" is unaffected.
- **FR63 has the same hole.** It lists EIK, LGT, EGN, PHN, DIM. The screen keeps all five as worded and breaks D_L=(1+z)²d_o. F04 says FR63 "agrees" and does not notice. Either FRE is added there too, or EIK is read as excluding scattering, and then FRE is not needed here.

Suggested repair: say "R229/F02 assumes a transparent medium; the F05 matrix and the register shorten this to number conservation". Report the same for FR63.

**2. GAP. FRE: the countermodel is not exact, and its relation to EIK and PHN needs one sentence.**
- FRE does not follow from PHN. It does not follow from EIK as worded: between collisions every quantum is on a ray of a wave phase.
- The hot-electron model uses the Kompaneets equation to first order in y, imported and not opened. It is also not an exact keeper of EIK: free electrons make a plasma, where ω²=c²k²+ω_p² is not a cone. The effect is tiny, but the rule asks for a model that keeps all other premises.
- An exact replacement exists (check 2): move a fraction p of quanta from ω to 2ω, at all places and in all directions alike. Number is kept; CWT, EJO, SPC, COS and the rays are untouched; the result is (1−p)n₀(x)+p n₀(x/2)/8, which is thermal at no temperature. Moving mirrors realise such moves.
- Redirection at fixed frequency is harmless under COS. So under COS only the frequency clause of FRE is needed for the spectrum. The F03 redirection model breaks COS; that is allowed for the per-direction target only.
- "Follows from EIK if EIK means a free wave": then PHN follows too. Say both or neither.

**3. GAP. The start is not one surface, and the extra premise is not in the list.** F01: "the same result needs T_s/(1+z_s) to be the same at all places of last contact along one ray. This is read into S1." CWT as registered says nothing about several places. Two layers with temperatures in ratio 1:2, each half seen, keep every listed premise and give a non-thermal sum (check 5). This is the real last-scattering surface, so it should be a named premise (or a named part of the start) and be on the page. The page says "At the start the light is heat radiation ... at one temperature", which a reader will not take to include it. Also: Thomson scattering at last contact moves quanta between rays. In a uniform isotropic sky this is harmless and no sharp surface is needed for it; say so.

**4. GAP. "Read without steps" is a new premise, and the price does not count it.**
- Registered SPC: "The step depends on the species only". S3: "The set of allowed actions, with its counting, does not depend on the frequency." This is not a weaker form of SPC. It drops steps and adds "with its counting".
- The added clause carries weight. Keep equal steps of one size (SPC holds) and let the number of states per step depend on ω (OSP broken): the form is lost (check 7). So "OSP REDUNDANT" holds only because S3 contains part of OSP. A frequency-dependent offset a(ω) is absorbed the same way for NOO, since F01 sets n=J̄/λ.
- F01 tags S3 "new". F04 counts it as "Registered and used". By the plan's rule a new premise is counted: 327, not 326 (or use registered SPC with OSP and keep OSP NEEDED).
- Without steps there are no quanta. PHN ("the number of photons") and FRE ("no quantum passes") must then be read as statements about mean action per bundle. This reading is not declared.
- Which target needs what: CWT and SPC/S3 are needed for the form and hence also for the temperature law. EJO is needed only for T∝1/(1+z): with E=Jω^{1+σ} the start is still carried in its own family. F01 and F03 say this; the page bullet does not.

**5. ERROR. Tired light is assigned to the wrong premise, against R287** (F03 "R · rays of one cone", F03 closing lines, page table row EIK).
- F03 says "no phase on the cone exists" for the first two models. For torsion this is right. For tired light it is wrong as stated: the rays are straight null lines at speed c, the rays of S=z−t, with constant phase frequency (check 8, first line). EIK as worded ("Light rays are the curves of one wave phase...") holds.
- What fails is that the quantum's momentum and energy are the gradient of that phase (k=∂S along the way, so EJO/EGN read with the phase rate). [R287/F02](../R287/F02.md) puts exactly this model under EGN and keeps EIK. If frequency means phase rate, occupation and frequency do not change at all; the grey factor appears because the measured energy per quantum drops.
- Consequence: F02 "EGN REDUNDANT for n" is true for n but not for the observed intensity. Tired light, as R287 builds it, keeps EIK and changes the spectrum an energy detector reads.
- The EIK verdict stands on torsion, mass and two cones. Remove tired light from that row, or state which clause it breaks.

**6. ERROR (no verdict change). "What is needed is that E(p) be homogeneous" is false** (F01 corrections). With the free μ′ that F01 itself allows, E=E₀+p^β keeps a thermal form with T∝a^−β and μ′=E₀−a^−β(E₀−μ₀); E=ln p keeps it with T fixed and μ shifted (check 6). The non-relativistic case mc²+p²/2m is the first kind and is not homogeneous. Homogeneity is needed only if μ is held at zero. The massive result itself is right.

**7. GAP. COS is not enough for one temperature over the sky** (page, F02 row COS, F03). A moving observer in a uniform isotropic universe keeps every listed premise and sees T(θ) with a dipole (check 4). The observer and the start must be at rest in the comoving frame (register key COM, used by FR10). The page says the universe "must also look the same everywhere and in every direction" and stops. The real sky has a measured dipole (3.372 mK in the Fixsen abstract). Also, F02 and the page give two verdicts for COS. The register holds one per key and case: choose the case target. Recommended: per direction, COS REDUNDANT; state the sky statement as a corollary with COS and COM. The same split occurs for slow expansion (REDUNDANT only for Maxwell in flat space) and for LGT ("shared cone clause" only; the massless clause is carried by EIK, so one row "LGT REDUNDANT given EIK" is enough).

**8. WORDING. Registered RAY contains slow expansion** ("Light follows rays while the universe expands slowly"). F01 uses RAY as background, while the table says slow expansion is REDUNDANT. Both are right only because the Maxwell route replaces RAY and uses COS and free Maxwell theory. F02 says so; the page should not list "slow expansion" as a plain removal. The conformal statement itself is correct: in four dimensions Maxwell modes keep their number for any a(η); massive or non-conformal fields would not (not treated).

**9. WORDING. Page.**
- The charter asks for a two-sentence answer; there are three.
- "Action is the thing that comes in light steps" and "The number of light steps in each wave state stays the same" contradict "Not needed: equal steps". Say "action per wave state".
- Add to the needed list: the start condition of finding 3; say EJO is for the temperature law.
- "Not yet reviewed" needs updating. Tolman is recalled from memory and marked so.
- No claim of novelty or confirmation was found. "Nothing is claimed as new" is stated.

**10. WORDING. Sources and checks.**
- Noterdaeme's β=−0.007±0.027 is, by its abstract, obtained with earlier constraints added; F05's row says "CO absorption systems".
- F02.py's c(t) assertion is true by construction. F03.py has no check of the two-cone model; its "frequency dependent step" line stands for SPC.

## Verdict per premise row

| row | reviewer | note |
|---|---|---|
| CWT | NEEDED, agreed | it is the hypothesis "starts thermal"; add finding 3 |
| EJO | NEEDED for T∝1/(1+z), agreed | not for carrying the shape |
| SPC read without steps | a frequency-dependent action set does break the form; but count it as a new key | finding 4 |
| EIK | NEEDED, agreed | torsion (PHA not separable), mass, two cones; not tired light |
| PHN | NEEDED, agreed | grey absorption |
| FRE | NEEDED against literal EIK and PHN, agreed | use an exact model; finding 2 |
| COS | per direction REDUNDANT agreed; sky: needed but not sufficient | finding 7 |
| RAY | UNRESOLVED, agreed | finding 8 |
| field equations; balance on the way; exact symmetry | REDUNDANT, agreed | balance given PHN and FRE |
| QNT | REDUNDANT, agreed | |
| OSP, NOO | REDUNDANT only given S3 | finding 4 |
| EGN | REDUNDANT for n; GAP for measured intensity | finding 5 |
| DIM | REDUNDANT for the ray route, agreed | |
| LGT, SCL | REDUNDANT given EIK, agreed | one LGT row |
| slow expansion | REDUNDANT for Maxwell, flat, uniform, four dimensions, agreed | a replacement, not a removal |

## Other points checked

- Preservation proof: zero divergence of the Hamiltonian flow and the common factor for all colours are right. The invariance of d³x d³k on the shell and its count of wave states are imported; so is the adiabatic meaning of n. Intensity formula and (1+z)⁻⁴ agree.
- Massive condition: rederived; m=0 or a=1 (check 9).
- Torsion: consistent with R287 (straight axis ray, z=0, not the rays of a phase). The divergence +1 matches the area growth e^L.
- Price: the union at a276b31 is 324 over 62 cases, and the snapshot equals `git show a276b31:reconstruction/premises.json`. 326 is short by S3 (finding 4).
- Experiment: the three abstracts were opened. T₀=2.728±0.004 K (95%), rms<50 ppm, |y|<15×10⁻⁶, |μ|<9×10⁻⁵; 5.13±0.06 K at z=0.89; β=−0.007±0.027. All agree. 40 standard errors is right. T(z) tests the temperature law at a few frequencies, given that the radiation alone excites the gas; it does not test the shape or which premise holds. F05 and the page say the latter.

## Not checked

The full papers behind the abstracts; the Kompaneets equation; Liouville's theorem on curved space-time; the five-dimensional Bogoliubov step beyond reading F02.py; the Kasner solution beyond R229; FR20's and FR55's proofs; STO.

## Weakest step

The premise accounting around "nothing happens on the way": FRE rests on the narrow wording of EIK, its model rests on an imported first-order equation, and the same question is left open in FR63 and in the FR10 listing. The physics of the preservation itself is sound.

## Second round

2026-12-24, after paper [P182](../../papers/P182/paper.tex) (source and all eight PDF pages read). Checks 11 and 12 were added to [review_independent.py](review_independent.py). The first round above is unchanged.

**State of the files.** The paper carries the changes. [FR68](../../reconstruction/FR68.md), F01–F05, RUN-001, F03.py and F04.py still have the times from before the first review (checked at 09:08). F04.md, F04.py and RUN-001 say 326; the paper says 328. check.py passes because it still asserts 326.

### New findings

**11. ERROR. The case page contradicts the paper.** FR68 still lists EGN as REDUNDANT, has no TSL, shows SPC "read without steps" as the premise, puts tired light under EIK, keeps the hot-electron FRE model, omits COM, has a three-sentence answer with "light steps", and says "Not yet reviewed". Its short answer and needed list are therefore not right: EGN and TSL are missing. The notes keep the withdrawn sentence on homogeneous energy (F01) and the old FR10 wording (F04).

**12. ERROR. EJO is not shown NEEDED beside EGN.** The paper lists EGN, E=λ₀ω per quantum, "at source, on the way and at the observer", and defines n=J̄/λ₀. A mode then holds J/λ₀ quanta of energy λ₀ω, so its energy is Jω. EGN, with additive quantum energies, gives EJO. The countermodel E∝Jω^{1+σ} has quantum energy ∝λ₀ω^{1+σ}, so it breaks EGN at the source (check 11). It does not keep "the other premises of the list".
- In the reading with a count of quanta, EGN and EJO are one premise: energy of light = action × frequency.
- In the reading without steps, the paper itself says EGN is contained in PHN and EJO (with EJO holding on the way and at the observer too).
- So in neither reading are they two independent premises as listed. Repair: list one law that holds everywhere, give it both countermodels (σ and tired light), and mark the other key REDUNDANT given it. Or restrict EGN to "on the way and at the observer" and say that it is EJO applied at another place. The price does not change: both keys are registered and used elsewhere.

**13. GAP. The tired-light reading depends on the detector.** In this model the phase frequency does not change. s³n₀(sν/θ) follows if the detector takes its frequency from the quantum's energy, ν=E/λ₀. A wave spectrometer takes the frequency from the phase and the power from the energy. It reads n₀(ω/θ_s)/s at the old ω: grey, no redshift, colour temperature T_s (check 12). FIRAS is an interferometer. The result still fails and EGN is still broken, but "a detector that reads energies" must say how it reads the frequency, and "right colour T_s/s, s³ too bright" holds only for that detector. A tired light that also stretches the wavelength moves quanta in frequency off the ray motion and so breaks FRE.

**14. GAP. COS has no countermodel in the paper.** "One sky temperature" needs COS and COM; only COM has a model (the dipole). The Kasner model of F03 was not carried over, while the heading says "one countermodel for each needed premise".

**15. WORDING. Without steps.** The section is clear about the two readings. But it says the verdicts use the count of quanta, while the row "QNT redundant" offers the continuum n∝θ/ω, which needs the other reading. Say that the proof holds in both. The final page and the case page do not mention the second reading.

**16. WORDING. Last contact.** TSL means the last exchange of frequency. FRE forbids any change of ray after the start. Scattering without frequency change after the last energy exchange (the real last scattering) is then outside FRE as listed. The paper's remark that redirection is harmless in a uniform isotropic sky covers it, but that uses COS, which is otherwise not needed. Say that FRE may be weakened to frequency changes under COS.

**17. WORDING. Small points in the paper.**
- The abstract omits EGN (and says nothing of the mode energy), which the paper needs for the spectrum a detector reads.
- "Transport needs no single temperature" (SPA): say "no temperature fits".
- G(ω)=1+ω/ω* is not an integer, so it is a weight, not a "number of state patterns".
- The torsion model: say that with ω from the momentum the background "frequency is the rate of the phase" cannot be kept.
- F05 needs a comoving cloud and observer (COM), not only a uniform universe.

### The points asked

1. **EGN and EJO.** One premise in substance; finding 12. EGN is needed in the sense that the energy–frequency law cannot be dropped on the way (tired light). It is not a second law beside EJO.
2. **SPA and TSL.** SPA follows from QNT, SPC, OSP and NOO together and is weaker than them (the continuum satisfies it). So listing SPA and marking the four redundant is right, and counting it is right. Its countermodels keep the others if n=J̄/λ₀, as the paper defines it. TSL is a real extra condition; the two-layer model is correct (check 5) and keeps the listed premises when "on the way" means after last contact.
3. **FRE.** The ω→2ω rule is exact and correct (check 2): number kept, not thermal, the rays untouched. It is honestly called a rule without mechanism. "PHN and FRE without steps" is stated clearly in the paper; finding 15.
4. **COS and COM.** Redundant for one direction, needed in words for one sky temperature: stated correctly. Finding 14. One verdict per key is now possible: the case target is one direction.
5. **Price.** 324 to 328 is right: none of EIK, FRE, SPA, TSL is in the snapshot or in the current register, and no entry leaves. [FR63](../../reconstruction/FR63.md) now lists EIK and FRE (309 to 311 on its own base), so after it FR68 adds SPA and TSL only.
6. **FR10.** The paper's text is now right. Missing: a condition against moving quanta out of the beam (the F05 list and the FR10 row say number only). Not wrong: the derivation in R229/F02, which assumes a transparent medium, and the verdict "PHN needed". The screen changes D_L and the brightness; the paper says D_L. FR63 now lists FRE, so that hole is closed.
7. **Claims.** No claim of novelty, confirmation or peer review in the paper. Values are within the opened abstracts. The final equations are the last section. The case page is not fit to publish (finding 11).

### State of the first-round findings

| finding | paper | notes and case page |
|---|---|---|
| 1 FR10 | resolved | open (F04, RUN-001); FR63 resolved |
| 2 FRE model | resolved | open (F03, FR68) |
| 3 thick last contact | resolved (TSL) | open |
| 4 step-free premise, price | resolved (SPA, 328) | open (F04.md, F04.py, RUN-001, FR68) |
| 5 tired light | resolved (under EGN); new points 12, 13 | open |
| 6 homogeneity | resolved | open (F01) |
| 7 COS, COM, one verdict | resolved; new point 14 | open (FR68, F02) |
| 8 RAY and slow expansion | resolved | open (FR68 table) |
| 9 page wording | not applicable | open |
| 10 sources and checks | Noterdaeme resolved | F05.md open; F02.py and F03.py unchanged |

### Remaining items

- ERROR: 11 (case page and notes not updated), 12 (EJO beside EGN).
- GAP: 13 (detector in tired light), 14 (COS countermodel).
- WORDING: 15, 16, 17, and the open entries of the table.

**Weakest step now:** the energy–frequency premise (EJO against EGN) and what the detector reads. The transport proof and the price count are sound.

## Third round

2026-12-24. Read as on disk: F01–F05 with their checks, RUN-001, sources.md, [FR68](../../reconstruction/FR68.md) and P182 (sources, registry, README; PDF pages 5 and 8 viewed). Check 13 was added to [review_independent.py](review_independent.py). check.py passes. Relative links in the notes and the case page resolve. Earlier rounds are unchanged.

### What now holds

- **The files agree** on the seven needed premises (CWT, EGN, SPA, TSL, EIK, PHN, FRE), on EJO redundant given EGN, on RAY unresolved and on one verdict per premise for one direction.
- **EGN and EJO.** One premise in F01, F02, F03, F04, RUN-001, the page and the paper. Both countermodels stand under EGN.
- **Count.** 328 everywhere; F04.py asserts it, and that SPA, TSL, EIK and FRE are not in the snapshot.
- **Whole sky.** Kasner for COS and the dipole for COM are in F02, F03 and the paper. The page states the two conditions.
- **Tired light.** Both readings are right (check 12) and appear in F03, F05, the page, the paper, the final page and the registry.
- **Short answer.** Two sentences. The list below it names all seven needed premises; RAY is named as background and as unresolved.
- **First and second round.** All items are resolved in the files they concern, apart from the small points 21 and 22 below. RUN-001 records the failed first correction.

### Remaining items

**18. ERROR (no verdict change). The step model has the wrong formula** ([F03](F03.md) line 58). With n=J̄/λ₀, as F01 line 25 and the paper define it, steps λ₀(1+ω/ω*) give n=(1+ω/ω*)/(e^{λ₀(1+ω/ω*)ω/θ}−1). The note drops the factor 1+ω/ω*. Without it n counts steps, whose energy λ₀(1+ω/ω*)ω breaks EGN, so the model would not keep the other premises (check 13). With the factor the spectrum is still not thermal, so SPA stays NEEDED. The paper states no formula there.

**19. WORDING. The short answer says "only if"** (FR68 line 3). The premises are sufficient, not necessary in each history: F03 line 75 says so. Write "This holds if".

**20. WORDING. "Action" is not explained on the page** (FR68 line 8; line 17 does not use the word). The earlier gloss was removed. Say "a wave's action, its energy divided by its frequency". n_th (line 29) is also not named as the heat spectrum.

**21. WORDING. A premise is dropped in two summaries.** [P182 README](../../papers/P182/README.md) line 5 and RUN-001 line 5 list the premises without SPA.

**22. WORDING. COM is missing in two places** where the temperature test is stated: final-equations.tex line 21 and registry.json line 54 say "uniform isotropic universe" only.

**23. WORDING. Units of n₀.** F03 line 3 and the paper (line 17, then lines 123, 135 and the final page) write n₀(ω/θ) with θ=k_BT. This needs λ₀: n₀(λ₀ω/θ), as in paper line 57, or a stated unit choice λ₀=1.

**24. WORDING. "(1+z)" for tired light** (FR68 line 68; F05 line 29). The wave-frequency detector sees no redshift, so z=0 there. The factor meant is the energy ratio s.

**25. WORDING. The two-cone check is empty** (F03.py, `factor = lambda o: 2 + o`): it only asserts that 3 differs from 4. RUN-001 line 34 counts it as a check.

### Verdict

No open GAP. No verdict changes. One wrong formula (18) should be corrected; the rest is wording.

**Weakest step:** FRE. It is needed against the registered wording of PHN and EIK, its countermodel is a rule without a mechanism, and it must be weakened under COS to cover real last scattering. Whether it follows from the entries about free fields is open.
