# R607 · Referee report on manuscript P189 revision 1

[Frozen questions](PLAN.md) · [manuscript](../../papers/P189/paper.tex). Internal mathematical referee report on `paper.tex`, `paper.pdf` (all seven pages inspected) and `final-equations.tex`/PNG. Nothing in the paper was edited. The working tree was changing while this was written, so findings about missing files describe the state at review time.

## Verdict: PASS WITH CORRECTIONS

The central mathematics survives. Findings 1 to 4 should be fixed before release.

What was checked and holds:

- Rows (4) and (5): determinant +4/3, both inverses, T, G = beta p and F = z^2(1 - 1/T).
- Four-label theorem (6), (7): b = 0 branch, D = -1 branch, Vieta relations, sign chain for S <= 1 including S = 1 and D = 0. No counterexample found.
- Gate (3) as a necessary condition. It is also sufficient for positive boxes and positive data.
- Three-label contact (8) to (10): extreme weights, derivative signs on both sides of saturation, the w derivative in both orders of T1 and T3, and the connectedness argument for a negative minimum. An exact-fraction recomputation gives E* = 1.1674470195e-11, and a grid search over (w, T1, T3) found nothing lower.
- Curvature identity (11), drift construction (12) (G and Gx are exactly affine in G, and the alpha slope vanishes at the pivot), the independence of the four functions in F04, and the recoil kick formula.

## Findings, by severity

### 1. High. The reproduction record the paper cites does not exist

Location: page 6, "Reproduction and limitations"; `papers/P189/README.md`; `registry.json` (`"check": "R607"`).

The text says the R607 record "uses exact fractions for the contact, the boundary roots and the error supports". `experiments/R607/` holds no `check.py`, `results.txt` or `RUN-001.md`, so the README command and its Verification link fail. `atlas/README.md` has no P189 entry, so the Dependency graph link also fails.

Correction: add and run the check and the run log, and the atlas entry. Name the command, commit and environment in the paper. Define "boundary roots" or remove it.

### 2. High. The priced aperture excludes the real deuteron, and the paper does not say so

Location: page 4 boxed design, F03, abstract.

The measured neutral ratio is D/H = 1.998464. The design takes [m, M] = [1.975, 1.995]. So 1.16745e-11 is a margin for a hypothetical nucleus and cannot be applied to hydrogen and deuterium as observed. The title and section 1 lead a reader to assume that it can.

Correction: state this next to the number, or price an aperture that contains 1.998464. With the same x, A and C, condition (8) holds for [1.99, 1.999] and gives E* = 2.1673e-11. For [1.997, 1.999] it gives E* = 2.7305e-11. These are referee values and need to enter the check.

### 3. High. The abstract omits fixed alpha, and the design's need for it is not quantified

Location: abstract; pages 4 and 5; F03.

Both obstructions require beta constant, and (12) shows that a drifting alpha removes them. The abstract says only "in the point Coulomb spectrum". In (12) with h = 0.02, ln(beta/beta*) at the ends is of order h^2 = 4e-4. In the F03 design, p = G/beta is held to A = 1e-10 with p about 5.4e-4, so beta must be known to about 1.8e-7 relative at every gate. That condition appears nowhere.

Correction: add "at fixed fine-structure constant" to the abstract. State in section 3 that A includes the beta uncertainty, with |Delta ln beta| below about A/p.

### 4. Medium. The final page is not self-contained and does not follow the template

Location: page 7, `final-equations.tex`, PNG/SVG.

- F01 refers to (3), F03 to (8), (9) and "page 4". These are meaningless on the standalone sheet.
- F03 gives a number without x_i, [m, M], A or C. "Registered lower chemistry design" is internal wording that the paper never introduces.
- There is no comparison table (`templates/PAPER.md` item 14).
- The escapes in the registry as F05, F06 and F07 (unbounded derivative, alpha drift, kick) are absent. The sheet therefore omits the conditions that defeat F02 and F03.
- "All ratios below are dimensionless" sits above F01, where M is a mass.

Correction: print (3), (8), (9) and the design inputs on the sheet, add a short table (model, premises, conclusion, escape), include F05 to F07, then rerender.

### 5. Medium. The role of S <= 1 is left open although a counterexample exists

Location: page 3, F02.

The paper does not say whether sum z_i <= 1 can be dropped. It cannot simply be removed. Take z = (0.30, 0.35, 0.40, 0.45), so S = 1.5, and f = z^2. Let s = p4 + f[123]/f[1234], Q(p) = (s - p) f interpolated as a quadratic, r its larger root (r = 0.27509), and T_i = (r - p_i)/(r - s). Then every d_i lies between 3.16 and 6.96, and (1, T, p, F) has exact rank two (numerical singular values about 3e-16 and 6e-17 against 7.6 and 0.62). This is the construction in `D6-01.md` L7.

Correction: add it to section 4. Say that S <= 1 is a sufficient condition and that some restriction is needed.

### 6. Medium. Wording of the nuclear hypothesis in F02

Location: F02, "Hold positive constant beta, d>1 and four distinct 0<z<1/2. Allow any nuclear ratio at each point."

This reads as one fixed d followed by an unrestricted ratio. The proof needs d_i > 1 at every label (for T > 1 and F > 0).

Correction: "Hold beta > 0 constant and four distinct z_i in (0, 1/2). The d_i > 1 are otherwise arbitrary and may differ."

### 7. Medium. Shared symbols carry several meanings

AGENTS.md asks for each shared symbol to be checked.

| Symbol | Meanings |
|---|---|
| a, b | optical gaps (p. 2); line coefficients T = a + bp (pp. 3, 5); a_i, b_i in (1) |
| M | mass matrix; Hc^2/h_P in Hz; M1, M2; upper threshold; recoil mass |
| H, D | hydrogen and deuterium masses; p gap H; slope D in F = C + Dp; kinetic difference D |
| C | row coordinate (4); intercept in F = C + Dp; half-width on T |
| A | assumption A-S1; half-width on p |
| w | secant weight (pp. 4, 7); zsb/T in (11) |

Correction: rename at least the gaps, the F-line coefficients, the p gaps, the half-widths and w in (11).

### 8. Medium. Section 5 states things the paper neither defines nor derives

Location: pages 6 and references.

- delta_H^a, delta_D^j and delta_H^j are never defined.
- "1.72e-21", "N2 calibration", "single unscreened inverse response" and "bounded proton response" have no derivation and no pointer to R602/R603, where the number comes from.
- "A reader using only integrated forces needs its rest anchors" has no argument or witness in the paper (the witness is in `D2-02.md` L8, L9).
- References [1], [4] and [5] are never cited in the body.
- "Transverse deuteron escape" and "signed audits" are not explained.

Correction: define the symbols, cite the dossier for each imported statement and cite every reference in the text. The entry details of [4] were not verified by this review.

### 9. Medium. Template sections are missing or only implicit

The paper has no assumption IDs (the registry has A01 to A07), no parent or unit annotations, no numerical verification section (environment, commands, residuals, tolerances) and no explicit open-questions section. A short note may combine sections, but the template asks to identify checks that were not performed. Add an assumption list keyed to the registry and a short verification paragraph.

### 10. Low. Layout

- Page 7 has two headers: the running "EUREKA / P189 A FINITE MATERIAL TEST" and, below it, the banner. Both also appear in the PNG. Use `\thispagestyle{plain}` on the final page.
- Page 6, reference [2], the DOI line runs slightly into the right margin. Use `\url` or a forced break.
- No clipping, overlap or broken equation was seen on pages 1 to 6.

### 11. Low. Precision of smaller statements

- Page 2: "With four sites a surviving triple needs the same common plane at the remaining site." The fitted plane is not unique within the boxes, so the four columns must be tested jointly, not triple first.
- Page 2, (3): state that boxes are positive (Y - S > 0), and give the converse, since F01 relies on it ("pass the plane gate when").
- Page 4, E*: the contact is sharp only for independent errors in p, T and F. F = (Q - G)/beta and p = G/beta share G, so with native errors it is a sufficient exclusion margin. Page 4 mentions this only briefly and F03 does not.
- F04: "reproduces the observed levels" should read "reproduces the point-model levels". Nothing was observed on this support.
- Page 5 kick: say that any positive M reproduces the same measured D. "Hide any positive mass" and "the exact relativistic recoil is unchanged" are unclear.

## Scope not covered

STO pins, the content of the external references and the R603 to R606 numerics other than E* were not re-verified. `tools/render.sh` and `tools/check.py` were not run.
