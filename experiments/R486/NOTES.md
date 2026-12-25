# R486: the N12 numbers as one program

E-441 · 2026-12-25 · [Plan](PLAN.md), [program](quadratic_medium.py), [check](check.py) (about 1 s, ends `PASS R486`). Not blind. Worker notes, not reviewed. No new physics claim and no novelty claim. STO read at afe2c769 with `git show` only.

## Verdict

**Every number printed in the two N12 notes is reproduced at its printed precision, from the stated inputs. The plan's fail test does not trigger.** Three qualifications matter, the first most.

1. **The baryon weight 0.048 is the u, d value only.** The row defines f = d ln(m_X/Λ_QCD)/du, and that includes the strange quark. With a strange sigma term of 40 to 60 MeV (from memory), f is 0.09 to 0.11, and c = 0, C = 0.25 lowers the envelope by up to 3.5 to 4.3 %. "2 % or less" then fails. The portal ranges become about 8 to 15 % (C = 0.25) and 29 to 48 % (C = 1). Suggested wording: "(about 0.048 for cosmic baryons from the u and d quarks; about 0.09 to 0.11 with the strange quark, which raises the c = 0 figure to about 4 %)". This was not in R463 or R466 (R448's review raised the strange term for the Earth's charge).
2. **The ranges are over the free field's mass window** (7.4×10⁻³⁰ to 5.08×10⁻²⁹ eV). At the moved lower edges the lowering is larger: 13 % at C = 0.25 and 47 % at C = 1 (portal). Suggested wording: add "over the free window's masses".
3. **2.0 to 2.4σ depends on what "1 % at recombination" means.** It takes u at z = 1100 (instantaneous) equal to 1 %. At the upper mass the field has by then fallen to 0.733 of the frozen value (0.740 for the free field, so most of this is ordinary onset of rolling, not the matter term). If instead 1 % is the frozen value, as `quadratic_field.py` uses dv_rec, the figure is 1.4 to 1.7σ at every mass. Suggested wording: "if the 1 % is the value at z = 1100 rather than the frozen one".

## Printed against computed

| printed | computed | masses or point |
|---|---|---|
| f about 0.048 | 0.0479 | 45 / 938.9 |
| c = 0, C = 0.25: lower by 2 % or less | 1.87, 1.45, 1.09 % | 7.4, 20, 50.8 ×10⁻³⁰ eV |
| c = 2/7, C = 0.25: 7 to 12 % | 12.39, 9.69, 7.37 % | same |
| c = 2/7, C = 1: 27 to 42 % | 41.70, 33.88, 26.58 % | same |
| lower mass edge moves down | 7.55 (free), 7.40 (c = 0), 6.53, 3.89 ×10⁻³⁰ eV | drift = N5 |
| dark matter shared: several times larger | 53.7, 44.5, 35.5 % at C = 0.25 (4.3 to 4.8 times) | q_dm = c |
| BBN shift 1.1 to 1.3 times the later value | 1.109, 1.323 | 0.07 and 1 MeV |
| 1.2σ | 1.209 | 1 % frozen |
| 1.4 to 1.7σ, lower edge | 1.397, 1.720 | u(1100)/u_ini = 0.985 |
| 2.0 to 2.4σ, upper edge | 1.975, 2.409 | u(1100)/u_ini = 0.733 |
| 3.3σ not recomputed | not recomputed | |

**The interval behind 2.0 to 2.4σ.** He + D window for δv from Feng et al. as quoted by STO (`docs/discharge-literature.md`, L17): −0.48 to +0.86 %. Read as 1σ: middle 0.19 %, σ = 0.67 %. The confidence level is not stated there. δv at nucleosynthesis = 1 % × r/a, with r = 1.109 or 1.323 and a = 0.7331, giving 1.513 and 1.805 %, hence (1.513 − 0.19)/0.67 = 1.97 and (1.805 − 0.19)/0.67 = 2.41. The lower figure rounds up to 2.0. This is a second derivation, by new code, of the figures from R471.

## Inputs

| input | value | source |
|---|---|---|
| H₀, Ω_m, Ω_r, Ω_b, Ω_dm | 67.4, 0.315, 9.1×10⁻⁵, 0.049, 0.266 | Planck 2018 (first three as in `proofs/core_numbers.py`) |
| drift bound | 1.04×10⁻¹⁶ per year | N5 |
| mass window | 7.4×10⁻³⁰ to 5.08×10⁻²⁹ eV | N12 |
| sigma term, nucleon mass | 45, 938.9 MeV | Gasser, Leutwyler, Sainio 1991, from memory |
| c (portal) | 2/7 | one-loop heavy-quark threshold, below the charm mass |
| m_e, neutrino decoupling | 0.511, 2 MeV | CODATA; assumption |
| BBN interval | −0.48 to +0.86 % | STO L17; not opened |
| freeze-out, deuterium | 1, 0.07 MeV | textbook values, from memory |

## Assumptions and method

Homogeneous field, frozen before the matter term acts, V = m²φ²/2, u = Cφ²/(2M²), C > 0, α fixed, flat ΛCDM without the field's own density. Electrons' share of matter mass neglected. Neutrino masses neglected. Three massless neutrinos, instantaneous decoupling, entropy conserved. The vacuum-energy mass is assumed cancelled. Integration: RK4 in ln a until m_eff/H > 30, then the adiabatic invariant (as in R463; R466 integrated in full to today). The annihilation run ignores the bare mass and the baryon term; recombination values come from the separate run after it. The program imports no earlier check file.

## Controls

Coupling zero gives the free field and a plasma factor of 1; the free lower edge is 7.55×10⁻³⁰ eV; C = −0.25 raises the envelope and reverses the plasma effect.

## Limits

No nucleosynthesis network: which factor between 1.11 and 1.32 applies to the He + D window is not computed. Other mass thresholds, the CMB visibility average and perturbations are not treated. The inputs from memory and STO's sources were not opened. As a file for STO the program is self-contained, but it repeats constants that `core_numbers.py` holds (H₀, Ω, the drift bound) and should import them there.
