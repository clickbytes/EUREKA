# R322 review

2026-12-24. Separate worker, one pass, internal (not peer review). Premises were listed from PLAN, D4 and R318 before NOTES and check.py were read. `check.py` replayed: PASS. FR18, FR19, FR20 were read in part.

## Verdicts

| target | verdict |
|---|---|
| F01 D4-02 | derivation correct; "real work" must say that IND is equivalent to the result (fix 1) |
| F01 D4-01 | correct as listed |
| F02 D4-03 | constant correct; the FR20 route is misquoted (fix 2) |
| F03 D4-04 | identity and signs correct; Q_h > 0 and some premises missing (fix 3) |
| F04 D4-05 | formula and constant correct (matches the card's ħ form); REST missing (fix 4) |
| F05 | the three refusals use a stricter rule than the two proposals (fixes 5, 6) |

## Checks that passed

- Gas law: the integration by parts, p = n<p·v>/3 and the |p|^a control are right.
- Radiation: 6ζ(4) = π⁴/15, coefficient π²/15; controls 7/8 and 1/2 are right (the 1/2 is not in check.py).
- Carnot: with unitary motion and a product start, ΔS_S + ΔS_h + ΔS_c = I and ΔS_i = −β_i Q_i − D_i. This gives the stated identity. The product of two baths at different T is a legitimate extra premise. The correlated control has a positive state, conserves energy and works.
- Entropy: Z₁ = V/λ³, S/(Nk) = ln(1/(nλ³)) + 5/2.
- A single mode nħω with a continuum partner is covered. From g₁₂((n+1)ħω+E) = g_m(n+1)+g_p(E) = g_m(n)+g_p(E+ħω), with E and E+ħω in the partner's interval, the step g_m(n+1)−g_m(n) depends neither on n nor on E. So the mode is exponential. R318 F03 states the sufficient case "partner already exponential"; that case also fixes one common β for all modes and is the one to quote.

## Fixes

**1. F01, D4-02.** The premise holds the result. Conversely to R318's claim, exponential weights with one β are a product and depend only on E₁+E₂. So for coupled continuous systems IND and the Boltzmann weight are equivalent. FR18 lists the matching bath premise as "equivalent to the result". Replace "IND does the **real work**: without it any positive F(E) passes (R318)." by:

> IND carries the result: without it any positive F(E) passes (R318), and with it the exponential follows in one step. The converse is immediate, so IND is the Boltzmann weight restated as a rule for composing systems, not a weaker ground for it. Its gain is that it names no temperature and no exponential, and serves more than one card.

In "What IND already contains" replace "It replaces FR18's large bath with a smooth state count." by "It replaces FR18's large bath by an exact product state."

**2. F02.** FR20 uses adiabatic invariance for Wien's form, not for T^(D+1). Replace the sentence "FR20 gets T^(D+1) from adiabatic invariance and the second law, if u is finite." by:

> FR20 gets T^(D+1) from pressure u/D, u depending on T only (universality, which has its own premises) and the second law (an entropy V s(T), a thermodynamic T), if u is finite. These are other imports, not fewer.

**3. F03.** In step 3 replace "W/Q_h ≤ 1 − T_c/T_h." by "for Q_h > 0, W/Q_h ≤ 1 − T_c/T_h." Replace the premise line by:

> Premises: UNI, IST, CYC, STA, and each bath canonical at the start (IND with NOR, or passivity, FR49); TMP and REST to name the temperatures. FR19 calls IST "IND"; it is not the IND of this run.

**4. F04 and price table.** Add REST (and STA through CEL) to the D4-05 premises. In the price table, D4-04 premises: "UNI, IST, CYC, STA, bath states, TMP, REST".

**5. Proposals D4-02 and D4-01.** Replace by:

> **D4-02.** Add IND as a premise, marked as imported; it is equivalent to the weight it yields. Then you may state: for systems with given states, normalisable, in the rest frame of the matter and with a named clock, P_i/P_j = (g_i/g_j) e^(−(E_i−E_j)/kT), kT defined as 1/β. Discrete levels also need a partner already exponential over more than the level spacing (or, for equal ladders, a second ladder). STO gives neither the levels nor their count.

> **D4-01.** Conditional extension: with IND and, as a second imported premise, free classical non-interacting particles in a container, counted by d³x d³p, p = nkT in the gas's rest frame. STO's own part stays T1 and P2: what the trace of this gas counts.

**6. Refusals.** "Adding them would import the result" is not fair as it stands. The ladder, the mode count and h³ with N! are more primitive than the two laws, while IND, which is accepted for D4-02, is equivalent to its law. D4-01 also accepts an imported count. And STO's p = u/3 gives D4-03 an STO part, as T1 and P2 do for D4-01. Replace the three texts by:

> **D4-03.** Partial, conditional. STO gives p = u/3 and no ticks. With the imported second law and a universal u(T), finite, u ∝ T⁴. The constant is not proposed: it needs the field's energy ladder, mode count and no photon number, which is quantum theory that STO does not have.

> **D4-04.** Not proposed. The bound follows from imported premises only (unitary motion, independent start, cycle, canonical baths). It is a ratio of energies and no STO statement enters. Cite it as outside physics.

> **D4-05.** Not proposed. The formula follows if the count of states (h³, N!) is also imported. IND does not supply it and no STO statement enters.

If D4-03 is changed, change RUN-001 F05 to "partial for D4-03, not proposed for D4-04, D4-05".

## Weakest step

That D4-02 counts as derived. Its premise is equivalent to its conclusion for coupled systems, and nothing shows that a system reaches a state satisfying it. The honest statement is that independence is a choice of composition rule that names the weight once, for use in D4-01 and D4-02.

## Not checked

The mode count, the wall-pressure formula, the general relative-entropy identity beyond the algebra above, and the Cauchy step.
