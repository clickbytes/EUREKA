# R463: STO's N12 with the mass that matter gives the field

[Plan](PLAN.md), [check](check.py) (under 2 s, ends `PASS R463`). Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD). Worker notes, not reviewed. Not blind. No new physics claim and no novelty claim. STO read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93 and not modified. **Reviewed once ([R466](../R466/review.md)): numbers reproduced, no objection that must be fixed; accepted remarks at the end.**

## Verdict

- **The plan's fail test triggers in part.** The induced term needs q = d ln m_matter/du = c + f, and N12's row states no c and no dark matter coupling. `quadratic_field.py` says "Lambda_QCD fixed". Read as fixed against M, that is c = 0, but the row does not say so.
- **c = 0, baryons only:** N12 stands at C = 0.25. Today's envelope is 0.98 to 0.99 of the free one and the edges move by 2 % or less. From C = 3 the change is no longer small (0.80 to 0.88; at C = 10, 0.46 to 0.64).
- **c = 2/7 (portal), baryons only:** at C = 0.25 the envelope is 0.88 to 0.93 of free and the lower edge moves from 7.55 to 6.5×10⁻³⁰ eV. At C = 1 it is 0.58 to 0.73 and the lower edge is 3.9×10⁻³⁰ eV. "The lower edge saturates the clock drift bound" is then false at 7.4×10⁻³⁰ eV (0.89 and 0.59 of N5).
- **Portal with dark matter also coupled (q_dm = c, an assumption):** C = 0.25 already gives 0.46 to 0.64. At C = 1 the field at z = 1100 is 0.15 to 0.21 of the frozen value and clocks give no lower edge.

## Premises

1. u = Cφ²/(2M²), V = m²φ²/2, frozen early (u_ini), flat ΛCDM with radiation: H₀ = 67.4, Ω_m = 0.315, Ω_r = 9.1×10⁻⁵, Ω_b = 0.049, Ω_dm = 0.266. Homogeneous field. Its own density is not fed back into H.
2. Nonrelativistic matter with masses m_i(u), d ln m_i/du = q_i, α fixed.
3. q_b = c + f, with f = 0.048 (free nucleon). Cosmic baryons are about 75 % H and 25 % He by mass, not the Earth's mix, so f = 0.081 does not apply. He binding would raise f to about 0.056 (rough estimate: a quarter of the Earth's binding increment). That is +2 % in q for the portal and +17 % for c = 0 (where the whole effect is about 2 %).
4. Electrons: q_e = 1 + c. Their mass share is at most 5.4×10⁻⁴ (4.8×10⁻⁴ for the H/He mix), so q_b shifts by (1 − f)×share ≈ 5×10⁻⁴. That is 1 % of q for c = 0 and 0.15 % for the portal. Neglected.
5. Dark matter: N12 says nothing (the only dark matter in the rows is N10's decay fraction). Option: q_dm = c.
6. "1 %" is u_ini unless said otherwise. Free fall: N2 = 2.5×10⁻¹², q_E = c + 0.081. Clocks: N5 = 1.04×10⁻¹⁶ per year on the drift envelope. Phase uniform, as in R454.

**Sign of C.** N12 writes "δv = Cφ²/(2M_Pl²)", "For δv_rec = 1 %" and "so C ≥ 0.25: φ_ini = 0.28 M_Pl". The script writes "F = 1 + C phi^2 / M_Pl^2". No sentence states C > 0, and none treats C < 0. A positive δv requires C > 0. A negative shift with C < 0 is not excluded by the model as written.

## Derivation

L = ½(∂φ)² − ½m²φ² − ρ(u). So φ'' + 3Hφ' + m²φ = −(dρ/du)(du/dφ) = −qρCφ/M², and

  **m_x² = qCρ/M² = 3C H₀² (q_b Ω_b + q_dm Ω_dm)/a³.**

For qC > 0 the induced m² is positive. For qC < 0 it is negative and the field grows until the bare mass dominates. Radiation does not source it (T = 0), apart from mass thresholds (see Not checked).

**Regimes.** Let μ = 3C ΣqΩ/Ω_m, the value of m_x²/H² in the matter era (μ = 0.47 q C for baryons; 0.88 C for the portal with dark matter). With x = a/a_eq, m_x²/H² = μx/(1 + x): negligible early, constant in the matter era. In the matter era φ ∝ a^(−p) with p² − (3/2)p + μ = 0:

  p = (3/4)(1 − √(1 − 16μ/9)).

For μ > 9/16 the field oscillates on the induced mass alone, with amplitude a^(−3/4).

**Exact through equality (no bare mass).** φ/φ_ini = ₂F₁(p, 3/2 − p; 2; −a/a_eq). At z = 1100, a/a_eq = 3.14.

**Today (matter era with bare mass).** φ = B(mt)^(−1/2) J_ν(mt), ν = ½√(1 − 16μ/9) = ½ − 2p/3. Matching to the line above gives the suppression of the u envelope:

  **S(q, C, m) = (2/π) [K 2^ν Γ(ν+1)]² (m t_e)^(4p/3)**, K = Γ(3/2 − 2p)/[Γ(3/2 − p) Γ(2 − p)], t_e = 2a_eq^(3/2)/(3H₀√Ω_m).

It equals 1 at μ = 0 and needs μ < 9/16. Against the numerics: the z = 1100 formula agrees to 0.6 % at 7.4×10⁻³⁰ eV. S agrees to 9 % for μ < 0.16 at all three masses (3 % at the lowest mass for μ = 0.156), to 15 % at μ = 0.22, and fails at μ = 0.47 (errors 40 to 105 %), because the onset is then too close to equality. All tables are numerical.

**Numerics.** RK4 in ln a until m_eff/H = 30, then the adiabatic invariant (envelope² ∝ 1/(a³ω)) to today. It reproduces R459's values.

## Tables

Three entries are for m = 7.4×10⁻³⁰ / 2×10⁻²⁹ / 5.08×10⁻²⁹ eV. (a) u(z=1100)/u_ini, instantaneous (free: 0.99 / 0.95 / 0.74). (b) envelope today / free. (c) drift envelope / N5. (d) phases passing free fall, and the largest drift after free fall / N5.

### Baryons only

| c, C | μ | (a) | (b) | (c) | (d) pass, % | (d) drift/N5 |
|---|---|---|---|---|---|---|
| 0, 0.25 | 0.006 | 0.985 / 0.947 / 0.733 | 0.981 / 0.986 / 0.989 | 1.00 / 0.405 / 0.182 | 21 / 63 / 100 | 0.61 / 0.405 / 0.182 |
| 0, 1 | 0.022 | 0.959 / 0.922 / 0.713 | 0.927 / 0.943 / 0.957 | 0.944 / 0.388 / 0.176 | 11 / 28 / 100 | 0.31 / 0.30 / 0.176 |
| 0, 3 | 0.067 | 0.894 / 0.859 / 0.663 | 0.795 / 0.838 / 0.876 | 0.810 / 0.345 / 0.161 | 6.6 / 17 / 42 | 0.17 / 0.17 / 0.156 |
| 0, 10 | 0.224 | 0.693 / 0.665 / 0.510 | 0.456 / 0.549 / 0.640 | 0.465 / 0.226 / 0.118 | 4.8 / 11 / 26 | 0.070 / 0.079 / 0.085 |
| 2/7, 0.25 | 0.039 | 0.935 / 0.899 / 0.694 | 0.876 / 0.903 / 0.926 | 0.893 / 0.371 / 0.170 | 10 / 27 / 84 | 0.28 / 0.28 / 0.170 |
| 2/7, 1 | 0.156 | 0.775 / 0.744 / 0.572 | 0.583 / 0.661 / 0.734 | 0.594 / 0.272 / 0.135 | 6.3 / 16 / 37 | 0.117 / 0.127 / 0.123 |
| 2/7, 3 | 0.47 | 0.457 / 0.438 / 0.331 | 0.180 / 0.275 / 0.386 | 0.183 / 0.113 / 0.071 | 6.6 / 14 / 29 | 0.038 / 0.048 / 0.055 |
| 2/7, 10 | 1.56 | 0.042 / 0.039 / 0.026 | 0.0042 / 0.0113 / 0.036 | 0.0043 / 0.0046 / 0.0067 | 24 / 40 / 56 | 0.003 / 0.004 / 0.007 |

The pass fraction rises again at large C only because the field has become small. All R459 values are reproduced (C = 0.25 portal: 0.88 to 0.93, 0.89 N5, 10.3 % and 84 %; C = 1: 0.59 N5, 6.3 % and 37 %; C = 10: 0.004).

### Portal with dark matter (q_dm = c)

| C | μ | (a) | (b) | (c) | (d) pass, % | (d) drift/N5 |
|---|---|---|---|---|---|---|
| 0.25 | 0.22 | 0.698 / 0.670 / 0.513 | 0.463 / 0.555 / 0.645 | 0.472 / 0.228 / 0.119 | 14 / 35 / 100 | 0.20 / 0.20 / 0.119 |
| 1 | 0.88 | 0.210 / 0.200 / 0.147 | 0.030 / 0.077 / 0.158 | 0.031 / 0.032 / 0.029 | 29 / 50 / 100 | 0.024 / 0.032 / 0.029 |
| 3 | 2.6 | <0.001 (all) | 0.0029 / 0.0071 / 0.013 | 0.0030 / 0.0029 / 0.0024 | 60 / 100 / 100 | same as (c) |
| 10 | 8.8 | ≈0.001 (all) | 0.0007 / 0.0017 / 0.0039 | 0.0007 (all) | 72 / 100 / 100 | 0.0007 |

At C ≥ 3 the value at z = 1100 sits near a zero or far down the decay, so the 1 % premise has no useful meaning there.

### Negative C (portal, baryons only)

| C | (a) | (b) | (c) | lower edge (u_ini = 1 %) |
|---|---|---|---|---|
| −0.25 | 1.06 / 1.02 / 0.79 | 1.14 / 1.11 / 1.08 | 1.16 / 0.455 / 0.199 | 8.6×10⁻³⁰ eV |
| −1 | 1.26 / 1.22 / 0.95 | 1.67 / 1.49 / 1.35 | 1.70 / 0.613 / 0.249 | 1.23×10⁻²⁹ eV |
| −10 | 8.3 / 8.0 / 6.5 | 80 / 33 / 15 | 81 / 14 / 2.8 | no window at these masses (computed values only) |

For c = 0 and C = −1 the envelope grows by 5 to 8 %; for C = −10 by a factor 1.5 to 2.1 (run separately, not asserted).

## What "1 % at recombination" means, and the edges

The text says "δv_rec"; the code uses it as the frozen value. Once the induced mass makes the field decay before recombination these differ. The observable one is the value at recombination, so the premise should be u(z = 1100) = 1 %, which means u_ini = 1 %/(a). The drift in (c) is then divided by (a): for portal C = 1, 0.77 / 0.37 / 0.24.

**Edges in the script.** Lower: the mass where the drift envelope m u_pk equals N5. Upper: not a bound. It is the definition of onset at recombination, m = 1.5 H_rec = 5.08×10⁻²⁹ eV (soft; the drift there must also be below N5, which holds in every case here). With the induced mass the upper edge can be redefined in two ways: (A) total mass at onset, m² + m_x²(z_rec) = (1.5 H_rec)²; (B) the bare mass at which (a) equals the free value 0.740 at STO's edge.

| case | lower, u_ini = 1 % | lower, u(z_rec) = 1 % | upper (A) | upper (B) |
|---|---|---|---|---|
| free | 7.55×10⁻³⁰ | 7.6×10⁻³⁰ | 5.08×10⁻²⁹ | 5.08×10⁻²⁹ |
| c = 0, C = 0.25 | 7.4×10⁻³⁰ | 7.5×10⁻³⁰ | 5.07×10⁻²⁹ | 5.0×10⁻²⁹ |
| portal, C = 0.25 | 6.5×10⁻³⁰ | 7.0×10⁻³⁰ | 5.04×10⁻²⁹ | 4.5×10⁻²⁹ |
| portal, C = 1 | 3.9×10⁻³⁰ | 5.3×10⁻³⁰ | 4.9×10⁻²⁹ | 2.1×10⁻²⁹ |
| portal, C = 0.25, DM | 2.7×10⁻³⁰ | 4.4×10⁻³⁰ | 4.9×10⁻²⁹ | none: decays more than that at any mass |
| portal, C = 1, DM | none | none | 4.3×10⁻²⁹ | none |

(STO's 7.4×10⁻³⁰ is its switch approximation; the exact free field gives 7.55×10⁻³⁰.) So the window does move: the lower edge goes down, and under (B) the upper edge goes down too.

**Energy condition.** The field's share scales as (b) at fixed u_ini, so C ≥ 0.25 only loosens. At fixed u(z_rec) it scales as (b)/(a): for portal C = 0.25, 0.94 at the lower edge and 1.33 at the upper edge, so near the upper edge C would have to be somewhat above 0.25.

## Local field (screening)

In a body the same term is m_x² = qCρ/M². For ρ = 5.5 g/cm³, m_x = 2.0×10⁻¹⁸ √(qC) eV. This is far above the bare mass, but the Compton length is 9.9×10¹⁰/√(qC) m, so m_x R_Earth = 6.5×10⁻⁵ √(qC). For the Sun, m_x R = 3.6×10⁻³ √(qC). In general (m_x R)² = 6qCΦ_N, so the fractional change of the field inside a body is of order qCΦ (about 10⁻⁹ qC for the Earth). A galaxy (Φ about 10⁻⁶) is also unscreened for |qC| up to many thousands. So "local field = cosmic field" holds for the values of C used here. Neutron stars (Φ about 0.2) would have (m_x R)² of order qC and are a separate question, in particular for C < 0.

## What to say about N12

- **c = 0:** "N12 treats the field as free. With Λ_QCD fixed against M_Pl, the mass induced by cosmic baryons changes the window and the drift by about 2 % at C = 0.25, if dark matter does not couple; it matters from C of a few."
- **c = 2/7:** "If the coupling is a Higgs portal, the field is not free: cosmic baryons lower today's envelope by 7 to 12 % at C = 0.25 and by 27 to 42 % at C = 1, the lower edge moves down (6.5×10⁻³⁰ and 3.9×10⁻³⁰ eV at fixed frozen value) and no longer sits at 7.4×10⁻³⁰. If dark matter shares the coupling the effect is several times larger, and at C = 1 clocks set no lower edge."
- **Premise to state:** "The field is treated as free: d ln m/dφ² of the cosmic matter is neglected. This requires Λ_QCD/M_Pl independent of φ (c = 0), dark matter masses independent of φ, C > 0 of order 0.25 to 1, and δv read as the value before recombination."

## Not checked

- Mass thresholds in the radiation era, above all e± annihilation, where the trace is not zero. This can change φ before the "frozen" value used here, and matters for any comparison with nucleosynthesis.
- The CMB quantity: an average over the visibility function and an oscillating field near the upper edge. (a) is the instantaneous value at z = 1100.
- Perturbations and clustering of φ; back-reaction on H; nucleosynthesis; Oklo; quasar bound with phases (envelope only spot-checked).
- The He binding share of f; N2, N5 and the dark matter coupling are imported or assumed.
- Whether Fung et al. or Luu include this term. No literature search.
- Free-fall fractions for C < 0.

## After review (coordinator, 2026-12-25)

The [review](../R466/review.md) rederived the induced mass and reproduced every table value it checked with its own integration ([check](../R466/check.py)). Accepted remarks:

1. **The premise sentence is sufficient, not necessary.** Only C·Σ(c + f_X)Ω_X enters. Wording in force: "The field is treated as free. This holds to a few per cent when C·Σ(c + f_X)Ω_X/Ω_m is small, for example c = 0, dark matter not coupled, and C near 0.25."
2. **"For c = 0 N12 stands" holds at the smallest C the row allows.** C has no upper bound in STO; at C = 3 the envelope is 0.80 to 0.88 of the free value.
3. **Electron-positron annihilation is not small**, and c = 0 does not remove it (electrons follow v fully). The reviewer's first-order estimate is a shift of the frozen value by −28 % (c = 0) to −36 % (portal) at C = 0.25. The tables here start after annihilation and are not affected, but STO's "same shift at nucleosynthesis" does not hold: the shift at nucleosynthesis is about 1.3 to 1.4 times the later frozen value. Estimate only; not integrated.
4. Neutrino masses add at most 0.2 % at C = 0.25.

*Note from the second ledger (2026-12-25, [LEDGER-2](../R453/LEDGER-2.md)):* item 3 of "After review" quotes first-order values (−28 %, −36 %, 1.3 to 1.4); the integration of [R469](../R469/NOTES.md) gives −25 %, −31 % and 1.1 to 1.3.

**Correction (2026-12-25, session 69).** The baryon weight 0.048 used here leaves out the strange quark. With it the weight is 0.093 to 0.109 and the lowering is 2.1 to 4.2 % (c = 0, C = 0.25), 8 to 14 % (c = 2/7, C = 0.25) and 30 to 47 % (c = 2/7, C = 1). Checked in [R489](../R489/review.md).
