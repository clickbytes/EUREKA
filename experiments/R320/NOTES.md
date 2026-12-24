# R320 notes: how fast may v/Λ change under any allowed law?

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). Reserved evidence: E-275 (not appended here). Translation of known physics. No novelty claim.

u = ln(v/Λ). φ is canonical in reduced Planck units: S = ∫√−g [M²R/2 − M²(∂φ)²/2 − V(φ)] + matter with m_A(φ), M⁻² = 8πG. α_A = d ln m_A/dφ, u' = du/dφ, φ' = dφ/dln a.

**Result (accepted in [review](review.md)).** For one canonical light (m ≲ H0) unscreened scalar with V ≥ 0 in flat GR, coupled to matter only through Λ and v with d ln Λ = (2/9) d ln v, MICROSCOPE and H0 give |d ln(v/Λ)/dt| ≤ 3.0·10⁻¹⁶ per year (1.8·10⁻¹⁶ if 1+w ≤ 1), one to three times the present clock limit; this is a known relation, translated.

## Result in detail

Linked case (d ln Λ = (2/9) d ln v), premises P1 to P6:

- |u'| ≤ 1.8·10⁻⁶ today (free fall).
- |du/dt| = |u'| |φ'| H0 ≤ **3.0·10⁻¹⁶ per year** with no dark-energy data (H0 only; V ≥ 0; flat; GR).
- ≤ **1.8·10⁻¹⁶ per year** if 1+w ≤ 1.0 (the loosest DESI DR2 value used).

The clock limit is 1.04·10⁻¹⁶ per year (R316, 2σ). The ceiling is 1 to 3 times that. It does not replace the clocks; it says how little room is left above them.

## F01 · Ceiling today

**Premises.** (P1) One scalar carries u. Canonical two-derivative kinetic term with positive sign. (P2) Einstein frame, GR Friedmann equation, V ≥ 0. (P3) Light on the scale of the Earth (m ≪ 3·10⁻¹⁴ eV) and unscreened. (P4) The field at the Earth is the cosmic mean: no clustering. P3 allows the whole light range for free fall, but the **drift** reading is for m ≲ H0 (or for a smooth field). For an unscreened linear field with m ≲ H0, local sources add only a nearly static profile, so the local time derivative is the cosmic one and P4 follows from P3 (Shaw–Barrow type of argument; source not opened). For H0 ≪ m ≪ 3·10⁻¹⁴ eV the field oscillates and may cluster. There is then no steady drift, and P4 is a separate assumption that can fail by about 10⁵ in energy. (P5) α, Yukawas fixed; matter feels φ only through masses (no dependence on composition other than through Λ and v). (P6) The link d ln Λ = (2/9) d ln v.

**Free fall.** M²∇²φ = α_E ρ, so φ = −2 α_E G M_E/r. Acceleration of body A: (GM_E/r²)(1 + 2α_A α_E). So **η_AB = 2 α_E (α_A − α_B)** for small couplings. (Damour–Donoghue use φ_DD = φ/√2, α_DD = √2 α, η = α_DD,E Δα_DD. Same thing.)

**In u.** m_A = Λ F_A(u). α_A = d ln Λ/dφ + f_A u'. So α_Ti − α_Pt = (f_Ti − f_Pt) u', with f(Ti) − f(Pt) = −2.83·10⁻³ (DD charges, strange quark left out).
Linked: ln Λ = (2/7) u + const, so α_E = (2/7 + f_E) u' = 0.386 u'. Here f_E = 0.10, from a = 0.30 for a nucleon (R298), used for the Earth as an approximation. f_N = 0.30 ± 0.03 gives f_E = 0.10 ± 0.04, about 5 % in the ceiling.

So η = 2 (0.386) Δf u'². MICROSCOPE: |η| ≤ 7.0·10⁻¹⁵ (|central| + 2σ). The predicted sign is negative, the side this number is for. Hence **|u'| ≤ 1.79·10⁻⁶**.

**Kinetic share.** M²φ̇²/2 = (1+w) ρ_φ/2, so |φ'| = √(3 Ω_φ (1+w)). Equivalently √(6 Ω_kin). H0 = 6.89·10⁻¹¹ per year.

| Input for φ' | φ' ≤ | ceiling, per year | against clock 1.04·10⁻¹⁶ |
|---|---|---|---|
| no dark-energy data: H0 only, V ≥ 0, flat (Ω_kin ≤ 1) | 2.45 | 3.0·10⁻¹⁶ | 2.9 |
| 1+w ≤ 1.0 (DESI+CMB, w0 = −0.42±0.21, 2σ) | 1.45 | 1.8·10⁻¹⁶ | 1.7 |
| 1+w ≤ 0.51 (+Union3, 2σ) | 1.04 | 1.3·10⁻¹⁶ | 1.2 |
| 1+w ≤ 0.27 (+Pantheon+, 2σ) | 0.76 | 9.3·10⁻¹⁷ | 0.9 |
| 1+w ≤ 0.034 (Planck 2018, constant w) | 0.27 | 3.3·10⁻¹⁷ | 0.3 |

Ω_φ = 0.7 and H0 = 67.4 in the data rows. The DESI+CMB fit has its own lower H0 (about 64) and Ω_DE about 0.65 (memory), so these inputs err on the loose side. DESI values are for a w0–wa fit that crosses w = −1. One canonical field cannot do that. So these rows are loose guides, not fits of this class. The Planck row holds for constant w only. If φ is only part of the dark energy, the bound still holds when the other parts have 1+w ≥ 0.

**Pure kinetic field, V = 0.** It dilutes as a⁻⁶. Assume (helium abundance) that at z = 3·10⁸ its energy does not exceed that of matter plus radiation. Then today Ω_kin ≤ 10⁻²¹ and φ' ≤ 8·10⁻¹¹. There is then no visible drift, provided also that no matter coupling drives φ. P5 does not fix the dark-matter coupling, so **no dark-matter coupling that drives φ** is an extra premise here. The R319 estimate of the matter drive (φ' of order the coupling, about 10⁻⁶) covers ordinary couplings only.

**Λ independent of v.** Then α_E = d ln Λ/dφ + f_E u' is a free number. Free fall bounds only the product: **|u' α_E| ≤ 1.24·10⁻¹²**.

| Choice | ceiling on |u'| |
|---|---|
| link | 1.8·10⁻⁶ |
| only v moves, Λ fixed in Planck units (α_E = f_E u') | 3.5·10⁻⁶ (drift ≤ 5.9·10⁻¹⁶/yr, no dark-energy data) |
| general | 1.24·10⁻¹²/|α_E|; opens without limit as α_E → 0 |

α_E = 0 means d ln Λ/dφ = −f_E u'. That is a tuned cancellation for one source.

- **Cassini does not close it.** It bounds products of couplings from above. It never forces α_E away from zero. With α_E = 0 and orbiting bodies like the Earth, γ − 1 ∝ α_Sun α_P = 0, although α_Sun ≠ 0. Planets of other composition (Jupiter) give a term of order u'² times small charge differences, which is negligible. This is a statement about the structure, not a fit.
- **Universality with a second source closes it, weakly, for any α_E.** α_S − α_E = (f_S − f_E) u', so u'² |f_S − f_E| ≤ |u'α_S| + |u'α_E|. Torsion balances toward the Sun give |u'α_S| from η = 2 α_S (f_Be − f_Ti) u'; MICROSCOPE gives |u'α_E| ≤ 1.24·10⁻¹². With η_Sun(Be–Ti) = (−3.1±4.7)·10⁻¹³ (Wagner et al. 2012), f_Be − f_Ti = −0.0072 and f_S − f_E = −0.028: **|u'| ≤ 5.6·10⁻⁵, drift ≤ 9·10⁻¹⁵/yr** (no dark-energy data). **Order of magnitude only.** H is set to fp = 0.048; the liquid-drop value for He is rough. P3 and P4 are needed here too.
  - *Failed estimate, kept:* an earlier version gave H the value 0.093, which includes the volume binding term that a free proton does not have. It gave f_S − f_E ≈ +0.005, |u'| ≤ 1.3·10⁻⁴ and 2·10⁻¹⁴/yr.

## F02 · Total shift

Premises: P1 to P3, V ≥ 0 at all times, and (P7) u' is the same constant through the whole interval (u linear in φ, link unchanged). P7 carries the whole statement. These are trivial (positivity) bounds, not sharp.

|Δu| = |u'| |Δφ|, and |Δφ| ≤ ∫|φ'| dN ≤ √6 N, since |φ'| ≤ √6 (Ω_kin ≤ 1), N = ln(1+z). Cauchy–Schwarz adds nothing here. It matters only for a mean share: ∫|φ'| dN ≤ √(N ∫6 Ω_kin dN).

| Since | N | |Δu| ≤ |
|---|---|---|
| quasar epoch z = 4 | 1.6 | 7·10⁻⁶ |
| recombination | 7.0 | 3.1·10⁻⁵ |
| helium formation, z ≈ 3·10⁸ | 19.5 | 8.6·10⁻⁵ |

With a mean kinetic share (mean over ln a) Ω_kin ≤ s, multiply by √s. The z = 4 figure is no stronger than the quasar measurement itself (R316: 5.3·10⁻⁶, 3σ). Under these premises a shift of 10⁻² since recombination is excluded by a factor of 300. This needs no potential and no dark-matter premise.

## F03 · What survives, what evades

**Two or more fields: survives in the linked case.** du/dt = ∇u·φ̇ ≤ |∇u| |φ̇|, and |φ̇| obeys the same kinetic identity for the whole set. The link makes ∇ln Λ = (2/7)∇u, so the Earth's coupling vector is 0.386 ∇u and η = 2 (0.386) Δf |∇u|². **The same ceiling, for any number of fields.** It needs a positive field metric (it may be curved). P3 and P4 must hold for **every** direction along ∇u: a short-range component drops out of η. A ghost direction evades it.

**Two fields, Λ independent: evaded by orthogonality.** η = 2 (β_E·∇u) Δf. If β_E ⊥ ∇u, then η = 0 for any |∇u| (negative control in check.py). Example: φ1 carries u; φ2 is chosen so that the Earth's vector points along φ2. A second source of other composition again closes this weakly, since β_S − β_E = (f_S − f_E)∇u.

**Nonlinear u(φ).** Today's ceiling survives, because free fall and clocks both read today's slope. **The history bound does not.** Explicit case: u = u0 + κ(φ − φ*)²/2 with the field at φ* today. Then u' = 0, free fall sees nothing at first order, and the past shift κΔφ²/2 is set by κ. κ = 1, Δφ = 1 gives 0.5. This is least coupling (Damour–Nordtvedt, Damour–Polyakov; STO N12 for the quadratic coupling). Other limits on such histories are not applied here.

**Screening.** The ceiling is lost. Free fall then reads a screened source charge, while u' of the field is larger. Whether a lab clock sees the cosmic drift depends on the model. Not computed.

**Heavy field (range below the orbit).** Free fall of MICROSCOPE says nothing. The field oscillates; it gives a periodic signal, not a drift. Short-range tests would be needed.

**Clustered field.** If φ oscillates and is dark matter gathered in the galaxy, the local kinetic energy is about 10⁵ times the cosmic critical density (local density 0.4 GeV/cm³, memory). The amplitude ceiling on du/dt then becomes about 9·10⁻¹⁴ per year. So P4 is essential. This figure is the peak amplitude of an oscillation, not a drift ceiling. For dark matter it cannot pass as a steady drift: at m = 10⁻²² eV the period is about 1.3 yr, and much lighter fields cannot be the galactic dark matter.

**P(X) kinetic term.** A theory L = P(X) with positive energy can screen the 1/r force or change the kinetic identity. The ceiling is not derived for it.

**Negative potential.** Ω_kin may exceed 1. The "no dark-energy data" row is lost. The data rows also need V + K ≥ 0 for the field.

## F04 · Against clocks

- Now: clock limit 1.04·10⁻¹⁶/yr, ceiling 3.0·10⁻¹⁶ (no dark-energy data; H0, V ≥ 0, flat) or 1.8·10⁻¹⁶ (1+w ≤ 1). Clocks already cut into the allowed range.
- Thorium-229: δf/f = K_q δm_q/m_q with K_q ≈ 10⁴ (Fadeev et al. 2021, order of magnitude; δm_q/m_q = u at fixed Yukawas). The ceiling is a fractional drift of at most about 3·10⁻¹² per year. The α sensitivity and the K_q factor have large nuclear uncertainty.
- A clock at precision below the ceiling tests the class further. A null result excludes nothing in the class; u' = 0 is allowed.
- **A detected steady drift above the ceiling** would exclude the joint set P1 to P6 with the chosen φ' input. It would not say which premise fails. The candidates: screening, a second source of coupling that cancels the Earth's charge, clustering, a ghost or negative potential, a change of α or Yukawas, or a short-range or oscillating field.

## F05 · Prior work and label

**Label: known.** A translation into u = ln(v/Λ) of an older relation.

- Damour, Piazza, Veneziano 2002, eq. 18 (opened): d ln e²/(H dt) ≃ ±3.5·10⁻⁶ √(1 + q0 − 3Ωm/2) √(10¹² Δa/a). This is the same structure: free fall times kinetic share gives the drift. They state about 10⁻¹⁶/yr for the bound of that time. Theirs is for α in the runaway dilaton; "model-independent" given their coupling.
- Dvali and Zaldarriaga 2001 (opened): a drifting α forces a fifth force; the kinetic energy cannot exceed the total; with η this gives a lower bound on η. The same logic read backwards, for α.
- Avelino 2016 (opened, abstract and intro): clock limits bound only |ζ|√|1+w|.
- Trivedi 2025 (opened in part): reads clock drifts as a bound on 1+w for assumed couplings.
- Damour and Donoghue 2010: charges used here. Martins and Vacher 2019 (search result only).
- Search: four web queries, listed in sources. Uzan 2011 was not opened. No published version with v/Λ and the 2/9 link was found; that proves nothing.

## Limits and weakest step

**Weakest step: the link**, which keeps α_E away from zero. Without it only |u'α_E| is bounded and the sharp ceiling is lost (only the weak two-source one remains). Within the linked case the weakest step is the homogeneous, non-oscillating field (P3, P4). Smaller points: f_E = 0.10 is a nucleon value used for the Earth; DD's charge difference leaves out the strange quark and has a 15 to 20 % spread (R298), about 10 % in the ceiling. P7 is needed for every history number. H0 = 73 would raise the ceilings by 8 %.
