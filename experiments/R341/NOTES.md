# R341 notes: three clocks

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). No novelty claim.

**Summary.** (To be written by the coordinator.)

## F01 · The claim: what STO says

STO is read at commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`. Paths below are inside `related/SPECIAL-THEORY-OF-OBJECTIVITY/`. "theory:57" means `docs/theory.md`, line 57.

### Table

"Status" is STO's own label. Its proofs and numbers were not rerun or rechecked here, except the algebra of S1 to S4. "Matter clocks" means any kinds with masses m = aΛ + bv.

| ID (line) | What it says | Status | Clocks covered | Held fixed |
|---|---|---|---|---|
| O6 (57) | matter time shows only if scale breaks differently for different matter | proved in the two-origin model | matter clocks only | the two-origin premise |
| S1 (67) | a common change of v and Λ leaves mass ratios | symbolic | matter pairs | a, b |
| S2 (68) | d ln(m_A/m_B) = (f_A − f_B) d ln(v/Λ) | symbolic | matter pairs | a, b; no α term |
| S3 (69) | free fall tests the same number | symbolic | matter bodies, clocks | a, b |
| S4 (70) | one shared time iff one composition or v/Λ constant | symbolic | matter kinds under conditions | a, b |
| E7 (111) | all clock ratios constant iff v/Λ frozen; GR is that sector | symbolic | "clock ratios", but the proof has mass ratios only | F3's ratios in the frozen sector |
| N1 (148) | the model is Damour–Donoghue with α fixed | symbolic + gate | matter | α; all fermion masses follow v |
| N2 (149) | free-fall bound on v/Λ per unit potential | numerical | Ti and Pt bodies, no clock | N1 |
| N3 (150) | the same as a shift at Earth and Sun | numerical | none | N1; field sourced by the potential |
| N4 (151) | a 2 % shift needs a tuned coupling | numerical, conditional | none | field excursion |
| N5 (152) | bounds on ln(v/Λ) by epoch | arithmetic on published bounds | today Yb⁺/Cs; quasar H₂; CMB (m_e alone) | two-origin model; proton Higgs share |
| N6 (153) | Th/Sr as the next test; α sets a floor | numerical | ²²⁹Th, ⁸⁷Sr | Yukawas; Sr response to quarks neglected; α separate |
| N7 (154) | a free field cannot shift v/Λ much since recombination | numerical | today's drift bound | linear coupling |
| N8 (155) | general bound for damped linear motion | symbolic, numerical | today's drift bound | linear coupling |
| N9 (156) | a decaying field can carry a 1 % shift | numerical estimate | today's drift, quasars | linear coupling; m = H_rec |
| N10 (157) | price of that field | numerical estimate | none | N4, N9, Planck decay limit |
| N11 (158) | decay through gravity is too slow | order of magnitude | none | standard modulus width |

Imported inputs are named inside N1 to N11 (Damour and Donoghue, MICROSCOPE, Lange et al., Zhang et al., and others). STO's N12 (159) treats a quadratic coupling.

### Answers

**Does STO say what happens to the Planck mass?** Yes, in part.
- G (M_Pl) is a constant and is the unit (Q31). Then only v/M_Pl and Λ/M_Pl can mean anything (Q22).
- The selection rule, a postulate, asks both ratios to be fields (Q20, Q32). So STO allows masses to move in Planck units.
- A common move of both is, for matter, a change of metric (Q23, Q30). STO does not say it is unseen by gravity: gravity then has an extra scalar (Q30, Q34). Light bounds a universal share sourced by the Sun (E8b).
- Under global sequestering, m/M_Pl is set by the whole history and is one number for the whole of space-time (Q21). Then it does not drift. That choice is proposed, not adopted (theory, line 199).
- STO gives no bound on a drift in time of m/M_Pl. We found none by search.

**Does it already compare an atomic clock with an orbit?** No such comparison of drifts was found. The nearest items are: matter against light (E8, Cassini); a static interior clock ratio against an exterior one "read by light or orbits" (Q36); a black hole's lifetime in its own ticks (Q24). None of these is a drift of an orbit against an atom. Search: `theory.md` in the ranges read, and grep for orbit, Kepler, Moon, pulsar, ephemeris, planetary in README, `docs/*.md` (without `material-time*`) and `proofs/*.py`.

**Which free parameters describe a drift?**
- v/Λ_QCD: the only one in O6, S2 and E7.
- v/M_Pl and Λ_QCD/M_Pl: two ratios (F3). Their quotient is v/Λ. The common factor is the second direction. STO gives it no clock.
- α: held fixed in N1. It appears as a separate nuisance drift in N6. It is not part of the two-origin model.
- Yukawa couplings: held fixed (N6). N5's CMB row and N12's follow-up use an electron-only change, which is outside N1.
- M_Pl alone is not a parameter. It is the unit.

**What linear relation already follows?** Let x = ln(v/M_Pl), y = ln(Λ/M_Pl), and f_i the Higgs-made share.
- d ln m_i = f_i dx + (1 − f_i) dy (proved here from m = aΛ + bv; same content as S2).
- Between matter clocks only x − y enters. For any two pairs: (f_C − f_D) d ln(m_A/m_B) = (f_A − f_B) d ln(m_C/m_D). So one number fixes all matter drifts. STO states this (Q29).
- If a clock of another type responded to x and y in a new direction, there would be two numbers, x and y. Then any three drifts would obey one linear relation. This is elementary rank counting. STO does not state it for a gravity clock. It needs: known exponents, no third moving quantity (α, Yukawas, G-independent terms), and the same field history for all clocks.
- A premise inside this: STO's clock is a mass (Compton rate). Real atomic lines depend on m_e, α and, for hyperfine lines, on nuclear factors. They are not of the form aΛ + bv in general.

### Empty readings

These are true by premise or definition and test nothing by themselves.
1. "A common factor cannot be seen in a ratio of two matter rates" (S1). It is arithmetic. O6 adds content only through the premise m = aΛ + bv with fixed a, b and α.
2. "Time carried by matter" (O6). The words exclude gravity clocks. Read as "no clock at all can see a common change", O6 does not follow from S1 to S4.
3. "GR is the frozen sector" and "the theories agree where the ratios are constant" (Q33, Q18). This defines the sector. It is not a recovery that could fail.
4. E7's "exactly when" needs at least one pair with f_A ≠ f_B, α fixed, and every clock a mass. With a clock run by gravity it is not covered. EUREKA already noted this (`docs/STO-T01-DURATION.md`, not STO text). STO's `proofs/correspondence.py` asserts the drift formula and the frozen case; the converse is not a separate assertion.

### Exact quotations

Each line below is copied from the named source line. `check.py` verifies each one. The list holds the rows O6, E7, S1 to S4, N1 to N11 and the sentences on clock-ratio drifts found by grep for drift, clock ratio, clock comparison and atomic clock. It may miss sentences worded otherwise.

> [Q01] `docs/theory.md:57` (O6): Observability: time carried by matter can be seen only where scale is broken differently for different kinds of matter.

> [Q02] `docs/theory.md:67` (S1): A common change of the two mass scales multiplies every mass by one factor; every ratio is unchanged.

> [Q03] `docs/theory.md:68` (S2): For masses m = aΛ + bv, d ln(m_A/m_B) = (f_A − f_B) d ln(v/Λ), f the Higgs-made fraction of the mass. One number, v/Λ, carries everything two kinds of clock can compare.

> [Q04] `docs/theory.md:69` (S3): A body whose mass depends on position falls at rest with a = −c² ∂ ln m; two kinds differ by −c² (f_A − f_B) ∂ ln(v/Λ). Clocks and free fall test the same number.

> [Q05] `docs/theory.md:70` (S4): The matrix of rates of kinds i under conditions j has minors (a₁b₂ − a₂b₁)(Λ₁v₂ − Λ₂v₁): the kinds share one time exactly when they have one composition or v/Λ is constant.

> [Q06] `docs/theory.md:111` (E7): GR is the frozen sector. By S2 every clock ratio drifts as (f_A − f_B) d ln(v/Λ_QCD), so all clock ratios are constant exactly when v/Λ_QCD is frozen. The two ratios of F3 are invariant under change 2, so freezing them is objective, not a choice of units.

> [Q07] `docs/theory.md:148` (N1): Our two-origin model is the dilaton framework of Damour and Donoghue 2010 with α fixed and every fermion mass following v: f_A − f_B equals their charge difference (their Table 1 reproduced to 0.2 %).

> [Q08] `docs/theory.md:149` (N2): MICROSCOPE: the ratio v/Λ_QCD follows the Newtonian potential at a rate below 2.5 × 10⁻¹² per unit potential.

> [Q09] `docs/theory.md:150` (N3): The same bound as a shift: ln(v/Λ) differs from its value far away by less than 1.7 × 10⁻²¹ at the Earth's surface and 2.4 × 10⁻²⁰ in the Sun's potential at 1 au.

> [Q10] `docs/theory.md:151` (N4): A 2 % shift of v/Λ since recombination with a field excursion of one reduced Planck mass needs its universal coupling below 1.2 × 10⁻¹⁰, a cancellation to 7 × 10⁻⁸.

> [Q11] `docs/theory.md:152` (N5): Bounds on ln(v/Λ) epoch by epoch: clocks today < 8.4 × 10⁻¹⁷ per year, quasars (z 2 to 4) < 5.3 × 10⁻⁶, CMB + BAO (z 1100) < 1.9 × 10⁻².

> [Q12] `docs/theory.md:153` (N6): **Ours, as a calculation.** The ²²⁹Th/⁸⁷Sr frequency ratio, measured to 1.06 × 10⁻¹² (Zhang et al. 2024), responds to v/Λ_QCD with K_q = −1.19 × 10⁴. A repeat of that measurement about 3 years later reaches N5's drift bound, provided its systematic uncertainty, which the authors have not yet given, stays at that level. This is a scenario of a single-point repeat at the 2024 precision; a trend fitted to a series, such as the 2025 data of Ooi et al. (SIRA D106), needs about 8 to 15 months of span at that cadence. The two are different scenarios, not a contradiction (SIRA note research/notes/E131-forecast.md, 2026-12-16). At 10⁻¹⁵ the limit is the present bound on the drift of α (K_α = −0.82 × 10⁴): 2.2 × 10⁻¹⁸ per year, 38 times below N5. To go further, α must be measured in the same comparison. **Follow-up 2026-12-16 (SIRA B108, corrected the same day):** a first repeat in the same lab already exists. Ooi et al. (arXiv:2507.01180, read) give a standard error of 280 Hz (1.4 × 10⁻¹³) on the mean frequency at 195 K over four months, with no systematic drift against ⁸⁷Sr; the Nature version (2026, by search) gives 220 Hz over seven months. A standard error of a mean is not a drift bound. A trend over the same span is about 3.5 times less well determined, which gives a 2σ bound on ln(v/Λ_QCD) of about 2.4 × 10⁻¹⁶ per year (1.1 × 10⁻¹⁶ for the Nature figure), 2.9 and 1.3 times weaker than N5. N6's expectation of a longer baseline stands. A fit by eye to the eight plotted points of their Figure 4a (SIRA B109) gives 3.3 × 10⁻¹⁶ per year, 3.9 times weaker than N5, and confirms the factor of 3.5 between the trend and the mean. A fit to the published ν(t) would replace these estimates. **Search level:** a 2026 review (arXiv:2606.26600) quotes the Yb⁺ E3/E2 limit on the drift of α as 1.8(2.5) × 10⁻¹⁹ per year, about 10 times below the 2.2 × 10⁻¹⁸ per year used above; this does not change any bound, since it stays far below N5 (8.4 × 10⁻¹⁷ per year).

> [Q13] `docs/theory.md:154` (N7): **A calculation of a known kind, for a coupling linear in the field (for a quadratic coupling see N12).** A free massive field carrying ln(v/Λ_QCD) cannot shift it by more than about 2 × 10⁻⁶ between recombination and today without exceeding N5's drift bound, whatever its mass. If it oscillates since recombination, the bound is exact: ≤ 1.9 × 10⁻⁶ at m = H_rec, falling as 1/m. If it starts later, or still rolls, the estimates are 2.2 × 10⁻⁶ and 1.2 × 10⁻⁶. A shift of order 10⁻², the level the CMB tests, needs a field whose motion stops faster than Hubble friction can stop it (N4 prices one).

> [Q14] `docs/theory.md:155` (N8): **Ours, as a general bound for linear damped motion.** If after recombination the field's amplitude falls as a^(−p) and it moves today at angular frequency ω₀, then Δ < drift × (1+z)^p / ω₀. This bounds the amplitude of the drift; for an oscillating field, a measurement taken near a turning point sees less. A shift of 10⁻² with ω₀ = H₀ needs p ≥ 1.29. The free field has p = 3/2 but ω₀ ≥ H_rec, so it fails. The attractor of Damour and Nordtvedt (imported) has p = 3/4, and with β = 1 it allows Δ < 2.4 × 10⁻⁴, so it fails too. A shift of order 10⁻² therefore needs energy to leave the field, by decay into radiation or particles; no such model is here. **Corrected 2026-12-16 (SIRA R178, M179): this holds only for a linear coupling.** A coupling quadratic in the field (δv ∝ φ², the axi-Higgs model of Fung et al. 2021, arXiv:2102.11257) makes the observable fall as a⁻³ and oscillate at 2m, and a shift of 10⁻² then needs no decay: see N12. N9 to N11 hold for a linear coupling only.

> [Q15] `docs/theory.md:156` (N9): **Ours, an estimate.** A field that also decays can carry a shift of 10⁻² since recombination past today's drift bound if its lifetime lies between about 3.7 × 10⁵ and 8 × 10⁸ years (m = H_rec). The quasar epoch then sees at most 1.3 × 10⁻⁶, below its bound. The decay products are not checked: their energy depends on the field's coupling, which N2 bounds only in combination (N4).

> [Q16] `docs/theory.md:157` (N10): **Ours, an estimate.** N9's field decays like a fraction of dark matter. Planck allows at most 3.8 % of the dark matter to decay between recombination and today (Poulin, Serpico and Lesgourgues 2016, read). For a shift of 10⁻² this needs the field's coupling d > 0.026 (m/H_rec). With N4, its universal coupling must then cancel to about 4 × 10⁻⁸. That is the full price of a percent-level shift since recombination.

> [Q17] `docs/theory.md:158` (N11): **Ours, an order-of-magnitude estimate.** A field that decays through gravity (Γ ≈ m³/64πM_Pl², the standard estimate for a modulus) decays 97 to 111 orders of magnitude too slowly for N9, across N9's range of masses. So the field of N9 and N10 cannot be a dilaton or a modulus. It needs an invisible decay into a hidden sector with a coupling not suppressed by M_Pl.

> [Q18] `docs/theory.md:30` (GR): - **Exact.** The two theories agree wherever the ratios v/M_Pl and Λ_QCD/M_Pl are constant and Λ is taken as measured. A change of units is then a symmetry of Einstein's equation for any metric (E1 to E1c). A universal variation of scale is, as far as matter can tell, a different metric (E2, Dicke's running units). Proper time is accumulated scale breaking (P1, E3), and a bound clock reads its total mass (E6). A black hole's lifetime, counted in its own ticks, is a pure number fixed by its entropy (E5 to E5c).

> [Q19] `docs/theory.md:31` (Different): - **Different.** Objectivity adds one observable, a composition-dependent variation of scale (O6, bounded by N2 and N5;

> [Q20] `docs/theory.md:46` (rule): F1 shows that one scale is always locally absolute, so the rule can only concern ratios of scales; F3 counts the ratios that the Standard Model with gravity holds fixed: v/M_Pl and Λ_QCD/M_Pl. The rule asks that they be fields. Its observable consequence is O6, bounded by N2 to N5. Under sequestering half of the rule is met: the overall ratio m/M_Pl becomes a quantity fixed by the whole history, universally, so without any composition-dependent signal (G1 to G3). The ratio left absolute is v/Λ_QCD, the one O6 bounds.

> [Q21] `docs/theory.md:85` (G3): | G3 | **Ours.** Of the two fixed ratios of F3, sequestering makes the overall one (m/M_Pl) historical and leaves v/Λ_QCD untouched: one absolute ratio is left, exactly the one O6 can see. | symbolic |

> [Q22] `docs/theory.md:141` (F3): | F3 | With ħ, c, G, v, Λ_QCD the dimension matrix has rank 3: exactly two dimensionless ratios, v/M_Pl and Λ_QCD/M_Pl, are fixed constants of the Standard Model with gravity. | symbolic |

> [Q23] `docs/theory.md:101` (E2): | E2 | **Known (Dicke 1962, via Faraoni and Nadeau 2007).** A mass varying in space in the same way for every body is, for matter, a metric Ω²g: the matter actions are identical. Only a composition-dependent variation is invisible to every choice of metric (O6). | symbolic |

> [Q24] `docs/theory.md:104` (E5): | E5 | A black hole's Hawking lifetime counted in its own Compton ticks is 3840π (M₀/m_Pl)⁴ (photon-only evaporation law, imported): a pure number, the objective form of the lifetime; about 8 × 10¹⁵⁵ for a solar mass. | symbolic |

> [Q25] `docs/theory.md:159` (N12): The lower edge saturates the clock drift bound; inside the window the drift today is 0.22 of the bound at the upper edge; the quasar bound holds by a factor 197.

> [Q26] `docs/theory.md:165` (O6-form): **O6 has a refutable form (N2, N5).** Non-universal scale breaking today is below 2.5 × 10⁻¹² per unit potential (free fall), 8.4 × 10⁻¹⁷ per year (clocks).

> [Q27] `docs/theory.md:172` (table): | clocks, Yb⁺ against Cs | drift of ln(v/Λ_QCD) today | 8.4 × 10⁻¹⁷ per year | N5 |

> [Q28] `docs/theory.md:173` (table): | ²²⁹Th against ⁸⁷Sr (coming) | the same drift | reaches N5 with a single-point repeat ~3 years after the 2024 measurement (a trend fit to a series needs about 8 to 15 months of span, see N6); at 10⁻¹⁵, limited by α to 2.2 × 10⁻¹⁸ per year | N6 |

> [Q29] `docs/theory.md:181` (O6-thm): - **O6 is a theorem, in a stated model.** If mass has two origins, everything observable about "time carried by matter" is one field, ln(v/Λ_QCD), multiplied by one difference, f_A − f_B. This is the refutable core: a bound on free fall (MICROSCOPE) and a bound on clock ratios are bounds on the same quantity (S2, S3).

> [Q30] `docs/correspondence.md:16` (dictionary): If m(x) is the same function for every body, this is a geodesic of Ω²g (E2): matter cannot tell a universal scale variation from a change of metric. The gravitational side is then a scalar-tensor theory, whose Jordan and Einstein frames are two descriptions of one theory.

> [Q31] `docs/correspondence.md:29` (M_Pl): | G (or M_Pl), a constant. | The unit. Every mass is read as m/M_Pl. Under sequestering this ratio is set by the history (G1 to G3). | **proved** (F3, G1 to G3) |

> [Q32] `docs/correspondence.md:30` (frozen): | v, Λ_QCD, the masses of the Standard Model: constants. | Ratios v/M_Pl and Λ_QCD/M_Pl, which the selection rule asks to be fields. GR is the sector where they are frozen: then every clock ratio is constant (E7). | the rule is a **postulate** (F4); the frozen sector is **proved** (E7); the observable part is O6 |

> [Q33] `docs/correspondence.md:38` (cond): 1. the ratios v/M_Pl and Λ_QCD/M_Pl are constant in space and time (no O6 signal; E7: then every clock ratio is constant, and the condition is about objective ratios, not units);

> [Q34] `docs/correspondence.md:41` (scalar): Under (1), E2 shows that any remaining universal variation of scale is absorbed into the metric as far as matter can tell; gravity then carries one extra scalar, which must be as weak as the tests of GR require.

> [Q35] `docs/correspondence.md:47` (compare): | Composition-dependent variation of scale | possible; it is the theory's only observable new content (O6). A free field cannot carry it across cosmic time above about 2 × 10⁻⁶ (N7); a decaying one can, within a window of lifetimes (N9) | excluded (Einstein equivalence principle: universality of free fall and local position invariance) | free fall (η < 2.5 × 10⁻¹² per unit potential, N2), clock ratios (N5)

> [Q36] `docs/correspondence.md:103` (readers): One dimensionless number compares the two readers on the same body. It is the interior part of the clock ratio, read from matter, divided by the exterior part, read by light or orbits:

> [Q37] `docs/summary.md:13` (summary): - **One new observable (O6).** If v/Λ_QCD varies, kinds of matter keep different time and fall differently. Today the drift is below 8.4 × 10⁻¹⁷ per year (N5).

> [Q38] `docs/summary.md:52` (summary): - A composition-dependent drift of v/Λ_QCD above the bounds of N2 and N5 (or, once the nuclear clock has measured it, of N6) would rule out O6 as stated. So would a shift since recombination larger than N7 and N8 allow, unless the field that carries it decays.

> [Q39] `docs/bridges.md:25` (bridge): **S2** and **S3** say that a field shifting v/Λ_QCD changes clock ratios and free fall together.

> [Q40] `docs/bridges.md:43` (N5 row): | Yb⁺ against Cs clocks, drift today | < 8.4 × 10⁻¹⁷ per year | same |

> [Q41] `docs/bridges.md:63` (M_Pl): **What it decides.** Of the three outcomes written in plan.md before the work, the first holds: exactly one dimensionful scale (M_Pl) is fixed once units are chosen, and the principle's content is the demand that the two ratios be fields.

> [Q42] `docs/theory-space.md:72` (L9): In Model B the two kinds of test are not equal. Free fall (MICROSCOPE) bounds the variation per unit potential at 2.5·10⁻¹², the best clock comparison at 1.0·10⁻⁶: free fall is tighter by a factor 4·10⁵ (L9).

> [Q43] `docs/plan.md:261` (N6 follow-up): That is not a drift bound. A trend estimate gives about 2.4 × 10⁻¹⁶ per year (1.1 × 10⁻¹⁶), 2.9 and 1.3 times weaker than N5.

> [Q44] `docs/plan.md:273` (N6 done): 2. **O6 as the theory's experiment.** *The table is in the README under "What the proofs change" (2026-12-07). Done as N6 (2026-12-07): the expectation holds; the nuclear clock passes N5 after a repeat about 3 years later at the 2024 precision, and by a factor of 38 at 10⁻¹⁵, where α becomes the limit.*

> [Q45] `docs/plan.md:344` (M180): The ²²⁹Th/⁸⁷Sr ratio responds with K_q = −1.19·10⁴ to a vev field and with no enhancement to an electron-only field

> [Q46] `docs/review.md:102` (chain): O6's chain now reads in one line: N2 and N5 bound the drift today; N6 says the nuclear clock will tighten it by up to 38 times; N7 and N8 turn the drift bound into a bound on any shift since recombination for free and linearly damped fields

> [Q47] `README.md:35` (O6): Read as a selection rule: **an objective theory contains no absolute structure except the causal class.** General relativity is this theory with changes 2 to 5 frozen. The theory departs from it in one observable (a composition-dependent drift of v/Λ_QCD, "O6"), which current experiments bound and a ²²⁹Th nuclear clock will test.

> [Q48] `README.md:49` (EP): | the equivalence principle | every scale ratio between kinds of matter is constant | ≠ differs: O6 allows a drift, now bounded | S2, N2 to N11 |

## F02 · Earlier work

Full list and searches: [literature.md](literature.md).

- Comparing atomic time with orbital time is old and standard (Dirac, Dicke, Shapiro; reviews by Uzan). A limit on G from an orbit is a limit on G m^2 in atomic units.
- Dent, Stern and Wetterich (arXiv:0808.0702) already write the drifts of alpha, of the mass ratio and of G m_N^2 in common parameters. So a table that joins atomic clocks and orbits is not new in substance.
- If the Higgs value, the strong scale and the Planck mass all move freely, the two mass ratios are independent. Then atoms and orbits alone give no relation between drifts.

## F03 · Existing limits

Full table: [limits.md](limits.md). Per year, one standard deviation:

| What | Value | Clock pair |
|---|---|---|
| fine structure constant | (1.8 +- 2.5)e-19 | two lines of the Yb ion |
| proton to electron mass | (-8 +- 36)e-18 | Yb ion against caesium |
| G from the Moon | (-5.0 +- 9.6)e-15 | Moon against atomic time |
| G from three pulsars | (-0.1 +- 0.9)e-12 | pulsar orbits against atomic time |
| anything from black holes | no measured limit found | - |

## F04 · Class of models and failure conditions

Drafted by the coordinator from F01 to F03, reviewed, and only then committed. B1 to B3 start after that.

**Class.**

1. Einstein gravity in the frame where the Planck mass M is constant. Masses move slowly and uniformly.
2. Three rates: A = d ln alpha/dt, x = d ln(v/Lambda_QCD)/dt, y = d ln(Lambda_QCD/M)/dt. Yukawa couplings and all other pure numbers are fixed.
3. Clocks: optical lines, caesium, the orbit of the Moon, orbits of pulsars, the ringing of a black hole.
4. A drift is driven by one scalar field with a canonical kinetic term, or its cause is left open. Each result says which.

**No open gate.** The first draft of this section had two gates. The [review](review.md), made before freezing, answered both in a few lines. They are recorded as results to be checked, not as tests.

- **R1.** With A, x and y free and Yukawa couplings fixed, the Moon, caesium time and the atomic limits give d ln(m_N/M)/dt = (1/2) d ln G/dt = (-2.5 +- 4.8)e-15 per year. y equals it to this accuracy. This is the known limit on G m_N^2 in other words, and not a success of this project.
- **R2.** Take a field without screening, lighter than the Hubble rate, with one linear universal coupling, and with its energy taken from dark energy. Then the Cassini measurement gives |y| <= 2.6e-13 sqrt(1+w) per year. The Moon is stronger by more than a factor of two when 1+w > 0.009.

**What would change them.** An error above a factor of two in R1 or R2, a direction in (A, x, y) that stays free, or a premise that the lunar data do not support.

**Consequence for the roadmap.** Boxes B1 to B3, C1 and C2 become one checking run, R342. Then D1.

**Two additions to F01, from the review.** STO treats a universal variation separately, as a scalar in gravity, and limits it with light (E2, E8b). In its GR sector both mass ratios are frozen, so a clock run by gravity is constant there too.
