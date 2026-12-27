# R607 · Review of the revised P189

Internal AI review of the revision made after [review-paper](review-paper.md) and [review-sources](review-sources.md). Read: `paper.tex`, all seven rendered pages, `final-equations.tex` and its PNG, `registry.json`, `README.md`, `check.py`, `results.txt`, `RUN-001.md`. Reviewed SHA-256 prefixes: paper.tex `f068d242`, final-equations.tex `cd07f09b`, check.py `83b967d7`, results.txt `a6f397ac`. No human physics review. `check.py`, `tools/check.py` and `tools/render.sh` were not run here; the stored transcript was read.

## Verdict: PASS WITH CORRECTIONS

The serious findings of both reports are addressed and no error was found in the theorems. Fix N1 to N3 before release. The others are small.

## Status of earlier findings

### review-paper.md

| # | Finding | Status | Remaining |
|---|---|---|---|
| 1 | Reproduction record missing | Resolved | The paper names the script but no command or commit. |
| 2 | Aperture excludes the real deuteron | Resolved | F05 and section 5 still refer to the old design (N6). |
| 3 | Fixed alpha and beta precision | Resolved | |
| 4 | Decision sheet not self-contained | Mostly resolved | See N8. |
| 5 | Role of S <= 1 | Resolved | |
| 6 | Free nuclear ratio wording | Resolved | |
| 7 | Symbol clashes | Partly | See N7. |
| 8 | Undefined statements in section 5, uncited references | Resolved | The Earth sentence has new faults (N2). |
| 9 | Template sections | Partly | No unit or parent annotations; numerical verification gives no command, residuals or tolerances. |
| 10 | Layout | Resolved | No clipping or overlap on pages 1 to 7. |
| 11 | Smaller precision points | Resolved | |

### review-sources.md

| # | Finding | Status | Remaining |
|---|---|---|---|
| 1 | Wrong arXiv identifiers | Partly, recorded | NOTES records the correction. D2-02 line 39 and review-motion line 11 keep the wrong identifiers; page anchors not rechecked. |
| 2 | Aperture | Resolved | |
| 3 | "One ratio" attributed to STO | Resolved | |
| 4 | N1 fixed alpha | Resolved | |
| 5 | CODATA equation range | Partly | N1 below. |
| 6 | Earth bound provenance | Partly | N2 below. |
| 7 | Wording and units | Mostly resolved | The level-shift sentence lacks units (N4). Journal numbering of Eq. 5 still unchecked. |

## New or remaining findings

### N1. Medium: reference [4] points to the wrong place for what it supports

"arXiv 2409.03787 (mass ratios; Sec. III.A.1, Eqs. 28-31)". The paper cites [4] only for the neutral ratio 1.998464. According to source finding 5, Eqs. (28)-(31) are level-energy formulas, not mass ratios. Cite the table of adjusted constants for m_d/m_p and m_p/m_e. State that 1.998464 is (m_d/m_p + x)/(1 + x). The table number was not looked up in this review.

### N2. Medium: the Earth sentence (page 6)

- "with a two-standard-deviation charge model" is wrong. In `R598/TRANSFER.md` the two standard deviations widen the MICROSCOPE measurement envelope, H = (1.5 + 2 sqrt(2.3^2 + 1.5^2)) 1e-15. The charge difference d is a pinned elemental proxy with no error. That note also says no coverage probability is claimed.
- STO N3 bounds the difference between the Earth's surface and far away. "Across the Earth" and "for the whole radial depth" should say that.
- The premise of one weak, unscreened inverse-distance law from orbit to surface has been dropped. "Sourced by gravity only" does not replace it: R598 shows that a finite range escapes this envelope.
- The step from ln(v/Lambda) to ln x (a proton Higgs fraction between 0 and 1) is in neither cited source. State it in one line.

Suggested: "Under one unscreened law sourced by gravity, an elemental Ti-Pt charge proxy and a free-fall envelope at two standard deviations (R598), the surface-to-infinity shift of ln(v/Lambda) is at most 1.72e-21. Since the proton's Higgs fraction lies between 0 and 1, this also bounds ln x."

### N3. Medium: what the replay does and does not certify

- In `check.py` three expected strings were replaced by computed digits, but the labels still read "printed". `results.txt` now says review-sheet printed `...164988e-11`, review-motion printed v `...122044` and D spin `95486632.8407`. The notes print `...166e-11`, `...7118` and `95486632.9`. Relabel these as recomputed and keep the noted printed values visible.
- The new paper values 2.807e-11 and 2.167e-11, the sheet's 1.167e-11 and the range 3.16 to 6.96 are only INFO lines or sign tests. Add `printed(...)` assertions. The label "final-equations F03 contact: printed 1.16745e-11" is stale, since the sheet prints 1.167e-11.
- RUN-001 gives input hashes for the first run only, and its first-run link to `results.txt` now shows the second run. Add second-run hashes and say that the first transcript is in commit e8339ba.

### N4. Low to medium: the frequency sentence on page 4

"In frequency terms eps_F shifts an optical gap by 3 beta eps_F U_H/4." This is a mass, and it is the D gap (equivalently D minus H), at held G. Write 3 beta eps_F U_H c^2/(4 h_P). At eps_* = 2.807e-11 this is about 127 MHz, which is worth printing.

### N5. Low to medium: registry parent of F03

`registry.json` gives F03 the parents F02 and A03, and the atlas draws F02 to F03. The three-label price does not follow from the four-label theorem, whose premises it does not meet. The parents should be A02 and A03.

### N6. Low: leftovers of the old aperture

- Section 4 still runs the unbounded-derivative escape at T = 1.985 inside [1.975,1.995] without saying that this is the hypothetical aperture. The same argument appears to work at T = 1.9985, since T - 1 - 3s < 0 there too. Either move it or label it.
- "The 2 percent design" (page 6) is never introduced. It means x_i = (.98,1,1.02)/1836.
- "Aperture" means the interval [m,M] in section 3 and the width of the x excursion in "scales as the square of the aperture". Write "excursion" in the latter.

### N7. Low: shared symbols

- S_ij are box radii on page 2 and S is the sum of z_i on page 3.
- On page 1, i labels the state and j the epoch. In (3), i, j, k are epochs and n is the state, and "S_ij < Y_ij" uses i as a row. The sheet shows both conventions under F01.
- M is the mass matrix, the upper threshold and the recoil mass in F07.

### N8. Low: scope lines

- Abstract and README state the four-label result without z_i < 1/2 (m_e < m_p). The proof uses it and S <= 1 does not imply it.
- Sheet F03 omits 1 < m < M and that corrected T may leave [m,M] by eps_T. F05 omits z < 1/4 and the pivot threshold. F06 omits constant T > 1. F01 uses "pass" without saying what is tested, and the table entry "(F01) coefficients" reads as a stray equation tag.
- README "on measured hydrogen and deuterium levels" suggests existing data. Write "on the levels a measurement would have to release".

### N9. Low: housekeeping

`papers/P189/render.txt` is an untracked TeX log; do not commit it. The banner and README are dated 26 December although the text was revised on the 27th.

## Checked and found correct

- Renaming: g_H, g_D, c_0, c_1, e_0, e_1, Delta, eps_p, eps_T, eps_F, q, K and kappa are used consistently in the paper. No leftover old symbol was found in (6) to (12). Registry expressions agree with the paper.
- Converse of (3): for independent positive boxes, weights satisfying (3) give a print of rank at most two. It does not extend to shared corrections, which the paper handles separately.
- S = 1.5 example: T affine in p and F = -(J(p+r)+K) give rank two. The d_i run from 3.166 to 6.957, inside the stated range.
- Contacts recomputed independently at 40 digits: 1.1674470e-11, 2.1673404e-11 and 2.8068599e-11.
- eps_p/p = 1.84e-7 and p = 5.44e-4.
- Digits 1.71758e-21 match R598. STO at 27f8d868 contains E6, E6b and N1 to N3 as cited.
- The paper does not claim a detection, an existing test or external review.
