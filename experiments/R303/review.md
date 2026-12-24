# R303 · independent review of D6

2026-12-24. Reviewer run. I derived the five response vectors before opening the cards, notes and check; they agree with the cards. `check.py` replays: PASS R303. STO text read at the pinned checkout.

Sources opened for this review: arXiv:1007.2792 (Damour and Donoghue, PDF text), arXiv:2411.04268 (FLAG review, PDF text, section 10.4.4), arXiv:1406.4088 (Borsanyi et al., PDF text). Berengut et al. (arXiv:1301.1738) was not re-opened.

## Findings

**1. ERROR · f_p = 0.048 is not the f_p the cards define (D6-01 value and prose; all uses of the number).**
The cards define f_p = d ln m_p/d ln v at fixed three-flavour Λ and fixed Yukawas. Then m_s moves with v, so f_p = (sigma_piN + sigma_s)/m_p at leading order (Feynman-Hellmann). The 0.048 is the u, d term only: Damour and Donoghue eq. 64, sigma = 45 MeV. Their footnote 11 and appendix (sec. 10) say the strange term is absorbed in the chiral-limit mass because it is isospin-blind and does not violate the equivalence principle. That reason does not apply to m_e/m_p.
FLAG averages (arXiv:2411.04268, eqs. 444 to 447):

| N_f | sigma_piN (MeV) | sigma_s (MeV) | f_p = sum/938.27 (errors added in quadrature, my arithmetic) |
|---|---|---|---|
| 2+1 | 42.2(2.4) | 44.9(6.4) | 0.093(7) |
| 2+1+1 | 60.9(6.5) | 41.0(8.8) | 0.109(12) |

So 1 - f_p is about 0.89 to 0.91, not 0.952. The symbolic responses are unaffected.
Fix: in D6-01 "why" replace "fp = 0.048 is quoted in STO bridges (N5) from Damour and Donoghue and counts u and d quarks only" by "STO bridges (N5) quotes 0.048 (u and d sigma term only). With the strange quark, which also follows v, FLAG sigma terms give fp about 0.09 (2+1) to 0.11 (2+1+1)." In NOTES F01 replace "Memory, not opened: ... Not used on the card." by the table above. In F03 say that B_d/m_p = -0.91 and B_d/m_e = -1.86 use the u, d value; with f_p = 0.093 the first is about -0.95.
Transfer note for the STO author: N5 uses d ln(m_e/m_p) = 0.952 d ln(v/Lambda). Its own premise (every fermion mass follows v, N1) includes m_s, so the factor is about 0.91 (or 0.89). Bounds converted through m_e/m_p (Yb+/Cs, quasar H2) would weaken by about 5 to 7 per cent. The CMB row varies m_e alone and its number does not change, only caveat (ii). N2 (free fall) is a composition difference, where the strange term largely cancels, as Damour and Donoghue argue.

**2. GAP · the pion exponent 1/2 has the same omission.**
B and f_pi/Lambda are "pure numbers in the chiral limit" of u, d only. In a three-flavour Lambda they depend on m_s/Lambda, which follows v and is not suppressed by m_u, m_d. So 1/2 is the two-flavour leading order at fixed two-flavour scale.
Fix: add to NOTES F02 limits and to D6-02 "held": "dependence of the condensate and f_pi on the strange mass neglected". Same sentence applies to the constant matrix element behind q in D6-05.

**3. GAP · D6-05 carries no uncertainty, and a second source was available.**
BMW (arXiv:1406.4088): QCD 2.52(17)(24), QED -1.00(07)(14) MeV; with the measured difference, QCD/QED = -2.49(23)(29). That gives q/(q-e) = 1.67 (about 1.54 to 1.89) and e/(q-e) = 0.67, against 1.59 and 0.59 from Damour and Donoghue eq. 67.
Fix: in D6-05 "why" write "about 0.6 to 0.7 (e = 0.76 MeV from Damour and Donoghue eq. 67; lattice BMW 2015 gives a QCD/QED split that implies 0.67)". The source tension with delta = 3.1 MeV is real: their eq. 64 coefficient 0.0017 equals delta/(2 m_N), so the reading of delta in the note is consistent.

**4. WORDING · symbol clash with D8-04.** Here q is the quark part in MeV; in D8-04 q is the share. D8 q = q/(q-e) of this card, about 1.6 to 1.7. Fix: state this in both notes.

**5. OK · muon lifetime.** tau is (-1,0,0). nu_opt tau is zero; m_mu tau is a pure number; nu_Cs tau is (1-f_p+k_g, f_p-1-k_g, 0); m_mu tau = 1536 pi^3/y_mu^4 is correct. The card says openly that the movement belongs to the clock. By the precedence rule with the SI second as the stated reference it is RESPONDS. The reference is a choice; against an optical clock the card would not respond.

**6. OK** · response vectors and sum rule on all five cards; GMOR scaling at the stated order; deuteron algebra; reader "matter".

**7. WORDING** · D6-01 has no "silent_on". STO gives the form a Lambda + b v as a premise but not the value of f_p.

## Verdicts

| Card | Final status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D6-01 | RESPONDS | "the value of fp, a QCD matrix element" | accept after fix 1, 7 | accept after fix 1 |
| D6-02 | RESPONDS | "chiral symmetry breaking and the relation itself" | accept | accept after fix 2 |
| D6-03 | RESPONDS (rests on outside theory, k_d != f_p) | "the nuclear force, so the value of kd" | accept | accept (number note in fix 1) |
| D6-04 | RESPONDS (against the SI second only) | "the weak interaction (Fermi theory)" | accept | accept |
| D6-05 | RESPONDS | "the isospin split of the nucleon and its electromagnetic self-energy" | accept | accept after fix 3, 4 |
