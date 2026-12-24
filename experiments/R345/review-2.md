# R345 second review: F05 against the literature

2026-12-24. Reviewer did not write the notes. I read PLAN, NOTES and sources.md before deriving, so this is not blind. F05 first; F01 to F04 only where F05 depends on them.

## What I computed

A two-loop SM running from the Buttazzo et al. matching values at M_t (RK4, not in `check.py`). Checks: λ(M_Pl) = -0.0151 at M_t = 173.34 (their three-loop: -0.0143); at 170.97, β_λ(M_Pl) = 1.33e-4 (STO D3: 1.3e-4). M_H = 125.2.

| Quantity (α_s = 0.1180 unless said) | M_Pl = 1.22e19 GeV | reduced, 2.4e18 GeV |
|---|---|---|
| smallest β_λ over M_t = 150 to 180 | +1.17e-4 | +6.3e-5 |
| λ = 0 at M_t | 170.86 | 170.84 |

- λ = β = 0 exactly at 1.22e19 GeV: no top mass works. Solving for M_t and α_s together gives M_t ≈ 164.8, α_s ≈ 0.103 (rough, a long extrapolation). This is far outside the data (nominally above 15 standard deviations; the number itself means little). The main lever is α_s and the choice of scale, not the top mass.
- λ = β = 0 at some scale near the Planck scale (two degenerate minima): met at μ ≈ 5e17 GeV for M_t = 170.83 (170.48 to 171.18 for α_s = 0.1171 to 0.1189). This is a top mass question only.
- λ(M_Pl) = 0 alone: dλ/dM_t = -0.0065 per GeV; one α_s standard deviation moves λ by 0.0023.

## Today's data (opened)

- PDG 2024 as tabulated by [Hiller et al., arXiv:2401.08811](https://arxiv.org/abs/2401.08811), Table I: pole mass from cross sections 172.4 ± 0.7; direct (Monte Carlo) 172.57 ± 0.29; α_s = 0.1180 ± 0.0009. Stability needs M_t = 171.1: 1.9 standard deviations (pole) or about 5 (direct, read as a pole mass).
- [Buttazzo et al., arXiv:1307.3536](https://arxiv.org/abs/1307.3536): stability excluded at 2.8 standard deviations, with M_t = 173.34 ± 0.76 ± 0.3.
- PDG 2025 top review: direct average 172.52 ± 0.33. I did not extract a 2025 pole-mass average.

So λ(M_Pl) = 0 is in tension at about 1.6 to 2 standard deviations with the pole mass. It is about 2.5 to 3 if one uses 172.57 and adds about 0.5 GeV for the link between the Monte Carlo and pole mass (that 0.5 is my assumption). The main uncertainty is the top mass, then α_s.

## Findings

**E1 ERROR (summary).** Replace
"Of the extra premises in F05, only "Higgs postulate with no new states" can be contradicted by today's data, and STO itself reports that it fails."
with
"Of the extra premises in F05, two can be tested with today's data: the Higgs postulate with no new states, and exact scale symmetry with one extra field (published relation between the spectral tilt and dark energy). The pair λ = β = 0 exactly at 1.22·10¹⁹ GeV fails for any top mass. The weaker forms (λ = 0 alone, or both at some scale near the Planck scale) are only in mild tension."

**E2 ERROR (F05 table, column 4, data).** Replace
"**testable now**; STO reports failure (D3)"
with
"**testable now**; exact pair at M_Pl fails for any M_t; λ = 0 alone about 2 standard deviations (pole mass)"

**E3 ERROR (F02 / D3, label of the mass).** 172.57 is the direct (Monte Carlo) average, not a pole-mass measurement. Add at the end of the first F02 bullet:
"The value 172.57 is the direct-measurement average. The pole mass from cross sections is 172.4 ± 0.7 (PDG 2024, as tabulated in arXiv:2401.08811). With it, λ(M_Pl) = 0 alone is off by about 2 standard deviations, not decisively. The β condition is different: at measured α_s, β_λ(M_Pl) is positive for every top mass (reviewer's two-loop run, review-2.md)."

**E4 ERROR (credit and premise, note 4).** Shaposhnikov and Wetterich did not impose λ = β = 0. Their premise is asymptotically safe gravity with a positive anomalous dimension for λ; it gives λ(M_Pl) ≈ 0 with β_λ small but not zero, and m_H at the lower bound. Their footnote 3 notes that for particular masses both vanish, and credits Froggatt and Nielsen. Replace the whole bullet "**4.** Shaposhnikov and Wetterich gave ... which D3 says fails." with
"- **4.** Froggatt and Nielsen imposed two degenerate minima, one near the Planck scale, and predicted m_t = 173 ± 5, m_H = 135 ± 9 GeV (abstract seen in a search). Shaposhnikov and Wetterich used a different premise (asymptotically safe gravity), which gives λ(M_Pl) ≈ 0 with small non-zero β_λ. Their formula gives m_H = 126 ± 2.2 (theory) GeV at m_t = 171.2; at today's m_t = 172.4 ± 0.7 it gives about 128.3 ± 2.6, against 125.2 measured (about 1.2 standard deviations). Neither is STO's pair taken exactly at M_Pl."

In the table, column 4, replace "Froggatt and Nielsen 1996; Shaposhnikov and Wetterich 2009" with "Froggatt and Nielsen 1996 (degenerate minima); Shaposhnikov and Wetterich 2009 (λ(M_Pl) ≈ 0 only)".

**E5 ERROR (premise against background).** "Nothing but the Standard Model" contradicts the plan's background (neutrino masses, dark matter). Replace
"between the weak scale and M_Pl there is nothing but the Standard Model"
with
"no new state up to M_Pl changes the running of λ, y_t or the gauge couplings noticeably (so neutrino masses and dark matter must come from light or very weakly coupled states, as in the νMSM)"

**E6 ERROR (missing candidate).** The plan names "one field that sets every scale". Column 3 tests a different premise (one field moves every ratio). The published model of the named premise has a testable relation: [García-Bellido, Rubio, Shaposhnikov, Zenhäusern, arXiv:1107.2163](https://arxiv.org/abs/1107.2163), eqs. (151) to (153); [Casas, Pauly, Rubio, arXiv:1712.04956](https://arxiv.org/abs/1712.04956). Replace the bullet "- **3, exact scale symmetry.** ... It is the opposite of STO's selection rule." with
"- **3, exact scale symmetry.** If one field sets every scale with fixed ratios, particle mass ratios do not drift. In the Higgs-dilaton model (scale symmetry plus unimodular gravity; García-Bellido, Rubio, Shaposhnikov, Zenhäusern 2011) there is still a testable relation between the primordial tilt and dark energy: n_s - 1 ≈ -(12δ/(4 - 9δ)) coth(6N*δ/(4 - 9δ)), δ = 1 + w0, with w ≥ -1 at all times. It gives n_s ≤ about 1 - 2/N* and, with the 2011 data on n_s, δ ≤ 0.02. Today: DESI DR2 with CMB and supernovae prefers w0 > -1, wa < 0 over a constant Λ at 2.8 to 4.2 standard deviations (arXiv:2503.14738, abstract). If that holds, this model is disfavoured about as much as ΛCDM, or more. Premises added: the symmetry, unimodular gravity, the extra field, non-minimal couplings, N*. The relation is theirs. Price for STO: v/M_Pl and Λ_QCD/M_Pl are constants, so the selection rule has nothing to select among them."

Also replace in the "point about null results" nothing; it is correct as written. In the table, column 3 "Can null results contradict it?" stays "no" for the moving-ratios premise.

**E7 ERROR (Calmet and Fritzsch number).** 37.7 ± 2.3 carries only the α_s error. Their final value is R = 38 ± 6 (eq. 17). Replace "Calmet and Fritzsch give 37.7 ± 2.3." with "Calmet and Fritzsch give 37.7 ± 2.3 from α_s alone and quote 38 ± 6 in the end." In sources.md replace "R = 37.7 ± 2.3" with "R = 38 ± 6 (37.7 ± 2.3 from α_s alone)".

**W1 WORDING (range of R).** Replace "d ln Λ_QCD = R d ln α, R ≈ 34 to 38, plus terms from v and Yukawas" with "d ln Λ_QCD = R d ln α, R ≈ 34 to 38 with v/M_G fixed (about 46 if κ ≈ 70), plus Yukawa terms". Signs and factors of 34, π/(12α) and the arithmetic (0.6 ± 0.9)·10⁻¹⁷ are OK.

**W2 GAP (credit, unification).** Calmet and Fritzsch cite Marciano, Phys. Rev. Lett. 52, 489 (1984). Add it first in column 2: "Marciano 1984 (not opened; cited by Calmet and Fritzsch);".

**W3 GAP (price of column 2).** The Standard Model couplings do not meet at one point, so unification needs new states. This clashes with candidate 4. Add to column 2 price: "cannot be combined with candidate 4 as worded".

**OK.** Column 1 one-loop relation and weights (β_λ at λ = 0 gives 16y_t⁴ = 2g⁴ + (g² + g'²)²). The DPV formula matches their eq. (18); add to its premises "spatial flatness, matter plus dilaton energy, Coulomb term dominant". The null-result argument.

## Is "fails" right?

- "λ = β = 0 at exactly M_Pl in the pure SM": right, and firmer than the top-mass framing suggests. β_λ ≈ 1e-4 is small, and unknown gravity effects at M_Pl could be larger. The verdict holds for the postulate as written, extrapolated with SM running only.
- "O4 as a near-Planck criticality statement": too strong. It is about 2 standard deviations.
- "λ(M_Pl) = 0 alone": too strong. About 2 standard deviations.

## Advice on a candidate

Adopt none as a postulate of STO. Each relation belongs to its source, and no STO postulate implies the extra premise. If the author wants one bet that data can lose, the cheapest is candidate 4 weakened to one condition: λ = 0 near the Planck scale. It is testable by the top mass and α_s. What is lost: the second condition F2 (β_λ = 0) and with it the trace-anomaly motivation; D4's rescue; freedom to add heavy states; and any claim that the number is new, since it is Froggatt-Nielsen and Shaposhnikov-Wetterich. The Higgs-dilaton route loses the selection rule's content and adds unimodular gravity and a new field. The unification and moving-ratio routes cannot be lost until a drift is seen.

## Verdict per target

F05: not accepted as written; accept after E1 to E7. F02: add E3. F01, F03, F04: not reviewed. Weakest step of this review: the joint (M_t, α_s) solution is two-loop with linearised matching far from its range; the positivity of β_λ near measured α_s does not depend on it. ACT's higher n_s, which would matter for E6, was not opened.
