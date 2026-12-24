# R346 · review

2026-12-24. Reviewer. The bound was derived from arXiv:2010.06620 before NOTES.md was opened. Not blind: the order and PLAN.md named both numbers, the doubt and the 67. STO, decision log and check.py output read; R302 and R316 seen only as search hits. Sources re-opened: Lange (results pages), Huntemann 2014 (Eqs. 5, 6 region), Dinh Table II, Flambaum-Dzuba Table III, parts of Flambaum-Tedesco. PDF hashes of Lange, Dinh, Flambaum-Tedesco, Flambaum-Dzuba and Huntemann match sources.md. Not re-opened: Godun, Guena, Filzinger.

## Own derivation

- Lange: d ln(E3/Cs)/dt = -3.1(3.4)e-17; kappa_mu(Cs) = -1; d ln alpha/dt = 1.0(1.1)e-18; kappa_alpha(E3) - kappa_alpha(E2) = -6.95; d ln mu/dt = -8(36)e-18; external term kappa_q(Cs) d ln Xq/dt = 0.14(9)e-16.
- With alpha and Yukawas fixed: d ln(m_p/m_e) = -(1-s) x and d ln Xq = x, so d ln(E3/Cs) = -(1 - s + kappa) x.
- |x| < (3.1 + 6.8)e-17 / (1 - s + kappa) = **1.04e-16** for s = 0.048, kappa = 0.002.
- **8.4e-17 is not right for STO's premises. 1.04e-16 is.**

## Checked: OK

- Signs. d ln(m_p/m_e) = -(1-s) x is right. kappa enters E3/Cs with a minus sign and adds to 1 - s. R = dK a + mu - Q is right.
- The published mu is rebuilt: -31 + 8.8 + 14 = -8.2; error 36.4.
- "Not removed twice": right. s (proton mass) and kappa (Cs nucleus) are different terms.
- Route B, 9.6 and 10.25e-17, inside printed rounding. Spread 1.03 to 1.06; 1.09 for s = 0.09 (memory). check.py prints PASS R346.

## ERROR

**E1, summary point 3.** The value taken out (14e-18) is about 7 times *smaller* than the bound (104e-18). What is 67 times larger is the drift of m_q/Lambda_QCD that this value implies (7e-15 per year). Replace point 3 with:

> 3. STO ties the two to one variable. The removed term, 1.4e-17 per year, then rests on a drift of m_q/Lambda_QCD of 7e-15 per year, about 67 times larger than the bound itself.

**E2, F02, last paragraph.** "It is a correct bound for a model where Xq drifts independently of mu and alpha is free." This is not shown and is doubtful. If m_q/Lambda drifts freely, the proton mass follows it too (s d ln Xq, about 0.048 x 7e-15 = 3e-16 at the Rb/Cs central value, not small), and dividing by 1 - s no longer turns mu into v/Lambda. Replace the paragraph's last two sentences with:

> **N5 as printed** is (8 + 72)e-18 / 0.952 = 8.4e-17. The arithmetic is right. The input is a mass-ratio drift from which an alpha term (8.8e-18) and a Cs quark term (1.4e-17, from a freely fitted Xq) were removed. STO's premises allow neither removal as made.

## GAP

**G1, the summary blames only the quark term.** N5 also inherits the alpha removal, although STO holds alpha fixed. Taking out the quark term alone gives 9.7e-17; the alpha term gives the rest, up to 1.04e-16. Add to point 2:

> The same published number also has an alpha term taken out, which STO's fixed alpha does not allow. The quark term accounts for about two thirds of the change from 8.4e-17, the alpha term for about one third.

**G2, rows that depend on N5.** N6 of STO compares with 8.4e-17 ("about 3 years", "38 times below N5", "2.9 and 1.3 times weaker", "3.9 times weaker"). With 1.04e-16 these become about 2.4 years, 47 times, 2.3 and 1.06 times, 3.2 times (hand arithmetic, linear scaling; the fixed-alpha treatment of N6's own inputs was not checked). Add this list to F03 so that the author sees what else moves. STO is not edited.

## WORDING

**W1, summary point 5.** As printed, the mass-ratio limit gives 8.4e-17, not the same result. Replace with:

> 5. The frequency ratio itself, and the published mass-ratio limit with its quark term put back and alpha held fixed, give the same result within printed rounding. With alpha taken from the E3/E2 data instead, the bound would be 9.7e-17.

**W2, final sentence for STO.** "N5's error" and "too strong" are fair only with the premise named. N5 copied a published limit correctly; the limit answers a slightly different question. Suggested final sentence, at the end of F03:

> For STO: N5's clock entry should read 1.04e-16 per year (1.0e-16) instead of 8.4e-17. N5's arithmetic is right, but the published mass-ratio drift it starts from was corrected for drifts of alpha and of m_q/Lambda that STO's premises exclude or tie to v/Lambda_QCD. The order of magnitude and STO's conclusions from it do not change.

Before using "STO's conclusions do not change", note that only N5 and the numbers in N6 were looked at here.

## Verdict

| Target | Verdict |
|---|---|
| F01 | OK (Godun, Guena, Filzinger rows not re-checked) |
| F02 | OK after E2 and W1 |
| F03 | OK: 1.04e-16 per year, premises P1 to P4. Apply G2 and W2 |
| Summary | fix E1, G1 before use |

Weakest step: kappa(Cs) rests on nuclear model calculations (-0.016 to 0.009 among the later values); it moves the bound by about 3 %, not enough to restore 8.4e-17. This is one of the two reviews a conclusion about STO needs.
