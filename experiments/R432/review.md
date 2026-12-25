# R432: review of the package as an unsolicited message

2026-12-25. One reader, not reviewed. Proposed changes: [edits.json](edits.json).

**Verdict: do not send it now.** Question 2 rests on a wrong estimate. Question 1 is mostly answered in print. After the fixes, check the new Question 2 estimate inside the project first. It may then need no outside physicist at all.

## MUST

1. **"About 20 H₀²" is not the curvature of this model.** V_N = −C m_H⁴ δ^N 2^(2−N) cos Nθ/((N−1)(N−2)), C m_H⁴ = 1.6×10⁴³ eV⁴, δ = ε²/m_H². At N = 10, δ = 3.1×10⁻⁶: V_N = 7×10⁻¹⁷ eV⁴, force 3×10⁻⁵ of ρ_DE/f, curvature N²V_N/f² = 5×10⁻⁴ H₀². The 20 (in fact 2.1 N = 21) holds only if N V_N = ρ_DE, which needs δ = 8.9×10⁻⁶. The sign is negative at maxima, positive at minima.
2. **"Rolls too fast unless placed very precisely" is false.** With N V_N = ρ_DE the height of the harmonic alone gives θ′ ≤ 0.92 H₀ without friction. I integrated θ'' + 3Hθ' + V'/f² = 0 (flat, Ω_m = 0.3, start at rest at a = 10⁻³). Starting phases Nθ of 0.1 to 1.5 rad from a maximum give θ′ today of 0.08 to 0.48 H₀. So the extra potential U, and with it Question 2, may be unnecessary. What is tuned is δ (amplitude ∝ δ^10), not the start. A constant dark energy is still needed. Free fall then caps the drift near 7×10⁻¹⁷ per year.
3. **Question 1 is mostly answered.** One inflaton per copy: 1911.13281 (section I, in outline) and, for N Z_N copies, 2012.02787 footnote 2, which the package omits. 2102.01082 section 2.1 says the two-inflaton case extends to Z_N "straightforwardly". 2107.04045 works it for two copies. What is left: ten copies with data, portals (2102.01082 says below about 10⁻⁸ for two copies, smaller for more), and no lasting Z_N breaking.
4. **Missing constraint.** A constant relative shift η of copy 0's Higgs mass term gives a θ potential about η δ m_H⁴/λ. Keeping it below ρ_DE needs η ≲ 2×10⁻⁵⁰.
5. **Free-fall margin (1.2 to 1.6) not disclosed.**
6. **Status of the text.** The page does not say that it reads a corrected STO that its author has not accepted.
7. **Attachment.** The cover says one page; P186 is eight. Do not attach it. It does not help with either question.

## SHOULD

- Say why there are N copies (one copy needs about 1 part in 10⁴⁹). Write Λ_QCD. State sin θ ≈ 1 and no portals. Write N ≥ 10, not N ≈ 10.
- For Question 2 cite Delaunay and Greljo, [2607.06774](https://arxiv.org/abs/2607.06774): Z_N axion with dark QCD copies, where reheating one copy softly breaks Z_N and supplies a dark-energy potential. It answers much of the old Question 2 for dark copies. With Standard Model copies the same coupling must satisfy MUST 4.
- Add to R425 that 0805.4250 already rejects Lloyd's trace form. Passage, section V after eq. (36): for radiation p = ρ/3, "which makes the maximal operations of the radiations obtained by Eq. (36) to be 0. It means the quantum units in radiations will never evolve to their orthogonal states." The introduction says Lloyd's form "has failed to apply on some systems, i.e. the radiation dominating era".
- The page leaves out STO's Higgs-coupling postulate. Harmless here, but "What it assumes" is then incomplete.

## Numbers that hold

- ΔN_eff: nine copies give 55 x⁴ at BBN and about 67 x⁴ at recombination, so x < 0.27 and 0.26. "About 0.27" is fine.
- Cancellation: remainder of order (ε²/m_H²)^N, for N ≥ 3. Correct, for vacuum only.
- ε²/m_H² = 3.1×10⁻⁶. Drift with θ′ = H₀ and sin θ = 1: 8.6×10⁻¹⁷ per year. Range fine.
- Page and P186 agree where both speak. P186 does not treat the copy model.

## Can each question be read in ten minutes?

Yes without P186, after the fixes. The STO half page is not needed for either question.

## What makes me delete it

A named "Theory of Objectivity" and AI-written text before the physics. Then a number I can check in five minutes that does not follow. **Is it worth sending?** Hardly. At most one short message with one checked question, physics first, STO in one line or not at all.

## Not checked

No full literature search. 1911.13281, 2102.01082, 2107.04045, 2607.06774 and 2012.02787 read in selected passages; 0805.4250 in the introduction and section V. Not searched: inflation bounds for ten inflatons, relics of dark copies, gravity operators, whether the leftover-harmonic route is in print. The integration and the η estimate are rough and unreviewed. The free-fall conversion and the clock limit were taken from the notes.

## Coordinator's decision

MUST 1, 2, 4, 5, 6 and 7 accepted; the numbers were recomputed in [check.py](check.py) (integration from rest at a = 0.01, a numerical control). MUST 3 accepted by dropping Question 1. The package is now one page with one question. The new text was not reviewed again.
