# R342 notes: three clocks, the checking run

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). Known physics. No novelty claim.

**Summary.** There are three moving numbers. Three independent comparisons fix them: two optical lines, one of them against caesium, and one orbit against caesium (four clocks). Each further comparison gives a consistency relation, if its own premises hold. A least squares of the published values gives d ln(m_N/M)/dt = (-2.5 +- 4.8)e-15 per year, which is half the published lunar Gdot/G. For a field rolling in its own potential with 1 + w above 0.009, this clock limit is more than two times stronger than the Cassini-based one. For a field moved only by its coupling to ordinary and dark matter, equally, the Cassini-based limit is stronger by about thirty. None of this shows that such a field exists.

**Premises (all targets).** Einstein gravity, Planck mass M constant. Rates A = d ln alpha/dt, x = d ln(v/Lambda)/dt, y = d ln(Lambda/M)/dt. Yukawas and other pure numbers fixed, so m_e is proportional to v. Nucleon mass: d ln(m_N/M) = a = y + f x, f = 0.093 (R310; not reopened). Drifts are uniform, linear and slow. The mass of the Sun, Earth, Moon and white dwarf moves like m_N: the parts from electrons, nuclear binding and Coulomb energy are neglected (not estimated here). For a neutron star, the dependence of the equation of state on x and alpha apart from m_N is also neglected.

## F01 · Exact table (proved here from the premises; orbit and hole laws from R310 and R332)

u = d ln(m_p/m_e)/dt = -(1 - f) x. Rates are d ln(frequency)/dt in Planck units.

| Clock | Rate | Coefficients of (A, x, y) |
|---|---|---|
| optical line j | (2 + K_j) A + x + y | (2 + K_j, 1, 1) |
| caesium | a - 2u + kA, k = 4.83 | (k, 2 - f, 1) |
| Moon (mean motion) | 5a | (0, 5f, 5) |
| pulsar orbit | kappa a | (0, kappa f, kappa) |
| ringing of one given isolated hole (no accretion, R332 F03) | 0 | (0, 0, 0) |

Newly formed holes at different epochs are a different clock. Their masses come from stars, and this was not studied.

kappa = (3 - w1)(1 - 2 s1) + (3 - w2)(1 - 2 s2). w_i is the mass share. s_i = -d ln M_i/d ln G at fixed particle number (about 0.16 for a neutron star in Zhu et al., about 0 for a white dwarf). The step d ln M/d ln m = 1 - 2s holds when one mass scale sets the star's structure (dimensions, R332 F04). With a white dwarf companion this reproduces the Nordtvedt form 2 Gdot/G [1 - (1 + M2/2M) s1], in atomic-mass units.

**Against caesium.** optical: (K_j - 2.83, -(1 - f), 0). Moon: n'/n = 4a + 2u - kA. Pulsar: (kappa - 1)a + 2u - kA. Ringing: -(a - 2u + kA). The caesium quark term K_q x is left out here and varied in F02.

**Rank and what each pair adds.**

| Pairs, in order | Rank | New |
|---|---|---|
| two optical lines | 1 | A |
| + optical against caesium | 2 | x |
| + Moon against caesium | 3 | y |
| + pulsar, black hole | 3 | nothing new; one consistency relation each |

Atoms alone never exceed rank 2 here: a ratio of two atomic frequencies does not contain M, so it has no y. A gravity clock is needed for y.

## F02 · R1 by least squares

**Data** (per year, 1 sigma, from R341 limits): A = (1.8 +- 2.5)e-19 (C1); E3 against Cs = -8.78A + u - K_q x = (-3.1 +- 3.4)e-17 (C3); Moon n'/n = 2 Gdot/G = (-1.00 +- 1.92)e-14 (G1) = 4a + 2u - kA. Errors taken as independent. Three data, three unknowns, so this is a solution with error propagation, not a goodness test.

| Case | u (1e-18) | a (1e-15) |
|---|---|---|
| main, K_q = 0 | -15 +- 40 | -2.5 +- 4.8 |
| K_q = 0.07 or -0.016 | -14 to -16 | -2.5 +- 4.8 |
| second alpha value (C2) added | -21 +- 35 | -2.5 +- 4.8 |
| f = 0.048 | -15 +- 40 | -2.5 +- 4.8 |
| published mu (-8 +- 36)e-18, Rb/Cs quark term | -8 | -2.5 +- 4.8 |
| Gdot and Gddot fitted together (G1b) | -15 +- 40 | +1.0 +- 6.5 |

y = a - f x differs from a by a few 1e-18. Negative control: forgetting that caesium also moves (n'/n = 5a) changes a by 20 per cent.

**Verdict R1: confirmed, conditional.** It is the known limit on G m_N^2 in other words.

**What the lunar fit does (as far as the source says).**
- Time: the ephemeris uses barycentric dynamical time, TDB (opened). That TDB rests on caesium time is a standard result, not opened. This is why the caesium formula is used.
- G: G0 is multiplied by a linear (and quadratic) function of time inside the ephemeris, and the partial derivative is taken numerically from the geocentric lunar ephemeris (opened). The separate fit fixes the lunar core rotation values.
- Sun: the passages read do not say how G M_sun or the Sun's mass loss is treated in the Gdot run. **Not verified.**
- Size of that gap (estimate, not a refit). The Sun perturbs the Moon at order (n_year/n_month)^2 = 0.0056. A common factor on all masses, with fixed particle numbers, leaves the ratio of year to month unchanged. An extra solar mass loss of about 9e-14 per year (memory) then shifts n'/n by about 4 x 0.0056 x 9e-14 = 2e-15, against an error of 1.9e-14. So it is about a tenth of the error, if the fit does nothing about it. The coefficient 4 is an order of magnitude.

## F03 · R2: force and energy ceiling

**Premises.** One canonical scalar, unscreened, range much longer than 1 au, universal linear coupling ln m = beta phi/M_r + const to all matter (so x = 0, A = 0, a = y). M_r is the reduced Planck mass.

**Force (standard result, not opened).** gamma - 1 = -4 beta^2/(1 + 2 beta^2). Cassini: gamma - 1 = (2.1 +- 2.3)e-5. The lower 2-sigma end, -2.5e-5, gives beta <= 2.5e-3.

**Energy (proved here).** For a canonical field, (dphi/dt)^2 = (1 + w) rho_phi.

**Case 1: own motion, energy from dark energy.** |a| <= beta sqrt(3 Omega (1 + w)) H0 = 2.6e-13 sqrt(1 + w) per year (Omega = 0.7, H0 = 70). Moon at |central| + 2 errors: 1.21e-14. The Moon is stronger at all when 1 + w > 0.0022, and by more than two when 1 + w > 0.009.

**DESI DR2 values (opened).** Constant w: DESI alone -0.916 +- 0.078; DESI+CMB+DESY5 -0.971 +- 0.021; DESI+CMB -1.055 +- 0.036. w0 today in w0waCDM with supernovae: -0.84, -0.75, -0.67. So the data allow 1 + w above 0.009, and also 1 + w = 0. Values below -1 cannot come from a canonical field. This applies to the constant-w value -1.055, and the w0waCDM fits go below -1 in the past. A coupled field also changes the fitted w. So no measured 1 + w can be put into this formula as it stands. It is a ceiling for a chosen value.

**Case 2: moved by its coupling to matter.** No potential, initial speed gone. d/dt(t_scale^3 dphi/dt) = -beta rho t_scale^3/M_r (t_scale is the scale factor). Today dphi/dt = -3 beta Omega_m (H0 t0) H0 M_r. In the matter era this is -2 beta H M_r (checked). So |a| = 3 Omega_m (H0 t0) beta^2 H0, coupling squared times H0, at most 3.9e-16 per year (Omega_m = 0.3). The Moon is weaker by about 30. **Here the force limit is much stronger.** Premises: cosmic mean matter drives the field, the solar system follows the cosmic value, the coupling is the same for dark matter.

If dark matter couples with its own beta_c, the speed goes with Omega_b beta + Omega_c beta_c, and |a| is beta times that (times 3 H0 t0 H0). Cassini does not bound beta_c. Then only the energy ceiling and cosmological bounds on beta_c (not searched) apply, and the lunar clock can be the stronger one again.

**Case 3: field that is dark matter.** A slowly rolling field of dark energy type is not dark matter. A field that behaves as dust oscillates faster than H. The lunar number applies only if the period is much longer than the data, about 50 years (mass well below 2.6e-24 eV); it then limits the rate at the present phase. For shorter periods there is no linear drift and the lunar number does not apply. Very light fields as all of the dark matter are disfavoured by structure formation (memory, not opened). For the record, the ceiling on the speed amplitude is sqrt(2 rho_DM), giving beta sqrt(6 Omega_DM) H0 = 2.2e-13 per year at the cosmic mean. Near the Sun the local dark matter density is far higher than the mean, so even this ceiling would rise if the field clusters. A mixture (part stiff kinetic energy counted as dark matter) is not dust and was not studied.

**Verdict R2: confirmed for case 1 only.** The plan's wording "lighter than the Hubble rate, energy from dark energy" is not enough: it must add that the field is not pushed only by matter. A matter-driven speed adds to the own motion and is at most 3.9e-16, so case 1 numbers are unchanged, but smallness of 1 + w then decides which case one is in.

## F04 · Where the comparison fails

1. **Oscillating drift.** The Moon fit assumes a linear change over about 50 years; the clocks cover a few years. For a rate D cos(wt), with t = 0 at mid-span, an unweighted straight-line fit to the value (the integral of the rate) over span T returns the slope D times 3(sin h - h cos h)/h^3, h = wT/2 (checked). For a 10 year period and T = 50 years this is about 0.01 in size. This is an illustration, not the lunar fit, which is weighted and fits positions. Then the three data of F02 cannot be combined.
2. **Screening.** A screened field can have a weak force at the Sun and a large cosmic value, so Cassini does not bound it. But screening can also keep the masses of the Earth and Moon, or the laboratory atoms, from following the cosmic field. Then the clock comparison says nothing about the cosmic drift either. Which wins needs a model. A short range (below 1 au) removes the Cassini bound in the same way.
3. **Drift in space.** A static gradient gives no time drift at a fixed place. A constant offset of G M is absorbed into the fitted G M, so the lunar Gdot is blind to it; free fall, redshift and light tests are the relevant ones (O6 side: N2; universal share: E8b). Motion through a gradient looks like a time drift at one place, but then there is also a force, and the uniform-field premise fails.
4. **Pure numbers.** If Yukawas move, a = d ln(m_N/M)/dt is still what the Moon limits, but it cannot be split into y and f x.

**Verdict.** The comparison holds only for a uniform, linear, unscreened drift. Each other case is blocked by a named missing model or fit.

## F05 · Proposed wording for O6 (proposal only; STO not edited)

O6 row:

> O6 | Observability: among clocks and bodies made of matter, a change of scale can be seen only where it differs between kinds of matter. | proved in the two-origin model (S1 to S4)

Note below the table:

> A change common to all matter, measured against the Planck mass, is not a change of units. Gravity can see it. Light bending bounds the part that follows the Sun's potential (E8b). Clocks against the lunar orbit bound a uniform drift of the nucleon mass: if it is slow, linear and unscreened, with fixed particle numbers and otherwise Einstein gravity, d ln(m_N/M_Pl)/dt = (-2.5 +- 4.8) x 10^-15 per year (one standard deviation, averaged over the lunar data; the handling of the Sun's mass loss in the lunar fit is not verified). This restates a known lunar limit. STO predicts no such drift. In E7, "all clock ratios" means ratios of matter clocks.

**Constant Yukawas are not needed for this number.** c = a - 2u + kA is an identity in the measured u = d ln(m_p/m_e)/dt, whatever moves m_e. So the Moon limits a = d ln(m_N/M)/dt with the measured u. A moving quark mass enters caesium only through K_q d ln(m_q/Lambda), which the Rb/Cs input holds near 1e-17 (R341 limits), far below the lunar error. Yukawas must be fixed only to split a into y and f x.

**What it does not claim.** No new observable. No statement about drifts that oscillate or are screened. No statement that black hole ringing has been measured against atoms. No adoption of a choice about Lambda/M (G3 stays a proposal).

**Verdict.** Proposed, with the wording of two reviews applied. The amended text itself has not been reviewed again. STO not edited.

## Correction to F05, 2026-12-24

The O6 sentence proposed in F05 is still false as worded, because the orbit of the Moon is made of matter too ([R344 review, E1](../R344/review.md)). Use instead: "In a model where only mass scales vary, comparing at one place clocks that do not run on gravity, and the fall of test bodies, reveals a change of scale only if it differs between kinds of matter." The note of F05 stays.
