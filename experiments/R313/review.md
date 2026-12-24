# R313 review

2026-12-24. Independent review. The helium response below was derived from the text of Dent, Stern and Wetterich (arXiv:0705.0696) before NOTES.md, sources.md and check.py were opened. `check.py` passes (PASS R313).

## Own helium derivation

d ln Y_p per d ln(v/Λ), with Λ, α, Yukawas, M and η fixed. Then m_e, m_d − m_u and m̂ are all ∝ v.

- Table 1 (⁴He): τ_n 0.73, m_e −0.71, Q 1.55, m_N −0.07, B_D 0.68, B_T, B_3He, B_4He 0.
- Table 4: ln τ_n = 4 ln⟨φ⟩ + 1.52 ln m_e − 10.4 ln δq; Q: 1.59 δq; m_N: 0.048 m̂; B_D: −4 m̂.
- Terms: G_F +2.92; m_e +0.40; δq −5.13; m̂ −2.72 (B_D) and −0.003 (m_N).
- **Sum −4.53** at r = −8. Table 5 gives 2.9 + 0.40 − 5.1 − 2.7 = −4.5.
- r is defined per **pion** mass: Δln B_D = r Δln m_π = (r/2) Δln m̂, with −10 ≤ r ≤ −6. So per quark mass it is −5 to −3, and S = −5.21 to −3.85.
- Y_p: measured 0.2458 ± 0.0013 (2601.22238, abstract); predicted 0.2467 ± 0.0002 (same abstract; 2601.22239 eq. 19). Δln Y_p = −0.0037 ± 0.0054.
- Δln(v/Λ) = +0.0008 ± 0.0012 at r = −8. At 2σ over the r range: **−0.2 % to +0.4 %**, so |Δln(v/Λ)| < 4·10⁻³.

This agrees with NOTES.md in every number.

## Checks asked for

| Question | Finding |
|---|---|
| G_F separate from τ_n? | **OK.** It is not a nuclear parameter. It enters only through τ_n (sec. 3.1, Δln τ_n = −2 Δln G_F; Table 4 gives 4 per ⟨φ⟩). |
| m_e and lifetime double counted? | **OK.** Table 1 varies m_e and Q at fixed τ_n; Table 4 then moves τ_n. Cross-check: −10.4/1.59 + 1.52 = −5.0, the m⁻⁵ scaling of τ_n. |
| m_d − m_u only through Q? | **OK.** Table 4: only Q and τ_n (the latter through Q). |
| Baryon density and nucleon mass | **OK.** η is held. If Ω_b h² were held instead, Δln η = −0.048 Δln v; times 0.04 this is −0.002. |
| Average nucleon mass (fp) | **OK.** −0.07 × 0.048 = −0.003. |
| Deuteron range | **OK.** Per pion mass, as above. NOTES converts correctly. |

## Findings

1. **GAP (D8-04).** The bound does not use the card's own response rows. The card's freeze-out row, −(1−Y/2) x (q−4/3), is near −0.5 for x ≈ 1.6 and q ≈ 1.66 (x and Y from memory). The matrix gives −4.5. Fix: add under "Meaning for STO": "The bound uses the imported matrix, not the card's rows. The card's freeze-out-only response is several times smaller, because it leaves out decay, the finite-temperature rate and the deuteron."
2. **GAP (helium, k_d).** The paper calls r a low-energy effective-theory result. The bound is lost near k_d = +2.65. Fix: in the bound line write "for k_d from −5 to −3 (2007 input, not rechecked; no bound if k_d is near +2.65)".
3. **WORDING (helium).** "over the paper's range of k_d, under these premises" should also say "u, d and lepton masses and G_F only; strange quark left out".
4. **WORDING (BMW).** u = 1.66 is quoted without a source here. Fix: "(BMW 2015 as recorded in R303 and R310)".
5. **ERROR (D8-05 verdict).** Ω_K is not in the card's formula, objective or rows. The card has u = |Λ|a_max²/(3k), with response 0, and NOTES says u is not measured. It is also not a test of H3 (an existence statement for closed space) or of H8 (H8 takes Ω_K as **input** to get its bound). The statement it bears on is H5/H6 with the global choice (theory.md: "a measured Ω_K ≥ 0 ... ends it"). The central value 0.0007 is positive and within error of closed, so it decides nothing. The fit also assumes a constant Λ, which the global version does not allow at turnaround. Fix: verdict "no match" for the card. Keep one sentence: "Separately from this card: Planck Ω_K = 0.0007 ± 0.0019 does not decide H5/H6 with the global choice."
6. **ERROR (D2-04 verdict).** The card's observables are the drifts of radius, period and (ticks)²/(rods)³. A published Ġ/G is a model parameter fitted with masses and clocks held constant. It is not one of them when v/Λ drifts, as NOTES itself says. Fix: verdict "no match"; keep the LLR number as context.
7. **ERROR (D7-01 verdict).** The card's observable is the limit, M_⋆ or N_⋆. One heavy white dwarf does not measure it, and its mass comes from a mass-radius model of the same theory. Fix: verdict "no match"; keep the number as context.
8. **ERROR (D8-01 verdict).** N_ν is not in the formula, objective or rows. The card holds the species content fixed. Fix: verdict "no match"; keep the number as context.
9. **WORDING (D7-05).** Say: "The card predicts no number (C_n and F unknown), so there is nothing to compare. The limit is a population-model lower bound on the card's M_max."
10. **GAP (check.py).** It checks that a number is present, not that it is the card's observable. After fixes 5 to 8, update the final table and RUN-001.md.

Depth of this review: Cassini passage (Will 2014), Lee 2020 abstract, the Y_p and D/H lines, Ω_K eq. 47b, and the matching number lines for the white dwarf, the two pulsars and LLR were seen. The pulsar-timing Ġ/G (Zhu 2019) was not opened. The R310 ceiling 3.3·10⁻¹⁷ was only matched to the R310 note.

## Verdict for pass 3

| Card | Decision | Label |
|---|---|---|
| D2-01 | accept | imported law only (exponent) |
| D2-03 | accept | imported law only (γ; bounds f) |
| D2-04 | reject | context only |
| D7-01 | reject | context only |
| D7-02, D7-03, D7-04 | reject | no match |
| D7-05 | accept after fix 9 | imported law only, lower bound |
| D8-01 | reject | context only |
| D8-03 | reject | no match |
| D8-04 | accept after fixes 1 to 3 | imported law only, conditional bound |
| D8-05 | reject | note on H5/H6 outside the card |

Accepted: **D2-01, D2-03, D7-05, D8-04.** No card has a "test".

## Follow-up: STO N12

Question: does the helium bound disfavour the +1 % shift at recombination that N12 keeps? Read: theory.md N5, N12; `proofs/quadratic_field.py` (docstring); discharge-literature.md L17, L18; arXiv:2102.11257 (sec. 1, 2); arXiv:2111.01347 (BBN passages); arXiv:2609.18168 (abstract, window passage). SIRA M180 itself was not available.

**1. Is the field frozen at BBN?** Yes against its own mass: at T ≈ 1 MeV, H ≈ 5·10⁻¹⁶ eV against m ≈ 10⁻²⁹ eV. The coupling to matter adds m_eff²/H² = 3C (ρ − 3p)/ρ. In the plasma this comes mainly from e±: at most a few per cent to 0.1 at one time. Integrated through e± annihilation (estimate with g* = 10.75 or 3.36, overdamped motion, radiation era) it gives Δln φ ≈ −(0.3 to 1)C. For C = 0.25 to 1 that is not negligible. The sign for C > 0 moves φ towards zero. So δv at neutron freeze-out was **at least** the value at recombination, plausibly some tens of per cent larger. This strengthens the disfavour. It is an estimate; the field equation with the plasma term was not solved. N12's "frozen" (same shift at BBN and recombination) is then approximate. C < 0 was not examined.

**2. Size.** Predicted Δln Y_p for 1 %, against measured minus predicted −0.0037 ± 0.0054 (N_ν = 3, η and α fixed, measurement errors only):

| k_d | S | +1 % | distance | −1 % distance |
|---|---|---|---|---|
| −3 | −3.85 | −0.038 | 6.4σ | 7.8σ |
| −4 | −4.53 | −0.045 | 7.7σ | 9.1σ |
| −5 | −5.21 | −0.052 | 8.9σ | 10.4σ |

The sign: a higher v gives less helium. The measurement is slightly below the standard prediction, far less than +1 % requires. These σ do not include errors of the response matrix, the strange quark or k_d outside the range, so they are not a significance.

**3. Λ fixed or Λ ∝ v^(2/9)** (heavy-quark threshold relation, standard result, source not opened). N12 and N1 hold Λ_QCD fixed. If instead v moves by 1 % and Λ follows, ln(v/Λ) moves by 0.78 % and Λ/M by 0.22 %. The latter adds 0.36 × 2 × 0.0022 = +0.0016. Distances become 4.5σ, 5.5σ, 6.5σ for k_d = −3, −4, −5. Weaker, same conclusion.

**4. Why M180 has 1.2σ and 3.3σ.** The two numbers are reproduced by the Feng et al. values recorded in L17: window −0.48 to +0.86 %, so (1 − 0.19)/0.67 = 1.2; and +0.10 ± 0.27 %, so (1 − 0.10)/0.27 = 3.3. That this is how M180 computed them is an inference. Feng et al. use Y_p = 0.2449 ± 0.0040 (three times the 2026 error), D/H as well, a free baryon density and their own nuclear model. L17 records that the confidence level of the window is not stated. The main difference is probably the older helium number. Their nuclear treatment may also differ; this was not traced.

**5. What k_d would rescue +1 %** (Λ fixed): within 2σ needs k_d from about +0.5 to +3.7; within 3σ from −0.3 to +4.5. This is the opposite sign, or near zero, against the −5 to −3 used. With Λ following v the 2σ lower edge is about −0.4.

**6. Prior work.**
- Fung et al. 2021 treat BBN. Their Table 2 gives for Y_p: m_W 2.9, m_e 0.40, m_d − m_u −5.9, m̂ −1.0; eq. 2.1: Y_p ∝ 1 − 3.6 δv + 0.039 δη. Their m̂ term is weaker than the −2.7 used here (equivalent to k_d ≈ −1.5). They fit δv = (1.1 ± 0.1) %, δη = (1.7 ± 1.3) % to Y_p, D and Li, with reduced χ² ≈ 7; lithium drives the fit. They used Y_p = 0.245 ± 0.003 against 0.2471 predicted. With their own response and the 2026 value, +1 % is about 6σ from helium (computed here: (0.036 − 0.0037)/0.0054), and about 4.5σ if the m̂ term is put into the Dent sum. Their two-axion variant lets the BBN shift differ from the recombination shift.
- Luu 2022 does not refit BBN. It cites Fung et al. for the roughly 1 % needed for lithium, and says the two-axion model can set the BBN value separately.

So the BBN test of this model is not new. What is added here is the 2026 helium number.

**Accepted wording for a note to STO's author:**

> N12, big bang nucleosynthesis. A free field with N12's mass does not move under its own mass before recombination. A positive quadratic coupling can only lower it on the way (estimate), so the shift during helium formation was at least the shift at recombination. With Y_p = 0.2458 ± 0.0013 (Aver et al. 2026) against 0.2467 ± 0.0002, and the response of Dent, Stern and Wetterich 2007, a +1 % shift of ln(v/Λ_QCD) predicts 3.8 to 5.2 % less helium than the standard value, where 0.4 ± 0.5 % less is seen. This disfavours N12's 1 % case by several standard deviations. It is conditional: deuteron binding response d ln B_D/d ln m̂ between −5 and −3; α, Yukawa couplings, baryon-to-photon ratio and three neutrino species fixed; Λ_QCD fixed (4.5 to 6.5 standard deviations if Λ follows v by 2/9); the strange quark and the errors of the response matrix not included. A response near zero or positive (about +0.5 to +3.7) would remove the tension. A second field that changes the shift between nucleosynthesis and recombination would also avoid it. The constraint of nucleosynthesis on this model was already studied by Fung et al. 2021; the newer helium value is what tightens it. It does not constrain shifts below about 0.4 %.

Not accepted: "N12 is excluded", or quoting 7.7σ as a significance.
