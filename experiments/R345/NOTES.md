# R345 notes: joint relations between the postulates of STO

2026-12-24. [Plan](PLAN.md) · [sources](sources.md) · [check](check.py) · [run](RUN-001.md). Author notes, revised after two reviews; the revised text is not reviewed again. No novelty claim.

**Summary.** In the four pairs of postulates I found no relation among measurable quantities that STO has and its sources lack, so the answer at K1 is no. In one pair (selection rule with closure) the two equations can be combined, but the result is not an independent relation and needs choices made by hand. A joint equation between variations (selection rule with Higgs postulate) appears only with a new premise, and the pair of Higgs conditions exactly at the Planck mass fails for Standard Model running. Two premises in F05 can be tested with today's data: the Higgs conditions with no new states, and exact scale symmetry with one extra field; the weaker Higgs forms are only in mild tension. Relations between two drifts cannot be contradicted while both drifts are compatible with zero.

"theory.md" is STO's `docs/theory.md` at commit `27f8d868`. "Measured" below means measurable in principle.

## F01 · What each ingredient gives

| Ingredient | Relations it gives | Source of the relation | Numbers or functions added |
|---|---|---|---|
| Selection rule (v/M_Pl, Λ_QCD/M_Pl are fields) | none until an action for the field is chosen (then its field equation); O6 needs the further two-origin premise | Anderson and Friedman (wording); Wetterich (fields for scales) | at least one field, its potential V, its couplings to each mass, its initial value and speed |
| O1 two structures | trace of fluid, scalar, Maxwell (T1 to T3) | textbook | ξ for each scalar |
| O2 time is broken scale | ∫(-T) = Σ m τ, an identity | textbook | none |
| O3 two sources | split of T into mass terms and running | trace anomaly | none. a and c follow from the fields; R² counterterms are extra |
| O4 Higgs postulate | λ(M_Pl) = 0, β_λ(M_Pl) = 0 | Froggatt and Nielsen; Shaposhnikov and Wetterich | none in the Standard Model, which fails it (F02) |
| O5 global | Λ = κ⟨T⟩/4; closed, finite history | Kaloper and Padilla; Avelino | function σ, scale μ, finiteness of the history, cutoff ρ_cut |
| O5 local | Λ = κ⟨T⟩/4 + ΔΛ, ΔΛ free | KPSZ | σ, μ, flux constants: ΔΛ |
| O6 observability | d ln(m_A/m_B) = (f_A - f_B) d ln(v/Λ) with N1 | Damour and Donoghue | the field's time history |
| N1 (assumption, not a postulate) | fixes four of Damour and Donoghue's five couplings | put in by hand | removes numbers; does not count |

Background numbers that no postulate touches, apart from O4's two conditions: three gauge couplings, v, the other Yukawas, CKM angles and phase, θ_QCD, neutrino masses, mixings and phases, dark matter mass or fluid law and abundance, baryon abundance, curvature, perturbations, coefficients of R², Weyl² and Gauss-Bonnet, M_Pl. Required extra sectors add more: a transient dark energy (H8), the scalar and mass of H10, and for the D4 rescue a scalar and a heavy neutrino.

## F02 · The Higgs postulate (cited, not recomputed)

- theory.md D3: in the Standard Model λ(M_Pl) = 0 needs a top pole mass of 170.97 GeV, where β_λ = +1.3·10⁻⁴; at 172.57 GeV, λ(M_Pl) = -0.0103. These are STO's numbers. The value 172.57 is the direct-measurement (Monte Carlo) average. The pole mass from cross sections is 172.4 ± 0.7 (PDG 2024, as tabulated in arXiv:2401.08811). With it, λ(M_Pl) = 0 alone is off by about 2 standard deviations, not decisively. The β condition is different: near the measured α_s, β_λ(M_Pl) stays positive for every top mass from 150 to 180 GeV (two-loop control, [control_rg.py](control_rg.py)).
- theory.md D4: a scalar and a heavy neutrino meet both conditions by choosing two couplings; "they fix couplings and predict no observable".
- Numbers added by the rescue (L11): y_N, the portal coupling κ, the singlet self-coupling λ_s, the singlet scale M_S. Two conditions on at least four numbers.

## F03 · The pairs

### O4 + O5 (both forms)

Equations: λ(L) = 0 and β_λ(L) = 0 with L = ln(M_Pl/v); and Λ = κ⟨T⟩/4 (+ ΔΛ).
Sequestering scales all masses by one factor, so it enters O4 only through L. That factor is set by the free function σ and the history. L is therefore an input, as before. O5 removes constant vacuum energy (C2), not the quartic coupling.
**Result: no joint relation, global or local.** Each equation survives dropping the other postulate. O4's equations also fail the data clause (D3).

### Selection rule + O5

Take one field φ, masses m(φ), dust, potential V (a chosen action). The field equation on a uniform background is

d(a³φ̇)/dt = -a³ (V'(φ) + β ρ), β = d ln m/dφ.

Averaged over the history, with J = [a³φ̇]_ends / V4:

(1) ⟨V'⟩ + ⟨βρ⟩ + J = 0.
(2) Λ = κ⟨-ρ - 4V + φ̇²⟩/4 (+ ΔΛ).

For constant β and V' = sV the two combine to

Λ = (κ/4) [⟨φ̇²⟩ - 4⟨V⟩ + (s⟨V⟩ + J)/β] (+ ΔΛ).

This formula is not a new relation. It is (2) with one term removed by (1). (1) follows from the rule with a chosen action and does not use O5. (2) is O5's relation and holds without the rule, which only adds entries to T. The count of independent relations for the pair equals the count for the two halves. The formula also needs a one-field action, constant β and V' = sV, which are chosen by hand and are not postulates.
**Global and local: fails** the independence clause and the hand-set clause. Separately, as information: it holds unmeasured β, s, J and history averages, and ΔΛ in the local form. The drift today depends on initial data, which are free.

### O3 + O5

Equation: Λ = κ⟨-Σρ_mass + running terms⟩/4 (+ ΔΛ).
O3 only says which pieces T has. Those pieces (masses and the trace anomaly) are part of the background. Dropping O3 leaves the equation unchanged.
**Result: fails the drop-one clause in both forms.** It is O5 alone. In the local form it says nothing about Λ.

### Selection rule + O4

As the rule stands (ratios of scales only): O4 at every point is λ(L(x)) = 0, β_λ(L(x)) = 0. With fixed high-energy couplings, low-energy couplings then move with L by ordinary running. That happens for any fixed boundary values, with or without O4. No joint relation.

With a new premise (couplings are fields too, and O4 holds at every point): at one loop, with λ = 0 at M_Pl,

16 y_t⁴ = 2g⁴ + (g² + g'²)²,

δ ln y_t = w δ ln g + (1 - w) δ ln g', w = g²(3g² + g'²) / [2g⁴ + (g² + g'²)²].

All couplings are taken at M_Pl. The first line is O4 alone. The second, the variation, is a real joint equation. It does not count: (i) it needs a premise that is not a postulate; (ii) O4 itself fails for Standard Model values (D3); those values do not test the new premise; (iii) with D4's new fields, unmeasured couplings enter and the equation restricts nothing.
**Result: does not count, in both closure forms** (O5 does not enter).

## F04 · Gate K1

**No.** None found in these four pairs, under these premises. Triples were not examined. This is not a proof that no relation exists. The "one-loop" step and the history averages were not extended to inhomogeneous cases.

One triple (rule + O4 + O5) was tried briefly in [review](review.md): none found.

| Pair | Global | Local | Failing clause |
|---|---|---|---|
| O4 + O5 | none | none | each half stands alone; data (D3) |
| rule + O5 | no independent joint relation | same, with ΔΛ free | independence; hand-set action, β and V' |
| O3 + O5 | O5 alone | O5 alone | drop-one |
| rule + O4 | needs new premise | same | premise; data (D3) |

Where I differ from the [pre-review](pre-review.md), section 4:

1. **Rule + O5.** An explicit combined formula can be written. It is not an independent relation: it is the closure relation with one term removed by the field equation.
2. **O3 + O5.** It fails earlier than the pre-review argues: O3 is background, so no dust value or solving is needed.
3. **Rule + O4.** I add that without extending the rule, fixed high-energy couplings already tie low-energy couplings to v/M_Pl. This is running, not O4. With gauge couplings fixed at high energy it moves α with v (run R301), against N1's fixed α.
4. **O4 + O5.** Same verdict. The pre-review's side point (couplings at M_Pl depend on the sequestering factor) gives one historical constant, with no variation to observe.
5. The variation of the equation as a weighted mean of δ ln g and δ ln g' is added here.

## F05 · Menu (outside the gate; nothing adopted)

**The point about null results.** A relation u = c·A between two drifts holds at u = A = 0 for every c. While both measured drifts are compatible with zero, data cannot contradict it. It becomes testable when one drift is detected.

| | 1. Rule for all couplings, plus O4 everywhere | 2. Unified gauge couplings | 3. One field moves every ratio | 4. O4 with no new states up to M_Pl |
|---|---|---|---|---|
| Premise | every dimensionless coupling is a field and O4 holds at every point | the three gauge couplings have one value at a high scale, and only it (and possibly other listed inputs) moves | every ratio is a fixed function of one field χ | no new state up to M_Pl changes the running of λ, y_t or the gauge couplings noticeably (so neutrino masses and dark matter must come from light or very weakly coupled states, as in the νMSM) |
| Relation | δ ln y_t = w δ ln g + (1-w) δ ln g' at M_Pl | d ln Λ_QCD = R d ln α, R ≈ 34 to 38 with v/M_G fixed (about 46 if κ ≈ 70), plus Yukawa terms | d ln X_i / d ln X_j = k_i/k_j; with constant k, the same at all epochs | λ(M_Pl) = β_λ(M_Pl) = 0, a relation between m_H, m_t, α_s, v |
| First published (as far as this search went) | static form: Froggatt and Nielsen. Varying form: not searched enough to name anyone | Marciano 1984 (not opened; cited by Calmet and Fritzsch); Campbell and Olive 1995; Calmet and Fritzsch 2001; Langacker, Segre and Strassler 2001 | Damour, Piazza and Veneziano 2002 (runaway dilaton); Wetterich (cosmon; earlier work not opened) | Froggatt and Nielsen 1996 (degenerate minima); Shaposhnikov and Wetterich 2009 (λ(M_Pl) ≈ 0 only) |
| Data today | fails through O4 itself (D3); the drift relation is untested | untested: both sides compatible with zero | untested: all rates compatible with zero | **testable now**; exact pair at M_Pl fails for any M_t; λ = 0 alone about 2 standard deviations (pole mass) |
| Can null results contradict it? | the drift part no; the static part yes | no | no | yes (static) |
| Price for STO | new premise; N1's fixed α goes; D4 rescue empties it | N1 goes; new high-energy physics (the Standard Model couplings do not meet), so it cannot be combined with candidate 4 as worded; v and Yukawa responses must be fixed or the relation is lost | N1 must be replaced by a model of χ; if all k vanish, the rule is broken | D4's rescue must be dropped, and then O4 is contradicted |

Notes on the candidates.

- **2.** Above all thresholds, one loop, fixed quark masses: d ln Λ / d ln α = π/(12 α(M_Z)) ≈ 34 (check). Langacker et al. give 34(1 + 0.005κ) with d ln v = κ d ln α, uncertain by about 20 percent, and κ unknown (about 70 in one class of models). Calmet and Fritzsch give 37.7 ± 2.3 from α_s alone and quote 38 ± 6 in the end. With v/Λ free through κ there is no relation between clock numbers until κ is fixed. Arithmetic for scale only: R = 34 and d ln α/dt = (1.8 ± 2.5)·10⁻¹⁹ per year give d ln Λ/dt = (0.6 ± 0.9)·10⁻¹⁷ per year. The direct μ limit is (-8 ± 36)·10⁻¹⁸. A comparison of these two needs κ and the electron Yukawa response; neither is a test.
- **2, the other side.** A model with a large R can still be squeezed: a detected μ drift with a null α drift would contradict it. That needs a detection.
- **3.** At one epoch, three rates and two free ratios k leave no relation. Content needs two epochs with non-zero rates. The published version with more content is Damour, Piazza and Veneziano: |d ln α/(H dt)| ≈ 3.5·10⁻⁶ √(1 + q0 - 3Ω_m/2) √(10¹² Δa/a). It ties a drift to a free-fall violation. Both are compatible with zero. It uses their string and inflation premises, spatial flatness, matter plus dilaton energy and a dominant Coulomb term.
- **3, exact scale symmetry** (the plan's "one field that sets every scale"). If one field sets every scale with fixed ratios, particle mass ratios do not drift. In the Higgs-dilaton model (scale symmetry plus unimodular gravity; García-Bellido, Rubio, Shaposhnikov, Zenhäusern 2011) there is still a testable relation between the primordial tilt and dark energy, their eq. (153): n_s - 1 ≈ -(12δ/(4 - 9δ)) coth(6N*δ/(4 - 9δ)), δ = 1 + w0, with w ≥ -1. It gives n_s ≤ about 1 - 2/N* and, with their 2011 data on n_s, δ ≤ 0.02. Today: DESI DR2 with CMB and supernovae prefers w0 > -1, wa < 0 over a constant Λ at 2.8 to 4.2 standard deviations. That preference is within the w0-wa form and is not a fit of this model. If it holds, the model is disfavoured about as much as ΛCDM, or more (our inference). Premises added: the symmetry, unimodular gravity, the extra field, non-minimal couplings, N*. The relation is theirs. Price for STO: v/M_Pl and Λ_QCD/M_Pl are constants, so the selection rule has nothing to select among them.
- **4.** Froggatt and Nielsen imposed two degenerate minima, one near the Planck scale, and predicted m_t = 173 ± 5, m_H = 135 ± 9 GeV (abstract). Shaposhnikov and Wetterich used a different premise (asymptotically safe gravity), which gives λ(M_Pl) ≈ 0 with small non-zero β_λ. Their formula gives m_H = 126 ± 2.2 (theory) GeV at m_t = 171.2; at m_t = 172.4 ± 0.7 (and α_s = 0.118) it gives about 128.3 ± 2.6, against 125.2 measured (about 1.2 standard deviations; our arithmetic). Neither is STO's pair taken exactly at M_Pl.

**Numerical control** ([control_rg.py](control_rg.py): published two-loop formulas; a control, not evidence by itself). α_s = 0.1180 ± 0.0009, M_H = 125.2, M_Pl = 1.22·10¹⁹ GeV.

| Statement | Result |
|---|---|
| β_λ(M_Pl) at M_t = 165, 170, 172.4, 175 | +1.70, +1.22, +1.62, +2.51, all ·10⁻⁴; smallest +1.17·10⁻⁴ near M_t = 169 |
| λ(M_Pl) = 0 | M_t = 170.86; pole mass 172.4 ± 0.7 is 2.0 standard deviations away with α_s error |
| λ = β_λ = 0 at some scale | μ = 5.0·10¹⁷ GeV, M_t = 170.83; 2.0 standard deviations |
| λ = β_λ = 0 exactly at M_Pl, α_s free | α_s ≈ 0.103, M_t ≈ 164.8 (rough, long extrapolation) |

So the failure of the exact pair is firm within Standard Model running: it is not a matter of the top mass. It rests on β_λ ≈ 10⁻⁴, a small number that unknown gravity effects at M_Pl could exceed. "O4 as criticality somewhere near the Planck scale" is only in mild tension. Three-loop terms (STO D3: M_t = 170.97) lower the 2.0 to about 1.8 (our estimate from the shift).

**Weakest step.** The verdict on rule + O5 rests on reading a combination of a one-postulate field equation and a one-postulate closure relation as no new relation. Without that reading, any two equations that share a term would count.
