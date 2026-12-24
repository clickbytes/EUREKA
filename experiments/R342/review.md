# R342 review 1

2026-12-24. Independent reviewer 1. Scope: [notes](NOTES.md), [check](check.py), [plan](PLAN.md).

**Order of work.** I derived the drifts, the rank, the lunar value, both Cassini routes and the gamma relation before opening NOTES.md, RUN-001.md, sources.md and check.py. I had read the plan, the roadmap and the R341 limits first. `check.py` ends with `PASS R342`.

**Agreement.** My results match: the optical, caesium, orbit and pulsar rates; a = (-2.5 +- 4.8)e-15 per year; gamma - 1 = -4 beta^2/(1 + 2 beta^2) and beta <= 2.5e-3; the driven speed -3 beta Omega_m (H0 t0) H0 M_r. I get 3.9e-16 per year for it (H0 = 70, Omega_m = 0.3).

**Not checked.** DESI, Biskupek and Cassini papers were not reopened. STO was read only at the lines quoted by grep. No lunar refit.

## Verdicts

| Target | Verdict |
|---|---|
| Summary | ERROR in the first sentence (R1) |
| F01 | Confirmed; one GAP, two WORDING |
| F02 | Confirmed; one small ERROR in the script |
| F03 | Cases 1 and 2 confirmed; ERROR in case 3; rounding |
| F04 | Confirmed; one ERROR of description |
| F05 | Needs the replacement below |

## Findings

**R1. ERROR (summary).** Rank 3 needs four clocks, not three. Two atomic clocks and one orbit give two ratios, so rank 2. F01's own table and `check.py` say this.

Replace "With three moving numbers, two atomic clocks of different type and one orbit fix everything; each further clock gives a consistency relation." with:

> There are three moving numbers. Three independent comparisons fix them: two optical lines, one of them against caesium, and one orbit against caesium (four clocks). Each further comparison gives a consistency relation, if its own premises hold.

**R2. GAP (premises).** The orbit rows use "body mass moves like the nucleon mass". This is not stated. Electrons, nuclear binding (depends on x) and Coulomb energy (depends on A) are dropped. Add to "Premises (all targets)":

> The mass of the Sun, Earth, Moon and white dwarf moves like m_N: the parts from electrons, nuclear binding and Coulomb energy are neglected (not estimated here). For a neutron star, the dependence of the equation of state on x and alpha apart from m_N is also neglected.

**R3. GAP/WORDING (F01, ringing).** The zero holds for one given hole only. In the table replace "black hole ringing" with "ringing of one given isolated hole (no accretion, R332 F03)". Add under the table:

> Newly formed holes at different epochs are a different clock. Their masses come from stars, and this was not studied.

**R4. WORDING (F01, rank).** Atomic ratios never contain y, whatever the nuclear factors, because atoms do not feel M. The sentence "For example, a black hole and the Moon ..." does not show what it claims. Replace the last paragraph before F02 with:

> Atoms alone never exceed rank 2 here: a ratio of two atomic frequencies does not contain M, so it has no y. A gravity clock is needed for y.

**R5. ERROR, small (check.py).** In the K_q cases the caesium quark term enters the E3/Cs row but not the Moon row, which is also against caesium. Since x = -u/(1 - f), replace `rows.append(([-kCs, 2, 4], moonv[0], moonv[1]))` with:

```python
    rows.append(([-kCs, 2 + kq/(1 - frac), 4], moonv[0], moonv[1]))
```

The expected shift of a is below 1e-18, so no quoted value should change. Rerun to confirm.

**R6. WORDING (F03, rounding).** The script prints 3.88e-16. Replace "at most 3.8e-16 per year" with "at most 3.9e-16 per year", and "is at most 3.8e-16" with "is at most 3.9e-16".

**R7. WORDING (F03, dark matter coupling).** Both couplings drive the field. Replace "the speed goes with beta_c and |a| goes with beta beta_c" with:

> the speed goes with Omega_b beta + Omega_c beta_c, and |a| is beta times that (times 3 H0 t0 H0)

**R8. WORDING (F03, DESI).** A constant w = -1.055 does not "cross" -1. Replace "Values below -1 cannot come from a canonical field, and those fits also cross -1 in the past." with:

> Values below -1 cannot come from a canonical field. This applies to the constant-w value -1.055, and the w0waCDM fits go below -1 in the past.

**R9. ERROR (F03, case 3).** "Oscillates faster than H" does not mean "faster than the data span". For masses between H0 (about 1.5e-33 eV) and about 2.6e-24 eV (period 50 years) the field behaves as dust, yet its rate changes little or slowly over the lunar data. Replace "A field that behaves as dust oscillates faster than H. Then there is no linear drift, and the lunar number does not apply." with:

> A field that behaves as dust oscillates faster than H. The lunar number applies only if the period is much longer than the data, about 50 years (mass well below 2.6e-24 eV); it then limits the rate at the present phase. For shorter periods there is no linear drift and the lunar number does not apply. Very light fields as all of the dark matter are disfavoured by structure formation (memory, not opened).

In RUN-001 replace "Oscillating dark matter: comparison does not apply." with "Dark matter field with a period shorter than the data: comparison does not apply."

**R10. ERROR of description (F04, item 1).** The script fits a line to the value whose rate is D cos(wt), not to the rate. A line fitted to the rate would give another factor. The time origin also matters. Replace "For a rate D cos(wt), an unweighted straight-line fit to the rate over span T returns D times" with:

> For a rate D cos(wt), with t = 0 at mid-span, an unweighted straight-line fit to the value (the integral of the rate) over span T returns the slope D times

**R11. GAP/WORDING (F05).** The number does not need constant Yukawas (F04 item 4 says so). It does need the error level, fixed particle numbers, constant M and the unverified solar term. Replace the second and third sentences of the quoted proposal with:

> Timing the Moon's orbit with atoms bounds one such change today, that of the nucleon mass in Planck units, if the drift is slow, uniform and unscreened, gravity is Einstein's and particle numbers are fixed: d ln(m_N/M)/dt = (-2.5 +- 4.8) x 10^-15 per year (1 sigma; the handling of the Sun's mass loss in the lunar fit is not verified). This is the known lunar limit on G m_N^2 in other words, and it does not show that any such change exists.

**OK.** F01 table and Nordtvedt reduction; F02 data, signs and error propagation; the size of the solar term; F03 thresholds 0.0022 and 0.009, factor about 30, matter-era check; F04 items 2 to 4.

## Weakest step

The lunar number rests on a published fit whose treatment of G M_sun was not read. The estimate (a tenth of the error) is reasonable but is not a refit.
