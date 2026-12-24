# R344 review: referee of P186 and of decisions.md

2026-12-24. One AI referee who did not write the text. Not peer review. STO read at `27f8d868`, read only.

## Verdict

**Accept after corrections (major but small to repair).** The algebra is right. Seven errors are in premises, attribution and the reading of what would refute what. In decisions.md, items 2, 3 and 4 need changes before the author sees them.

## Checked and correct

- Trace identity, signs and c = 1. The integral is mass times time; over hbar it is the phase.
- d ln m = d ln Lambda + f d ln(v/Lambda) with f = bv/m (constant a, b), and the ratio formula.
- Common change: ratios fixed, d ln(G m_A m_B) = 2 d ln(m/M_Pl).
- Closure: the trace of Einstein's equation is 4 Lambda - R = kappa T, so the global form is <R> = 0.
- Short proof: a^3 R = 6 d(a^2 a')/dt + 6a(k - a'^2). The end term is <= 0 and the integrand is <= 0 for k <= 0, strictly negative where a' != 0.
- Cut: under "kept history starts expanding, ends contracting" the cut term is <= 0. It helps the proof. In R343's words it has the sign harmful to the loophole. Text and notes agree.
- Kaloper and Padilla 1406.0711, section 4, opened in full text: "hasty", boundary term, k = 1 for large old universes, "Small inhomogenous universes may evade this". Fair.
- P185 numbers: 0.5159 x 0.29/0.0031 = 48.3; lifetime 22 230 Gyr. 1.04e-16 = (3.1 + 6.8)/0.954 x 1e-17.
- DESI DR2 Table 5, opened: 2.3 +- 1.1 (LCDM, DESI+CMB) and 1.1 +- 1.3 (w0waCDM, DESI+CMB+Pantheon+). See E6.
- Web check: Shaposhnikov and Wetterich 0912.0208; Rugh and Zinkernagel 0805.1947; Damour and Donoghue 1007.2792; Penrose THESPA01 (text: "no way of building a clock"); Froggatt and Nielsen hep-ph/9511371 (1996, both conditions); Nozick 2001 (secondary source). Weyl 1952 not opened here; it stays at "S".
- R344 check.py passes.

## ERROR

**E1. The corrected O6 sentence is still false (principle section 3, decisions item 3).** The Moon and the Earth are bodies made of matter, and their orbit is the clock that sees the common change. Light also sees a universal variation in space (STO E8b). Replace the italic sentence by:
> Comparing matter clocks and test bodies with one another, without using their mutual gravity or light, one can see a change of scale only where it differs between kinds of matter.

Also replace "nothing comparing only matter can see it. Gravity can:" by "no comparison of matter clocks or of the fall of test bodies with one another can see it. Gravity can:". Use the same sentence in decisions item 3 (and offer it to T03 by a dated correction).

**E2. The premises of the two bounds lack "no phantom matter".** P185 premise D is rho + p >= 3 Omega_m/a^3. Without it the bounds do not follow, and DESI w0wa fits go below w = -1 in the past. Replace "at least today's dust" by:
> at least today's conserved dust and nothing else with negative $\rho+p$ (no phantom energy)

**E3. The recommendation in decision-o5.md is not STO's or the author's.** Its heading is "Recommendation (Claude's, not the author's)", and its first lines say the author has not chosen.
- Paper: replace "STO has not chosen; its \texttt{decision-o5.md} recommends the global form." by "The author of STO has not chosen; an AI recommendation in STO's \texttt{decision-o5.md} (marked there as not the author's) favours the global form."
- decisions.md item 2: replace "Your `decision-o5.md` recommends the opposite, and that is a legitimate choice of principle." by "The note `decision-o5.md` in your repository carries an AI recommendation (not yours) for the opposite. Choosing it is a legitimate choice of principle."
- NOTES.md: "STO's own recommendation (global)" needs the same correction.

**E4. STO's duration claim is cut in half.** STO line 53 says "objective duration is the scale breaking accumulated along a history". That is the stronger claim the section says it did not find: a black hole has T = 0 and fixed ratios of durations. T01 says so itself (the sentence holds for point matter; "a definition, or else doubtful, if meant for all duration"). Replace the first two sentences of "Duration without matter" by:
> STO's second postulate says that \stoq{53}{objective duration is the scale breaking accumulated along a history}, and that where $T=0$ there is no duration \emph{carried by matter}. For point matter the first statement is the identity above. If it is meant for all duration, it is a definition, or else doubtful:

Continue with "In general relativity, if duration means ... some empty solutions ...". Keep "We did not find in STO the claim that there is no clock at all without matter" if wanted.

**E5. The free-fall row compares different derivatives.** Clock drifts give d/dt of ln(v/Lambda); free fall gives its gradient. No relation between them follows without a model. Replace the observation cell of row 2 by:
> composition-dependent forces that are not proportional to $f_A-f_B$ from one pair of bodies to another, or that do not match through $f$ the change of clock ratios with position (gravitational potential)

In section 2 also write "falls, when at rest, with acceleration".

**E6. A dataset is left out of the table.** 1.1 +- 1.3 includes supernovae (Pantheon+). Replace "[c] DESI DR2 with microwave background data" by "[c] DESI DR2 with microwave background data (first number) and also Pantheon+ supernovae (second)".

**E7. "Two detected drifts" is not needed.** One detected drift together with a tight enough null result for another pair with a different f_A - f_B already contradicts S2. Replace row 1's observation cell by:
> clock drifts that do not fit one $d\ln(v/\Lambda_{\rm QCD})$: for two pairs, a detection in one with a different value, or a null result too tight, in the other

In decisions item 4 replace the price by: "the test needs at least one detected drift, and none has been detected. A drift of alpha would break a premise and escape the test. STO may stay untestable for a long time."

## GAP

**G1. A close earlier author of the selection rule is missing.** R343's cold reading found Wetterich (1988; arXiv:2007.08805): no intrinsic mass scales, replaced by field values, "close" to "ratios must be fields" (1988 from memory, 2020 introduction read). The text then says the rule was not found. Add a table row "no fixed mass scales, only fields & Wetterich 1988, 2020 & T" (mark 1988 as M), with the reference, and change the closing sentence to "... or the selection rule in the words above; Wetterich's programme is close in part."

**G2. Froggatt and Nielsen have no reference, and they came first.** Put them first in that row, add "C. Froggatt, H. Nielsen, Phys. Lett. B 368, 96 (1996), arXiv:hep-ph/9511371", depth "S".

**G3. The local form has no source.** [13] gives the global form. STO takes the local one from Kaloper, Padilla, Stefanyszyn and Zahariade (2016), arXiv:1505.01492. Add it to [13] and cite it at "Local form".

**G4. "Absolute structure" is misquoted in a way that matters.** STO line 46: "a field that is not dynamical, or whose solutions are all locally equivalent". The text says "a field or constant that does not take part in the dynamics"; "constant" sharpens the alpha tension by itself. Replace by "An \emph{absolute structure} is, in STO's words, a field that is not dynamical, or whose solutions are all locally equivalent". Replace "Since a single unit of mass can always be chosen away" by "Since one scale alone can always be set to 1 by a choice of coordinates (STO F1)".

**G5. STO's own claimed novelty of content is not stated.** STO says objectivity "adds one observable", a composition-dependent variation of scale (O6), and in the global form one equation. Add after the STO quotation in the first section: "STO itself names one added observable, a composition-dependent variation of scale, and, in one of its forms, one added equation."

**G6. The other ends are not named, and the other tests of the global form are not listed.**
- Replace "It also does not cover histories with other ends." by "It also does not cover histories with other ends, for example one that begins while contracting or is still expanding where it is stopped; there the end term can have either sign."
- STO's decision-o5.md also lists as refuting the global form a dark energy that stays constant for good and a universe that does not recollapse. Add to row 3: "(STO also names: dark energy constant for ever, or no recollapse; neither can be observed to completion)". decision-o5.md further records that the minimal global form cannot cross w = -1 while DESI fits prefer a crossing (flat fits worse by 4 to 15 in chi-squared; not reopened). One sentence under "Global or local" should say so.

**G7. "Related correction" has no visible target.** STO's sentence on two sources is never shown. Replace the first words by "STO's third postulate says that scale is broken from two sources, classical masses (from $v$ and $\Lambda_{\rm QCD}$) and quantum running. More exactly:" (the strong-scale mass belongs to the running).

## WORDING

**W1.** "The global form says something about the world but needs a finite history, a recollapse and closed space, and it assumes uniformity for more than a thousand times the present age." Uniformity is a premise of the results here, not of the form. Replace the end by "and what is derived from it here assumes uniformity for more than a thousand times the present age."

**W2.** After "allow that small inhomogeneous universes may evade it" add "(and that for small ones the boundary term is large enough to allow any $k$; under the ends stated here its sign is fixed)". "Read in parts by an earlier worker" can become "section 4 read".

**W3.** "Whether matter that fell into a black hole keeps counting": cite note T02 beside R338; the "no" leaning is stated there.

## decisions.md

| Item | Supported? | Price honest? | Change |
|---|---|---|---|
| 1 | yes | partly: "until something can fail" contradicts the bet, which can fail | "you give up claiming new physics beyond the one bet and the one observable until one of them is tested". Fix G5 |
| 2 | yes, as a judgement | incomplete | add: "O5 then has no test of its own (STO's note calls it a cancellation without a prediction)". E3 |
| 3 | no: E1 | yes after E1 | new sentence |
| 4 | yes | no: E7 | new price |
| 5 | yes (STO's A1, A2) | yes | none |
| 6 | yes | incomplete | add the other option: "or make alpha a field too, which removes the premise of the two-origin test" |
| 7 | "open" is supported | understates and misplaces | replace price: "with 'no', swallowed dust drops out of the average, so the two bounds of P186, which assume conserved dust, are no longer proved; R338 found that one history survives after retuning, and has no proof near the collapse" |
| 8 | yes (R302, R316) | incomplete | add: "other numbers in STO built on N5 move too (R316)" |

After these changes, rerun `experiments/R344/check.py` (the new line-53 quotation is checked by it) and render P186 again.

## Final check

2026-12-24, same referee, on the revised P186 and decisions.md. `check.py` passes (8 quotations). **E1 to E7 and G1 to G7 are fixed.** The free-fall row, the open-space row, footnote [c], the chi-squared sentence (it matches the record in `decision-o5.md`), and decisions 7 and 8 hold. The black-hole sentence in decision 7 is supported by P185, "Black holes": both bounds survive swallowed dust in a Swiss-cheese model whose interiors add nothing else; R338 alone shows only that one history survives after retuning.

Still to repair (all small):

1. **ERROR, decisions 1.** "a new way" is a novelty claim that P186 does not support. Replace "a new way of putting known physics together" by "a way of putting known physics together". The price also counts the observable as new physics, while P186 says the known frameworks allow it. Replace "you claim no new physics beyond the one hypothesis and the one observable until one of them is tested" by "you claim no new physics of your own until some observation can separate STO from the frameworks it uses".
2. **GAP, P186 section 3.** The sentence called too wide is never shown. Replace "STO's sentence on observability is worded too widely for this." by "STO's sentence, \stoq{57}{time carried by matter can be seen only where scale is broken differently for different kinds of matter}, is worded too widely for this." (rerun check.py; if the quotation test fails on the table markup, quote without the macro).
3. **WORDING, P186 section 3 and decisions 3.** "test bodies that do not run on gravity" reads oddly, since falling bodies do. Use in both: "In a model where only mass scales vary, comparing at one place clocks that do not run on gravity, and the fall of test bodies, reveals a change of scale only if it differs between kinds of matter."
4. **WORDING, "What STO adds".** O1, O2 and the selection rule are further premises too. Replace "Its one further postulate, on the Higgs coupling, is also borrowed, and STO reports that it can be met by adding new fields." by "Its postulate on the Higgs coupling is also borrowed; STO reports that it can be met by adding new fields, and that the solution it gives predicts no observable."
5. **WORDING, decisions 5.** The recommended sentence still leaves out the non-conformal scalar. Replace "but that pairing blurs which part is which and leaves cases out" by "but that pairing blurs which part is which".
6. **WORDING, table and chi-squared.** "Also named by STO:" should read "Also named in STO's note on the choice:", and "STO records a cost" should read "that note records a cost" after "current fits prefer;" (the note is partly AI-written, not the author's statement).

**Verdict: accept once items 1 and 2 are repaired; 3 to 6 are recommended.** No further review needed for these replacements.
