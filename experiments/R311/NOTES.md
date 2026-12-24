# R311 · What STO lacks, and what is the smallest addition

2026-12-24. [Plan](PLAN.md). Inputs: `translation/D1.json` to `D9.json` (D4 and D7 as in the reviews [R308](../R308/review.md) and [R304](../R304/review.md)), [premises.json](../../reconstruction/premises.json), STO at `27f8d868ed` (read only). Check: [check.py](check.py). Evidence reserved: E-266 (not appended here).

This is a translation of known physics. Adding a law as a premise imports it. It does not derive it. No novelty is claimed.

Corrected on 2026-12-24 after the [independent review](review.md). The changes are listed in [RUN-001](RUN-001.md). One claim is withdrawn and kept visible in F03.

## F01 · Sorting

45 cards. 3 have no `silent_on` text: D1-03, D8-02, D8-05. The other 42 are sorted below. A card lists **all** the additions it needs; its silence is removed only when all of them are added. The sorting is a judgement.

**These counts depend on how the additions are cut. Only the separation into field theory, gravity and a rule for states is meant, and that separation is itself this sorter's choice.**

"Closed" below means that the law behind the `silent_on` gap is imported. It does not mean that a number is obtained, and it is not a change of card status.

| Key | Addition | Cards that need it | Cards it closes alone |
|---|---|---|---|
| MOT | equation of motion from an action | 10 | 3 |
| EM | light field (Maxwell) and its coupling to charge | 21 | 3 |
| GRAV | field equation of the metric | 13 | 4 |
| QM | quantum rule: ħ, wave equation, spin, exclusion | 24 | 1 |
| STAT | measure on states, temperature, second law | 9 | 3 |
| QCD | strong interaction | 8 | 0 |
| WEAK | weak interaction | 3 | 0 |
| PHASE | existence and response of a state of matter | 5 | 0 |
| UFF | universal free fall / constant ratios | 1 | 0 |

The full need-set of each card:

| Need-set | Cards |
|---|---|
| MOT | D1-01, D1-02, D1-04 |
| EM | D1-05, D3-01, D3-02 |
| EM MOT | D3-03, D3-04 |
| QM | D5-05 |
| EM QM | D3-05, D5-01, D5-02, D5-03 |
| GRAV | D2-01, D2-02, D2-03, D8-01 |
| GRAV MOT | D2-04 |
| GRAV UFF | D2-05 |
| GRAV EM MOT | D7-04 |
| GRAV QM MOT | D7-01 |
| STAT | D4-01, D4-02, D4-04 |
| STAT QM | D4-05 |
| STAT QM EM | D4-03 |
| GRAV STAT QM | D7-03 |
| GRAV STAT QM EM | D8-03 |
| QM QCD | D6-01, D6-02, D6-03 |
| QM QCD EM | D5-04, D6-05 |
| QM WEAK | D6-04 |
| GRAV QM QCD MOT | D7-05 |
| GRAV STAT QM EM QCD WEAK MOT | D7-02 |
| GRAV STAT QM EM QCD WEAK | D8-04 |
| QM EM PHASE | D9-01 to D9-05 |

Judgements that could go the other way:

- QCD and WEAK are taken to need QM, because both are quantum theories.
- D2-02 and D2-03 need the source law only. The light-cone part is already STO's (E8).
- D7-03: how the hole got its mass is not a law. It is left open and is in no group.
- D8-03: the kinetics of last scattering needs the expansion rate, hence GRAV.
- D5-02: the ground state needs the Coulomb field, hence EM, although the text names only the ground state.
- Numbers named in the texts (G, ħ, f_p, couplings) are not premises. No addition here supplies them.
- D3-01: a fixed α stays a restriction (N1). Maxwell does not derive it.
- D7-01, D7-02, D7-05 need MOT: gravitational or hydrostatic support is a force balance, as for D2-04 and D7-04. The first version left MOT out.
- D5-05 needs QM only: formula and objective use only the rest-mass frequency. The text also names Compton scattering, which would need EM. The first version had QM EM.
- D9-05 contains kT_c and could also need STAT. Not counted. It would change no best count.
- D6-01's only stated gap is the value of f_p, and no addition gives it. The card is counted as closed by QCD QM because the law is imported, but its stated gap stays open. The same holds in part for D6-03 (k_d).

## F02 · What each group needs

Keys are from `premises.json`. "Case" is the reconstruction case that marked them NEEDED. The lists are those of one route each, under that case's assumptions; they are a selection, not the whole of each case. A case's list was not re-proved.

| Group | Premise keys (selection) | Cases | Explains or imports |
|---|---|---|---|
| MOT | ACT, FST, CLS, WHL, SEP, HOM | FR01, FR04, FR12 | Imports. FR13: not every law has an action. FR52 gets an action from quantum evolution, which needs QM first. |
| EM | VEC, SCL, ANA, BND, DIM, MCP, LGT | FR06, FR22, FR50, FR63 | Mostly imports. FR06 does shorten the list: gauge symmetry and linearity follow. SCL (light has no fixed scale) agrees with STO's T = 0 for light. STO does not supply VEC, ANA or BND. |
| GRAV | MTO, ORD, DIM, DIV | FR09 | Imports. FR09: objectivity, locality and conservation do not select Einstein's equations. |
| QM | QNT, SPC, LIN, NRM, TRV, CTY, GRP, TRA, ROT, GBO, DEN, IDP, XCL | FR04, FR14, FR21, FR34 | Imports. FR14 does not give ħ or linearity. |
| STAT | EQW, SHE, ADE, IBS, SLP, MES, CAN, IND, RET, BPS | FR18, FR19 | Imports. The counting explains the exponential weight, but the weighting of states is an input. |
| QCD | GFL (field list only) | FR23 | Imports. No case derived a strong-interaction law or number. |
| WEAK | GFL, LMT | FR23 | Imports. No case derived a weak rate law. |
| PHASE | NMM, DFS, SFR, SMG, FGR, NXF, UGS, CHS, TZE, SGV, NZR, PRS | FR35, FR32, FR33 | Imports, and it is a bag, not one premise. No case covers why a crystal exists or why electrons pair. |
| UFF | MET, RAT, NOF | FR07 | Imports, and clashes with STO (F03). |

None of the listed routes uses STO's principle to derive a silent law; no further search was made. Every addition is an import.

## F03 · Compatibility with the five changes

Test for change 2: g → Ω²g, with every mass and temperature → 1/Ω, Ω depending on the point. STO's bridge row 2 names this Weyl form for fields.

| Candidate | Units (2) | Other changes | Result |
|---|---|---|---|
| point action, mass terms | m dτ is unchanged only if m → m/Ω (checked). Among field terms only the mass term was checked here, besides Maxwell. With m held fixed a mass term picks up Ω² (negative control). | 3: the action is reparametrisation invariant (bridge B4). | Survives if masses are fields that transform. |
| Maxwell, 4 dimensions | weight 0 (checked; STO T3, E11) | 5: at one loop the coupling runs and the trace is not zero (A3). Objective only if the cut-off follows the masses (B7, REG). | Survives classically; with REG in the quantum theory. |
| Einstein's equations | Constant Ω is harmless (E1 to E1c; only the trivial constant case was checked here). Point-dependent Ω moves to a frame where M_Pl is a field with a gradient term; constant M_Pl is one choice of units (correspondence.md, free-fall row). The gradient term 6M²(∂Ω/Ω)² is not a total derivative (checked on a conformally flat metric). | 1: fine. | Clash only with MTO, when the ratio fields count as gravitational (FR09). |
| Galilean wave equation (GBO, in QM) | not tested. | 1: Galilean boosts do not keep intervals and causal order; they also conflict with LGT and EM in the same need-sets (D3-05, D5-01 to D5-03, D9). | **Clash.** GBO holds only as the slow limit. Exact agreement with change 1 needs a relativistic wave equation, which the group does not list. |
| Schrödinger equation | not tested in full. Standard expectation: it holds when Ω varies slowly over a wavelength; the relativistic field is needed otherwise. Not proved. | 3: it uses an external time t (GRP, CTY, TRV). That must be read as the reading of a reference clock. STO lists general quantum states as an edge. GRP (no dependence on date), read against a reference clock, holds only while the ratios do not drift. | **Tension**, not a proved contradiction. |
| thermal weight | E/kT unchanged if T transforms as a mass (checked; control). u/T⁴ unchanged. | 2: d³x d³p/h³ unchanged (checked); needs ħ. Coarse cells (CGR) are a chosen division, so a coarse entropy is description-dependent; the FR19 and FR49 routes do not list CGR. Equilibrium under a point-dependent Ω was not tested. | Survives, on the routes without CGR. |
| QCD, weak | Λ and v are the two masses of S2; G_F scales as 1/v². | 5: couplings run. Only Λ-type invariants and amplitudes are objective (B6, B7). A "fixed coupling" must name its scale. A scalar (Higgs) gradient term is not invariant under point-dependent units unless ξ = 1/6 or the term is added (FR10, HGG); not checked here. | Survives with REG and HGG. |
| PHASE | relations are between a body and its rest state; ratios. | Not tested. | No clash seen. |
| UFF / constant ratios (MET, RAT, NOF) | unchanged by units. | Rule on absolute structures: constant ratios are exactly what F3 calls absolute. | **Clash** through RAT. |

The clashes with STO:

1. **Constant ratios (RAT).** Adding constant mass ratios removes STO's one local observable, O6 (S3, clocks and free fall). Universal free fall alone (β = d ln(v/Λ)/dU = 0, card D2-05) removes only the free-fall half; a drift of v/Λ in time, read by clocks (N2, N5), remains. STO's global form also adds Λ = κ⟨T⟩/4 and a closed universe, which this premise does not touch. RAT can be kept only as the frozen sector (E7).
2. **Metric-only gravity (MTO).** MTO, not Einstein's equations, clashes: the selection rule asks v/M_Pl and Λ_QCD/M_Pl to be fields (F3), so it wants further fields. With those fields as sources, Einstein's equations with constant M_Pl stand (L16, T5). This holds when a field that sets masses counts as gravitational (FR09 records MTO as denied by the STO rule). Metric-only gravity holds only in the frozen sector (E7).
3. **Galilean symmetry (GBO).** It conflicts with change 1 and with the light cone used by EM. It can be kept only as the slow limit.

**Withdrawn claim (first version of clash 2).** "Einstein's equations with a constant M_Pl clash with STO, because they make M_Pl/mass a constant; a version with M_Pl as a field is a different theory." Withdrawn after review E1. Constant M_Pl is a choice of units, not a physical premise: the ratios can vary as matter-sector fields (L16 and T5 use Friedmann's equations with constant G). The frame with varying M_Pl is the same scalar-tensor theory in other units (correspondence.md: "that is change 2 made local"). The term 6M²(∂Ω/Ω)² shows only that M must transform, with a gradient term, when one changes frame.

## F04 · Smallest extension

Exhaustive search over the 512 subsets of the nine additions (`check.py`). A card counts only when its whole need-set is included.

These counts depend on how the additions are cut (see the sentence above the F01 table and the coarse cut below).

| Additions | Cards whose `silent_on` gap is closed (of 42) | A best set |
|---|---|---|
| 1 | 4 | GRAV |
| 2 | 8 | three ties: MOT EM; MOT GRAV; EM QM |
| 3 | 14 | MOT EM GRAV |
| 4 | 20 | MOT EM GRAV QM |
| 5 | 27 | MOT EM GRAV QM STAT |
| 6 | 33 | + QCD |
| 7 | 38 | + PHASE |
| 8 | 41 | + WEAK |
| 9 | 42 | + UFF |

- To close all 42 gaps, all nine are needed in this cut. Each one blocks at least one card.
- UFF clashes with STO. Without it the largest count is 41 of 42: D2-05 stays, and STO is not silent in the usual sense there, since S3 and L12 predict a departure.
- There is no sharp knee. Each addition from the third to the seventh gives 5 to 7 cards.
- A useful middle set is **MOT, EM, GRAV, QM, STAT** (27 cards). It is Lagrangian mechanics, Maxwell, Einstein, quantum mechanics and statistical mechanics: textbook physics, imported.
- Clash 2 removes MTO from GRAV, not the field equation. No card is lost. Without MTO the FR09 route no longer selects the equation, so it is imported directly.

**Coarse cut.** If MOT, EM, QM, QCD and WEAK are one addition ("a quantum field theory with a standard action"), then that one gives 19 cards, with GRAV 27, with STAT 36, with PHASE 41, with UFF 42. So "nine" is a property of this cut, not of the laws. The stable statement is narrower: a field theory of matter and light, a gravity equation and a rule for states are separate here, and STO supplies none of them.

What stays open after all nine: the values of α, G, ħ, f_p and the couplings; why there is a single outcome; why the start of the universe was special; how a given hole got its mass; why a given crystal or superconductor exists (PHASE only assumes it); and every ratio that STO says must be a field, whose dynamics it does not give.

## F05 · For the author

Each is a choice to accept or refuse. None follows from STO's principle.

| # | Proposal | Testable consequence |
|---|---|---|
| P1 | Accept a free-motion action with masses that may depend on the point (MOT). | None new. The mass-gradient force is already S3, bounded by N2. |
| P2 | Accept Maxwell's theory with α fixed, and require the cut-off to follow the masses (EM with REG). | None new. α fixed under a change of v/Λ is already assumed in N1. |
| P3 | Accept Einstein's equations with the ratio fields as sources (GRAV). Metric-only gravity (MTO) holds only in the frozen sector (E7). | None new beyond P4. |
| P4 | Treat M_Pl constant or M_Pl as a field as two unit frames of that theory. | γ − 1 = −2f for a universal scale share f. Already bounded (E8b: f ≤ 1.25·10⁻⁵, Cassini as quoted in STO). The field's potential and coupling are not fixed, so no value is predicted. |
| P5 | Accept quantum mechanics as imported, with time read off a reference clock (QM). | No testable consequence. |
| P6 | Accept a thermal weight with T transforming as a mass (STAT). | No testable consequence: it is the same physics in other units. |
| P7 | Import the Standard Model field list for the strong and weak interaction (QCD, WEAK). | No testable consequence beyond the Standard Model. f_p stays an input. |
| P8 | Refuse a general premise for states of matter (PHASE). Treat those cards as applications. | No testable consequence. |
| P9 | Refuse constant mass ratios (RAT) as a law. Universal free fall alone (β = 0) removes only the free-fall half of O6. | Testable, and it is O6 itself: composition-dependent fall and clock drift may exist. STO predicts no size; both are bounded (N2, N5). |

## Limits

- One sorter, one pass. A different cut gives different counts.
- The cards were chosen by topic, so the counts say nothing about physics as a whole.
- The Weyl tests are on single terms and one conformally flat metric. They do not test a full theory.
- The effect of point-dependent units on the Schrödinger equation and on equilibrium is not proved.
