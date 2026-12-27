# R612 review (2026-12-27)

Referee reading of PLAN.md, NOTES.md, CARD.md, check.py and RUN-001.md. check.py was replayed (PASS; SHA-256 matches RUN-001). No other file was edited.

## MUST

**M1. The converted thawing errors are wrong.** S8 (arXiv:2504.15190v3, Figure 5, page rendered and read) prints 10^6 Omega_Ki = 7.3 +3.0/-3.4. That converts to 10^3 Omega_K0 = **3.3 +1.35/-1.5**, not 3.4 +1.8/-1.6.

- check.py itself prints 3.29, 1.35 (for 3.0) and 1.53 (for 3.4).
- The value 3.4 and the error +1.8 match `decision-o5.md`. That file gives the upper error as +3.9 (3.9 converts to 1.76), which S8 does not print. So "It agrees with the text's own conversion" is not an independent check. The input text's +3.9 should be reported to its owner.
- The thawing row in check.py types in 3.4, 1.8, 1.6, not its own conversion. The tolerance of 0.1 on the conversion line hides the gap.
- Change the values in the NOTES table, the forecast section and check.py. The distance stays 2.15 SE.
- At sigma = 0.0011 (the BAO-only forecast) the centre 3.29 gives **2.99 SE, not 3.1**. The check.py line "thawing centre gives 3.1 SE" and "error falls to about 1.1 or less" are at the knife edge. Only the errors with broadband power (0.0009, 0.0007) clear 3 SE with any margin.

**M2. CARD row 4 is false.** It says the limit is "between about 0.01 % and 1.4 % wherever closed space is still allowed". The note's own table has 3.0 % (CMB alone) and 17 % (DESI alone, w0-wa), both with closed space allowed. NOTES Verdict 5 keeps these two exceptions; the card drops them.

**M3. The floor is misquoted.** S16 gives sigma(Omega_K) about 1.5 x 10^-5 as the cosmic-variance noise. It then says model confusion is unavoidable at |Omega_K| about 10^-4 for "strong" evidence, and: "We adopt this more stringent value as the 'curvature floor'." Its abstract also puts the floor at about 10^-4.

- CARD's "Curvature smaller than about 0.000015 can never be measured" turns a one-sigma noise into a detection limit. It is also about seven times below the source's floor.
- NOTES' "a few times 10^-5" also needs correction. H8 at 10^-4 reads about 0.014 %, not 0.002 %.

**M4. The thawing model does not contain the closure's fading field.** S8's realistic model has constant Gamma = 5, that is V proportional to phi^(-1/4) (n = 1/4).

- It never crosses w = -1.
- Its potential is positive everywhere, with no negative constant. The dark energy does not decay before a turnaround, there is no turnaround, and the acceleration goes on for ever (my reading of an inverse power law).
- So it is not "a model class that contains the closure's own dark energy" (the plan's wording), and the table's "(contains the fading field)" is wrong. NOTES' own limit says no thawing class includes a collapse.
- Call it a proxy that matches the closure's field over the observed past at best. Then say that no fit read here contains the closure's dark energy in the strict sense. "No fading class reaches 3 SE" still stands.

## SHOULD

1. **K2 and the plan's rule.** The plan's rule, read literally: 3 SE against in a class containing the closure's dark energy. CPL gives 3.1 / 4.3 / 3.9 SE against no crossing (S10 Table I, as reported; I opened S10's abstract and confirmed the range 3.1 to 5.2), so the threshold is met for w >= -1. The note set this aside. That is a departure made after the values were seen.
   - The substance is defensible. w >= -1 is an assumption of the minimal version only, and the significance holds only inside CPL.
   - NOTES says this once. CARD says "Not firmly yet" and never says that the line fixed in advance was crossed inside that formula. Add that sentence.
   - The support is thinner than written. S8 fits Pantheon+ only, so nothing read answers the 4.3 (Union3) and 3.9 (DESY5) cases.
   - DESI (2503.14743, section VI.E) does say "the apparent crossing in the w0 wa parameterization may be spurious to match observables". The same passage says flat algebraic thawing is "considerably less favored" than w0-wa, and that matching it needs fine tuning or data-informed priors.
   - S10 concludes that the data favour a real crossing. NOTES does not report that conclusion.
2. **What S8 does not say.** Add these to the limits:
   - S8 prints no Omega_K0, no initial redshift and no significance for curvature. It only calls the model "open".
   - It uses "data-informed priors" on Omega_Ki and does not print them. This could move the number that matters most.
   - The posterior is not Gaussian, and the two-dimensional 95 % contours reach about zero. "About 2 SE, our conversion" is fairer than "2.1".
3. **2027.** The Fermilab sentence is about "first dark energy results". It does not promise a curvature or broadband-power analysis. The 2016 errors 0.0009 and 0.0007 need broadband power, so "2027" and "3 SE" may not arrive together.
4. **Omitted value.** ACT's appendix prints Omega_K = 0.0018 +-0.0011 (P-ACT-LBDR2, LambdaCDM + curvature, 1.6 SE). It is not counted under the plan, so no verdict changes.

## Holds

**S8.** Dinda and Maartens. Data: DESI DR2 BAO + CMB + Pantheon+. Printed: 7.3 +3.0/-3.4; Omega_ri = 0.2440 +-0.0015; ln L(oTQR) - ln L(flat w0-wa) = -0.03. The abstract says the crossing is an artifact of the parametrisation. Omega_K0 is not printed.

**My conversion.** Omega_K0 = (Omega_Ki / Omega_ri) Omega_r0 (1+z_i)^2 is correct. With h = 0.6785, Omega_r0 = 9.08e-5 and z_i = 1100: 3.29 +1.35/-1.53 (x 10^-3), 2.15 SE toward open. z_i follows from Omega_ri only once Omega_m0 is chosen: Omega_m0 = 0.30 / 0.31 / 0.32 gives 1+z = 1066 / 1102 / 1137 and a centre of 3.09 / 3.30 / 3.51. The ratio to the error does not move.

**Curvature values re-opened** (10^3 Omega_K), all matching:

- DESI DR2 Table V: CMB -10.7 +6.4/-5.3; DESI + CMB 2.3 +-1.1; w0-wa 1.1, 0.6, 0.8 (+-1.3); DESI alone -2 +-56.
- SPT-3G eqs. 85 to 87: 4.0 +-2.0, 5.1 +-1.7, 2.7 +-1.2. Table VIII: 0.4 +-3.1 and -1.8 +-2.5.
- ACT: 1.9 +-1.5; m_e fits -3.1 +-3.7 and 0.8 +3.2/-3.6.
- DESI Lya: 2.1 +-1.1 and 2.2 +-1.0.
- Planck eq. 47b: 0.7 +-1.9.

**Sign.** Positive Omega_K is open: DESI eq. 3 uses sinh, and ACT states Omega_k > 0 is open.

**Row H8.** u* = 0.0042 x 0.6889 / 0.0031 = 0.933. Recomputed: DESI + CMB + Pantheon+ w0-wa, 0.938 x 0.0015 / 0.687 = 0.205 %; P-ACT-LB with m_e, 0.938 x 0.0105 / 0.69 = 1.43 %; CMB alone 3.04 %. 1 - Omega_m - Omega_K is the right denominator where printed. For w0-wa it stands in for "Omega_Lambda", which H8's assumption carries.

**K2 numbers.** Delta chi^2 penalties 7.8 / 10.5 / 7.8 (S2 Table III).

**Forecast.** S11 Table 2.9 is the collaboration's own: 0.0011, 0.0009, 0.0007, with Planck, 14k deg^2. The text ties curvature to the DETF model with w0 and wa, not to a thawing field, as NOTES says.

**Date.** news.fnal.gov, April 2026: "the first dark energy results from DESI's full five-year survey expected in 2027" (read through the fetch summariser).

**CARD wording.** No sentence says the hypothesis is supported, refuted or in trouble. It reports distances and conditions. Faithfulness fails at M2, M3 and SHOULD 1.

## Fail condition

"No requirement has a threshold that planned data can reach" is **not met**, so the card may say there is a dated test, with these conditions:

- It is conditional on the outcome. 3 SE is reachable only if the true Omega_K is at least about +0.0021 to +0.0033. For a flat or closed universe it never is.
- Under the strict class wording (M4), the model in which the test would be passed still has to be fitted.
- The date is for first dark-energy results, not for a stated curvature error (SHOULD 3).

K3 and K5 are correctly listed as undecidable and not counted.

## Not checked

- S7 (varying electron mass preprint), S9 (eq. 4.10), S13, S14, S15 and the ESA release dates.
- S10 Table I entry by entry, and S4 section 5.2.2 in full.
- Waterhouse and Zibin 2008.
- The proofs behind H1 to H13. Only the text of the rows was read.

Opened: arXiv PDFs 2504.15190, 2503.14738, 2503.14743, 2506.20707, 2503.14454, 2607.27410, 2506.19053, 1807.06209, 1611.00036, 1604.01410 (the relevant passages only); the Fermilab news page; one web search for the date.
