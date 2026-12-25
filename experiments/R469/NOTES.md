# R469: the quadratic field at electron-positron annihilation

[Plan](PLAN.md), [check](check.py) (about 1 s, ends `PASS R469`). Units ħ = c = 1, M = reduced Planck mass, u = ln(v/Λ_QCD) = Cφ²/(2M²). Worker notes, not reviewed. Not blind. No new physics claim and no novelty claim. STO read at 1e99ddb4889c7d97223ec4f6ae617697d73b9d93 with `git show` and `git grep`; not modified. **Reviewed once ([R471](../R471/review.md)): numbers reproduced; the wording on nucleosynthesis was too strong. See the end.**

## Verdict

1. e± annihilation lowers u by 25 % at C = 0.25 when only v moves (31 % with c = 2/7), so u at n/p freeze-out is 1.33 (1.44) times the value frozen afterwards; STO's "same shift at BBN and at recombination" does not hold.
2. A 1 % shift at recombination then means about 1.34 % at 1 MeV and 1.13 % at 0.07 MeV (c = 0, C = 0.25), above the +0.86 % upper edge of the BBN window STO uses; larger C is worse up to C of order 1, and this is a comparison of one number with a window, not a BBN calculation.
3. The row needs the premise that its value is the one frozen after annihilation, with the plasma source −∂ρ/∂φ kept and δv_BBN computed from it, not set equal to δv_rec.

## Source term

For an ideal gas at fixed T (and μ) the free energy density satisfies ∂f/∂m = ⟨∂E/∂m⟩n = g∫d³p/(2π)³ F(p) m/E. The trace is ρ − 3p = g∫d³p/(2π)³ F (E − p²/E) = g∫d³p/(2π)³ F m²/E. Hence **∂f/∂φ = (ρ − 3p) ∂ln m/∂φ = (ρ − 3p) q Cφ/M²**, exactly. It is the T^μ_μ coupling. With N = ln a, H² = ρ_tot/(3M²), H'/H = −2 + Σ_tot/2 and the bare mass dropped:

  φ_NN + (1 + Σ_tot/2) φ_N + 3C (Σ_X q_X Σ_X) φ = 0, Σ = (ρ − 3p)/ρ_tot.

First order: φ_NN + φ_N = S gives a final shift ∫S dN, so Δu/u = −6C ∫Σ_X q_X Σ_X dN. For one species and constant g*, exactly ∫Σ dN = g_eff/(3 g*) (g_eff = g for bosons, 7g/8 for fermions).

Electrons: q_e = 1 + c. Photons, e±, three neutrinos decoupled at 2 MeV (instantaneously), entropy conserved.

**I_e = ∫Σ_e dN = 0.186** (peak Σ_e = 0.101). R466 had 0.187.

The baryon trace after annihilation is Ω_b/Ω_m × a/(a_eq + a) of the total: it is the term of R463 and is in its column (a).

## e± only: full ODE

u_fin is the value frozen after annihilation. Δu/u = u_fin/u_before − 1. The columns u(T)/u_fin give the shift during annihilation.

| c | C | Δu/u | first order | 1 MeV | 0.8 MeV | 0.1 MeV | 0.07 MeV | 0.03 MeV |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.25 | −0.246 | −0.279 | 1.32 | 1.32 | 1.16 | 1.11 | 1.05 |
| 0 | 1 | −0.724 | −1.12 | 3.59 | 3.56 | 2.05 | 1.69 | 1.27 |
| 0 | 3 | −0.995 | (−3.4) | 180 | 177 | 25 | 9.5 | 0.53 |
| 0 | 10 | −0.933 | (−11) | 13 | 12 | 0.62 | 0.93 | 0.99 |
| 2/7 | 0.25 | −0.307 | −0.359 | 1.44 | 1.44 | 1.21 | 1.15 | 1.06 |
| 2/7 | 1 | −0.829 | (−1.4) | 5.8 | 5.7 | 2.8 | 2.1 | 1.43 |
| 2/7 | 3 | −0.952 | (−4.3) | 20 | 19 | 1.2 | 0.17 | 0.17 |
| 2/7 | 10 | −0.997 | (−14) | 268 | 246 | 17 | 13 | 4.5 |

R466's first-order −0.28 and −0.36 are reproduced as first order; the integrated values are −0.25 and −0.31. From C of about 1 the kick is not a small perturbation, and at C ≥ 3 the field oscillates during annihilation: the final value depends on where in the swing it stops.

## Earlier thresholds (rough)

Ideal gases from 2 TeV to 5 keV, field at rest at the start. Above 155 MeV: gluons and u, d, s quarks; below: pions. The QCD interaction measure (ρ − 3p)/T⁴ is a lattice curve **from memory** (2+1 flavours; peak about 4 near 200 MeV; cut at 3 GeV).

| species | t | h | Z | W | b | τ | c | QCD anomaly | s | π | μ | e |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ∫Σ dN | 0.036 | 0.003 | 0.011 | 0.022 | 0.044 | 0.016 | 0.054 | 0.20 | 0.006 | 0.063 | 0.086 | 0.186 |
| q | 1+c | 1+c | 1+c | 1+c | 1+c | 1+c | 1+c | c | 1+c | c+½ | 1+c | 1+c |

Pions: m_π² ∝ m_q Λ. The QCD anomaly is the response to Λ, so it enters with q = c and drops out for c = 0. For the portal it gives c × 0.2 ≈ 0.06: a moderate kick, not a large one. Kaons and heavier hadrons are left out.

| c | Σ q∫Σ dN | C | u_fin/u(2 TeV) | u(1 MeV)/u(2 TeV) | u(0.07 MeV)/u(2 TeV) |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.25 | 0.48 | 0.63 | 0.53 |
| 0 | 0.49 | 1 | 0.038 | 0.14 | 0.064 |
| 2/7 | 0.70 | 0.25 | 0.34 | 0.50 | 0.40 |
| 2/7 | 0.70 | 1 | 0.007 | 0.042 | 0.015 |

Setting the t, W, Z, h masses to zero above 160 GeV changes these by less than 10 %. The electroweak crossover itself is not treated. So the cumulative kick is of order one half: at C = 0.25 the field loses half of u, at C = 1 more than 95 %. This is the attraction of a quadratically coupled scalar toward the coupling's extremum (Damour and Nordtvedt 1993; Damour and Polyakov 1994; **from memory**, not opened). u at recombination is u_fin times R463's column (a) (0.985 at C = 0.25, 0.959 at C = 1, c = 0, lower edge of the mass window).

## Consequences for N12

N12 quotes: "If the field's coupling to v is quadratic, δv = Cφ²/(2M_Pl²)", "C ≥ 0.25: φ_ini = 0.28 M_Pl", and on nucleosynthesis: "(SIRA M180: the same shift at BBN is 1.2σ from the BBN window alone and 3.3σ from the BBN+CMB value of Feng et al., which uses other CMB data)". `docs/plan.md`: "A frozen quadratic field gives the same shift at BBN and at recombination. The BBN window for v (−0.48 to +0.86 %) ...". `quadratic_field.py`: "dv_BBN = dv_rec when the field is frozen".

1. **"Frozen value"** must mean the value after e± annihilation (below about 10 keV). Clock, quasar and recombination statements of N12 and R463 start there and do not change.
2. **BBN over recombination** (dividing by R463's column (a)): at C = 0.25, c = 0, 1.34 at 1 to 0.8 MeV and 1.13 at 0.07 MeV; at the upper edge of the mass window column (a) is 0.73, giving 1.8 and 1.5. At C = 1, lower edge, 3.7 and 1.8.
3. **The BBN window bites.** For δv_rec = 1 %: 1.34 % (freeze-out) and 1.13 % (deuterium bottleneck) against +0.86 %. If the window is a 1σ interval about its middle (0.19 ± 0.67 %, which reproduces STO's 1.2σ; inferred, the source was not opened), 1.2σ becomes about 1.7σ and 1.4σ. Allowed δv_rec from the upper edge alone would be about 0.65 to 0.75 %. The 3.3σ with Feng et al.'s BBN+CMB value would grow; not recomputed. The window holds Λ_QCD fixed, so it does not transfer to c = 2/7.
4. **C > 0** drives the field toward zero, so 1 % at recombination needs a larger early value. At 2 TeV: u = 2.1 % (c = 0, C = 0.25; φ = 0.41 M), 28 % (C = 1; φ = 0.74 M); portal 3.1 % (φ = 0.50 M) and about 190 % (φ = 1.9 M). No bound before BBN is used or known here, so this is a statement about the initial condition, not a contradiction. At large u the small-shift formulas are only indicative.
5. **C < 0** amplifies: |u_after/u_before| across annihilation is 1.3, 2.6 and 12 at C = −0.25, −1, −3 (c = 0); 1.4, 3.4, 20 (portal). The BBN value is then smaller in size than the later one (about 0.77 at C = −0.25), but the shift is negative.

## Premise to add to N12

"δv is the value frozen after electron-positron annihilation. The trace of the plasma acts on the field through −∂ρ/∂φ; for C = 0.25 and fixed Λ_QCD the shift at nucleosynthesis is about 1.3 times the later one. The φ-dependence of the vacuum energy is assumed cancelled."

The last sentence: if v depends on φ, the Higgs potential's minimum (of order −λv⁴/4) would give a mass far above 10⁻²⁹ eV unless cancelled. STO's row does not say this; R463 assumed it too.

## Not checked

- No BBN network: the effective shift for He and D lies between the listed temperatures and was not computed. The BBN window's sources were not opened.
- QED plasma corrections, non-instantaneous neutrino decoupling.
- The QCD curve (from memory), the hadron gas, the quark-hadron matching, running quark masses, the electroweak crossover. The thresholds table is an order of magnitude.
- The state of the field before 2 TeV (inflation, reheating), fluctuations of φ, its energy at large early u.
- Feedback of the changed masses on the BBN temperatures; thresholds move with u but the integrals do not depend on the mass to first approximation.
- No literature search; the attractor references are from memory.

## After review (coordinator, 2026-12-25)

The [review](../R471/review.md) rederived the source term and reproduced every number it checked ([check](../R471/check.py)). One change must be made, and five remarks are accepted.

**Wording in force on nucleosynthesis** (replaces "above the upper edge" and "the window bites"): a 1 % shift at recombination then means about 1.34 % at 1 MeV and 1.13 % at 0.07 MeV (c = 0, C = 0.25, lower edge of the mass window). This is above the upper end of the interval STO quotes (+0.86 %), whose confidence level STO does not state; read as 1σ, as STO's own 1.2σ implies, the tension rises from 1.2σ to about 1.4 to 1.7σ. It weakens agreement and excludes nothing. A time-dependent v was not run through a nucleosynthesis code.

1. The factor is a range, 1.11 to 1.32: helium freeze-out comes before annihilation, deuterium late in it.
2. STO's 3.3σ figure cannot be rescaled; it includes a CMB value that assumes one constant v.
3. I_e = 0.186 assumes neutrinos decoupled; it is 0.131 if they stayed at the photon temperature.
4. **Vacuum energy.** If v depends on the field, the Higgs potential and loops give the field a mass of order 10⁻⁶ eV at C = 0.25, against the 10⁻²⁹ eV the row needs. This is the standard tuning problem of any light field coupled to the Higgs. It is an unstated premise, not a refutation. Whether the model STO imports cancels the tree term was recalled from memory and not opened.
5. The value 2/7 for the portal holds only below the charm mass; the rough thresholds row is affected, nothing else.

*Note from the second ledger (2026-12-25, [LEDGER-2](../R453/LEDGER-2.md)):* the proposed premise in the body says "about 1.3 times"; in force is the range 1.1 to 1.3.
