# R607 · Source audit of P189 and the R607 notes

27 December 2026. Targets: `papers/P189/paper.tex` and the notes in `experiments/R607`. STO was read at `27f8d868ed16cc121bd908dd641cb5859611d6a4`, which is the checked-out submodule commit. Web requests carried only public identifiers and titles.

No imported measured value in the paper was found to be wrong. The main faults are two wrong arXiv identifiers in the notes, an example aperture that excludes the real deuteron, and some attribution and citation precision.

## Ranked findings

### 1. High: two arXiv identifiers point to unrelated papers

`D2-02.md` line 39 and `review-motion.md` line 11 cite:

| Cited as | Identifier used | What that identifier is | Correct identifier |
|---|---|---|---|
| Gupta et al., sodium recoil contrast | `physics/0209047` | Kuznetsov, vortex line representation in fluid flows | `cond-mat/0202452` |
| Landhuis et al., hydrogen 2S decay | `physics/0301035` | Zondy, optical parametric oscillator stability | `physics/0210019` |

All four documents were downloaded and their title pages read. `experiments/R605/D2-05.md` already has both correct identifiers. The rate 8.2 s^-1 and the 122 ms lifetime are in `physics/0210019`. The `review-motion.md` sentence "I could not freshly authenticate the linked manuscripts" is consistent with the error having passed unchecked.

Correction: replace both identifiers, recheck the page anchors against the right papers (R605 uses pages 4 and 14 for Landhuis), and record a dated correction.

### 2. High: the numerical example excludes the measured deuteron

Paper line 101 uses `[m,M]=[1.975,1.995]` and section 5 speaks of the "2 percent design". With the CODATA 2022 table values m_d/m_p=1.9990075012699(84) and m_p/m_e=1836.152673426(32) (arXiv 2409.03787), T=(m_d+m_e)/(m_p+m_e)=1.998464. `D2-02.md` gets the neutral ratio 1.9984640 from its own engineering labels. Both lie above M=1.995.

The quoted E*=1.16745e-11 reproduces, but it applies to a hypothetical nucleus. With the same x, A, C and `[1.998,1.999]`, formulas (8)-(10) give E*=2.807e-11 and condition (8) holds. This recomputation was not added to the replay. `review-paper.md` (parallel work) reports the same problem.

Correction: say next to the number that the aperture does not contain the measured deuteron, or price one that does and add it to `check.py`.

### 3. Medium: "one ratio" is not a separate STO claim

Paper line 25 says, after citing A-S1, that "the separate claim that one ratio controls material derivatives allows a curved response for each species". At the pin, the one-ratio result is S2, derived for m=a Lambda + b v. `docs/theory.md` states it conditionally: "If mass has two origins, everything observable ... is one field". A search of the tree for two-origin, A-S1, composition and atom or excited-state wording found no independent one-ratio premise that keeps the response curved.

Correction: present it as a weaker premise that the paper introduces for comparison, not as an STO statement. For example: "A weaker reading, which STO does not state separately, keeps only one driver and allows curved responses."

The paper is right that STO does not assign fixed coefficients to prepared excited occupations. The nearest statements are E6 and E6b (a bound clock in an energy eigenstate reads its whole mass) and material-time notes that use M + Delta E/c^2. Neither gives fixed a, b per state. S4 is about Compton rates proportional to mass, not optical transition frequencies. Citing E6b would help the reader, as `D5-03.md` does.

### 4. Medium: N1 is cited but its condition is missing from the text

Reference [1] cites N1, and the body never uses it. N1 is the identification with Damour and Donoghue "with alpha fixed and every fermion mass following v". Section 4, "Electromagnetic drift", varies alpha. That is outside N1, as `D5-03.md` correctly says.

Correction: add to section 4 that STO's N1 mapping holds alpha fixed, so the drift rival tests a release of that condition and is not an STO prediction.

### 5. Low to medium: CODATA equation range

Paper line 140 cites "Sec. III, Eqs. 27-31". In arXiv 2409.03787, Eq. (27) is Delta E_ii' in the preceding molecular section. Section III.A.1 starts the Dirac formulas at (28). The finite nuclear mass formulas are (30) for hydrogen and (31) for deuterium.

Correction: "Sec. III.A.1, Eqs. (28)-(31)". CODATA's expressions include relativistic mass corrections. The paper's exact 1/4 ratio between 2S and 1S binding is the leading term only, which the paper already states.

### 6. Low to medium: provenance of the Earth bound

Paper line 130 gives |Delta ln x| below about 1.72e-21 "under the N2 calibration".

- STO states the shift bound in N3 (1.7e-21), derived from the N2 rate. It is a bound on ln(v/Lambda_QCD), not on ln x.
- The digits 1.7176e-21 come from the EUREKA replay in R598 (D=2.4678e-12 times U=6.96e-10, a 2 sigma charge-model ceiling).
- For x, the factor is 1 minus the proton's Higgs fraction. With STO's 0.048 this gives about 1.64e-21, so 1.72e-21 is conservative.
- STO L9 says the bound is valid only for a field sourced by gravity.

Correction: cite N2 and N3 plus R598, and say "gravity-sourced".

### 7. Low: wording and units

- Line 25 says Lambda and v "have mass units" but never names them. STO: Lambda is the strong-interaction scale and v the Higgs vacuum value.
- Line 127: both measured values are hyperfine-centroid values. Say so, since j = b - a is a difference of centroids. The 2011 value is 2 466 061 413 187 035(10) Hz.
- Line 127, "different histories": arXiv 1107.3101 says its beam apparatus was used before, citing the 2010 isotope paper. So the runs differ but the apparatus is shared. No joint covariance is claimed or available here.
- Line 101: E is a half-width on F=(Q-G)/beta. The level shift is 3 beta E/4 per U_H (`D5-01.md` L1). The paper should say this, and state the beta used elsewhere.
- Line 141: "Eq. 5" matches arXiv 2209.15487. The journal numbering was not checked.

## Checked and found consistent

| Item | Result |
|---|---|
| A-S1: m=a Lambda + b v, a,b >= 0 | matches `proofs/scale.py` |
| S2, S3, S4 and N1, N2 exist with the content the paper needs | yes, apart from findings 3, 4 and 6 |
| D minus H 1S-2S 670 994 334 606(15) Hz, PRL 104, 233001 | matches the abstract (OpenAlex copy); sign D minus H positive |
| H centroid 2 466 061 413 187 035(10) Hz, p. 4 | matches arXiv 1107.3101 |
| H spin correction +310 712 229.4(1.7) Hz | matches p. 2-3 text; added to the F=1 line |
| D minus H spin term -215 225 596.5 Hz | arithmetic and sign consistent with the H value and the D intervals in `physics/0405058`; the 2.9 Hz width and thesis table not checked |
| Two-photon total transition equals the rest gap, j/2 = 335 497 167 303 Hz per photon | consistent for counter-propagating photons at rest |
| eta(Ti,Pt)=[-1.5 +/- 2.3 +/- 1.5]e-15 | matches Eq. (5), p. 5 of arXiv 2209.15487 |
| D=sqrt(M^2c^4+P^2c^2)-Mc^2 gives P=sqrt(2MD+D^2/c^2) | units and sign correct |
| Unbound-sum ratios in (5) and rows (4), determinant +4/3 | consistent |
| Contact 1.16745e-11 for the printed inputs | reproduces (1.167447e-11) |
| Yb+ q and wavenumbers (-63752, 21419; 11438, 22961), k=-6.949 | match Table I of `0805.0462` |
| Lange et al. ratio drift -6.8(7.5)e-18 per year | matches `2010.06620` |
| Deuterium 410 microsecond delay | present in `physics/0405058`, including Table I |

## Not opened or only partly checked

- Parthey et al. 2010 full text: not opened. APS, MPG, CORE and Scholarsmine refused automated download (403). Only the abstract was read. Its reference chain, hyperfine prescription and state selection are unverified.
- Parthey thesis (edoc.ub.uni-muenchen.de): timed out. "Table 4.1, pp. 25-26" in `D2-02.md` is unverified.
- Journal versions of Parthey 2011, Touboul 2022 and CODATA 2022: not opened; arXiv versions were used.
- R603-R606 dossiers: only specific imports were checked (Earth bound, contact transcript values, spin arithmetic, identifiers). This was not a full audit of those dossiers, including the R303 pion exception cited in `D6-01.md`.
- The mathematics of the theorems was not audited here. See the other R607 reviews and replay.

Only this file was written. No state-changing git command was run.
