# R428 · Fresh reading of the corrected STO text

E-383 · 2026-12-25 · [plan](PLAN.md) · [edits](edits.json). Not blind. One worker, not reviewed. STO tree at 0d916c3 (base 27f8d868), read only.

**Verdict.** Ready after the edits. The recomputed numbers agree. 14 replacements; each old text occurs once. On a partial copy with them applied, `test_proofs.py` and `test_quadratic_field.py` gave 140 passed, 1 failed (links to the absent `docs/material-time`).

## Must fix

1. A lost condition. `theory.md` ("The closure, read through the clock") and `bridges.md` section 6 say that under sequestering Λ is set by the ticking of matter. That holds for ΔΛ = 0 only; the theory's base form now has ΔΛ free.
2. `bridges.md` section 3: "a cosmological one needs a switch-off and a tuning" holds for a linear coupling only (N12).
3. `README.md` ("F2 cannot") and `theory-space.md` 6b ("a half that cannot (L7, L10, L11)") contradict L11, where two residents meet both conditions.
4. `FINDINGS.md` STO-CORR-01 does not say that the T = 0 clause of O2 is withdrawn, gives the wrong reason for "bounded size", and omits the changed O4, the √2 correction of N4 and N10, the linear-coupling limits and the common-change paragraph.

## Should fix

Six: the E8b condition in `correspondence.md` section 2; H8's assumption beside 0.42 % in `theory.md`; "the only place" and "(O1, O2)" in `bridges.md`; a stray bold marker in `theory.md` (older); one label in `tools/figures.py` (redraw the figure after it).

## Old numbers

All history; keep. 8.4e-17 in `FINDINGS.md` appears only as "instead of". In `quadratic_field.py` and its test it is the input of the registered prediction, with the rescoring beside it. In `plan.md` it is an expectation marked "kept as written". The old mass window, "about 3 years", "38 times", "10⁴ times" and "2.9 and 1.3 times weaker" in `plan.md` and `review.md` are dated entries. The committed figures were redrawn on this branch.

The Yb⁺/Cs potential-coupling row (1.0 × 10⁻⁶) was not moved to α fixed; R316 gets 9.6 × 10⁻⁷, so the printed bound stays true and L9's 4·10⁵ does not change in substance.

## Read and not read

Read in full: `README.md`, `summary.md`, `theory.md`, `theory-space.md`, `correspondence.md`, `bridges.md`, `decision-o5.md`, the diff outside `docs/figures`. `plan.md`, `review.md` and other files: searches and selected passages only. Recomputed: the drift bound, the two N6 ratios, the free-field window; N4 and N10 by hand.

Not checked: the full test suite, the document build, figures as images, outside papers, the EUREKA sources behind the added limits (R309 to R348, R425), and the proof code outside the diff.
