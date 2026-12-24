# R341 F03 · Existing limits

Collected 2026-12-24. Plan: [PLAN.md](PLAN.md). All values are quoted from sources. Nothing here is re-derived or refitted. Errors are as the source gives them (1 sigma unless a level is stated). This is a selection, not a complete or "latest possible" survey.

**Summary.** The tightest clock limit opened is on the fine structure constant alpha, from Yb+ E3/E2: (1.8 ± 2.5)e-19 per year. The tightest mu = mp/me limits opened are of order 4e-17 to 7e-17 per year, and they use caesium clocks. The tightest orbit limit on G is from lunar laser ranging, of order 1e-14 per year. No observational limit on a G drift from a black hole was found; only forecasts for LISA.

Depth codes: **T** = the passage holding the number was read in the full text (not the whole paper); **S** = secondary (quoted from another paper); **A** = abstract only.

## A. Atomic clocks

| ID | Comparison (reference) | Quantity | Value per year | Year | Assumed about other constants | Source, place | Depth |
|---|---|---|---|---|---|---|---|
| C1 | Yb+ E3 / E2 (same ion) | d ln alpha/dt | (1.8 ± 2.5)e-19 | 2023 | only alpha enters; ratio drift -1.2(1.8)e-18 | [Filzinger et al.](https://arxiv.org/abs/2301.03433), text near Fig. 1, p. 3 | T |
| C2 | Yb+ E3 / E2 | d ln alpha/dt | (1.0 ± 1.1)e-18 | 2021 | K(E3)-K(E2) = -6.95 | [Lange et al.](https://arxiv.org/abs/2010.06620), Table II | T |
| C3 | Yb+ E3 / **Cs** fountains CSF1, CSF2 | d ln(nu_E3/nu_Cs)/dt | (-3.1 ± 3.4)e-17 | 2021 | none (measured ratio) | Lange, p. 5 | T |
| C4 | same, converted | d ln mu/dt | (-8 ± 36)e-18 | 2021 | alpha from C2; quark term from a Rb/Cs result, kappa_q(Cs) d ln X_q/dt = 0.14(9)e-16 | Lange, p. 5 and Table II | T |
| C5 | **Al+ / Hg+** (optical ratio) | d ln alpha/dt | (-1.6 ± 2.3)e-17 | 2008 | only alpha | [Rosenband et al., NIST proceedings copy](https://tf.nist.gov/general/pdf/2323.pdf), text at Fig. 3 | T |
| C5b | same, revised Hg+ coefficient | d ln alpha/dt | (-1.7 ± 2.5)e-17 | 2014 | only alpha | [Godun et al.](https://arxiv.org/abs/1407.0164), p. 4 | T |
| C6 | world data with Yb+ E3, E2 | d ln alpha/dt; d ln mu/dt | (-0.7 ± 2.1)e-17; (0.2 ± 1.1)e-16 | 2014 | linear drift; Cs nuclear g-factor insensitive to strong interaction | Godun, p. 4 | T |
| C7 | Yb+ / Cs and others | d ln alpha/dt; d ln mu/dt | (-0.20 ± 0.20)e-16; (-0.5 ± 1.6)e-16 | 2014 | quark term subtracted using Rb/Cs | [Huntemann et al.](https://arxiv.org/abs/1407.4408), eqs. (6), (9), (10) | T |
| C8 | Yb lattice / **Cs** (via time scales), with Sr/Cs | d ln mu/dt | (5.3 ± 6.5)e-17 | 2019 | alpha and X_q drifts taken from earlier papers | [McGrew et al.](https://arxiv.org/abs/1811.05885), p. 20 | T |
| C9 | world clock data (review) | d ln(m_e/Lambda)/dt; d ln alpha/dt | (1 ± 3)e-16; (-8 ± 8)e-17 | 2008 | superseded; X_q effect (about 2%) neglected | [Flambaum and Dzuba](https://arxiv.org/abs/0805.0462), eqs. (13), (14) | T |

**X_q = m_q/Lambda_QCD.** Lange and Huntemann use a Rb/Cs input, kappa(Cs) d ln X_q/dt = 0.14(9)e-16 per year (S; the underlying Rb/Cs paper was not opened). Flambaum and Dzuba quote the atomic clock sensitivity to X_q as about 1e-14 per year (2008, T). No newer direct X_q drift limit was opened.

## B. Sensitivity coefficients

A frequency in units of the Rydberg frequency scales as alpha^K times mu^K_mu times X_q^K_q. Sources use different zero points (with or without the common factor alpha^2). Do not mix them.

| Clock | K_alpha (beyond c R_inf) | K_mu | K_q | Source |
|---|---|---|---|---|
| Yb+ E3 | -5.95 | 0 | 0 | Godun p. 4; [Sherrill et al.](https://arxiv.org/abs/2302.04565) Table 1 |
| Yb+ E2 | 0.88 (Godun), 1.0 (Huntemann Table I) | 0 | 0 | as named |
| Sr | 0.06 | 0 | 0 | Sherrill Table 1; Huntemann Table I |
| Cs hyperfine | 2.83 | 1 in magnitude (sign depends on the definition of mu and of the ratio) | 0.07 (Sherrill); 0.002 (Huntemann); -0.016 (Flambaum-Dzuba table, total kappa) | as named |
| Rb hyperfine | 0.34 | 1 in magnitude | -0.026 | Flambaum-Dzuba table |
| Al+, Hg+, Yb lattice | not extracted | 0 | 0 | |

- The three K_q(Cs) values disagree, in size and in sign. Any use of X_q must pick one and say why. [Flambaum and Tedesco](https://arxiv.org/abs/nucl-th/0601050) (Tables I, II) give further, model-dependent values (0.110 and 0.044 in different approximations).
- K_mu = 1 for hyperfine clocks and 0 for optical clocks: Lange p. 5 writes kappa_mu = -1 with mu = mp/me.
- Consequence: an optical-optical ratio sees only alpha. A limit on mu needs a hyperfine (here Cs) clock.

## C. Change of G

| ID | Method | d ln G/dt per year | Year | Masses and dipole radiation | Source, place | Depth |
|---|---|---|---|---|---|---|
| G1 | Lunar laser ranging, Gdot fitted separately | (-5.0 ± 9.6)e-15 | 2021 | linear and quadratic parts fitted in separate runs; lunar core rotation initial values held fixed; which masses were fitted or fixed for Gdot: not stated in the passage read | [Biskupek, Mueller, Torre](https://arxiv.org/abs/2012.12032), Sec. on Gdot, pp. 9-10 | T |
| G1b | same data, Gdot and Gddot fitted together | (0.2 ± 1.3)e-14 | 2021 | as above; correlation 70% | same | T |
| G1c | earlier LLR (Hofmann and Mueller 2018) | (7.1 ± 7.6)e-14 | 2018 | - | quoted in G1 and G7 | S |
| G2 | MESSENGER ephemeris of Mercury | abs < 4e-14 | 2018 | the fit measures d ln(G M_sun)/dt; G is separated with an assumed solar mass loss (search summary, not verified) | Genova et al., Nat. Commun. 9, 289, quoted in Bellinger intro and Biskupek p. 9 | S |
| G3 | PSR J1713+0747 + J0437-4715 + J1738+0333, combined | (-0.1 ± 0.9)e-12 | 2019 | kappa_D (dipole) fitted together: (-0.7 ± 2.2)e-4. Neutron star mass depends on G: s_p = 0.16 (M_p/1.33 M_sun) at fixed baryon number; white dwarf s_c neglected. Needs a theory assumption | [Zhu et al.](https://arxiv.org/abs/1802.09206), eqs. (5)-(11) | T |
| G4 | PSR J0437-4715 | (-5 ± 18)e-12 (95%) | 2008 | simple relation Gdot/G = -(1/2) Pdot_excess/P: no neutron star sensitivity, no dipole term | [Verbiest et al.](https://arxiv.org/abs/0801.2589), eq. (4) | T |
| G5 | PSR J1738+0333 | not an independent G limit | 2012 | uses the LLR Gdot as input to bound kappa_D = (-0.8 ± 1.6)e-4, s_p = 0.15 | [Freire et al.](https://arxiv.org/abs/1205.1450), eqs. (13), (14) | T |
| G7 | Asteroseismology of the old star KIC 7970740 | (1.2 ± 2.6)e-12 | 2019 | assumes G(t) = power law in cosmic age and standard stellar physics; average over about 11 Gyr | [Bellinger and Christensen-Dalsgaard](https://arxiv.org/abs/1909.06378), eq. (7) | T |
| G8 | BBN (note only) | 0.7 (+3.8, -4.3) e-12 (2 sigma) | 2020 | assumes G linear in time over 13.8 Gyr; other physics standard; this is G_BBN/G_0 = 0.99 (+0.06, -0.05) | [Alvey et al.](https://arxiv.org/abs/1910.10730), eqs. (10), (12) | T |

## D. Black holes

| ID | Item | Value | Note | Depth |
|---|---|---|---|---|
| B1 | LISA forecast, black hole inspirals | could reach abs(Gdot/G) below about 1e-11 per year | forecast, no data | [Yunes, Pretorius, Spergel](https://arxiv.org/abs/0912.2724), A |
| B2 | GW170817 (**neutron stars, not black holes**) | -7e-9 to 5e-8 per year | average between merger and today; uses the neutron star mass range | [Vijaykumar et al.](https://arxiv.org/abs/2003.12832), A |
| B3 | Black hole X-ray binary XTE J1118+480, orbital decay | Pdot = -1.90 ± 0.57 ms per year | faster than standard models; **not** a G limit; the authors' systems involve mass transfer and magnetic braking | [Gonzalez Hernandez et al.](https://arxiv.org/abs/1311.5412), A |
| B4 | same class, A0620-00 | used to bound scalar Gauss-Bonnet gravity | not a G limit | [Yagi](https://arxiv.org/abs/1204.4524), A |

One search for a G-drift limit from black hole binaries found none. This is not proof that none exists.

## Notes for the class of models (F04)

1. Every orbit limit is a limit on a dimensional G or on G M in SI-like units, so it is a limit relative to atomic clocks and atomic masses. To read it as a drift of G m^2/(hbar c) one must say which masses are held fixed. The LLR and ephemeris passages read here do not say how baryon or lepton masses may vary. Treating them as constant is our reading, not a quoted premise.
2. Only the pulsar analyses (G3) state a mass premise: fixed baryon number, with M depending on G through self-gravity. They do not let the proton mass or v/Lambda_QCD drift.
3. None of the G limits opened states which atomic clock kept its time (for example TAI, Cs based). That the pulsar and ranging timing rests on Cs-based time scales is a standard result, source not opened.
4. The clock limits assume linear drifts over a few years. G7 and G8 average over billions of years. Do not combine them without a time-dependence premise.

## Not opened

- Genova et al. 2018: the nature.com and PMC pages returned a bot check. Value taken secondhand (G2).
- Science 319, 1808 (Rosenband): the NIST proceedings version was read instead.
- Hofmann and Mueller 2018; Pitjeva and Pitjev or INPOP ephemeris limits; Cassini-based Gdot.
- Rb/Cs source for the X_q input; a Sr/Cs drift paper (arXiv 2005.14694 was downloaded, no drift limit on constants was found by keyword search, so it is not used).
- Original helioseismology limit on Gdot (Guenther et al. 1998). Asteroseismology (G7) is given instead.
- Any clock paper after 2023 (for example newer Yb+/Sr or nuclear Th-229 limits) was not searched.
