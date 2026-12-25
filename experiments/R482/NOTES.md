# R482: what fixing c would mean for STO

E-437. 2026-12-25. One worker, not reviewed. Not blind. [Plan](PLAN.md), [check](check.py) (ends `PASS R482`), [Polish summary for the owner](WARIANTY-PL.md). STO read only through `git show`/`grep` at `2fd8b9ec75b564a3c081f1747592bdf3994fca7c`. Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD). No new physics claim, no novelty claim. **Reviewed ([review](review.md)); corrections at the end.**

**The number.** c = d ln(Λ_QCD/M)/du. It is a premise about the content of the theory. STO does not fix it ([R465](../R465/NOTES.md)) and the choice is the owner's.

## Verdict

- **The plan's fail condition triggers.** V0 and V1 each conflict with STO statements that rest on tuning the universal coupling (N4's target, "allowed" in the O6 table). V1 also conflicts with the independence of v and Λ (bridges.md:52), "Lambda_QCD fixed" (quadratic_field.py:17) and the "Higgs-only = d_g = 0" case (L15, TC4).
- **One conflict is independent of c:** the O6 table's "allowed" for a decaying linear field (theory.md:183), under R468/R470's premises.
- V2 contradicts no sentence. V3 matches N4's wording (with −0.081 in place of −0.093) and is excluded for a linear field by solar free fall.

## Variants

| | c | In one sentence |
|---|---|---|
| V0 | 0 | The strong scale keeps its size against gravity; only the Higgs value moves. |
| V1 | 2/7 | Only the Higgs value is touched at high energy, and the strong scale is dragged along by the heavy quarks. |
| V2 | free | The theory does not say, and every row that depends on it says so. |
| V3 | about −0.081 | The two scales move in a ratio chosen so that the Earth does not source the field. |

V1 validity: 2/7 holds for physics below the charm mass with all of c, b, t integrated out, one loop, a fixed high-scale strong coupling, fixed Yukawa couplings and no other heavy coloured particle that takes its mass from v. Between the charm and bottom masses the response is about 0.21, above the top mass 0 ([R471](../R471/review.md) item 5). This affects early-universe history, not today's rows.

## Contradictions, quoted

| Where | Quote | V0 | V1 | V2 | V3 |
|---|---|---|---|---|---|
| docs/theory.md:183 | "universal coupling cancelled to about 2 × 10⁻⁸" (row begins "allowed for lifetimes") | yes: no free coupling to cancel | yes | yes, the only usable c is excluded by the Sun | yes (Sun) |
| docs/theory.md:159 (N10) | "That is the full price of a percent-level shift since recombination." | price cannot be paid | same | same | same |
| docs/theory.md:169 | "allowed only if it switches off by z ≈ 4 and its field has a universal coupling tuned to about 3 × 10⁻⁸ (N4)" | stays true as "only if"; the condition cannot be met | same | stays true | stays true, not sufficient |
| docs/bridges.md:36 | "d_g must cancel −0.093 (d_h − d_g) to 3.3 × 10⁻⁸" (this is c ≈ −0.093) | yes | yes | no | value should be −0.081 |
| docs/bridges.md:52 | "the model here treats v and Λ as independent" | no | yes | no | no if the tuning is a choice of couplings |
| proofs/quadratic_field.py:17 | "shifts by dv (Lambda_QCD fixed)" | no (read against M) | yes | premise to state | yes |
| docs/bridges.md:47 | "α, the Yukawa couplings, G_N Λ², ... held fixed" (helium) | no | premise of the row fails | row is c = 0 only | fails |
| docs/theory.md:128, proofs/trace_coupling.py:29 | "A consistent Higgs-only coupling gives d·Q_E"; "Higgs-only coupling d_g = 0" | no | yes: a coupling to the Higgs value alone has d_g = (2/9) d_h | no | no |
| docs/theory.md:150 (N1), tension only | "At fixed high-energy couplings α would itself move" | the same premise applied to the strong coupling gives c = 2/7, not 0 | consistent | no | no |

No contradiction found with F3 (theory.md:143), G3 (theory.md:87) or theory.md:30: two ratios may move together and remain two ratios.

## Rows

β = du/d(φ/M). Earth charge c + 0.081, so β_max = √(N2 / 2|c + 0.081|). "lo/up" are the edges of N12's mass window. Percentages are the share of mass values (phases) passing free fall.

| Row | V0 | V1 | V2 | V3 |
|---|---|---|---|---|
| N2 (rate 2.5×10⁻¹² per unit potential) | unchanged; β ≤ 3.93×10⁻⁶ | unchanged; β ≤ 1.85×10⁻⁶ | unchanged; β needs c | unchanged as a number; no Earth limit on β |
| N3 | unchanged | unchanged | unchanged | unchanged |
| N5 (clocks, quasars, Oklo, CMB) | unchanged (ratios). The CMB row's "m_e alone" neglects the proton, as STO says | same ratios; with gravity the proton also moves by (c + 0.048) du | same | same |
| N4 (β = 0.02) | excluded by Earth free fall: 5×10³ above β_max (η: 2.6×10⁷) | excluded: 1.1×10⁴ (η: 1.2×10⁸) | open only near c = −0.081 | excluded by the Sun: 400 to 670 times β limit 5×10⁻⁵ (3×10⁻⁵ joint); 1.3×10⁵ in η (R468) |
| N9 | drift arithmetic unchanged; 1 % needs an excursion ≥ 2.5×10³ M | ≥ 5.4×10³ M | needs c | excursion ≥ 200 M; R475 review: a decaying field is not excluded up to about 2×10⁻⁵ |
| N10 (floor d > 0.026) | floor 6.6×10³ above β_max | 1.4×10⁴ above | excluded for every c | floor about 520 times the solar limit |
| Drift ceiling, linear (free fall + expansion), per year | 4.87×10⁻¹⁶ √(Ω(1+w)); clocks add only if 1+w₀ > 0.065 | 2.29×10⁻¹⁶ √(Ω(1+w)); only if 1+w₀ > 0.30 | formula with c | about 6.2×10⁻¹⁵ √(Ω(1+w)) from the Sun (this note), 50 times N5 at w₀ = 0; does not bind |
| Induced mass² (C > 0, baryons) | 3CH₀²·0.048 Ω_b/a³; μ = 0.006 at C = 0.25 | q_b = 0.334; μ = 0.039 | q_b = c + 0.048 | q_b = −0.033; small and negative |
| N12 envelope today / free, C = 0.25; C = 1 | 0.98 to 0.99; 0.93 to 0.96 | 0.88 to 0.93; 0.58 to 0.73 | between, or other | within a few per cent of 1 (estimate from the size of μ, not integrated) |
| N12 lo, up (eV), C = 0.25 | 7.4×10⁻³⁰, 5.0 to 5.07×10⁻²⁹ | 6.5×10⁻³⁰, 4.5 to 5.04×10⁻²⁹ | state c | about the free window 7.55×10⁻³⁰ to 5.08×10⁻²⁹ (not integrated) |
| N12 free fall, C = 0.25: passing lo / 2×10⁻²⁹ / up | 21 / 63 / 100 %; drift ≤ 0.61 of N5 | 10 / 27 / 84 %; drift ≤ 0.28 of N5 | state c | all phases pass: peak β = 1.22×10⁻⁵ at lo, below 3×10⁻⁵ (this note); clocks again set the lower edge |
| Nucleosynthesis (N12) | shift 1.11 to 1.32 times the later value; for 1 % at recombination STO's 1.2σ becomes 1.4 to 1.7σ (lo), about 2.0 to 2.4σ (up; R475 review's own conversion) | factor 1.15 to 1.44 (1.23 to 1.54 over recombination at lo); STO's window holds Λ fixed and does not transfer | cannot be stated | close to V0 in the kick from electrons (q_e = 1 + c = 0.92); not computed |
| Helium row (bridges.md:47) | stands as imported | must be redone | c = 0 only | must be redone |

Sources: β_max, ceilings R448 (after review); N4, N10 R468, R470, R475; N12 envelope and edges R463; free-fall fractions R463 table (d) (matter mass included; the free-field window averages of R454 are 65 % / 80 % for c = 0 and 30 % / 39 % for c = 2/7, uniform in log m / in m); nucleosynthesis R469, R471. Recomputed here: N4 and N10 ratios per c, excursions, the V3 ceiling and N12 solar comparison (they scale R468's limit, not reviewed), the L15 number below.

**STO's N12 estimate.** STO says the equivalence-principle bound is "3 to 6 times above N2's bound". The amplitude in R454 gives, in η, 9.7 (lo) to 0.25 (up) times for c = 0 and 44 to 1.14 for c = 2/7; the time average is half. No contradiction is claimed for an estimate with a stated factor of uncertainty.

**L15 under V1.** d_g = (2/9) d_h gives α_E = 0.285 d_h and d_q α_E = 0.222 d_h² instead of 0.081 d_h². In STO's convention M_* > 4.1×10⁵ M_Pl instead of 2.5×10⁵ (this note, not reviewed).

## Dark matter: what must be assumed

STO is silent. The quantity needed is q_dm = d ln(m_dm/M)/du.

| | Simplest assumption | Alternative and its cost |
|---|---|---|
| V0 | q_dm = 0: dark mass independent of v | mass made by v gives q_dm ≠ 0; not computed for q_dm = 1 |
| V1 | q_dm = 0, to be stated: the dark mass follows neither v nor the strong scale | q_dm = c (it follows Λ, R463): N12 envelope 0.46 to 0.64 at C = 0.25, lo 2.7×10⁻³⁰ eV, free fall 14 / 35 / 100 %, drift ≤ 0.20 of N5; at C = 1 clocks give no lower edge |
| V2 | state q_dm next to c | |
| V3 | q_dm = 0 | not computed |

## What STO would have to change

All variants: add one sentence with c (R475 note 4: "A field that changes u = ln(v/Λ_QCD) may also move Λ_QCD against the reduced Planck mass, d ln(Λ_QCD/M_Pl) = c du..."), one for dark matter, one at N12 ("The field is treated as free ..."), and notes at N10 and the O6 table row (theory.md:183). R475's prepared notes are not in STO at this commit.

- **V0:** theory.md:153, bridges.md:36, theory.md:159 and :169, :183: the tuning is not available when c = 0; write "excluded by free fall". quadratic_field.py:17: add "against M_Pl". bridges.md:52: say the high-scale strong coupling is taken to move so that Λ stays fixed.
- **V1:** all of V0's linear-field sentences; bridges.md:52 (v and Λ no longer independent); quadratic_field.py:17; bridges.md:47 (row does not apply); theory.md:128 and trace_coupling.py TC4 (Higgs-only is d_g = (2/9) d_h, M_* about 4.1×10⁵); N12's percentages and edges; BBN window to be redone.
- **V2:** no physics sentence is false for it; every row in the table above that needs c says "for c = ...". bridges.md:36 and theory.md:183 still need the solar note.
- **V3:** bridges.md:36: −0.093 becomes −Q_E ≈ −0.081; N4, N10, :183 need the solar note; the tuning depends on the Earth's composition and no mechanism for it is given.

## Why V3 does not rescue the linear field

Tuning c = −0.081 removes the Earth's charge only. The Sun is hydrogen and helium, so its charge stays (0.053 − 0.081)β = −0.028β. At N4's β = 0.02, free fall toward the Sun is exceeded by about 10⁵ in η ([R468](../R468/NOTES.md), [R470](../R470/review.md)). Premises: linear coupling, α and Yukawa couplings fixed, range well above the Earth-Sun distance, no screening. An unspecified hidden sector, decay products included, is not covered.

## What would test c

| Test | What it can tell | Reach |
|---|---|---|
| A detected equivalence-principle violation with two sources | Sun/Earth source charge (c + f_Sun)/(c + f_E): 0.66 (V0), 0.92 (V1), Earth zero (V3) | needs a detection; rough compositions |
| A detected clock drift x with w₀ | the linear ceiling needs 1+w₀ > (x/4.07×10⁻¹⁶)² (V0) or (x/1.91×10⁻¹⁶)² (V1) at Ω = 0.7; for x = 10⁻¹⁶: 0.06 or 0.27 | tests c together with all ceiling premises |
| Ġ/G (lunar laser ranging) | (c + 0.048) du/dt: at most 5×10⁻¹⁸ (V0), 3.5×10⁻¹⁷ (V1) per year | STO's limit is ±4.8×10⁻¹⁵ (theory.md:59): 100 to 1000 times too weak |
| Nucleosynthesis with time-dependent v | depends on c through Λ, G and thresholds | calculation not done |

No present measurement fixes c.

## Is there a physical argument for one variant?

Kept separate from the table. It is an argument, not a result.

**If** (1) the field touches the Standard Model only through the Higgs value v, (2) the Planck mass, α and the strong coupling at high energy do not depend on the field, (3) the Yukawa couplings are fixed, so c, b, t masses follow v, and (4) no other heavy coloured particle takes its mass from v, **then** one-loop matching at the heavy-quark thresholds gives d ln Λ = (2/9) d ln v, hence c = 2/7. Nothing extra is needed. c = 0 under the same setting needs a second coupling, to gluons, of d_g = −(2/9) d ln v, with no stated reason for that value. STO already uses premise (2) for α in N1.

**Weaknesses.** Premise (1) is not STO's: which coupling is meant is left open (theory.md:128). With a gluon coupling of any size, any c is possible, and then no value is preferred. A field that multiplies all scales, or a UV completion that fixes Λ, would change the answer. The same Higgs-only coupling gives the field a large vacuum-energy mass that must be cancelled ([R471](../R471/review.md)), so "automatic" refers to c only. Higher loops were not computed. The argument favours V1, which is the variant with the tighter free-fall limits and more STO sentences to change.

## Not checked

No paper opened, no web. No integration was rerun; N12 numbers are R463's. V3's N12 entries are estimates. Dark matter whose mass follows v was not computed. Binding and strange-quark terms in the charges as in R448 and R468. Not reviewed.

## After review (coordinator, 2026-12-25)

The [review](review.md) reproduced the arithmetic ([check](review_check.py)). The Polish text was rewritten after it. Corrections to this note:

1. **L15.** V1 conflicts with STO's "Higgs-only coupling d_g = 0" only if "Higgs-only" means a coupling to the Higgs value at high energy; then d_g = (2/9) d_h and M_* is about 4.2 × 10⁵ M_Pl (not 4.1). STO writes d_g = 0 in Damour and Donoghue's low-energy couplings. That is a consistent definition and corresponds to V0. STO should say which it means.
2. "V2 contradicts no sentence" should read: no sentence apart from `docs/theory.md:183`, which every variant contradicts.
3. "50 times N5 at w₀ = 0" means at Ω = 0.7 and 1 + w₀ = 1.
4. The argument for V1 also needs: no unknown heavy coloured particle takes its mass from v.
