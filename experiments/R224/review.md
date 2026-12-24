# R224 · Independent review (FR07)

[Plan](PLAN.md) · [check](review_independent.py) · [Case FR07](../../reconstruction/FR07.md)

The five targets were derived from the plan and the pinned parents before the author's notes were opened. `sources.md` was seen first, with the plan. Replay `.venv/bin/python experiments/R224/review_independent.py` and `.venv/bin/python experiments/R224/check.py`. Both pass. STO is at `27f8d868ed16cc121bd908dd641cb5859611d6a4`. The repository-wide check was not run.

The core equations are confirmed: `m_i=A/c²`, `m_p/m_i=1+d ln A/d ln N`, `a_X−a_Y=−c² h∂ ln(A_X/A_Y)`, `η_AB≃−(f_A−f_B) d ln(v/Λ)/dU`, and the Tolman bookkeeping of F04.

## ERROR

**E1. The lunar test does not discriminate the `G_XY` alternative** ([F05](F05.md), row "`m_a ∝̸ m_p` (M2/M1)"). A symmetric `G_XY` obeys Newton's third law. The self-force of an asymmetric Moon is then exactly zero. The lunar, Bartlett and Kreuzer numbers bound a failure of M2 (antisymmetric part). They say nothing about a failure of factorization. A symmetric non-factorized `G_XY` with inertia `M` makes free fall depend on composition, so its test is the Eötvös experiment, with the coupling of the source body as the stated assumption. Split the row.

## GAP

**G1. "Factorized pair force: NEEDED" depends on an unstated definition** ([F04](F04.md), FR07 table). Fix one reference body `t`. Define `m_a(X)` by the force of `X` on `t`, and `m_p(X)` by the force of `t` on `X`, in units of `t`. The third law for the pair `(X,t)` then gives `m_a(X)/m_p(X)` equal to the same constant for every `X`, with no factorization. In `G(1+α_Xα_Y)` this ratio is `G_Xt/G_tX=1`. What fails is that `m_a(X)` and `m_p(X)` separately depend on `t`. So the matrix model does not give two bodies with different `m_a/m_p`. It removes the body property that the ratio is meant to compare. State the target as "there exist probe-independent `m_a`, `m_p` with a universal ratio". For that target the verdict is correct.

**G2. M1 follows from universal free fall and M2.** This removes M1 whenever T1 already holds. Let `F` on `Y` from `X` be `b_X m_Y`, with `m_Y` the inertia and `b_X` independent of `Y` (universal free fall, same `r`). The third law gives `b_X m_Y=b_Y m_X`, so `b_X=G m_X`. Hence the force factorizes and `m_a=m_p=m_i` up to one constant. The matrix countermodel necessarily violates T1. The author's list treats T1 and T2 separately, so the countermodel is admissible, but this implication should be recorded.

**G3. The "invariant statement" in [F02](F02.md) is false for universality as defined there.** It says effective metrics `(A_X/A_ref)² g_X` must agree up to constants "for timelike paths of all velocities". Same free-fall paths for the same initial velocity is geodesic equivalence, not homothety. Countermodel: `A_1=A_2` constant, `g_1` Minkowski, `g_2` the Beltrami (projective) chart of de Sitter or anti de Sitter space, `g_2=η/S−k(ηx)(ηx)/S²`, `S=1+kη(x,x)`. All geodesics of both are straight lines in `x`, so bodies with common initial data move together, locally, for every common timelike velocity. The cones differ and the metrics are not conformal (checked in 2D). R177's argument assumes two-way equality of the timelike path sets, which includes equal cones. Add that premise. Rest release alone is weaker still. The one-metric result (3) is unaffected, because conformal metrics share cones.

**G4. `K>0`: "NEEDED" is not shown under the plan's rule.** C0 has no `dτ` and no metric interval, so it does not satisfy P1 or P2; they cannot be stated at `K=0`. The `K→0` limit of the `K>0` theory keeps universality. A `K=0` analogue with species `q_X` shows that the Galilean group does not tie the coupling to the inertia. That is a useful remark, but the verdict should read "domain of the statement" or UNRESOLVED.

**G5. P1 against boost quasi-invariance can be settled; F05 leaves it open.** Add to the premises: at each event, `L(x,·)` is quasi-invariant under the local boosts of the same `g`, pointwise, with `K>0`. FR01 (F01, steps 1 to 4) applies at fixed `x`, since it uses only that the change is affine in `v`. So
`L dt = −A_X(x) dτ + ω_Xμ(x) dx^μ`.
The mass term is redundant: C1 is excluded (`Δ` is not affine). The one-form `ω_X` is not excluded. It contains the `B(x)dt` of C5 and a magnetic-type `C·dx`, and it breaks universality unless `dω_X/A_X` vanishes or is matched. It must be removed by P5. Therefore:

- P1 is REDUNDANT given local boost quasi-invariance about the shared metric and P5 ("no one-form coupling").
- It is not redundant given quasi-invariance alone.
- This replaces P1 by another premise; it does not derive it. C1 remains a valid countermodel inside the present list.

With `K=0` the same pointwise step gives `vᵀMv/2 + C·v + B`, and rotations are needed.

**G6. Shared metric and constant ratios are not separately testable by point-body motion.** `A_X=A_0/f_X`, `g_X=f_X² g` is the same action, as F02 says. So each NEEDED verdict holds only with the other premise fixed, and it presupposes that `g` is defined by something other than the bodies (light fixes only its cone; F01 says this). The invariant premise for one cone is "`A_X² g_X` are proportional". F05 lists MICROSCOPE for both "species metrics" and "varying ratios"; it cannot tell them apart when the species metrics are conformal. Say so in F05 and in section 5 of the case page.

**G7. Weak checks.** The "DD sign" assert in `F03.py` is `x−x=0` after substitution and cannot fail. The convention is checked in STO `trace_coupling.py`; cite that or delete the line.

## On the "common origin" verdict (attack point c)

- "One generating field" is not sufficient, even with one metric. The power law is a valid countermodel. Its `μ_0` is a second constant of the coupling. A variable pure number `y_X(φ)` breaks universality with one dimensional scale and no `μ_0`, so both exclusions in O\* are needed.
- O\* with one metric is sufficient. The proof is dimensional analysis. But O\* already says that every `A_X/μ` is a fixed number, so it contains "constant ratios". It is a stronger form of P4, not a second route to it.
- So the answer is: "common origin" has no verdict until it is defined. Weak reading: insufficient. Strong reading O\*: sufficient with the shared metric, because it assumes the ratios. In neither reading is it necessary. The case page says this in its table and last paragraph of section 2; the opening sentence should add "in the weak sense of one mechanism" before "nor sufficient" (it has the parenthesis, so this is wording).

## WORDING

- **W1.** FR07 section 1: the third law alone does not equate active and passive mass. It needs the factorized force (F04 says so).
- **W2.** FR07 section 4, "no universal active mass": write "no probe-independent active mass" (G1).
- **W3.** [F04](F04.md) "a universal `m_a/m_p` needs M1 as well": same correction.
- **W4.** [F03](F03.md) "The bound on `κ` is the same in all three": for a pure trace coupling `κ=0` identically, so the data constrain nothing there. Say that the data bound on `κ` does not depend on the reading.
- **W5.** [F03](F03.md): `|central|+2σ` is STO's convention, a conservative choice, not a stated 95 % interval of the experiment.
- **W6.** `K<0`, named in the plan's common rules, is not treated. State the domain.

## Sign and normalization of η (attack point f)

With `η_AB=2(a_A−a_B)/(a_A+a_B)`, `a` counted toward the source, and `U=GM/(rc²)>0`, F03 (1) and its sign are correct. STO L12 agrees with `s_STO=d ln m/dU`. STO N2 uses only the modulus. `(1.5+2·√(2.3²+1.5²))×10⁻¹⁵=6.99×10⁻¹⁵`; divided by `2.8×10⁻³` it is `2.5×10⁻¹²`. The clock conversion `d ln(m_p/m_e)/dU=−0.952 κ` and `|κ|≲1.0×10⁻⁶` are consistent. The Sun is the source there and the Earth in MICROSCOPE.

## Sources opened by the reviewer (2026-12-24)

| source | depth | result |
|---|---|---|
| [arXiv:2209.15487](https://arxiv.org/abs/2209.15487) | abstract, through a summarizing fetch | `η(Ti,Pt)=[−1.5±2.3±1.5]×10⁻¹⁵` confirmed |
| [arXiv:2005.11624](https://arxiv.org/abs/2005.11624) | same | `⁸⁵Rb/⁸⁷Rb`, `[1.6±1.8±3.4]×10⁻¹²` confirmed |
| [arXiv:2010.06620](https://arxiv.org/abs/2010.06620) | same | `(c²/μ)dμ/dΦ=7(45)×10⁻⁸` confirmed |
| [arXiv:2212.09407](https://arxiv.org/abs/2212.09407) | same | Al–Fe `3.9×10⁻¹⁴` confirmed |
| [Will, arXiv:1403.7377](https://arxiv.org/abs/1403.7377) | PDF text, Nordtvedt and Newton-third-law passages | `|η_N|=(4.4±4.5)×10⁻⁴`, eq. 66 sign, Kreuzer `5×10⁻⁵`, eq. 72 `4×10⁻¹²` confirmed |

Damour and Donoghue were not opened; STO's `trace_coupling.py` restatement was read in part.

## Verdict per premise (FR07 table)

| premise | author | reviewer |
|---|---|---|
| `K>0`, inertia `A/c²` | NEEDED | NOT AGREED: domain condition; UNRESOLVED as a removal test (G4) |
| velocity only through `dτ` | NEEDED | AGREED inside the list; REDUNDANT if local quasi-invariance is substituted, with P5 (G5) |
| one metric | NEEDED | AGREED, only with P4 fixed and `g` defined independently (G6) |
| constant ratios | NEEDED, sufficient | AGREED, same condition |
| no other force | NEEDED | AGREED; it must cover one-form couplings |
| static weak field | REDUNDANT | AGREED (covariant law) |
| common origin | REDUNDANT, alone insufficient | AGREED for the weak reading; O\* is P4 restated |
| momentum conservation | NEEDED | AGREED |
| factorized pair force | NEEDED | CONDITIONAL: needed for probe-independent masses, not for the ratio (G1); redundant given T1 and M2 (G2) |
| no self-gravity | UNRESOLVED | AGREED |

Recommended run outcome: CONDITIONAL, after E1 is corrected and G1, G3 and G4 are reworded.
