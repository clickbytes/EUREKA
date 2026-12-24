# STO: the table of claims

Quotations are from `related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/theory.md` at STO commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. Line numbers are of that commit. Paths under `proofs/`, `docs/` and `tests/` are in the STO repository. T00 to T03 are notes in EUREKA (`docs/STO-T0*.md`); they are proposals that STO has not accepted.

Kinds: definition, premise, known theorem, own proof, limit, test.

**Glossary**

1. T: trace of the energy-momentum tensor; zero for light; ⟨ ⟩ is the average over the 4-volume of the whole history.
2. v: Higgs value; Λ_QCD: strong-interaction scale; M_Pl: Planck mass; α: fine-structure constant.
3. Λ alone: cosmological constant (in S2 and aΛ + bv it means Λ_QCD); κ = 8πG/c⁴; R: spacetime curvature.
4. Matter clock: a clock whose rate is set by particle masses and couplings, such as an atom; gravity clock: one set by G, such as an orbit.
5. Ω_K: curvature parameter, negative for closed space; w: pressure divided by energy density.

## Row 1 · Principle

- **Kind:** definition
- **Quote** (theory.md:12): A statement about the world is **objective** exactly when it stays the same under every admissible change of description at once.
- **Quote** (theory.md:14): The proposal is that there are five, and that they belong together.
- **Premises:** The list of five changes (theory.md lines 18-22): coordinates; units; reference clock; labelling of a history; renormalisation scale. That the list is complete and belongs together is proposed, not proved.
- **Contradicted by:** none
- **Check at:** Nothing to prove for the definition. The five changes are listed in theory.md lines 16-24; docs/correspondence.md section 1.
- **Proposed correction:** none

## Row 2 · Selection rule

- **Kind:** premise
- **Quote** (theory.md:46): an objective theory contains no absolute structure except the causal class.
- **Premises:** The notion of absolute structure (Anderson, Friedman). One scale alone is locally absolute (F1), so the rule concerns ratios of scales: v/M_Pl and Λ_QCD/M_Pl must be fields.
- **Contradicted by:** none (a field may couple arbitrarily weakly; theory.md line 192 says a null result cannot refute it)
- **Check at:** proofs/absolute.py: f1_single_scale_can_be_gauged_away, f2_ratio_is_invariant, f3_count_fixed_ratios. These check the counting, not the rule.
- **Proposed correction:** none

## Row 3 · O1 · two invariant structures

- **Kind:** premise
- **Quote** (theory.md:52): There are two invariant structures: the causal one (light cones), which matter does not carry, and the breaking of scale T, which matter does carry.
- **Premises:** Matter with energy-momentum trace T. That clock rates can be assigned to matter and causal structure cannot is imported from the sibling project time-matters (D3-001, D3-003).
- **Contradicted by:** none
- **Check at:** proofs/trace.py: t1_fluid_trace, t2_scalar_trace, t3_maxwell_trace (the values of T only). The imported part is not proved in STO.
- **Proposed correction:** T01: Einstein's gravity carries duration too, through the Planck mass (proposal to consider).

## Row 4 · O2 · duration

- **Kind:** definition
- **Quote** (theory.md:53): Time is broken scale: objective duration is the scale breaking accumulated along a history; where T = 0 there is order but no duration carried by matter.
- **Premises:** For classical point matter the integral of -T equals the sum of mass times proper time (P1 to P3, a known identity). Not proved for fields in a general quantum state.
- **Contradicted by:** none
- **Check at:** proofs/duration.py: p1_trace_is_proper_time, p2_gas_counts_ticks, p3_light_carries_no_duration.
- **Proposed correction:** T01: the first clause holds for point matter; if meant for all duration (empty solutions of general relativity included) it is a definition, or else doubtful.

## Row 5 · O3 · two sources of scale

- **Kind:** known theorem
- **Quote** (theory.md:54): Scale is broken from two sources: classically by masses (from the Higgs value v and the strong scale Λ_QCD), and by quantum running (β-functions).
- **Premises:** Quantum field theory with the trace anomaly. STO checks it in a one-loop, one-scale model (A1, A2).
- **Contradicted by:** none named
- **Check at:** proofs/anomaly.py: a1_mass_is_anomaly, a2_two_origins_in_the_trace.
- **Proposed correction:** none

## Row 6 · O4 · foundation

- **Kind:** premise
- **Quote** (theory.md:55): Foundation: the Higgs self-coupling and its β-function vanish at the Planck scale (F1, F2).
- **Premises:** A postulate, known from Shaposhnikov and Wetterich 2009. F1 is λ(M_Pl) = 0 and F2 is β_λ(M_Pl) = 0.
- **Contradicted by:** none (in the Standard Model alone F2 fails where F1 holds, D3; with new fields both can be met by choosing couplings, D4)
- **Check at:** proofs/desert.py: d3_foundation_standard_model, d4_two_conditions_two_couplings (numerical).
- **Proposed correction:** none

## Row 7 · S2 · one number

- **Kind:** known theorem
- **Quote** (theory.md:68): For masses m = aΛ + bv, d ln(m_A/m_B) = (f_A − f_B) d ln(v/Λ), f the Higgs-made fraction of the mass.
- **Premises:** Every mass has the form aΛ + bv with Λ = Λ_QCD and a, b constant. The fine-structure constant α is held fixed (N1). The same framework is in Damour and Donoghue 2010 (N1).
- **Contradicted by:** Two detected drifts of ratios of matter clocks whose quotient differs from the quotient of the values of (f_A − f_B). No drift is detected; no number.
- **Check at:** proofs/scale.py: s2_ratio_follows_one_number; free fall: s3_free_fall.
- **Proposed correction:** T00: f need not lie between 0 and 1; reading f as the log-slope of a clock frequency in v/Λ covers hyperfine clocks, the pion and quartz.

## Row 8 · O6 · observability

- **Kind:** known theorem
- **Quote** (theory.md:57): Observability: time carried by matter can be seen only where scale is broken differently for different kinds of matter.
- **Premises:** The two-origin model of S2 (S1 to S4), α fixed. Comparisons are between matter clocks and between bodies made of matter.
- **Contradicted by:** A detected change in comparisons of matter clocks or of free fall that does not follow S2. None detected; no number.
- **Check at:** proofs/scale.py: s1_common_scale_is_units, s2_ratio_follows_one_number, s3_free_fall, s4_common_time_is_rank_one.
- **Proposed correction:** T03: 'Among clocks and bodies made of matter, a change of scale can be seen only where it differs between kinds of matter.' A change common to all masses can show against a gravity clock; its drift is limited to (-2.5 ± 4.8) × 10⁻¹⁵ per year (R342).

## Row 9 · General relativity as the frozen case

- **Kind:** limit
- **Quote** (theory.md:28): General relativity is this theory with changes 2 to 5 frozen: G, Λ and every mass ratio held constant (E7).
- **Premises:** v/M_Pl and Λ_QCD/M_Pl constant; Λ taken as a measured constant.
- **Contradicted by:** none (a measured drift would mean the world is outside this limit)
- **Check at:** proofs/correspondence.py: e7_gr_is_the_frozen_sector; docs/correspondence.md section 2.
- **Proposed correction:** T01 (for E7): say 'all ratios of matter clocks'; a clock made of gravity also depends on the mass in Planck units.

## Row 10 · O5 · closure

- **Kind:** premise
- **Quote** (theory.md:56): Closure: the vacuum curvature is fixed by the history of matter, Λ = κ⟨T⟩/4.
- **Premises:** Global vacuum-energy sequestering (imported, Kaloper and Padilla 2014): a history of finite 4-volume with a future collapse. The local version has Λ = κ⟨T⟩/4 + ΔΛ with ΔΛ free. STO has not chosen between them (decision-o5.md).
- **Contradicted by:** none for the equation as long as the local version is allowed; for the global version see row 11
- **Check at:** proofs/closure.py: c1_mean_curvature_vanishes, c5_local_version_adds_a_free_constant.
- **Proposed correction:** T02: take the local form as the base and keep the global form as a named optional bet. decision-o5.md recommends the global form; the choice is the author's.

## Row 11 · Closed space

- **Kind:** own proof
- **Quote** (theory.md:185): Flat and open self-consistent histories do not exist for any −1 < w < 1/3 (H5 exact for flat, H6 numerical for open dust).
- **Premises:** O5 in the global form; a uniform (homogeneous and isotropic) history; one fluid of constant w (flat space), dust (open space). The closed solutions are Avelino's (2014).
- **Contradicted by:** A measured spatial curvature of the open sign, Ω_K > 0, beyond errors. Reported in decision-o5.md line 32: DESI DR2 with CMB, constant dark energy, Ω_K = (2.3 ± 1.1) × 10⁻³ (2.1σ). With dark energy free (line 36): 10³ Ω_K = 1.1 ± 1.3.
- **Check at:** proofs/selfconsistency.py: h5_flat_one_fluid_never_selfconsistent; H6: x_open_dust, tested in tests/test_proofs.py.
- **Proposed correction:** T02: H5 and H6 cover flat space (constant w) and open dust only; a short proof covers any matter in a uniform, finite history that starts expanding and ends contracting.

## Row 12 · Bounds today

- **Kind:** test
- **Quote** (theory.md:165): Non-universal scale breaking today is below 2.5 × 10⁻¹² per unit potential (free fall), 8.4 × 10⁻¹⁷ per year (clocks).
- **Quote** (theory.md:165): A measurement above these numbers, or a recombination shift without the switch-off, ends O6 as stated.
- **Premises:** N2 (MICROSCOPE, titanium against platinum) and N5 (published clock results); the two-origin model with α fixed.
- **Contradicted by:** By the quoted text: a value of d ln(v/Λ_QCD) above 2.5 × 10⁻¹² per unit potential or above 8.4 × 10⁻¹⁷ per year.
- **Check at:** proofs/core_numbers.py: n2_bound_on_Dq, n5_epochs (arithmetic on published bounds).
- **Proposed correction:** T00: the clock bound is about 1.04 × 10⁻¹⁶ per year. T03: a measurement above the bounds would show what O6 describes; what could end the two-origin model is a detection that does not follow S2.
