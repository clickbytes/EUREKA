# R422 · Independent review of the STO patches and letter 3

2026-12-25. Reviewed: `all-local.patch` (main), `all-global.patch`, `all-open.patch`, `gaps.patch`, `letter-3.md`, `papers/P186/paper.tex`. Line numbers are lines of the patched trees unless stated.

**Verdict.** No decision lacks its text. The patches are not ready yet: the thorium correction (A26) missed one sentence, and the local version still calls space closed without a condition in four places. The letter needs two corrections and one more citation.

**Checked.** Each patch applies to the original and gives exactly the prepared tree. Every "New" text of LIST.md was searched for by program. The sentences not found (A2, A5, A6, A20, A21) were replaced by later ones (A26, C8, closure, gaps). C5, Q1 and C1 to C11 were read. C9 ("add nothing") rightly has no text. The existing test logs show one failure before and after, `test_every_relative_link_resolves`. I did not rerun the STO tests.

## Must fix

**1. A26 is incomplete, all three trees. `docs/correspondence.md:47`** still says the thorium clock "moves with v/Λ_QCD about 10⁴ times faster than an atomic clock's (K_q = −1.19 × 10⁴, ...)". This contradicts `theory.md:155`, `theory.md:169` and `summary.md:13`. New end of the cell:
> next, the ²²⁹Th nuclear clock, expected to be much more sensitive to v/Λ_QCD than an atomic clock, by a factor not yet established (N6) |

**2. "Space must be closed" has no condition, local and open trees.** In the local form ΔΛ is free, so "satisfies the closure" no longer implies closed space.
- `docs/theory.md:190`: "**Space must be closed (H1 to H6).**" -> "**With ΔΛ = 0, space must be closed (H1 to H6).**"; "satisfies the closure" -> "satisfies the closure with ΔΛ = 0".
- `docs/theory.md:90` (H3): "Within this theory space must be closed." -> "With ΔΛ = 0 space must be closed."
- `proofs/selfconsistency.py:20`: "within this theory (sequestering + dust)" -> "with DeltaLambda = 0 (global sequestering + dust)".
The same wording is also correct in the global tree, so one common patch is enough.

**3. What refutes the theory is told in two ways, all trees.** `theory.md:169` and `summary.md:52` now say a signal above N2 or N5 would not end O6. But `docs/decision-o5.md:17`, right column, says "nothing cosmological; only O6 (N2, N5 to N11) can refute the theory". New:
> nothing cosmological; the two-origin model behind O6 can fail if several clock drifts or free-fall differences do not fit one d ln(v/Λ_QCD) (theory.md, "What would count against the two-origin model")

Leftovers of the old wording: `theory.md:186`, `bridges.md:25`, `theory-space.md:98` ("refutable core" -> "testable core"); `bridges.md:66` ("O6 is the refutable part" -> "O6 is the testable part"); `README.md:119` ("the falsifier table" -> "the table of bounds"). `summary.md`, "How it can fail", should gain one line:
> - The two-origin model: detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains.

## Should fix

**4. O5 still named as Λ = κ⟨T⟩/4, local tree.** `theory-space.md:122`: "O5 closure Λ = κ⟨T⟩/4 + ΔΛ (ΔΛ = 0 optional)". `theory-space.md:98`: "O5 is a postulate, with its own refuter in cosmology" -> "O5 is a postulate; its optional form ΔΛ = 0 has its own refuter in cosmology". `decision-o5.md:5`: "O5 says" -> "O5 in its global form says". `tools/figures.py:516`: label "Λ = κ⟨T⟩/4 + ΔΛ".

**5. "Nothing is decided", local and global trees. `decision-o5.md:46`** -> "These data did not decide it." The heading at line 42, "for the author's decision, not a decision" -> "written before the decision".

**6. Global tree only.** `theory.md:204` says the local form "is not part of the theory", while `decision-o5.md:50` keeps it "as the declared fallback". Add to the status at line 56: "The local form is not kept as a fallback."

**7. N6 contradicts itself. `theory.md:155`**: "N6's expectation of a longer baseline stands" against "whether a longer baseline is needed depends on it". Change the first to "With the superseded K_q, a longer baseline is needed."

**8. `CONTRIBUTORS.md:23`** gives K_α and K_q without a warning. Add: "K_α since revised (arXiv:2407.17300); K_q not established, see N6."

**9. Records.** `docs/figures/o6-bounds.svg` and `.pdf` still show 8.4 × 10⁻¹⁷, 1.9 × 10⁻⁶ and "~10⁴ times"; rerun `tools/figures.py` in the same commit. `docs/progress.json`, "IV2 O5 decision": "owner" -> "done" for local or global. STO's `AGENTS.md` asks for a dated `FINDINGS.md` entry for corrections; no patch adds one.

**Old numbers.** No live text states 2 × 10⁻⁶, 4 × 10⁻⁸ or 1.2 × 10⁻¹⁰ as current. 8.4e-17 remains only as history and in the old figure. `tests/test_quadratic_field.py:51` says "about 2e-6": write "about 3e-6". The clock row for the gravitational potential (1.0 × 10⁻⁶) still uses the processed input; LIST.md already lists this as left out.

## Letter 3

**10. The first claim about P186 is wrong.** The paper does not "use" the scalar model: it calls it an example, not part of STO (`paper.tex:50`). The numbers for A and the mass are not in P186 but in R348. The letter also lost letter 2's sentence that the author of STO has not accepted the paper.

**11. Hook is described too broadly.** I read parts of arXiv:1802.10093. The cancellation is general, and Hook does couple φ to N copies of the Higgs. But that example has N = 3 or 4 and serves the little hierarchy problem, not a very light drifting field. He also warns that the loop potential is then only 1/N² suppressed. That is for a large coupling (ε² above m_H²); here ε²/m_H² is about 10⁻⁶.

**12. A closer paper is missing, and it answers part of the question.** Brzeminski, Chacko, Dev and Hook, arXiv:2012.02787 (read through a page summary), use Z_N with copies of the Standard Model for a varying α. The field is dark matter. They assume only our copy is reheated and compute the thermal potential. Gan and Liu, arXiv:2302.03056 (abstract), state that N of about 10 brings the correction far below 10⁻³³ eV in their model. "We found no paper" still holds for my two short searches.

**13. "About ten" is defensible as a rough count, if its condition is stated.** With A = 10⁻¹¹ eV and f = the reduced Planck mass I get 9.5. A from 10⁻¹² to 10⁻¹⁰ eV gives 8 to 11.4; f ten times smaller gives 8.1. Two limits: the letter's own mass limit, 3 × 10⁻²⁴ eV, needs only about 6 to 7, so ten comes from the dark-energy condition; and the count shows the correction is small, not what drives the drift.

**14. QCD vacuum energy is a weak example.** In vacuum the copies cancel it in the same way. The open part is the real universe, where only one copy is hot and dense.

Proposed text from "The paper uses" to the question:
> The author of the proposal it discusses, the Special Theory of Objectivity, has not accepted it. The paper studies a model in which the Higgs value v drifts slowly relative to Λ_QCD. One known example, not part of that proposal, is a very light scalar φ coupled to the Higgs mass term. In our rough estimate (not in the paper), a drift near today's clock limit (about 10⁻¹⁶ per year) needs a coupling A of about 10⁻¹¹ eV and a scalar mass below about 3 × 10⁻²⁴ eV. Loop corrections would normally make the scalar far heavier.
>
> A discrete Z_N symmetry with N copies of the Standard Model can suppress such corrections (Hook, arXiv:1802.10093). It has been used for a dark-matter field that changes α (Brzeminski et al., arXiv:2012.02787). In a short search we found no paper that uses it for a slowly rolling, dark-energy-like field that changes v/Λ_QCD. If the field range is about the Planck scale, a crude count suggests about ten copies to keep the correction below the dark energy density.
>
> **Is there a known obstacle to this, for example because only our copy was heated in the early universe? A "yes, because ..." or one reference would help.**

The Polish half needs the same changes, and "[sender]" there should be "[nadawca]".

## P186 after the patch (`papers/P186/paper.tex`)

P186 quotes the pinned commit, so it stays correct as a record. If it is re-pinned to a patched STO, these change:
- 68: the quotation of STO line 57 is gone; the "corrected sentence" becomes STO's own.
- 70: O3 no longer speaks of two sources; drop the correction.
- 76: the quotation of STO line 56 no longer matches (local and global; it still matches in the open tree).
- 81: "The author of STO has not chosen", and EUREKA's proposal, become history (local and global).
- 16: "one optional additional hypothesis" is right for local, wrong for global. Same in `README.md` of P186.
- 48 and 119: the Higgs condition is now "close to zero, not necessarily exactly".
- 73: STO now says itself that the wide reading of duration is a definition or doubtful.
- 108: "STO prints 8.4 × 10⁻¹⁷" and "not accepted by the author of STO" become false.
- 113: STO now calls fixed α and Yukawa couplings an open point. 115: STO now says "not decided" about black holes.
- 50: STO now carries the same example, still marked as not part of it.
- 126: STO lines 139--141 become 141--143.
"Not accepted by the author" (line 16) stays: accepting the patches is not accepting P186.
