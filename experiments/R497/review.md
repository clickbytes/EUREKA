# R497: hostile merge review of STO aecfff17..c2203aa1

2026-12-25. One AI reviewer who wrote none of the branch. STO read with git only. [check](check.py) (`python3 -B experiments/R497/check.py`, about 1 s, ends `PASS R497`; own integrator, imports nothing). No git writes.

**Recommendation: do not merge as it stands.** The numbers reproduce. Eight wording and process fixes are needed; no rerun.

## MUST

**M1. what-would-refute.md:7-13 presents possibilities as claims of the theory.** The theory does not say that v/Lambda_QCD changes (summary.md:13, "If v/Lambda_QCD varies"), and theory.md:191 says the O6 test "tests the known assumption that only v/Lambda_QCD moves, not anything particular to this theory". The chapter omits this.
Replace the second paragraph by: "The selection rule itself (\"no absolute structure except the causal class\") is a way of choosing theories. No single measurement refutes it. The theory does not say that v/Lambda_QCD changes. The first row below tests the known assumption that only v/Lambda_QCD moves, not anything particular to this theory; the next two rows are possibilities the theory leaves open, and excluding them does not refute it; the global closure is an optional hypothesis." Column head: "What is stated or left open".

**M2. what-would-refute.md:9, "a drift between two optical clocks, which would be a drift of α" refutes.** N1 predicts a small induced drift of α.
"...fits; or a drift of α larger than the small induced one of N1 (seen, for instance, between two optical clocks)". Also "with α and the Yukawa couplings fixed".

**M3. what-would-refute.md:10, "excluded by a factor of 10^5 in free fall" for 1 %.** 10^5 (1 to 4 × 10^5) is N4's figure for **2 %** per reduced Planck mass. It goes as the square: at 1 %, 3 × 10^4 to 9 × 10^4. Premises are missing (excursion, fixed α and Yukawas), and for a free field the exclusion is N7's drift bound, not free fall.
"**excluded**, with α and the Yukawa couplings fixed: a free field by the clock drift bound (N7, at most about 3 × 10⁻⁶); a field that moves by about one reduced Planck mass by free fall toward the Sun (more than 10⁴ times over the limit). Not covered: screening by an unspecified hidden sector and, without decay, excursions of some hundreds of Planck masses".

**M4. what-would-refute.md:11, "or a tighter limit on the field's share of matter" does not refute.** At 0.3 % of matter 7 to 42 % of phases still pass the local tests (R492); the conflict is only through nucleosynthesis, only on average over the epoch at larger C (R496 SHOULD 5; at the upper mass and 3 C_min the lowest shift is 0.84 %, inside the window: check.py), and "not excluded" (R496). The direct refuter is missing.
"a measurement that excludes a 1 % shift at recombination; or a nucleosynthesis calculation with this field, for every allowed C, that contradicts the measured helium and deuterium (for c = 2/7 with Λ_QCD changing too). A tighter limit on the field's share of matter would add pressure but would not by itself refute it".

**M5. what-would-refute.md:12, "the sign of Ω_K depends on the dark energy model used" is false.** decision-o5.md:32 and :37: DESI + CMB give +2.3 ± 1.1 (constant) and +1.1 ± 1.3, +0.6, +0.8 (free), all × 10⁻³, all on the open side. Only the significance changes.
"not refuted; some data lean toward open space, by about 2σ with a constant dark energy and within 1σ with it free".

**M6. theory.md:163, third note (two faults), and the same in what-would-refute.md:11.**
(a) "The newest limit found ... is about 0.85 %" is false: arXiv:2502.04432 (2025), cited two sentences later, is newer and gives 1 to 2 % of cold dark matter; R490 also lists a 2025 quadratic-coupling figure of about 0.5 %. Write: "The limit adopted here, for a field with a free early electron mass, is about 0.85 % of all matter (...)".
(b) "other helium values or nuclear inputs allow it" after "which the helium value of arXiv:2601.22238 disfavours with the response of Feng et al.": with that helium value 1.6 % is above the 95 % edge for all three published responses (+0.48, +0.54, +1.17 %; R496), so other nuclear inputs do not rescue it. Write: "which the helium value of arXiv:2601.22238 disfavours (above its 95 % range with each of three published responses; helium only, our linear arithmetic, EUREKA R496); older or other helium values allow it."
(c) "The published windows hold Λ_QCD fixed and do not apply to c = 2/7" is false: R491 records that Burns et al. (arXiv:2402.08626) let Λ_QCD move as v^0.25. Write: "The window of Feng et al. used here holds Λ_QCD fixed and is not applied to c = 2/7; an analysis that lets Λ_QCD move with v (arXiv:2402.08626) was not converted."

**M7. theory.md:163: the two earlier notes now stand at an excluded coupling and are not said to.** The percentages and "1.2σ becomes about 1.4 to 1.7σ" are at C = 0.25 (and C = 1). Add to the third note after "C ≥ 0.25 rests on the older 3 %.": "So the figures at C = 0.25 in the notes above, including 1.4 to 1.7σ, are for a coupling the newer limit excludes and understate the effect at nucleosynthesis."

**M8. FINDINGS.md STO-CORR-05: its eight EUREKA links point to `blob/main`, and EUREKA origin/main (6f6778b) has none of R490 to R496** (only R486, R489). Commit 97debf81 exists, on origin/research/R490-n12-joint only. Merge EUREKA to main before STO (no text change), or link `blob/97debf81e251a071eb91dd8c7c7283f15c8d46f8/...`.

## SHOULD

1. README.md:114-124 chapter table and the tree at README.md:198-208 lack the new chapter. Row: "| 2a | [What would refute it] (docs/what-would-refute.md) | each claim or open possibility, what would count against it, where it stands |"; tree line "what-would-refute.md  2a what would count against it".
2. Stale without a note: plan.md:344 ("with C ≥ 0.25"), plan.md:346 ("same shift at BBN and at recombination"), plan.md:260 and decision-o5.md:46 ("equivalence-principle bound is not yet shown to hold"). Append: "*Noted (2026-12-25): computed since (row N12 of theory.md, third note): C ≥ about 0.7 to 1.2, free fall is passed only for part of the unknown phases, and the shift at nucleosynthesis is larger than at recombination.*" Also proofs/quadratic_field.py:37-49 (X_MAX = 0.03, "NOT computed"): point to quadratic_medium.py.
3. what-would-refute.md:3, "Each line rests on a row of theory.md or decision-o5.md": the factors 150, 50, 40 to 50 are in neither and are not computed in STO. Add "except the improvement factors, from EUREKA R492 and R496 and not computed here".
4. what-would-refute.md:15: "free fall alone" means improving one test with the other kept. Say "improving free fall only ... or the clocks only (the other test kept)". With no other test the clock factors would be about 73 and 92.
5. what-would-refute.md:17: "at least three probes" is in no row; one fitted number is overdetermined by two. "A drift or free-fall differences seen with at least two probes of different known sensitivity and fitted by one number (this would support the assumption that only v/Λ_QCD moves, not this theory in particular)."
6. what-would-refute.md:19: "Until it does" is wrong; fixing c would not help. "It predicts no size for the shift, so a null result narrows it but cannot end it: a shift small enough passes every test."
7. theory.md:163: after "Every phase passes only for frozen shifts below ..." add "at the least C for that shift"; after "is then at least 1.6 to 1.9 %" add "at that least C".
8. STO-CORR-05, "N12 is the only case described here in which a percent-level shift is not excluded": N4's note leaves screening and large excursions uncovered. "the only case with an explicit model".
9. Tests tie the N12 strings to code, but nothing ties what-would-refute.md (10^5, 150, 50, 40 to 50) or "0.85 %" / "1.3 %" to anything.

## Holds

- theory.md third note: C 0.92 to 1.16 (c = 0), 0.68 to 0.92 (c = 2/7); passing 11 to 77 % and 7 to 38 %; C = 0.25 too small at 1.7 % of matter for both c (0.47, 0.40); 1.6 to 1.9 % during nucleosynthesis; 0.85 and 1.3 % against R490. Safe shifts and first and second notes: checked against the code's output and R492/R496, not recomputed independently here.
- quadratic_medium.py: free-fall condition du/dΦ = 2(c + Q_E)(Cφ/M)², factor 2 right; drift expression right (it samples the quadrant where the two terms add; the difference is of order H0/m, negligible); share is monotone in C and the all-phases condition flips once in the scanned range, so both bisections are sound. `safe_shift`'s docstring could say "free fall and clocks".
- 77 % against 79 %: explained by 2.468e-12 against 2.5e-12 (78.4 % in check.py).
- STO-CORR-05 has all the fields AGENTS.md asks for.
- Attributions (Damour and Donoghue; Fung et al.; Kaloper and Padilla), the local-closure row, "a passed test is no support", cell counts, relative links, chapter order in build_document.py and docs/README.md.

## Not done

Test suite and document build not run. The figure was not viewed. No paper opened.

## Recheck, 2026-12-25 (633dd9e, `git diff c2203aa1 research/n12-computed`)

**M1 to M7 are met.** **M8 is open until done:** EUREKA origin/main (6f6778b, local ref) still has none of R490 to R496. Merge the EUREKA records to main, then STO.

**One new MUST.** docs/what-would-refute.md, "What would support a changing v/Λ_QCD": "The same holds for a shift of the electron mass at recombination" says such a shift would support the assumption that only v/Λ_QCD moves. It is one number from one probe, fails the sentence's own "at least two probes", and a change of the electron Yukawa coupling would give it too. Replace with: "A shift of the electron mass at recombination alone would not be enough: it is one number from one probe, and a change of the electron Yukawa coupling would give it too."

SHOULD (same chapter, "What cannot decide the quadratic field"): add "for a 1 % shift" after "To leave less than 5 % of the phases"; "about 40 to 50" for the clocks is 37 (c = 0) and 46 (c = 2/7), so write "about 35 to 50".

No other new sentence found false or overstated. The row strings the tests ask for are present; the tests were not run.

**Recommendation:** merge after the one sentence is replaced and the EUREKA records are on main.

Coordinator, later the same day: the open sentence was replaced as proposed, with both SHOULD items, at 658232de323b31863e512aa739ba9b58a200ac74.
