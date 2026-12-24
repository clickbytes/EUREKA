# R334 review 1

2026-12-24. Independent reviewer 1. I derived the end behaviour, the logarithm, the identity, the frozen-bang case and the past bound before opening NOTES.md, check.py, RUN-001.md and sources.md. I had read PLAN.md and R333 F04 first. `check.py` ends with `PASS R334`.

## Own derivation, in short

- Ends a -> 0 with H^2 ~ a^-n: dust and radiation ends converge (dt ~ a^(n/2-1) da). Kinetic (n = 6): the integral of a^3 R dt is -sqrt(6) |P| ln(a1/a_cut), with P = a^3 phidot. n > 6 (w > 1): diverges as a^(3-n/2), negative.
- (a^3 phidot)' = -a^3 V' gives the integral of a^3 V' dt = P_bang - P_end.
- A frozen bang (P_bang = 0) with a kinetic collapse is allowed: P_end = -∫a^3 V' dt. So one convergent end is possible for a slope, but not two.
- Cut ends: eps ∫a dt = ∫a a'^2 dt + (positive boundary term) >= (past part).

All agree with the notes, except the number 0.483 as a bound for the class.

## Findings

**1. ERROR (F04 item 2, and F02 "M >= c = 0.483").** 0.483 is the past integral for Omega_m = 0.315. R333 F04 allows Omega_m from 0.29 to 0.345. My quadrature of ∫0^1 a a' da:

| Omega_m | field as Lambda | field share negative as far as F04 note 7 allows |
|---|---|---|
| 0.29 | 0.474 | 0.453 |
| 0.315 | 0.483 | 0.464 |
| 0.345 | 0.493 | 0.476 |

(eps up to 0.0031 changes the third digit by less than 1.) So 0.483/eps is not necessary for every history of the class. Replacement for item 2: "∫a dt >= c/eps, with c >= 0.45 for the whole match of R333 F04 (c = 0.474 if the field energy is never negative in the past; 0.483 for the LCDM proxy with Omega_m = 0.315). At eps = 0.001 this is at least about 450 Hubble times." In the premises replace "R325's LCDM past" by "a past no slower than the slowest one allowed by the match". Item 3: add "computed for the LCDM proxy with Omega_m = 0.315; not recomputed over the class". In F02 use c ~ 0.45 (the K threshold becomes 0.019, still "about 0.02").

**2. GAP (F02, "K is unknown").** This is true for the collapse, not for the bang. F04 note 7 makes the field share below 1 per cent for a < 0.15, except above 1e10 times today's density. At that density a = 3.8e-4. If the field's kinetic energy is at most its allowed 1 per cent there, then K_bang <= 6e-7. Premises: U is not strongly negative there, and V' adds nothing important to a^3 u before that time. Then the bang part of the cut dependence is at most about 24 K = 1.4e-5, negligible against G >= 0.45. Replacement, add after the K paragraph: "For the bang the match limits K: under note 7 of R333 F04, with U >= 0 and V' negligible before a = 4e-4, K_bang is below 1e-6. The cut dependence that matters is then at the collapse."

**3. GAP (F02, the split with a1 = 1).** "D = (K/6) ln(X/K^2) (with a1 = 1)" treats everything below a = 1 as kinetic. For a matched bang that is false, and then "M >= 0.483" counts the past twice or not at all. The change of D with X is right for any a1. Replacement: "a1 is where the kinetic regime starts; for the bang it is far below 1 and the past integral belongs to M. The table takes a1 = 1 as a bookkeeping choice, so only its last column (the change) applies to a bang."

**4. WORDING (F03 and F05, "monotonic").** The argument needs V' of one sign and nowhere zero. A monotonic potential with a flat part can escape it. In F05 replace "for monotonic potentials that is always" with "for potentials with bounded slope that never vanishes that is always".

**5. WORDING (F03, frozen bang).** The identity does not forbid one convergent end, and this is the relevant case. Add: "A bang with the field held by friction (P_bang = 0) converges. For a strict slope the collapse then has P_end = -∫a^3 V' dt != 0, so only the collapse needs the cut."

**6. WORDING (F02, last line).** "J falls steadily with ln X" holds only for cuts inside the kinetic regime. Replacement: "Once both cuts lie in the kinetic regime, J falls steadily with ln X, so it vanishes for at most one such cut."

**7. OK.** The identity a^3 R = 6[(a^2 a')' + a(k - a'^2)], the end table and its signs, the -K ln coefficient, the D numbers and the slope 24.1, the conservation law, the fixed points and their stability (with |x| >= 1 for negative V), the convergent dust-radiation example and its sign Lambda + V < 0, and the K0 wording.

## Verdict per target

| Target | Verdict |
|---|---|
| F01 | pass |
| F02 | pass after findings 2, 3 and 6 |
| F03 | pass, with findings 4 and 5; the one-number tuning is rightly marked as argued only |
| F04 | **correct the number (finding 1)**; the inequality itself is proved |
| F05 | pass, K0 within limits (finding 4) |

Not checked: STO H9 to H13 and R325's time bound of 2900 Gyr (only its premises were read by grep); inhomogeneity near a collapse. No conclusion about STO is drawn from this run by me.
