# R263 · review

2026-12-24. Separate worker. F01–F04 were derived from [PLAN.md](PLAN.md) before the author files were read. Checks: [review_independent.py](review_independent.py) (no author code).

## Reviewer derivation

**F01.** Independent classical molecules give P(N) ∝ ∏ z_i^{N_i}/N_i! on the compositions allowed, z_i = V q_i(T). Let S be any set with: N ∈ S, N ≥ α ⇒ N+ν ∈ S, and N ≥ β ⇒ N−ν ∈ S. Shifting the sum gives Σ_S w N^(β) = z^ν Σ_S w N^(α). So S may be one communicating class, a union of classes, or all of ℕ^m, with any number of conserved quantities and any number of reactions (each reaction closes S separately). A mixture with different total weight per class also keeps the identity. Conservation is not used. A set cut by another rule fails. Concentrations follow only for large numbers and a positive limit composition. 1/N! also comes from labelled atoms (pairing count), so quantum identity is not needed; dilute counting is.

**F02.** Equilibrium fixes where the net rate vanishes; the second law adds its sign. Any positive factor on each jump pair keeps the stationary weight. Mass action follows from one elementary step, a constant probability per reactant tuple per unit time (dilute, well mixed, constant temperature), and large sharp numbers.

**F03.** A reversal that maps each channel step to the reverse step of the same channel gives π a_r⁺ = π' a_r⁻. With π the weight of F01 this gives k_r⁺/k_r⁻ = ∏q^{ν_r}, hence ∏(k⁺/k⁻)^{σ_r} = 1 when Σσ_rν_r = 0. Stationarity alone permits currents (three-state ring). Complex balance gives c^ν fixed without detailed balance. A reversal that swaps two channels leaves a current in each.

**F04.** Interactions drop independence; few molecules drop only the concentration form; a drive drops the weight; degeneracy drops dilute counting.

The author results agree with this except for the items below. The F01 identity, its bounds for the large-number limit, the gravity factor (u/2)coth(u/2), the boson limit, the propensities, the enzyme rate, the ring current, the complex-balance proof, the light-driven network and the matrix of F05 were rederived and are correct.

## Findings

1. **ERROR (case page, short answer and table).** "The reaction can reach every composition that the weight covers" reverses the condition. RCH in F01, and F05, say the weight must cover every composition the reaction can reach (closure). The page's version is not needed: a mixture of the even and odd classes of 2A ⇌ B keeps the identity although neither reaches the other (check 2). Say: "every composition that the reaction can lead to from a weighted one is weighted too, by the same rule." The table row "the reaction reaches the compositions weighted" needs the same fix.

2. **ERROR (experiment, F05 and case page §5).** 63 ± 12 nM is not a bulk value. Thesis Table 1.9, footnote a: it was measured from correlated occupancy **on 250 nm dimples** (§1.5.2). Only 57 ± 12 nM is from a bulk fluorimeter (footnote b). "Against 63 ± 12 and 57 ± 12 nM in bulk" must be corrected. The thesis also says the ± of the Table 1.8 fit (63 ± 12) are 95 % confidence intervals. No statement for the four per-size values was found.

3. **GAP (what the experiment separates).** No fit of the concentration form to the same data was found in §§1.5–1.6. A shift of the dimer fraction with occupancy is expected from both forms, since more molecules in one volume bind more. They differ in value: at occupancy (1,1) with K/V = 1 (one molecule per dimple in concentration units) the counted law gives a bound fraction 0.500 and the concentration law 0.382; at (3,3), 0.618 and 0.566 (check 11). So the observation that one K with counting fits all occupancies is consistent with the finite-number law, but the rejection of the concentration form is the author's inference, not a reported test. State it so. The thesis itself says the mean dimer number follows "the usual equilibrium expression" with local concentrations, which F01 shows is not exact; worth one sentence. Also, the size trend is reported at fixed occupancy (Fig. 1.23), not "at the same nominal bulk concentration". The fit also is kinetic in form: the four K values equal k_off/k_on of Table 1.9 (check 11). The erratum was not opened here either (no open copy found).

4. **ERROR (verdicts "complex balance UNRESOLVED", F03 limits, case "Open").** By the plan's rule a premise is NEEDED if a model breaks it, keeps the others and the result fails. F03's own light-driven network breaks complex balance, keeps mass action and stationarity, and has no ratio law. So complex balance is NEEDED relative to that premise list, in the same sense as every other NEEDED row. The separate question, whether it is a necessary condition for a ratio law, is not open either: it is **not** necessary. Take A ⇌ B (1, 1), 2A → A+B (rate 1), 2B → A+B (rate 1). Then ȧ = (b−a)(1+a+b), so every positive stationary state has a = b, and c^ν = 1 for every channel. Complex 2A has outflow and no inflow, so the network is never complex balanced. A reversible version (2A ⇌ A+B at 2, 1; 2B ⇌ A+B at 2, 1; A ⇌ B at 1, 1) gives ȧ = (b−a)(1+2a+2b) and is not complex balanced either (check 7). Remove the item from "Open".

5. **GAP (domain of result B).** The limit is proved only for one reaction with both sides nonempty, no species on both sides and a composition with all c_i > 0. The case page says only "one reaction". For A+B ⇌ 2A started with no A, the set {(0, N)} is closed, all five premises hold, the identity reads 0 = 0, and c_A/c_B = 0 ≠ K at any size (check 3). Add "with no species on both sides and all species able to be present".

6. **GAP (F02 countermodel IEH).** MIX is worded "every such group has the same probability, at all times". Crowding makes that probability change as the composition changes, so under one reading it breaks MIX as well as IEH. Reword MIX as "at each instant, the same for every group" and put constancy in time (fixed temperature, no dependence on the others) in IEH. Then the countermodel is clean. Constant temperature should be named somewhere for result C.

7. **GAP (F04 table).** "External field, gravity: law holds point by point" is true only if Σ ν_i U_i(x) = 0, as the text below the table assumes (mass, or charge). A potential that acts on B and not on A in A ⇌ B changes the local ratio by e^{−U/kT}. Put the condition in the row. The case §4 sentence is correct for gravity.

8. **ERROR (F05 alternative 4).** "Lattice gas (one molecule per site): c/(q−c) replaces c" holds only if each species has its own set of sites. If the species share one lattice, the factor is c_i/(q − Σc), and for A ⇌ B the ratio c_B/c_A = K stays exact (check 5). State which lattice gas is meant. The claim is not derived in the run and is not used by the case page.

9. **WORDING (result D).** D joins two statements. For "no steady current" the equilibrium weight is not needed: the two reversal premises give detailed balance for any stationary π. The 2K countermodel breaks only k⁺/k⁻ = K. Split the row. F03 should also write the one line that gives k_r⁺/k_r⁻ = K_r for several channels from π a⁺ = π' a⁻; it gives the existence of c_* only by assumption now. The reversal premises must refer to histories with channel labels; F03 implies this and should say it.

10. **WORDING.** The case page must open with a two-sentence answer (house rule); it opens with two paragraphs. The short answer does not mention that the no-current statement rests on the reversal premises. F01 "for finite numbers the concentration form is false" should read "can be false" (for A ⇌ B it is exact). F05 uses q for sites per volume, already the one-molecule count.

## Verdicts on the premise rows

| row | review |
|---|---|
| A, B · CSB NEEDED | agree; the light-driven molecule keeps the others |
| A, B · NIM NEEDED | agree (sufficient premise; some interactions, depending only on conserved totals, would also keep the law) |
| A, B · DIL NEEDED | agree; the premise is dilute counting, not identity of particles |
| A, B · UNF NEEDED | agree for a constant that depends on T and V only |
| A, B · RCH NEEDED | agree with the note's wording; disagree with the page's wording (1) |
| A, B · conserved atoms REDUNDANT | agree; proof complete for A, and for B in its stated domain |
| A, B · rates, reversal, detailed balance REDUNDANT | agree |
| A · LNM REDUNDANT | agree |
| B · LNM NEEDED | agree (one A, one B) |
| C · ELM NEEDED | agree |
| C · IEH NEEDED | agree after the rewording of MIX (6) |
| C · MIX NEEDED | agree |
| C · LNM NEEDED | agree |
| C · CSB REDUNDANT | agree |
| D · CSB NEEDED | agree for k⁺/k⁻ = K only (9) |
| D, one channel · TRS REDUNDANT | agree |
| D, cycles · TRS NEEDED | agree (biased ring) |
| D, cycles · CHR NEEDED | agree (two channels) |
| D, cycles · KER UNRESOLVED | agree |
| some ratio law · detailed balance REDUNDANT | agree only as "complex balance can replace it"; say so |
| some ratio law · complex balance UNRESOLVED | disagree: NEEDED under the plan's rule, and not a necessary condition (4) |

## Experiment and sources

Opened here: PubMed abstract; thesis PDF, §§1.5–1.6 as text (repository copy `https://dash.harvard.edu/server/api/core/bitstreams/88ce7b95-fbf2-4ed9-b4b7-cbe4b1160015/content`), figures not viewed. The values 54 ± 3, 51 ± 4, 56 ± 4, 74 ± 4, 57 ± 12 and 63 ± 12 nM match the table. An experiment on interactions (ammonia synthesis equilibrium at high pressure, Larson and Dodge) would separate NIM more sharply in principle. No copy with numbers could be opened, so it is not proposed as evidence.

## Verdict

The F01 identity and the rate results stand. Fix findings 1, 2, 3, 4 and 8 before the case closes. Weakest step: the experiment, whose claimed separation is not a reported comparison. Run outcome CONDITIONAL is appropriate.

## Second round

2026-12-24. Read after the corrections: case page FR42, paper P152 (source and rendered pages), F01–F05, RUN-001, sources. Thesis §1.6.5 was opened as text. Checks 12 and 13 were added to [review_independent.py](review_independent.py). The first round above is unchanged.

### The two partial rejections

- **Error bars (finding 2).** The author is right. §1.6.5 states 95 % confidence intervals for a fit of the distribution for each dimple size. My first-round sentence that no statement was found is withdrawn. One detail should be added: §1.6.5 says those estimates take "the data for low joint occupancy". §1.6.3 reports the global fit to all occupancies, 56 ± 4 nM at 250 nm. Table 1.9 does not say which fit it lists (R2-5).
- **Two-sentence answer (finding 10).** The worker brief says "a two-sentence answer first". The page has two short paragraphs. The author cites a later instruction from the coordinator, which is not in the files. This is the coordinator's decision; no scientific content depends on it.

### The other points asked

- **Limit conditions.** Sufficient. With no species on both sides, the compositions form the whole line Vc₀ + kν, and the bounds hold on it. "Both sides nonempty" is a condition of this proof (it bounds x), not of the law. The countermodel A+B ⇌ 2A with no A is correct. It also shows that "every species can be present" is a needed premise of result B, not only a proof condition (R2-1).
- **No current against k⁺/k⁻.** The split is correct. KER, TRS and CHR give balance in each channel for any stationary π. With the weight of F01 and mass-action propensities, π(N+ν)/π(N) gives k_r⁺/k_r⁻ = K_r for every channel, also with a catalyst (check 13). Mass action is used in that step (R2-3).
- **Complex balance.** Both statements are correct. The light network has no positive complex-balanced state, since its two stationary states have different ratios. The network with 2A → A+B and 2B → A+B has a = b and is not complex balanced; the reversible version also.
- **Experiment text.** The numbers, the footnotes and the comparison 0.500/0.382, 0.618/0.566 are correct. It now says that no reported test rejects the concentration form. So the experiment does not yet separate the two forms; it is consistent with one of them.

### First-round findings

| finding | state |
|---|---|
| 1 closure backwards | resolved on the case page's table and in the logic; "in either direction" is missing from the short answer (R2-2) |
| 2 63 ± 12 nM not bulk | resolved |
| 3 separation overstated | resolved, except R2-4 |
| 4 complex balance | resolved |
| 5 limit conditions | resolved in F01, paper and the domain line; not in the short answer or verdict tables (R2-1) |
| 6 MIX wording | resolved |
| 7 field condition | resolved |
| 8 lattice gas | resolved (still stated, not derived, and labelled so) |
| 9 result D split, channel labels | resolved; R2-3 is a remainder |
| 10 wording | resolved, apart from the two-sentence question above |

### Remaining items

- **R2-1 ERROR.** The short answer says a ratio of concentrations "also needs large numbers" and stops. That is false as written: A+B ⇌ 2A started with no A meets all the named premises, with large numbers, and c_A/c_B = 0 ≠ K (check 3). Name the premise "every species can be present" in the short answer, and add a NEEDED row for result B on the case page and in the paper's verdict table.
- **R2-2 GAP.** "Whenever the reaction's step can be taken from a composition that has weight, the result has weight too" can be read as forward only. Forward closure is not enough (check 12). Add "in either direction".
- **R2-3 GAP.** The short answer says the link k⁺/k⁻ = K needs the weight "as well" as reversal. For one channel reversal is not needed (the page's own table). Say "with several channels". The F03 heading of the final equations lists KER, TRS, CHR and CSB for k_r⁺/k_r⁻ = K_r; add the mass-action premises (ELM, IEH, MIX). Fixed temperature, now part of IEH, is not named in the short answer.
- **R2-4 GAP.** "The source reports no fit of the concentration form" (case page, paper) goes beyond the reading: thesis §§1.4–1.6 in part, and only the abstract of the article. Say "none was found in the pages read".
- **R2-5 WORDING.** Say that the per-size estimates with stated intervals in §1.6.5 use low joint occupancy. "One constant for all occupancies" is reported for 250 nm.
- **R2-6 WORDING.** The short answer uses "detailed balance", "complex balance" and "in our list" without explanation. A reader without the project cannot follow the last three sentences. Explain the two terms in a few words, or move those sentences to §2.
- **R2-7 WORDING.** The paper abstract and README name neither dilute counting nor closure; "classical" does not say either. The abstract also states the concentration law without "one reaction" and the presence condition.

### Verdict

No error remains in the derivations. No claim of novelty or confirmation was found. Fix R2-1 before the case closes; R2-2 to R2-4 are one-line changes. The experiment is the weakest part and is now described as such, apart from R2-4. CONDITIONAL stands.
