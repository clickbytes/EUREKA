# R312 notes: measurements against the mechanics and electromagnetism cards

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). No new measurement, no refit, no novelty claim. STO at commit 27f8d868.

Rule used. **Test**: the number could have contradicted a statement of STO. **Imported law only**: it tests a law that STO takes over or is silent on. **No match**: no opened source gave a number for an observable on the card. A passed test of an imported law is no support for STO.

## F01 · D1-01, D1-02, D1-04: forces, masses, phases

**D1-01.** The card's formula has the term −c²∂m. For two materials it is a composition dependence of free fall. MICROSCOPE (arXiv:2209.15487, abstract): η(Ti,Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)]·10⁻¹⁵. Errors in quadrature give |central| + 2σ = 7·10⁻¹⁵. Verdict: **imported law only**. The result is what universal free fall predicts. STO S3 gives the form a = −c²∂ ln m but not the size of the gradient, so a non-zero η would not have contradicted S3. STO N2 turns the same number into a bound on its own coupling. That is a bound on a free number, not a test. The match is with the two-kinds gradient sentence in the card's objective, not with a response row. It assumes that the Earth is the source of ∂ ln(v/Λ), as in N2. The card rows a_e/a_p and p_e/p_p were not matched.

**D1-02.** Rainville et al. 2005 (PubMed 16371997, abstract): 1 − Δmc²/E = (−1.4 ± 4.4)·10⁻⁷, from mass differences and γ wavelengths in Si and S isotopes. This is the card's relation at p = 0 (body) with E = pc (photon), for differences of nuclear mass. Verdict: **imported law only**. It does not test the p dependence.

**D1-04.** Verdict: **no match**. Related determination only: Parker et al. (arXiv:1812.04130, text) give h/m(Cs) = 3.0023694721(12)·10⁻⁹ m²/s from a recoil phase. This is the reciprocal of a caesium Compton frequency, per a hyperfine clock, for a species that is not in the card's rows. One value compares nothing. The recoil phase is a kinetic phase, not the rest phase mτ. The paper's comparison with g − 2, δa = −0.88(36)·10⁻¹² (the authors say 2.5σ), tests QED and α, which are not on the card. A later Rb recoil result (Morel et al. 2020) disagrees with this Cs α (standard result, source not opened). The clock limits on m_p/m_e (R309) bear on the card's proton row. They bound STO's free coupling and cannot contradict P1; they are not counted here.

## F02 · D1-03: time dilation

Botermann et al. 2014 (arXiv:1409.7951, text): ⁷Li⁺ ions at β = 0.338. √(ν_a ν_p/(ν₁ν₂)) − 1 = (1.5 ± 2.3)·10⁻⁹, so γ√(1 − β²) = 1 within ±2.3·10⁻⁹. In their test model |α̂| ≤ 2.0·10⁻⁸. Verdict: **imported law only**. STO keeps Lorentzian intervals. One kind of process (an electronic line) was used; this does not test that all processes share the factor.

## F03 · D1-05: Doppler shift

The same experiment. The resonance condition uses the Doppler formula at angles near 0 and π, and the product of the two shifts gives the number above. Verdict: **imported law only**. It is **one measurement counted on two cards**, not two tests. It does not test the angle dependence (no transverse geometry), and it does not test one shift alone.

## F04 · D3-02: light cone and limit speed of matter

Hohensee et al. 2009 (arXiv:0904.2031, abstract): no vacuum Cherenkov radiation from 104.5 GeV electrons and positrons at LEP, and stable 300 GeV photons at the Tevatron, give −5.8·10⁻¹² ≤ κ̃_tr − (4/3)c_e⁰⁰ ≤ 1.2·10⁻¹¹. In the Standard-Model Extension this compares the speed of light with the limit speed of electrons. Verdict: **test**. STO assumes one causal structure (O1; the card says it assumes, and does not derive, that Maxwell waves follow it). A clearly non-zero value would have contradicted that assumption. It is also the assumption of special relativity, so the pass gives STO no support over it. Limits: isotropic part only, electrons only, inside one test model, a null inference.

## F05 · D3-01, D3-03, D3-04, D3-05

**D3-01.** Williams, Faller and Hill 1971 (Phys. Rev. Lett. 26, 721, abstract; found and opened by the reviewer, not by the author): for a force law r^−(2+q), q = (2.7 ± 3.1)·10⁻¹⁶. Verdict: **imported law only** (STO gives no premise for the law). The review of Goldhaber and Nieto (arXiv:0809.1003, passage) quotes the result as a photon-mass limit, μ ≲ 10⁻¹⁴ eV (ħ/μc > 2·10⁷ m), with no confidence level; that is one model of a deviation.

**D3-03.** Verdict: **no match**. Buzinsky et al. (arXiv:2405.06847, text) compare cyclotron frequency slopes of MeV electrons and positrons with the Larmor and waveguide calculations. They report agreement ("approximately consistent", strongest at high signal-to-noise). No single number with an uncertainty was found in the passages read. The plan asks for one. This is not evidence against the formula. Only one web search and this paper were tried.

**D3-04.** Alvarez, Crawford and Stevenson 1958 (Phys. Rev. 112, 1267, abstract): elastic scattering of 1.6 MeV γ rays at 124°, measured over classical Thomson value: H 0.94 ± 0.16, Li 0.92 ± 0.10, C 1.06 ± 0.10, Al 1.15 ± 0.10. Verdict: **imported law only**. The hydrogen row is the card's σ with m = m_p (photon energy far below m_pc²). It is one angle, not the total σ, at 16 %. No electron measurement was found in one search. The card's formula is the total σ; the link uses the lowest-order angular law, which is imported.

**D3-05.** Verdict: **no match**. The card's objective and rows are for atomic hydrogen, with b = m_e/m_p, and for the heavy-nucleus row b = 0. Related check of the atomic theory only: Garberoglio et al. (arXiv:2304.14308, passage), quoting Gaiser and Fellmuth 2018, give the helium molar polarizability, measured 0.5172544(10) cm³/mol and theory 0.51725408(5) cm³/mol. This is neither α_pol(H) nor a row of the card. No index and density of a gas were compared with n − 1 ≃ 2πNα_pol in the quoted numbers. The original 2018 paper was not opened.

## Final table

| Card | Observable | Measured number | Level | Source, depth | Verdict |
|---|---|---|---|---|---|
| D1-01 | composition dependence of the −c²∂m term | η(Ti,Pt) = (−1.5 ± 2.3 ± 1.5)·10⁻¹⁵ | direct, satellite | arXiv:2209.15487, abstract | imported law only |
| D1-02 | E/(Δm c²) | 1 − Δmc²/E = (−1.4 ± 4.4)·10⁻⁷ | direct, laboratory | PubMed 16371997, abstract | imported law only |
| D1-03 | γ√(1−β²) at β = 0.338 | 1 + (1.5 ± 2.3)·10⁻⁹ | direct, storage ring | arXiv:1409.7951, text | imported law only |
| D1-04 | Compton phase per clock tick | none for the card's observable (h/m(Cs) is related only) | — | arXiv:1812.04130, text | no match |
| D1-05 | product of two Doppler shifts | as D1-03 (same data) | direct, storage ring | arXiv:1409.7951, text | imported law only |
| D3-01 | exponent in r^−(2+q) | q = (2.7 ± 3.1)·10⁻¹⁶ | direct null test, laboratory | Phys. Rev. Lett. 26, 721, abstract | imported law only |
| D3-02 | c_light against c_lim of electrons | −5.8·10⁻¹² ≤ κ̃_tr − (4/3)c_e⁰⁰ ≤ 1.2·10⁻¹¹ | indirect, test model | arXiv:0904.2031, abstract | test |
| D3-03 | radiated power | none with uncertainty | — | arXiv:2405.06847, passages | no match |
| D3-04 | differential σ at 124° over Thomson (proton) | 0.94 ± 0.16 | direct, laboratory | Phys. Rev. 112, 1267, abstract | imported law only |
| D3-05 | n − 1 or polarizability of atomic hydrogen | none (helium polarizability is related only) | — | arXiv:2304.14308, passage | no match |

Count: 1 test, 6 imported law only, 3 no match.

No passed test or imported-law check in this run supports STO over ordinary physics. The one test (D3-02) is shared with special relativity.

## Weakest entry

D1-01. MICROSCOPE bears on the gradient term, which is STO's reading of a varying mass, so one could call it a test. It is not called one here because STO leaves the size of the gradient free and N2 takes the number as input.
