# R333 · The closure in STO's own words, and what would count as failure

2026-12-24. Plan: [PLAN.md](PLAN.md). Sources: [sources.md](sources.md). Check: [check.py](check.py). Run: [RUN-001.md](RUN-001.md). The global form of O5 is not adopted by the STO author; everything about it is conditional. No novelty claim.

## Summary

The global form of O5 is the condition that the curvature R averages to zero over the whole history. It is an imported condition, not adopted by STO. If the region or the end cut may be chosen freely, it is nearly always satisfiable, so both are fixed here in advance. Others have tried to match it to our universe with the simplest field and report failure (F02). F04 fixes the matter allowed and what counts as failure for the rest of roadmap 2.

## F01 · The claim

### Short statement

Global form: Lambda = kappa <T> / 4, with no free remainder (DeltaLambda = 0). <.> is the 4-volume average over the whole history. STO writes G + Lambda g = kappa T, so R = 4 Lambda - kappa T, and for constant Lambda and finite 4-volume the closure is the same statement as <R> = 0. This equivalence uses Einstein's equation; it is exact (check.py, 1).

### Quotations

Files are in `related/SPECIAL-THEORY-OF-OBJECTIVITY/` at commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. Each quotation is a whole line or one unbroken piece of it; check.py tests this. Search: grep for O5, the average brackets, "global form" and related words over md, tex, py, json and yaml files. Repeats in FINDINGS.md, review logs, plan.md, archive, figures and the discharge and fit notes are not all copied.


**The claim and what the global form is**

- **Q1** `docs/theory.md:56` · O5
  > | O5 | Closure: the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4. | **derived under global sequestering** (C1: ⟨R⟩ = 0 follows); in the local version (C5) it holds only if a free flux constant ΔΛ vanishes, which that version leaves to observation; with O2 it becomes C3: Λ counts the Compton phase of all matter per unit 4-volume, with a minus sign. Sequestering itself (a finite history, a future collapse) is imported, not derived |
- **Q2** `docs/theory.md:31` · O5 global
  > In its global form it adds one equation, Λ = κ⟨T⟩/4, which requires a closed universe (H5, H6).
- **Q3** `docs/theory.md:42` · T4, C1, C5, H5 to H10
  > - If the space-time average of curvature vanishes, the cosmological constant is Λ = κ⟨T⟩/4 (proved as a conditional, T4). The premise follows in global vacuum-energy sequestering (C1); the local version adds a free constant (C5). Which of the two the theory takes is the open choice of O5. With the global one, space must be closed (H5, H6), the residual Λ is negative for fluids (C3, H7), positive with a light scalar rolling into the singularities and a Planck cutoff (H10), and in either case below 0.42 % of the observed Λ (H8).
- **Q4** `docs/theory.md:74` · T4
  > | T4 | Trace of Einstein's equations: −R + 4Λ = κT; with ⟨R⟩ = 0 assumed, Λ = κ⟨T⟩/4. | symbolic, conditional |
- **Q5** `docs/theory.md:79` · C1
  > | C1 | Under vacuum-energy sequestering (Kaloper and Padilla 2014, read in full) the premise of T4 is a consequence: the trace of their field equation averages to ⟨R⟩ = 0, and Λ = κ⟨T⟩/4. | symbolic |
- **Q6** `docs/theory.md:80` · C2
  > | C2 | A constant vacuum energy drops out of the sequestered source exactly. | symbolic |
- **Q7** `docs/theory.md:81` · C3
  > | C3 | **Ours (the reading).** With P1: Λ_res = −(κħ/4) Φ/V₄, Φ the total Compton phase of all matter in the history and V₄ its 4-volume. For a homogeneous average of fluids, ordinary matter and radiation can only make Λ_res ≤ 0 (known: Avelino 2014); a light scalar rolling into the singularities can make it positive (H10); averaging over collapsing cells instead can give a positive value (Lombriser 2019). | symbolic |
- **Q8** `docs/theory.md:92` · C5
  > | C5 | In the local formulation of sequestering (Kaloper, Padilla, Stefanyszyn, Zahariade 2016, read in full) Λ = ⟨T⟩/4 + ΔΛ with ΔΛ = κ²⟨R⟩/4 free. C1 is its case ΔΛ = 0. C3 and H1 to H6 hold in the global version, or in the local one with ΔΛ = 0. | symbolic |
- **Q9** `docs/theory.md:93` · C6
  > | C6 | **Ours, by the principle.** For any partition of the history into cells, the 4-volume average is the volume-weighted mean of the cell averages, so a partition cannot change Λ = κ⟨T⟩/4. Any other rule, such as the plain mean of cell averages, changes when a cell is split, so it is not objective. A cell-wise Λ that differs from the homogeneous one must come from a different history (an inhomogeneous collapse) or from a constraint imposed cell by cell (the free branch of C5). | symbolic |
- **Q10** `docs/theory.md:103` · E4
  > | E4 | Every GR solution with constant Λ is a local-sequestering solution with ΔΛ = Λ − κ⟨T⟩/4; the global form is GR plus Λ = κ⟨T⟩/4. | symbolic |
- **Q11** `docs/decision-o5.md:5` · O5
  > O5 says that the vacuum curvature is fixed by the history of matter. Vacuum-energy sequestering gives it in two forms, which are one equation with one constant (C5, from Kaloper, Padilla, Stefanyszyn and Zahariade 2016, eqs. 9 and 10):
- **Q12** `docs/decision-o5.md:7` · C5
  > Λ = κ⟨T⟩/4 + ΔΛ.
- **Q13** `docs/decision-o5.md:11` · row "What it is"
  > | What it is | Kaloper and Padilla 2014. Two global constraints; the 4-volume must be finite. | KPSZ 2016. The same cancellation of vacuum energy, from local 4-forms; ΔΛ is a ratio of fluxes, "to be fitted to observations". |
- **Q14** `docs/decision-o5.md:12` · row "Relation to GR"
  > | Relation to GR | GR plus one global equation (E4) | exactly GR with a free Λ, plus the cancellation of the vacuum energy of matter loops (E4) |
- **Q15** `docs/correspondence.md:27` · E4, C1, C5
  > | Λ, a constant of nature. | Λ = κ⟨T⟩/4 + ΔΛ. GR with any Λ is local sequestering with ΔΛ = Λ − κ⟨T⟩/4 (E4). The global form (ΔΛ = 0) is GR with one extra global equation. | **proved** (E4, C1, C5); the choice of form is **open** |
- **Q16** `docs/bridges.md:67` · KP 2014, eq. 3
  > Their eq. (3), M²_Pl G^μ_ν = T^μ_ν − ¼δ^μ_ν⟨T⟩, with ⟨·⟩ the 4-volume average over the whole history, finite only for a universe finite in space-time; "the universe will collapse in the future" is their stated consequence.
- **Q17** `docs/bridges.md:69` · C1
  > - **C1 (bridge).** Averaging the trace of eq. (3) gives ⟨R⟩ = 0; the premise that T4 had to assume is a theorem inside sequestering, and Λ = κ⟨T⟩/4 follows.
- **Q18** `README.md:58` · C5, E4
  > | Λ, a constant | Λ = κ⟨T⟩/4 + ΔΛ: GR is the local form; the global form adds ΔΛ = 0 | ⚖ open choice (O5) | C5, E4 |
- **Q19** `docs/summary.md:14` · C5
  > - **One open choice (O5).** Under vacuum-energy sequestering, Λ = κ⟨T⟩/4 + ΔΛ (C5). With ΔΛ = 0, the global form, Λ is fixed by the history of matter. Space must then be closed (H5, H6), and the present acceleration must be transient. If that transient has decayed by the turnaround (H8's assumption), the constant part of Λ is below 0.42 % of the observed value. With ΔΛ free, the theory is exactly general relativity for cosmology. The choice is laid out in [decision-o5.md](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/decision-o5.md) and belongs to the author.

**Commitments: space, fate, dark energy, sign, falsification**

- **Q20** `docs/decision-o5.md:13` · row "The universe", H5, H6
  > | The universe | must be closed (H5, H6) and must recollapse | any curvature; may expand for ever |
- **Q21** `docs/decision-o5.md:14` · row "Today's acceleration", H8
  > | Today's acceleration | almost all of it must be a transient that decays before the turnaround (H8: the constant part is below 0.42 % of the observed Λ) | may be ΔΛ itself |
- **Q22** `docs/decision-o5.md:15` · row "sign", C3, H10
  > | The sign of the constant part | fixed by the history: negative for fluids (C3, Avelino 2014); positive with a light scalar and a high cutoff (H10) | free |
- **Q23** `docs/decision-o5.md:16` · row "singular ends", H11, H12
  > | What the principle can say at the singular ends | a cutoff-independent bound (H11), with a physical cutoff in one model (H12) | nothing is needed: ΔΛ absorbs it |
- **Q24** `docs/decision-o5.md:17` · row "Refuted by"
  > | Refuted by | a measured Ω_K > 0 beyond errors (open space, k < 0; Ω_K = −k/(aH)², so closed space has Ω_K < 0); a dark energy that stays constant (w = −1) for good; a universe that does not recollapse | nothing cosmological; only O6 (N2, N5 to N11) can refute the theory |
- **Q25** `docs/decision-o5.md:18` · row "Status"
  > | Status of O5 | a prediction | a cancellation without a prediction |
- **Q26** `docs/decision-o5.md:23` · global bets
  > - **Global.** The theory makes two cosmological bets beyond GR: space is closed, and the present acceleration ends. Both are open to measurement now (Ω_K, w(z)). A robust detection of Ω_K > 0 (open space) would end the theory in this form; a flat universe can only be approached, never confirmed, so the test is one-sided. Planck 2018 with BAO allowed it (Ω_K = 0.0007 ± 0.0019). DESI DR2 with the CMB and w = −1 leans the other way, 2.1σ toward open space; with the dark energy left free that pull is gone (see *The data since*, below).
- **Q27** `docs/correspondence.md:28` · H5, H6, H8
  > | Spatial curvature k, a free initial condition. | In the global form k > 0 is required (H5, H6). Its size bounds the residual Λ (H8). | **proved** under the global form |
- **Q28** `docs/correspondence.md:48` · H5, H8
  > | The value of Λ | fixed by the history in the global form | free | a measured Ω_K ≥ 0 or a dark energy still constant at the turnaround ends the global form (H5, H8) |
- **Q29** `docs/correspondence.md:49` · fate
  > | The fate of the universe | finite: a crunch, in the global form | any | the same tests |
- **Q30** `docs/correspondence.md:63` · C5; infinite universes
  > The 4-volume average is not defined. The global form excludes them (matter scales vanish, D'Amico et al. 2017); the local form allows them, with ΔΛ free. | **proved** as a dichotomy (C5)
- **Q31** `docs/theory.md:86` · H1
  > | H1 | **Ours.** In flat space a dust history with the residual Λ it produces is never self-consistent: \|Λ\| comes out as twice κ⟨ρ⟩/4 for every Λ. | symbolic |
- **Q32** `docs/theory.md:88` · H3
  > | H3 | **Known (Avelino 2014, arXiv:1410.4555, read in full), reproduced as a gate for constant w.** With closed space a self-consistent dust history exists: at maximum expansion \|Λ\|/3 = 0.938 k/a²_max (matter term 1.938, curvature −1). Within this theory space must be closed. | numerical |
- **Q33** `docs/theory.md:90` · H5
  > | H5 | **Ours; corrects a statement of Kaloper and Padilla 2014.** Flat space, one fluid with −1 < w < 1/3: \|Λ\| / (κ⟨−T⟩/4) = 2(1−w)/(1−3w) > 1 for every Λ (exact, Wallis integrals). No flat history closes on itself; KP 2014 (arXiv:1406.0711, after their eq. 46) assert that one exists for k ≤ 0. | symbolic |
- **Q34** `docs/theory.md:91` · H6
  > | H6 | **Ours.** Open space (k < 0) with dust: the same ratio is above 2 for every Λ. | numerical |
- **Q35** `docs/theory.md:94` · H7
  > | H7 | **Ours (the threshold); the logarithm at w = 1 is noted by Kaloper and Padilla 2014 and by Avelino.** In the global version, a positive residual Λ needs a component with p > ρ/3 that is large at turnaround: in a closed dust history, the share s* = ρ_w/ρ_dust at turnaround above which Λ > 0 is 2.8 (w = 0.4), 0.89 (w = 0.5), 0.20 (w = 0.7), 0.020 (w = 0.9). At w = 1 the average diverges logarithmically (ρa³ ∝ 1/t at the bang); Kaloper and Padilla cut this off at the Planck density, where it is finite but large (see H9). | numerical, symbolic |
- **Q36** `docs/theory.md:95` · H8
  > | H8 | **Ours, under a stated assumption** (the transient dark energy has decayed before the turnaround, which lies in the future). \|Λ_res\|/Λ_obs < u*(−Ω_K)/Ω_Λ. With Planck 2018 + BAO, Ω_K = 0.0007 ± 0.0019 (eq. 47b), Ω_K ≥ −0.0031 at 2σ, so \|Λ_res\| < 0.42 % of the observed Λ. Within the global choice, essentially all of today's acceleration is the transient. | symbolic, numerical |
- **Q37** `docs/theory.md:184` · H8, H10
  > - **The measured flatness leaves almost nothing for the residual Λ (H8, H10).** Under the global choice, if the transient has decayed before the turnaround, the residual is smaller than 0.42 % of the observed Λ. It is negative for fluids. With a light scalar rolling into the singularities it is positive (H10), and then its sign depends on the Planck cutoff. A dark energy that is still exactly constant when the expansion stops would refute the global form.
- **Q38** `docs/theory.md:185` · H1 to H6
  > Refutable: a measurement establishing flat or open spatial geometry, would end O5 in its global form.
- **Q39** `docs/theory.md:195` · scope
  > - **Sequestering itself, and which version**: C1 to C4 and H1 to H8 hold in the global reformulation (or the local one with ΔΛ = 0), which needs a history finite in space-time: a closed space and a future collapse. Whether the world is like that is not shown. The global choice is proposed to the author, not adopted (C5). Its consequences are refutable: a measured Ω_K ≥ 0, or a dark energy still constant when the expansion stops, ends it.
- **Q40** `docs/theory.md:196` · H8 assumption
  > - **H8's assumption**: the transient dark energy must have decayed before the turnaround. No model of today's acceleration that satisfies the global version has been found. H10's scalar is not one: it is subdominant at the turnaround (1.5 % of the density there). H10 shows only that such a field is allowed and what it does to the sign. With a Planck-scale cutoff the self-consistent residual Λ is then positive, about 0.88 k/a²_max, and H8's bound tightens to below 0.13 % of the observed Λ. The sign of the residual depends logarithmically on the cutoff, i.e. on Planck physics. Other transients (a component that decays into dust or radiation) are not yet computed. An ekpyrotic potential (w > 1) is excluded by the dominant energy condition, which Kaloper and Padilla assume.
- **Q41** `docs/theory.md:199` · status
  > - **Which form of O5**: global or local. Laid out for the author in [decision-o5.md](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/decision-o5.md); not decided.

**The ends, the cut, the bounce**

- **Q42** `docs/theory.md:96` · H9 (superseded by H10)
  > | H9 | **Ours, corrected the same day.** In a collapse the kinetic energy of a homogeneous scalar grows as a⁻⁶ and beats dust and any power-law potential, so w → 1 and ∫T a³dt grows like ln(1/a) (exact for kination; numerical for V = m²φ²/2: +0.976 per decade of a). Kaloper and Padilla 2014 already note this logarithm and cut it off at the Planck density. With the cutoff the integral is finite. A scalar that drives the collapse from the turnaround still outweighs all the dust (−4.53 in the example) after about 4 decades, against about 20 available, so the history with Λ_res ≈ 0 is not self-consistent. *Superseded by H10*, which does the full self-consistent solve. | symbolic, numerical |
- **Q43** `docs/theory.md:97` · H10
  > | H10 | **Ours.** The full self-consistent solve for closed dust plus a light rolling scalar (V = m²φ²/2, m of the order of the curvature scale), with Kaloper and Padilla's Planck cutoff. **A self-consistent history exists, and its residual Λ is positive once the cutoff is high**: Λ_res = −1.70 k/a²_max for a cutoff of 10¹⁰ times the turnaround density, crossing zero near 10²⁶, and +0.884 at 10¹²⁰, almost independent of the field's initial speed. With the mass: +0.96 (m = 0.3), +0.88 (m = 1), about +0.60 (m = 3), negative near −0.5 (m = 10, rough). Only a light scalar reverses the sign of C3. A quartic potential (λφ⁴/4, same V(φ₀)) gives the same pattern: about −1.8 at 10¹⁰ and about +0.97 at 10¹²⁰. So does an exponential one (V₀e^(−φ), λ² = 1 < 6): −2.47 at 10¹⁰, +0.13 at 10¹²⁰, below its recollapse edge at 0.956. So does a second initial state, with four times the potential energy at the turnaround (φ₀ = 0.6): −0.50 and +0.90. The residual becomes logarithmically sensitive to the cutoff. | numerical |
- **Q44** `docs/theory.md:136` · H11
  > | H11 | **Ours.** What is objective at the singular ends, by change 5: H10's residual rises with ln(cutoff) (+0.884 at 10¹²⁰, +0.916 at 10²⁴⁰) but stays below the largest Λ for which the history still recollapses (0.985 in the example). The bound Λ_res < Λ_edge does not depend on the cutoff; the value does. | numerical |
- **Q45** `docs/theory.md:137` · H12
  > | H12 | **The cutoff replaced by physics, in one model.** With the effective bounce H² = (ρ/3)(1 − ρ/ρ_c) (loop quantum cosmology, imported), kination through the bounce contributes exactly what a hard cutoff at 4ρ_c contributes, up to O(ρ/ρ_c). So H10 and H11 hold with ρ_cut = 4ρ_c, and the cutoff becomes a physical density. Open: a repeating bounce makes the total 4-volume infinite, which the global form does not allow. | symbolic |
- **Q46** `docs/theory.md:138` · H13
  > | H13 | **Ours, numerical.** Going back from the turnaround, the bang end is kinetic: with up to 88 % of the turnaround density in the potential (m²φ²/2), the kinetic fraction at 10¹⁰ is above 0.9998. Slow roll attracts forward and repels backward. So a history that starts potential-dominated, as Kaloper and Padilla assume, must start exactly on the slow-roll trajectory or without a singular bang; otherwise H10's logarithm at the bang is there. | numerical |
- **Q47** `docs/correspondence.md:58` · H7, H9 to H13
  > | **Singularities** (bang, crunch, black-hole interiors) | T and ⟨T⟩ are integrated up to a cutoff. For matter stiffer than radiation near the singularity the integral grows like ln(1/a) (H7, H9). The sign of the residual Λ then depends on the cutoff (H10). By change 5, a result that moves with a regulator is not objective, so H10's value is a demand on physics beyond the cutoff, not a prediction. What survives every cutoff is a bound (H11): the residual rises with ln(cutoff) but stays below the largest Λ at which the history still recollapses. Checked for three potentials (quadratic, quartic and exponential). The bang end is generically kinetic, even with most of the turnaround density in the potential, so assuming that the history begins with inflation does not remove the bang's logarithm (H13). In one physical model of the end, an effective bounce at density ρ_c, the cutoff is no longer a choice: the bounce acts exactly as a cutoff at 4ρ_c (H12). A repeating bounce, however, conflicts with the global form's finite 4-volume. GR itself is incomplete there (singularity theorems). | **open**: the theory is silent until the singular ends are described by physics |
- **Q48** `docs/theory.md:198` · H11, H12
  > - **The singular ends**: the residual Λ is objective only as a bound (H11). In one model the cutoff is physics: an effective bounce acts as a cutoff at 4ρ_c (H12). Whether the world bounces, and how a repeating bounce fits a finite 4-volume, is not shown.
- **Q49** `docs/correspondence.md:79` · C6
  > - C6 and change 4: cutting a history into cells is a labelling of the history. C6 shows that the 4-volume average, and so Λ in the global form, does not depend on it. Other averaging rules do, so change 4 selects this rule.

**Topology (a tension STO records and does not close)**

- **Q50** `docs/review.md:118` · R11
  > D'Amico, Kaloper, Padilla, Stefanyszyn, Westphal and Zahariade 2017 (arXiv:1705.08950, S-0029 in mass-confusion; the sentence is quoted in a search summary) say that the global form "picks out a universe with spatially compact sections, which is also temporally finite". Compact is weaker than closed: a flat torus or a compact hyperbolic space is compact with k ≤ 0. H5 and H6 are local Friedmann results and do not depend on the topology, so they add that compactness with k ≤ 0 is not enough for ordinary fluids; k > 0 is needed. No retraction of the 2014 sentence was found.
- **Q51** `docs/bridges.md:86` · H5, H6
  > Closure therefore *requires* k > 0 for any single ordinary fluid. Their paper's own conclusion ("we now require the universe to be spatially closed") stands, now as a necessity rather than one option among compact spaces. A compact flat space (a torus) is excluded too.
- **Q52** `docs/review.md:29` · R12
  > | R12 | O5's form (global or local) is a choice the author has not made. Many results (H1 to H10) hold only in the global form. The README says so in the O5 row and in "What is not proved". | dependence on an open choice | stated; decision belongs to the author |

### Status of each part

"Proved" means proved or checked in STO from stated premises. I did not re-prove STO's rows, except where check.py says so.

| Part | Status | Premises or source |
|---|---|---|
| -R + 4 Lambda = kappa T; <R> = 0 gives Lambda = kappa <T>/4 (T4) | proved, conditional | Einstein's equation, constant Lambda; rechecked here |
| <R> = 0 (C1) | imported | global sequestering action of Kaloper and Padilla; STO averages their field equation |
| Finite 4-volume, future collapse | imported | Kaloper and Padilla; theory.md (O5 row, Q1) says sequestering is not derived |
| Constant vacuum energy drops out (C2) | proved | the sequestered source |
| Lambda = <T>/4 + DeltaLambda, DeltaLambda free (C5) | imported | local form of KPSZ 2016; not opened here |
| Global form itself (DeltaLambda = 0) | assumed | author's open choice (Q41, R12) |
| Lambda counts Compton phase (C3) | proved for classical point matter | P1; quantum states open |
| Partition into cells cannot change the average (C6) | proved | the average is over a given history; it does not say which history or region |
| Flat space excluded, one fluid -1 < w < 1/3 (H5) | proved | homogeneous, whole history |
| Open dust excluded (H6) | numerical only | the table says so (Q34); the prose of Q38 says "do not exist" for the whole w range |
| Closed dust history exists, u* = 0.938 (H3) | numerical only (known, Avelino) | rechecked by quadrature here |
| Space must be closed for every ordinary fluid | proved for flat; numerical for open dust only | open space with other w is not covered by H5 or H6 as worded (see note 1) |
| Residual below 0.42 % (H8) | numerical, under an assumption | transient has decayed before turnaround; Planck 2018 + BAO number not reopened here |
| Self-consistent scalar history, sign change (H10), bound (H11), bang kinetic (H13) | numerical only | light scalar, chosen potentials, Planck cutoff |
| Bounce equals cutoff at 4 rho_c (H12) | proved in one imported model | loop quantum cosmology, up to O(rho/rho_c) |

Note 1. Q38 says flat and open histories do not exist for any -1 < w < 1/3 and then "H6 numerical for open dust". H5 is flat only and H6 is open dust only. The statement for open space with w other than 0 is wider than the two rows. bridges.md:86 has the same wording. I did not check whether another STO proof covers it.

Note 2. Q3 and Q22 say the constant part is negative for fluids. This needs w < 1/3. H7 itself shows that fluids with w > 1/3 can make it positive.

### Where the wording leaves a choice

| Choice | What STO says | What stays open |
|---|---|---|
| Region | "over the whole history", finite 4-volume (Q13, Q16). C6: the partition cannot matter. | Whole of space or one homogeneous patch; lumpy universe; several disconnected pieces; a universe that does not end. C4 averages over the past only and calls itself an estimate. |
| Topology | H5, H6: k > 0 needed. review.md R11: compact is weaker than closed; "stated, not resolved". | Whether "closed" means k > 0, compact, or finite. |
| Ends | Bang to crunch. Stiff ends make the integral grow like ln(1/a). | Whether a history must have both ends, and whether inflation replaces the bang (H13: it does not remove the logarithm in the cases run). |
| Cut | "integrated up to a cutoff"; KP's Planck density; by change 5 only cutoff-independent statements are objective (H11). | Cut at density, curvature or time; same at both ends or not; surface terms; whether a cut theory still "has" the closure or only a bound. H11 is a bound on the residual, shown in one example, not a definition of <T>. |
| Which matter | T is the trace of all matter; radiation has T = 0; H10 counts the scalar field. H8 separates a "transient dark energy" from the constant Lambda. | STO does not say in one place that the dark energy field belongs in T. It is implied by H10 and H9. Quantum states: open (correspondence.md:61). The anomaly part is in T (A3); no closure run includes it. |
| Vacuum part of T | C2: a constant vacuum energy drops out. | Where the zero of a potential V is put does not matter for the same reason. A vacuum that changes in a step (discharge) is not constant: STO puts it in the local form (discharge-plan.md:125). Lambda in the closure is the remainder, not a bare constant. |
| Which "Lambda" | Constant part; today's acceleration is "a transient". | If Lambda is read as today's observed dark energy, the sign fails (reading E below). |
| Bounce | H12: acts as a cut at 4 rho_c; "a repeating bounce makes the total 4-volume infinite, which the global form does not allow". | One bounce inside a finite history; one cycle of a repeating one; which quantity is averaged, since with a modified Friedmann equation R is no longer 4 Lambda - kappa T of the matter alone, so <R> = 0 and Lambda = kappa <T>/4 are different conditions. STO says nothing on this last point. |
| Averaging rule | 4-volume weight (C6). | Lombriser's cell-wise rule is placed in the local form (Q9), not excluded by the average itself. |

### Readings that make the claim empty

"Exact" items are checked in check.py.

- **A. Free region. Nearly automatically true.** In closed dust with Lambda = -3u (units of the turnaround), R = 3(1+u)/a^3 - 12u. Over the whole history <R> = 0 only at u* = 0.938. But for u = 0.5 there is a symmetric piece around the turnaround with <R> = 0, because <R> is negative near a = 1 and positive over the whole. The same intermediate-value step works for any u between 1/3 and u* (for u above u*, a one-sided piece from the bang works). For u <= 1/3, R >= 0 everywhere and no region works. So if the region or the two cuts can be chosen freely, the closure stops selecting u. The wording "whole history" forbids this; a cut in time would bring it back. R324 found the same for a cut while expanding. Exact for the sign change; the root is numerical.
- **B. Average as a limit. Automatically true for diluting universes with Lambda = 0.** Flat dust, Lambda = 0: int rho a^3 / int a^3 = 3C/t^2, which goes to 0 = 4 Lambda. So an ever-expanding universe would pass, against H1's note that the average "is not defined" there. STO excludes this by demanding finite volume, which is a premise, not a result of the identity. In the same reading an eternal expansion with Lambda > 0 is automatically false (<R> goes to 4 Lambda). Exact.
- **C. Local form. Always true.** DeltaLambda = Lambda - kappa <T>/4 can be read off any GR history with finite volume (E4). STO says this itself: "an accounting identity" (decision-o5.md:52). Exact.
- **D. Uncut kinetic end. Automatically false.** a^3 ~ t, p = rho: int rho a^3 dt diverges like ln, the volume does not. Then no finite Lambda satisfies the closure (R326; H9). Exact for this asymptotic form. With a cut the value moves with the cut (H10). So the reading "no cut" is false for such histories and the reading "any cut" is loose.
- **E. Constant positive Lambda as today's dark energy, ordinary fluids. Automatically false.** w <= 1/3 gives T <= 0, so Lambda = kappa <T>/4 <= 0 (C3). STO avoids this with the transient. Exact.
- **F. Conformal matter only. True with no content about matter.** T = 0 gives Lambda = 0. A closed radiation universe with Lambda = 0 has R = 0 at every point, so the closure holds for every size of it. Exact. It selects Lambda = 0 and nothing else.
- **G. Transient taken as any field one likes.** If the dark energy potential may be chosen after the fact, one number (the closure) can probably be met by shaping it. STO says no model satisfying the global form has been found (Q40). This is a conjecture here, not tested; it is for F04 to fix the class.

No reading was found in which the global form, with finite 4-volume, whole history, fixed matter class and no cut, is true or false by the identity alone. That is not a proof that none exists.

### What F04 should fix (suggestions only)

Whole history, no free choice of region; finite 4-volume as a premise; a stated rule for the ends, with the part that depends on the cut listed separately; the dark energy field inside T; only a constant may drop out; no bounce, or a stated choice between <R> = 0 and the matter form.

## F02 · Earlier work

Full list, queries and depth of reading: [literature.md](literature.md).

- **The nearest predecessor is Ferreira and Avelino (arXiv:1508.00631).** They took a linear potential with matter and curvature, asked for |w+1| < 0.1 and |Omega_K| < 0.005, cut both ends in density, and report no solution compatible with observations. Our R326 reached a similar conclusion by an inequality without knowing this paper. The priority is theirs.
- Kaloper and Padilla give existence arguments and estimates, not a fit. Avelino shows that the average diverges at a kinetic collapse, and that black hole interiors may matter.
- We found no history that satisfies the closure and matches today. This rests on five searches, not on a full walk through the citations.

## F03 · Today's numbers

Sources are in [literature.md](literature.md). Omega_K < 0 means closed.

The reference row with a cosmological constant (DESI DR2 + CMB) has an interval of two standard deviations that lies wholly on the open side. A closed history therefore relies on Planck + BAO, or on the rows where dark energy is free. This is a real tension for the global form and is carried through all boxes.

## F04 · Allowed matter and failure conditions

Written by the coordinator from F01 to F03, and committed before B1 to B4 are executed. Not widened later.

**The condition.** The integral of R over the whole 4-volume is zero. No free region: the whole history counts, from one end to the other. A limit of ever larger finite regions does not count as a finite history.

**The class.**

1. General relativity. Closed, homogeneous and isotropic space. One expansion from a bang, one collapse at the end. No bounce.
2. Radiation, conserved dust, and one canonical scalar field with a potential V that is a single-valued, continuously differentiable function of the field. V may be negative. A constant in V is allowed, because the closure cancels it.
3. No interaction of the field with matter. No phantom field.

**Match with today.** All of these at a = 1:

- -0.0031 <= Omega_K < 0;
- Omega_m between 0.29 and 0.345, with radiation as measured;
- for a between 0.5 and 1, the field has -1 <= w <= -0.9, the window of Ferreira and Avelino;
- before that, the field is a negligible share of the total, except possibly near the bang.

**The ends.** Any cut is stated as an energy density, the same at both ends. Results are given as a function of the cut. A result that holds only for one chosen cut is marked so.

**Gate K0.**

- *Yes, completely:* for histories in the class, moving the cut between a density of 10^60 times today's and the Planck density decides by itself whether the closure can hold, and no necessary condition is free of the cut.
- *Within limits:* there is a necessary condition free of the cut, or a stated part of the class in which the integral converges.
- *No:* the integral converges for the whole class.

**Gate K1.**

- *Yes:* one history is given, with its potential, that meets the condition and the match. Existence must be argued, for example by continuity between a positive and a negative value of the integral. A numerical solution alone is a control.
- *None:* a proof for the whole class.
- *Open:* anything else. Then B4 is tried once.

**Price, for C1.** Each dimensionless number of the potential and of the start is varied alone, with the constant in V free to restore the closure. The price is the largest relative change that still matches today. A price below one part in a million is called fine tuning.

**What would not be a success.** A history that fits only because the field was shaped for it shows that the closure is possible. It does not support STO.

### Note of 2026-12-24, after the review

F04 above is unchanged. These readings are used from here on. Two are corrections of errors in F04.

1. **Correction.** "w of the field" means w of the field together with Lambda, since only their sum has a meaning.
2. **Correction.** The constant in V cannot restore the closure, because it cancels. The closure fixes the total constant (V and Lambda together). In C1 one number of the potential after today must be named that restores it, and it is counted in the price.
3. The cut is on the total density 3 (H^2 + k/a^2)/kappa.
4. **Gate K0 is answered before B1: within limits.** A field at rest with dust and radiation converges, and R324 gives closed space for every cut. A moving free field diverges like a logarithm. So K0 was not a real test. B1 still has to say how large the divergent part is.
5. The linear potential already has a negative result (Ferreira and Avelino, numerical; R326, conditional).
6. A result that needs w > 1 is marked as breaking the dominant energy condition, and is not used for a conclusion about STO.
7. "Negligible" means that the field with Lambda is below 1 per cent of the total density for a < 0.15, and between a = 0.15 and 0.5 it is at most twice its density today. "Near the bang" means above 10^10 times today's density. The reviewer proposed 1 per cent for a < 0.5. That would exclude the standard model, where the share at a = 0.5 is about 23 per cent.
8. The window -1 <= w <= -0.9 is a choice of this project. It leaves out the central values of DESI DR2 with free dark energy. "None" at K1 means none in this window and class.
9. The limit -0.0031 on the curvature comes from Planck with BAO and a cosmological constant. It is the most generous choice. With free dark energy the limit is about -0.0015 to -0.0020.
