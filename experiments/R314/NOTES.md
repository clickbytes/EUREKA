# R314 notes: measured comparisons for heat, atoms, nuclei and solids

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). No new measurement and no refit. No novelty claim. Each search was short.

Verdicts. **test**: the measurement could have contradicted a statement of STO. **imported law only**: it bears on a law that STO takes over or is silent on. **no match**: no opened source gives a number for an observable of the card. A passed test of an imported law is no support for STO. No card here gets "test": none of the measurements below could have contradicted a statement of STO.

## F01 · Heat (D4)

- **D4-01, no match.** Context only: Johnson noise thermometry gives k = 1.3806497(37)·10⁻²³ J/K (2.7 ppm, Qu et al. 2017) and CODATA 2014 has 1.38064852(79)·10⁻²³ J/K, resting mainly on acoustic gas thermometry, that is sound speed (standard result, the weighting was not opened). They differ by 0.3 combined standard uncertainties. The noise method assumes the Nyquist law; no p, n or p/(nkT) is measured. A dielectric-constant gas thermometry k against the noise value would be a match; its value was not opened.
- **D4-02, no match.** No opened source tests the weight itself. CO populations in distant gas (Noterdaeme et al. 2011: β = −0.007 ± 0.027 in T = T₀(1+z)^(1−β)) and molecules at z = 0.89 (Muller et al. 2013: T = 5.08 ± 0.10 K, 68 %) assume level populations to read a temperature. They test T against z, which is not on the card.
- **D4-03, imported law only.** Total radiation of a blackbody: Quinn and Martin measured σ with a cryogenic radiometer to within 0.02 % of the value calculated from the fundamental constants (1985, as reported in NIST SP958; the original paper was not opened). σ carries the card's coefficient π²/15. No separate uncertainty and no temperature range were opened.
  Context: COBE/FIRAS finds the sky to be a blackbody (rms residuals below 50 ppm of the peak; |y| < 15·10⁻⁶, |μ| < 9·10⁻⁵, 95 % CL; T = 2.728 ± 0.004 K, Fixsen et al. 1996). T is taken from the fit, so it shows that the sky is thermal and does not measure π²/15 or T⁴.
- **D4-04, no match.** No source opened on the Carnot bound.
- **D4-05, imported law only.** Grimus reruns Tetrode's test with mercury vapour pressure: replacing h by zh gives z = 1.003 ± 0.004 ± 0.005. So the Sackur-Tetrode constant agrees with today's h at about 1 %. The author says the error estimate is not a sound statistical one. It assumes an ideal monatomic vapour.

## F02 · Atoms (D5)

- **D5-01, imported law only.** H–D 1S–2S isotope shift: 670 994 334 606(15) Hz (Parthey et al. 2010); 605(15) in the opened source (Jentschura et al. 2011). Theory without the nuclear finite size is 670 999 566.90(66)(60) kHz. The gap, 7.8·10⁻⁶ of the shift, is closed by fitting the deuteron–proton radius difference, so it is not an independent check below 7.8·10⁻⁶. It tests the Coulomb level law with QED. STO has no premise for it.
- **Distant gas.** One search found no mass-ratio bound from atomic D and H lines. The D I shift is used there to identify deuterium. HD appears inside H₂ analyses; that is a molecule and no card here.
- **D5-02, no match.** No opened source measures the Bohr radius or a_H m.
- **D5-03, imported law only.** Hydrogen, from CODATA 2010 (arXiv:1203.5425): ν(2S1/2−2P3/2) = 9 911 200(12) kHz (Hagley and Pipkin 1994) plus ν(2P1/2−2S1/2) = 1 057 845.0(9.0) kHz (Lundeen and Pipkin 1986) gives ν(2P3/2−2P1/2) = 10 969 045(15) kHz (sum, errors in quadrature). Theory (eq. 87): 10 969 041.571(41) kHz. Difference 3(15) kHz, 1.4 ppm, 1σ. The card's α⁴m_r/32 is the leading term only; it is about 0.23 % low, mainly from the electron anomaly (reviewer's estimate; the size is rechecked in check.py with standard constants, the cause is not). The two measured inputs are part of the CODATA adjustment, so the comparison is not fully independent of the constants. The card's zero response to v/Λ is not tested.
  Context for α fixed: Si IV doublets at z about 2 to 3 give Δα/α = (−0.5 ± 1.3)·10⁻⁵ (Murphy et al. 2001). That analysis assumes the α² doublet law and reads α from it, so it bounds a held-fixed quantity and does not test the card's ratio.

## F03 · Nuclei (D6)

- **D6-02, no match.** No source opened on the Gell-Mann–Oakes–Renner relation.
- **D6-03, no match.** Context only: Dmitriev, Flambaum and Webb 2004 fit helium-4, deuterium and lithium-7 with a free deuteron binding at nucleosynthesis: δQ/Q = −0.019 ± 0.005, with Λ held fixed. It is a free parameter of a fit that assumes standard physics otherwise, not B_d/m_p measured against anything, and the card predicts no number (kd is an input). The non-zero value, about 4σ, comes from the data of 2003, mainly the lithium discrepancy. It is not evidence that v/Λ changed.
- **D6-04, no match.** MuLan: τ = 2 196 980.3(2.2) ps. With the Fermi formula this fixes G_F, so it fixes y_μ in m_μτ_μ = 1536π³/y_μ⁴. A number that fixes the constant cannot test the formula on its own. No independent G_F fit was opened.
- **D6-05, imported law only.** Lattice QCD plus QED (Borsanyi et al.) gives m_n − m_p = 1.51(16)(23) MeV. The measured value is 1.29333205(48) MeV (CODATA 2014). They agree within 0.8σ. It tests QCD and QED. STO supplies neither part.

## F04 · Solids (D9-01, D9-02, D9-04, D9-05)

- **D9-01, imported law only.** A silicon sphere counts atoms: density, lattice spacing and atomic mass together give N_A and so h. CODATA 2010 table: h = 6.62607009(20)·10⁻³⁴ J s from silicon (IAC-11) against 6.62606891(24)·10⁻³⁴ J s from the NIST-07 watt balance. That is 1.8·10⁻⁷, or 3.8 combined uncertainties: they **disagreed**. CODATA doubled both uncertainties. Later data were not opened. The disagreement is between two routes to h and was not traced to the cell relation. CODATA 2014 and later report agreement (standard result, source not opened). It concerns metrology, not STO.
- **D9-02, no match.** The card predicts no number (s unknown), and the data below only bound a dark-matter field using the card's scaling. Context: Campbell et al. 2021 compare a quartz acoustic resonator with a sapphire microwave oscillator and a hydrogen maser. From their scalings, quartz over sapphire goes as α(m_e/m_p)^(1/2). That is the card's c_s/c, with the same v/Λ response as quartz over an optical clock (α differs). No oscillation was found. 95 % exclusion at the most sensitive mass, within 4.4·10⁻¹⁹ to 6.8·10⁻¹⁴ eV: |d_me − d_g| ≳ 6.97·10⁻¹ and d_e ≳ 1.59·10⁻¹ are excluded. These are joint fits of two couplings, not a conversion at fixed α. They assume the field is the local dark matter. They use the sound-speed scaling to bound a field; they do not test the scaling.
- **D9-04, no match** for the cavity against an optical clock, and none for C/m_e⁴. What was opened:
  - *Silicon cavity against Sr clock* (Kennedy et al. 2020, arXiv:2008.08773). At leading order it moves with α and not with v/Λ. The paper converts it into d_e only. The linear cavity drift is removed, so there is no drift limit. The oscillation limits are in figures; the text gives only "a factor of five" better. No number was read off a figure.
  - *Silicon cavity against hydrogen maser* (same paper). This one **does** move with v/Λ, because the maser is hyperfine. It gives d_me, also only in figures apart from "∼4·10⁻⁵ for the lowest masses" (no level for that sentence; the figure is 95 %).
  - *Silicon resonator against maser, drift* (Wiens et al. 2016): |d ln f/dt| < 1.4·10⁻²⁰ /s over 163 days, a 2σ upper limit for cavity against H maser, after maser correction. This is cavity over maser, so it is the card's zero times the hyperfine-over-optical response. With α fixed and the nuclear g-factor response dropped it reads |d ln(v/Λ)/dt| < 4.6·10⁻¹³ per year, about 5500 times weaker than STO's N5 clock bound of 8.4·10⁻¹⁷. It is not counted for the card.
- **D9-05, no match.** No source opened on the gap or its isotope exponent. The card's bi stays unknown.

## F05 · Electrical constants (D9-03)

- **D9-03, imported law only.** Write K_J = (2e/h)(1+ε_J), R_K = (h/e²)(1+ε_K). CODATA 2010, after deleting five discrepant inputs: ε_K = (2.8 ± 1.8)·10⁻⁸, ε_J = (15 ± 49)·10⁻⁸. With all data: ε_K = (2.2 ± 1.8)·10⁻⁸, ε_J = (5.7 ± 2.4)·10⁻⁸ (2.4σ), but the inputs are then inconsistent. This tests the quantum electrical laws. STO has no premise for them.
- **Kibble balance.** The one opened comparison is the watt balance against silicon under D9-01. No bound on a drift of an artefact mass against h was opened, so the card's mass rows have no number.

## Final table

| Card | Observable | Measured number | Level | Source (depth) | Verdict |
|---|---|---|---|---|---|
| D4-01 | p/(nkT) | none (k agreement is context) | — | — | no match |
| D4-02 | population ratio | none | — | — | no match |
| D4-03 | σ, the coefficient of u(T) | within 0.02 % of the calculated value | as reported; uncertainty not opened | NIST SP958, Coblentz article (passage) | imported law only |
| D4-04 | W/Q_h | none | — | — | no match |
| D4-05 | Sackur-Tetrode constant | z = 1.003 ± 0.004 ± 0.005 | about 1σ (author's caveat) | arXiv:1112.3748 (passages) | imported law only |
| D5-01 | ν_D/ν_H | 606(15) Hz above 670994334000 (Parthey); 605(15) in the opened source | 1σ; no check below 7.8e-6 (radius fitted) | Jentschura 2011 (passages) | imported law only |
| D5-02 | a_H m | none | — | — | no match |
| D5-03 | H 2P splitting | 10969045(15) vs 10969041.571(41) kHz | 1σ, 1.4 ppm | arXiv:1203.5425 (tables, eq. 87) | imported law only |
| D6-02 | m_π/f_π | none | — | — | no match |
| D6-03 | B_d | none (free fit parameter is context) | — | — | no match |
| D6-04 | m_μτ_μ | τ fixes G_F; no test | — | arXiv:1010.0991 (abstract) | no match |
| D6-05 | (m_n − m_p)/m_p | lattice 1.51(16)(23) vs 1.29333 MeV | 1σ | arXiv:1406.4088 (abstract, table) | imported law only |
| D9-01 | ρ through atom counting | h(Si) − h(watt) = 1.8e-7, 3.8σ in 2010, later reported resolved (not opened) | 2010 | arXiv:1203.5425 (tables, passages) | imported law only |
| D9-02 | c_s/c | none for the card (field bound is context) | — | — | no match |
| D9-03 | K_J, R_K | ε_K = (2.8 ± 1.8)e-8; ε_J = (15 ± 49)e-8 | 1σ | arXiv:1203.5425 (sec. on the relations) | imported law only |
| D9-04 | cavity/optical clock | none quotable | — | arXiv:2008.08773 (text) | no match |
| D9-05 | Δ/(α²m_e) | none | — | — | no match |

## Observations

- Zero "test" verdicts in 17 cards. STO's mass-ratio statements concern how ratios move with the field. These measurements either check a law at one value of the constants or bound a change that STO does not predict to be non-zero.
- The pair "cavity against optical clock" and "maser against cavity" answer different questions. The first is blind to v/Λ at leading order, the second is not. A limit quoted as "clock against cavity" needs its clock named.
- D9-02 and D9-04 draw on the same kind of oscillators: quartz over cavity is c_s/c.
- None of these comparisons supports STO over ordinary physics.
- **Weakest accepted entry: D4-03.** It rests on a one-sentence secondary account; the measured value, its uncertainty and the temperature range were not opened.
