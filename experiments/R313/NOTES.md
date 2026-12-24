# R313 notes: measured comparison for gravitation, stars and the universe

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). Known physics. No novelty claim. No new measurement and no refit.

**A passed test of an imported law is no support for STO.** Verdicts: **test** (the number could have contradicted a statement of STO), **imported law only**, **no match**. "No match" means no number for the card's own observable was opened here. It does not mean none exists.

## F01 · Inverse square, bending, delay (D2-01, D2-03)

- D2-01. Lee et al. 2020: Newtonian gravity fits from 52 µm to 3.0 mm; a Yukawa term of gravitational strength must have range below 38.6 µm (95 %). This tests the exponent 2. The card says STO gives no premise for it. Imported law only. The response of G m1 m2 is not tested.
- D2-03. Cassini: γ − 1 = (2.1 ± 2.3)·10⁻⁵ (Will 2014, passage read). STO E8 takes over γ = 1 − 2f (it calls this known physics) and E8b reads off f ≤ 1.25·10⁻⁵ at 2σ. f is free, so no value near 1 contradicts STO. A significant γ > 1 would need f < 0, against the reading of f as a "share"; E8 does not state f ≥ 0, so this is not counted. Imported law only.

## F02 · Orbits (D2-04)

**No match.** The card's observables are the drifts of radius, period and (ticks)²/(rods)³. A published Ġ/G is a parameter fitted with masses and clocks held constant, which is not one of them when v/Λ drifts.

Context only: LLR gives Ġ/G = (−5.0 ± 9.6)·10⁻¹⁵ per year (Biskupek, Müller and Torre 2021); pulsar J1713+0747 gives (−0.1 ± 0.9)·10⁻¹² (Zhu et al. 2019). R310 (reviewed and corrected) puts its ceilings on the apparent drift far below the LLR value at |central| + 2σ (2.4·10⁻¹⁴): at least about 85 times. STO has no premise about orbits.

## F03 · Stars and holes (D7-01 to D7-05)

- D7-01. **No match.** The card's observable is the limit, M_⋆ or N_⋆. Context only: white dwarf ZTF J1901+1458 has 1.327 to 1.365 solar masses (Caiazzo et al. 2021). One heavy star does not measure the limit, and its mass comes from a mass-radius model of the same theory.
- D7-02, D7-04. No source was opened. No match. (Mass-luminosity data surely exist; they were not read.)
- D7-03. No source was opened for any measurement of Hawking emission. No match.
- D7-05. **No match.** The card predicts no number (C_n and F unknown), so there is nothing to compare. Context only: PSR J0740+6620 has 2.08 ± 0.07 solar masses (68.3 %, Fonseca et al. 2021); PSR J0952−0607 has 2.35 ± 0.17, and a population model gives M_max > 2.19 (1σ), > 2.09 (3σ) (Romani et al. 2022). That is a model-based lower bound on the card's M_max. (The review kept this as "imported law only"; the coordinator decided the stricter "no match".)

## F04 · Expansion, recombination, closure (D8-01, D8-03, D8-05)

- D8-01. **No match.** N_ν is not in the formula, objective or rows; the card holds the species content fixed. Context only: LBT Paper V gives N_ν = 2.925 ± 0.082 from helium, deuterium, BBN theory and the CMB.
- D8-03. The card's observable is T_rec/B. No measurement of it was opened. Planck measures 100θ* = 1.0411 ± 0.0003. Its z* = 1089.92 ± 0.25 is an output of a model that assumes standard recombination, so it cannot test Saha. No match.
- D8-05. **No match.** The card's u = |Λ|a_max²/(3k) is not measured, and Ω_K is not in its formula, objective or rows. Separately from this card: Planck Ω_K = 0.0007 ± 0.0019 does not decide H5/H6 with the global choice.

## F05 · Helium (D8-04)

**Source.** Dent, Stern and Wetterich 2007 (arXiv:0705.0696), Tables 1, 4, 5. Units: Λ constant. Tables are linear responses from a BBN code.

**Premises.** α, Yukawas, M (so G_N Λ²), baryon-to-photon ratio η and species fixed. Only v/Λ moves. Then G_F ∝ v⁻², and m_e, m_d − m_u and m̂ = (m_u + m_d)/2 are all ∝ v. So the response is the sum of four columns of Table 5.

**Derivation** (d ln Y_p per d ln(v/Λ)).

1. G_F through the neutron lifetime (Table 4: τ_n ∝ v⁴ at fixed m_e and quark masses): 4 × 0.73 = +2.92.
2. m_e: phase space in τ_n and in the weak rates: 1.52 × 0.73 − 0.71 = +0.40.
3. m_d − m_u: Q and τ_n: 1.59 × 1.55 − 10.4 × 0.73 = −5.13 (table: −5.1).
4. m̂: almost all is deuteron binding. Let k_d = d ln(B_D/Λ)/d ln(m̂/Λ), a **named unknown**. Its term is 0.68 k_d. (The table row −2.7 is k_d = −4, from r = −8 and B_D ∝ m_π^r; the nucleon-mass term is −0.003.) The A = 3 and 4 binding columns are zero for ⁴He.

With the table's rounded entries: **S = 2.9 + 0.40 − 5.1 + 0.68 k_d = −1.8 + 0.68 k_d.** The paper takes −10 ≤ r ≤ −6, so k_d from −5 to −3 and S from −5.2 to −3.84. S = −4.52 at k_d = −4. The sign would flip only for k_d > 2.65. A larger v gives less helium, as in card D8-04 and R310.

**Measurement.** Y_p = 0.2458 ± 0.0013 (Aver et al. 2026, LBT IV). Standard BBN with the Planck baryon density: 0.2467 ± 0.0002 (same abstract; Paper V eq. 19).

**Result.** Δln Y_p = ln(0.2458/0.2467) = −0.0037 ± 0.0054. So Δln(v/Λ) at BBN against today = Δln Y_p / S:

| k_d | S | Δln(v/Λ) | \|central\| + 2σ |
|---|---|---|---|
| −3 | −3.84 | (0.95 ± 1.39)·10⁻³ | 3.7·10⁻³ |
| −4 | −4.52 | (0.81 ± 1.18)·10⁻³ | 3.2·10⁻³ |
| −5 | −5.20 | (0.70 ± 1.03)·10⁻³ | 2.8·10⁻³ |

**Bound: |Δln(v/Λ)| < 4·10⁻³ (about 2σ), for k_d from −5 to −3 (2007 input, not rechecked; no bound if k_d is near +2.65). It covers u, d and lepton masses and G_F only; the strange quark is left out.**

**What it rests on, and what could break it.**
- The k_d range is the paper's adopted input from low-energy effective theory. It was not checked against newer nuclear calculations. Outside it the bound changes; near k_d = 2.65 there is none.
- The strange quark also follows v. Its effect on nuclear forces is not in the matrix (the paper says so). This can matter as much as the u, d term and is not bounded here.
- The matrix entries carry no errors. It is a 2007 code with older rates, used only for the derivative. The quark share u = 1.66 (BMW 2015 as recorded in R303 and R310) in place of 1.59 would move S by about −0.23 (computed from the τ_n and Q entries).
- Linear response; α fixed; η taken as unchanged.

**Deuterium cross-check, weaker.** The same sum with the paper's choice f_T = f_3He = 1 gives S_D = 1.6 + 0.46 − 2.9 + 17 = 16.16. D/H = (2.513 ± 0.028)·10⁻⁵ against (2.506 ± 0.083)·10⁻⁵ (Paper V) gives |Δln(v/Λ)| < 4.5·10⁻³. It depends on two more unknown binding responses and strongly on η. It is not combined with helium.

**Meaning for STO.** The bound uses the imported matrix, not the card's rows. The card's freeze-out-only response is several times smaller, because it leaves out decay, the finite-temperature rate and the deuteron. STO states no value of v/Λ at BBN and has no weak rate or nuclear physics (card: silent). N5 and N7 cover later epochs. So no statement of STO could be contradicted: **imported law only**. The bound is a limit on the premise "v/Λ differed then", about five times below N5's recombination number (1.9·10⁻²), but conditional on nuclear inputs. Not a support for STO. Prior bounds of this kind exist: Yoo and Scherrer 2002 (as recorded in R309) found about −0.7·10⁻² to 2·10⁻²; Dent et al. give −2.3 % to +1.2 % for ⟨φ⟩ with G_F only.

## Final table

| Card | Observable | Measured number | Level | Source (depth) | Verdict |
|---|---|---|---|---|---|
| D2-01 | F r² against r (exponent) | Yukawa of gravitational strength: range < 38.6 µm, 95 % | laboratory | Lee et al. 2020 (abstract, conclusion) | imported law only |
| D2-03 | θ, delay (γ) | γ − 1 = (2.1 ± 2.3)·10⁻⁵ | Solar System | Will 2014 (passage) | imported law only |
| D2-04 | drift of radius, period | context: Ġ/G = (−5.0 ± 9.6)·10⁻¹⁵ per year | Solar System | Biskupek et al. 2021 (abstract, table lines) | no match |
| D7-01 | limit M_⋆, N_⋆ | context: one white dwarf, 1.327 to 1.365 solar masses | one white dwarf | Caiazzo et al. 2021 (opening, mass lines) | no match |
| D7-02 | L, lifetime | none opened | none | none | no match |
| D7-03 | Hawking T, lifetime | none opened | none | none | no match |
| D7-04 | Eddington L, time | none opened | none | none | no match |
| D7-05 | M_max (no number predicted) | context: M_max > 2.19 (1σ), 2.09 (3σ) solar masses | neutron stars | Romani et al. 2022 (abstract) | no match |
| D8-01 | H/m_e, density parameter | context: N_ν = 2.925 ± 0.082 | BBN + CMB fit | Yeh et al. 2026, LBT V (abstract, parts) | no match |
| D8-03 | T_rec/B | none for this observable | CMB fit | Planck 2018 VI (abstract, tables) | no match |
| D8-04 | Y_p | 0.2458 ± 0.0013 | BBN | Aver et al. 2026, LBT IV (abstract) | imported law only |
| D8-05 | u = Λ a_max²/(3k), size | none for this observable | none | none | no match |
