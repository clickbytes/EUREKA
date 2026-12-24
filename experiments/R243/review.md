# R243 independent review

Reviewer derivation from PLAN.md first; notes read afterwards. Checks: [review_independent.py](review_independent.py). Outcome of review: the main results stand. Three statements are wrong and one experiment claim does not follow.

## Own derivation

1. **Universality.** Join one frequency window of two cavities by a passive two-port with transmissions t12, t21. Net flux is proportional to t12 J_A(T1) - t21 J_B(T2). Clausius gives it the sign of T1 - T2 (or zero). With continuity, t12 J_A(T) = t21 J_B(T). Two copies of one material give t12 = t21 (same channel type, J > 0). So J_A = J_B. Channel-changing devices with equal transmission give isotropy and polarisation independence.
2. **Scaling.** One mode, action J, energy J w. A slow change of w at fixed J is work J dw. Exchange with a bath, then dS = dE/T - (J/T) dw = w dJ/T. Adiabatic invariance makes S a function of J alone, so T = w/S'(J) and J = J(w/T). This replaces Wien's displacement argument. It uses no spectrum law and is not circular. Separately, p = u/D and exactness give u_tot' = (D+1) u_tot/T.
3. **f.** Z(x) = sum d_n exp(-x n l), x = w/kT. d_n = const gives l/(exp(lx) - 1). d_n = 1/n! (weights) gives l exp(-lx). d = (1,1) gives l/(exp(lx) + 1). An offset adds a constant. dJ gives 1/x.
4. **Fluctuations.** Under a fixed measure Var J = -J'. With Var J = J^2 + l J (l > 0) and J -> infinity at x -> 0 one gets l/(exp(lx) - 1), so ln Z = -ln(1 - exp(-lx)) + const. Laplace uniqueness gives equal weights on l N.
5. **Finite total.** High-frequency finiteness needs an atom at 0 and int_(0,1] J^-D dmu < infinity. Low-frequency finiteness is a separate condition on large actions.

The author's F01 flux, F02 cycle signs, F02 exactness, F03 formulas and totals, F04 solution and uniqueness, F05 model 2 and the theorem proof all agree with this.

## ERROR

**E1. F01 and FR20: "equal transmission both ways" is not NEEDED for material independence.** The countermodel's device transmits "from X to Y with factor tau/gamma_X". Its coefficient depends on which material is plugged in, so it is not a fixed device. Freeze the coefficients and swap the materials: there is a flux at equal T. For a fixed device joining the same direction and polarisation in two copies of material X, CLA and CTT (both kept) force t12 J_X = t21 J_X, so t12 = t21. Verdict: REDUNDANT for universality across materials. It stays NEEDED only for channel-changing devices, that is for isotropy and polarisation: take J = gamma_channel B and a fixed device with tau/gamma_channel. This also changes the row "isotropy REDUNDANT (derived)": it is derived from equal transmission.

**E2. F02 section D, SLW: "The cycle above then makes work from one bath" is false.** With J = c0 T/w^2 and T' = T the work output is -N c0 T (a-1)^2 (a+1)/(a^2 w) <= 0 for every a. The model does violate the second law, but with two baths: a = 1/4, T' = 8T pumps heat uphill with a coefficient 1/3, above the Carnot value 1/7. Work from one bath then needs an added Carnot engine. The NEEDED verdict survives with this repair. Note also that in this model J rises with T, so F01's CLA holds.

**E3. FR20 section 2 and RUN-001: "A finite total holds if and only if ..." is false.** Countermodel: Z = exp(x^-9) = sum x^(-9k)/k!. It is a positive measure with atom 1 at zero and density of order J^8 near zero, so both conditions hold. But J = 9 x^-10 and int_0 x^3 J dx diverges. The F05 theorem itself is correct: it is about int_1^infinity, and F05 says so. The case page and the run record must say "finite high-frequency energy", or add the low-frequency condition. They should also keep "lowest action 0; energy counted above it".

**E4. F05 experiment and FR20 section 5: the quoted FIRAS result does not separate the spectra f.** The 50 ppm figure is a sky-minus-calibrator result (opened: astro-ph/9605054, abstract and sections 2, 3, 6). If sky and calibrator are thermal at one T, they cancel for *every* universal J(w,T), by F01. Planck, Rayleigh-Jeans and models 1 and 2 all predict a null. The reference to a Planck curve comes from the calibrator model. So "this spectrum fits the model" does not follow from the null, and the factors 5.6 and 0.048 compare formulas, not data. A test of the shape of f could come from the calibration runs at other temperatures (2 to 25 K in the paper), where one transfer function must fit all of them. No figure for alternative f is quoted or computed. Correct statement: the null tests universality and that the sky is thermal; separation of f by this result is UNRESOLVED. Also the 50 ppm is after fitting T and a Galactic template; say so.

## GAP

**G1. F04, "CAN with universal mu NEEDED".** The cited countermodel (sharp J = 1/x) breaks the premise V(m) = m^2 + l m, which the test should keep. A valid one: at each x let J/l be geometric with mean f(x)/l, for any f with f -> infinity at 0. Then Var J = f^2 + l f and f is arbitrary. The verdict stands.

**G2. FR20 table, "no scale in the waves NEEDED" for Wien's form.** It is needed for u = w^D f. It is not needed for J = J(w/T): with massive waves the same cycle still links any two frequencies above the mass and gives J(w/T). F02 half says this; the table does not.

**G3. F02 cycle, unstated premise.** Steps 3 and 5 assume that opening a filtered port brings the modes of C to the bath's J(w,T'). This is F01 applied with the port as the only wall. State it.

**G4. F05 short answer and FR20: "finite total energy alone forces".** Not alone. It needs E = J w, the canonical weight and a universal state measure. F05's own e^(-x^2)/x has finite energy and comes from no measure.

## WORDING

**W1. F03 ONS countermodel.** The weights (a/l)^n/n! are not integers for all n, so they are not a count of states. An integer example keeps the verdict: multiplicities 1, 2, 2, ... give J = 2 l y/(1 - y^2), y = exp(-lx).
**W2. F04.** State l > 0; l < 0 gives offset steps {|l|, 2|l|, ...}. "Equivalent to equal steps with ONS" needs the boundary condition. Without it only C <= 0 gives a measure (geometric weights, same steps); C > 0 has a pole.
**W3. F01 large, empty.** Both countermodels change the mode density and so u; J stays universal. Say that the premises are needed for u. CTT: J is monotone, so without CTT universality already holds except at countably many T.
**W4. FR20 offset row.** "REDUNDANT for the thermal part" is not a REDUNDANT verdict for Planck's u: the offset changes u and makes the total diverge.
**W5. FR20 short answer.** It is right in substance but hard to read cold. w, f, "action" and "mode at rest" are not introduced; omega^3 assumes three dimensions; the T^4 clause also needs a finite total. "Neither Wien's law nor the T^4 law" answers a question about premises with two laws. Suggestion: "Equilibrium and the second law fix how the spectrum of a hot empty box scales with temperature, but not its shape. The shape is Planck's if each wave's energy divided by its frequency comes only in equal steps, one state per step; finite radiation energy by itself does not force equal steps."

## Premise verdicts

| case row | review |
|---|---|
| CLA; continuity in T | NEEDED, confirmed (W3) |
| walls exchange every frequency | NEEDED, confirmed |
| large, empty cavity | NEEDED for u, not for J (W3) |
| equal transmission | wrong as stated: REDUNDANT for materials, NEEDED for isotropy (E1) |
| isotropy, polarisation | derived, given equal transmission: confirmed |
| adiabatic invariance | NEEDED, confirmed |
| second law | NEEDED; fix the justification (E2) |
| no scale | NEEDED for w^D only (G2) |
| narrow-band filters | UNRESOLVED, agreed |
| boosts | REDUNDANT, confirmed (not used) |
| p = u/D; second law for T^(D+1) | NEEDED, confirmed |
| Wien's form for T^(D+1) | REDUNDANT, confirmed |
| E = J w; canonical weight | NEEDED, confirmed |
| equal steps | NEEDED, confirmed by dJ (keeps one state per value). Models 1, 2 also break one-state-per-step |
| one step for all w; redundant with adiabatic invariance | confirmed |
| one state per step | NEEDED, confirmed with W1 |
| offset | see W4 |
| separate universality premise | REDUNDANT, confirmed |
| F04: CAN, V(m), boundary | NEEDED; first test needs G1 |

## Sources

Opened: astro-ph/9605054 (text extracted: abstract, instrument, calibration, monopole fit), 0911.1955 (abstract summary; 2.72548 +/- 0.00057 K agrees), 0901.3209 (section on Poincare: divergence unless the weight is singular at zero; agrees with F05). The values |mu|, |y|, the band 2-21 cm^-1 and x from 1.1 to 11 agree.

**Weakest step:** section 5 (E4).

## Second round · 2026-12-24

The first round above is unchanged. Read: the revised notes, FR20, P132 (paper.tex, registry, final equations). Checks added to [review_independent.py](review_independent.py).

### First-round findings

| finding | status |
|---|---|
| E1 equal transmission | resolved. The across-materials proof is correct. One new gap, H1, partly from my own suggestion |
| E2 second-law countermodel | resolved. a = 1/4, T' = 8T: heat 2 taken, 8 given, work 6 (units N c0 T/w), 1/3 > 1/7 |
| E3 finite total iff | resolved. The older run entry remains, with the correction below it |
| E4 FIRAS | resolved in F05, FR20 and P132 |
| G1 fluctuation test | resolved. Geometric law: Var = h^2 + l h for any h; the boundary needs h -> infinity at 0 |
| G2 no scale | resolved. The general-dispersion cycle is correct |
| G3 port exchange | resolved as a statement (PRT); see H3 |
| G4 finite energy alone | resolved |
| W1 integer counts | resolved. 1, 2, 2, ... gives 2 l y/(1 - y^2), right low limit, not Planck |
| W2, W4 | resolved |
| W3 J and u | resolved in F01 and P132; one row of FR20 remains (R3) |
| W5 short answer | partly. See R1, R2, R6 |

### J and u

For universality of J: Clausius, continuity, walls exchanging every frequency, filters; equal transmission only between different channels. For u(w,T) in the stated form also: large and empty cavity. The small-cube and medium models change the mode density, not J. F01 and P132 say this correctly.

### The port premise (PRT)

It hides no verdict. It is F01 applied to C. Modes the port does not reach keep J and cancel between the two strokes. Full relaxation is not needed: if each contact moves J by a fraction k of the way to the bath value, the periodic cycle transfers k (A - B)/(2 - k), with the same sign, so the inequality and the result are unchanged. The ADI and second-law countermodels satisfy PRT. It still has no verdict in the FR20 table (H3).

### Sources

- Rubens and Kurlbaum: PDF opened, Table II read on the page image. 51.2 µm; 85 K: 20.6, 21.9, 107.5; 1773 K: 196.8, 200, 147.5. All correct. No uncertainties in the table; the authors say in text that Wien, Thiesen and Rayleigh lie outside experimental error.
- With a step equal to Planck's, model 1 gives about 20.0 and 196.3, not farther from the data than Planck. This supports "does not separate" for model 1. Model 2 and free steps were not fitted.
- Yoon and Gibson: abstract opened at nist.gov. 0.5%, 260 to 1050 nm correct. It states a temperature near 2900 K, so x is about 4.7 to 19: exponential tail only. It does not test Planck against the exponential law, and the pages do not claim that. Volume 37, pages 429-432 confirmed by Crossref.

### Remaining items

**ERROR**

**R1. FR20 short answer, first claim.** "Equilibrium and the second law fix how its spectrum scales with temperature" is false by the case's own test: steps l proportional to w^s obey equilibrium and the second law and break Wien scaling. Adiabatic invariance (and, for w^D f, no scale in the waves) is missing. I proposed this sentence in round one; the error is partly mine. Suggested: "Equilibrium, the second law and the way a wave responds to slowly moving walls fix how the spectrum scales with temperature, but not its shape."

**GAP**

**R2. FR20 short answer, Planck clause.** "Equal steps" does not say that the step is the same for all waves. Without that, l proportional to w^s gives another spectrum. Add "of one size for all frequencies". The P132 abstract and README omit it too (A05 has it).

**H1. F01, equal transmission NEEDED for isotropy.** F01's FIL says "lossless linear device". For a linear lossless two-port, unitarity makes |S|^2 doubly stochastic, so t12 = t21 with no reciprocity assumption. The countermodel conserves energy in intensities but is not such a two-port. Either read FIL as an energy-conserving intensity device (drop "linear"; then NEEDED stands), or keep linear waves (then equal transmission is REDUNDANT for two-ports). Say which. A device with more ports is a different case and was not built.

**H2. P132 "The total law needs only A03"; abstract "needs only the second law and the radiation pressure".** It also needs u_tot to be a function of T alone (F02 takes this from UNI) and to be finite. A03 lists finiteness but not the first. Add it.

**H3. FR20 table.** PRT and the existence of filters for universality have no verdict. By the plan rule, add rows marked UNRESOLVED (or give the argument above for partial relaxation).

**H4. P132 final equations.** The F01 header omits continuity and, for "all channels", equal transmission. The F04 "iff" holds only under canonical weight and one measure; the header omits both.

**WORDING**

**R3.** FR20 row "universality of u: walls exchange every frequency; large, empty cavity": the first is needed for J too.
**R4.** FR20 section 5, "grows linearly with T up to 1773 K" (and P132 "grows linearly"): linear at high T only; the slope from 293 K is 25% lower at 85 K. Say "at high temperature".
**R5.** FR20 section 5 gives the table numbers without saying they are deflections relative to a 293 K detector, scaled at 1273 K. Read alone, 20.6 at 85 K contradicts linear growth. P132 states both.
**R6.** FR20 "Neither Wien's law nor the T^4 law" still answers "which premise" with two laws. Say "No premise used for Wien's law or the T^4 law."
**R7.** "It does not separate Planck from the models" is stated as a fact for all of them. Safer: "They were not fitted; no separation is claimed."

**Short answer:** readable without knowing the project, apart from "mode" (defined just below). It is right after R1 and R2.
