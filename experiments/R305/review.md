# R305 · independent review of D8

2026-12-24. Reviewer run. I derived the responses and the H3 condition before opening the cards, notes and check. My H3 condition was (1+u) J_1 = 4u J_4; the author's identity turns it into theirs. `check.py` replays: PASS R305. STO propositions E11, L16, D1, G1, H3, A3 and proofs/selfconsistency.py were opened.

## Findings

**1. OK · H3.** H^2 = (1+u)/a^3 - 1/a^2 - u, dt = a da/y, 4u J_4 = (1+u) J_1, d(a y) identity, hence 3(1+u) J_1 = 8 J_2: all correct. Independent 40-digit quadrature (mpmath, my own integrand) gives u* = 0.938003606194311760781, matter term 1.938003606, and Lambda/(kappa<T>/4) = 1 there. Domain: for every u >= 0, R > 0 on (0,1) and a = 1 is a simple root, so a turnaround exists.

**2. GAP, closed here · uniqueness of the root (notes say not proved).**
Put t = u/(1+u) in [0,1). The ratio |Lambda|/(kappa<rho>/4) is g = 4 t <a^3>, with <.> the average over a in (0,1) with weight proportional to a^(1/2) (1-a)^(-1/2) (1 + t h0)^(-1/2), h0 = a(a+1). Differentiating the weight, d<a^3>/dt = -(1/2) cov(a^3, h), h = h0/(1 + t h0). Since 0 <= h <= 1/t and a^3 >= 0, cov(a^3, h) <= <a^3 h> <= <a^3>/t. So d ln g/dt >= 1/t - 1/(2t) = 1/(2t) > 0. g is strictly increasing from 0, so g = 1 has at most one root; F changes sign (check.py), so exactly one. g tends to 2 as u grows, consistent with STO's "0 to 2".
Fix: replace the sentence "Uniqueness of the root is not proved here; ..." in F05 by this proof. Elementary; no novelty claim.

**3. GAP · D8-04 freeze-out: the high-temperature rate is not a good premise.** T_f^3 proportional to v^4/M needs Q, m_e much smaller than T_f, but Q = 1.29 MeV is above the freeze-out temperature of order 1 MeV (standard result, source not opened). The full rate is G_F^2 T^5 f(Q/T, m_e/T), and then T_f is not exactly (4/3, 0, -1/3). The note lists this under "left out"; the card does not.
Fix: add to D8-04 "held": "high-temperature weak rate (corrections in Q/T and m_e/T left out, not small at freeze-out)". The T_f, Q/T_f, n/p and Y rows are exact in this model only.

**4. GAP · D8-04 says no number for q is quoted, but R303 has one from opened sources.** q here is q/(q-e) of D6-05: 1.59 (Damour and Donoghue eq. 67 with CODATA), about 1.67 from the BMW split. Then Q/T_f is about (0.26 to 0.34, -0.59 to -0.67, 1/3): the v response nearly cancels, which is worth saying. Fix: add this sentence to F04 and note that D6 uses q for a quantity in MeV.

**5. WORDING · D8-03.** T_rec = alpha^2 mu/(2 y*) and "the logarithm has no response at fixed eta" are correct (same mu in the binding energy and the thermal factor). The only response of T_rec/m_e is the reduced mass, d(1-f_p) with d about 1/1836; against B it is exactly zero. RESPONDS holds for 1+z_rec under fixed T_0/M, and by a very small amount against m_e. Fix: add to "why": "Against the atomic scale the response is only the reduced-mass term, about 1/1836; against B it is zero."

**6. WORDING · D8-05 card.** "held" does not say that dark matter is left out, although <T> contains all matter. Fix: add "all dust taken as nucleons (dark matter response unknown)". Row 1 is twice the D8-01 dust row; the note says it is an identity. Row 2 (the self-consistent number) has zero response; keep both. The status RESPONDS rests on the choice of row 1 as held list, and the note says that the input is not free.

**7. GAP · check.py.** The last block tests only the sum rule and the presence of a dimensionless row, although its comment says "agreement with the values above". The card strings are never compared with the computed vectors. I compared all rows by hand: they agree. Fix: compare them as R303/check.py does, or change the comment.

**8. WORDING · observation 4.** H4 and C3 treating radiation as T = 0 while A3 gives a plasma trace is an approximation of different accuracy, not yet a contradiction. The note's "possible tension" and "not quantified" are fair; do not strengthen.

**9. OK** · D8-01 rows (H/m_e dust, radiation, density parameter, H) and the frame check; D8-02 rows, including molecular rotation and 21 cm with g_p; the held choice a_o/a_e is stated with its alternative, and the line-ratio rows move under either choice; E11 states the common-scale part as quoted; D8-03 rows; D8-04 algebra including 1 - Y/2.
Related, not a finding: N5's quasar H2 row in STO is a measurement of the kind in D8-02 step 5; the note could say so.

## Verdicts

| Card | Final status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D8-01 | RESPONDS | "the field equation behind the law; L16, E7 and T5 assume Einstein's equations" | accept | accept |
| D8-02 | RESPONDS | none (E11 and S2 bear on it) | accept | accept |
| D8-03 | RESPONDS (small against m_e; stated reference T_0/M) | "the Saha equation, thermal statistics and the non-equilibrium kinetics of last scattering" | accept | accept after fix 5 |
| D8-04 | RESPONDS | "the weak rate, the freeze-out criterion, the neutron-proton difference and nuclear reactions" | accept | accept after fix 3, 4 |
| D8-05 | RESPONDS (Lambda/m_e^2; the self-consistent number is blind) | none for the law (STO postulate O5); sequestering and Einstein's equations are imported | accept after fix 6 | accept after fix 2, 6 |
