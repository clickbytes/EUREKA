# R306 notes: condensed matter and metrology in STO

2026-12-24. [Plan](PLAN.md). [Cards](../../translation/D9.json). Translation of known physics, not a blind derivation. Nothing is claimed as new.

## Common premises

Units ħ = c = 1 for responses. Fixed: α, Yukawa couplings, pure numbers. Then

- electron mass m_e ∝ v: response (v, Λ, M) = (1, 0, 0);
- atomic mass m_at ≈ A m_p: (fp, 1−fp, 0). Neglected: nuclear binding (about 1% of the mass, its own response unknown), the neutron-proton difference in fp, the electrons (a few 10⁻⁴). fp = 0.048 is quoted in STO bridges.md (N5);
- Bohr radius a0 = 1/(α m_e): (−1, 0, 0);
- electronic energy α² m_e: (1, 0, 0). "Optical clock" below means an idealised clock with ν ∝ α² m_e.

Standard solid-state results used here are from memory: **standard result, source not opened**. They are the Born-Oppenheimer scaling, a lattice spacing of order a0, moduli of order energy per a0³, the BCS gap, the Kibble balance equation and the caesium hyperfine scaling. Corrections of order (m_e/m_at)^{1/2} from zero-point motion and nuclear-size effects are dropped. They are small but not zero.

One reference is used for dimensional solid properties: powers of m_e (the electronic unit). The status depends on this choice (see Observations).

## F01 · D9-01 density

1. Premise: a given crystal has Z_c atoms of mass m_at in a cell of volume V_c = Z_c a0³/n, n a pure number of the structure.
2. ρ = Z_c m_at / V_c = n m_at/a0³ = n α³ m_e³ m_at.
3. Objective form: ρ/m_e⁴ = n α³ m_at/m_e.
4. Response: (fp−1, 1−fp, 0), mass dimension 0. ρ itself: (3+fp, 1−fp, 0), dimension 4.
5. Ratio of two solids: m_at cancels up to a pure mass-number ratio, so (0,0,0) at this order. Binding differences between nuclei give a small residue, unknown here.

Status **RESPONDS** (against m_e⁴). Held: phase, isotopes, T = 0, P = 0. Holding the phase matters: a change of m_e/m_at could in principle move a phase boundary. STO is silent on why matter forms a crystal with spacing near a0.

## F02 · D9-02 speed of sound

1. c_s² = C/ρ (units of c²).
2. C = κ α⁵ m_e⁴ (F04), ρ = n α³ m_e³ m_at.
3. c_s/c = sqrt(κ/n) α sqrt(m_e/m_at).
4. Response: ((1−fp)/2, −(1−fp)/2, 0).
5. A thickness mode of a plate with N cells: f = c_s/(2 N a0 n') (n' pure) ∝ α² m_e sqrt(m_e/m_at)/N. Its own response is ((3−fp)/2, (fp−1)/2, 0), dimension 1. Against an optical clock it is ((1−fp)/2, (fp−1)/2, 0). A quartz resonator is of this kind.

Status **RESPONDS**. Known: the bound c_s/c ≲ α sqrt(m_e/(2 m_p)) of Trachenko and coworkers (2020), and the use of mechanical resonators against cavities and atoms to look for varying constants (Campbell and coworkers 2021). Both are from memory, sources not opened. STO is silent on lattice dynamics.

## F03 · D9-03 Josephson and von Klitzing

1. K_J = 2e/h and R_K = h/e² ([FR33](../../reconstruction/FR33.md), [FR32](../../reconstruction/FR32.md)), with K_J² R_K = 4/h.
2. α = e²/(4π ε0 ħ c) gives R_K c ε0 = 1/(2α). In natural units K_J = e/π, a pure number too.
3. So at fixed α neither constant has a scale: responses (0,0,0).

What the Kibble balance then compares:

4. Weighing: m g = (BL) I. Moving the coil: U = (BL) u. So m g u = U I; the coil factor BL cancels if it is the same in both steps.
5. U is read by a Josephson array, U = n1 f1/K_J. I is read as a voltage over a Hall resistor, I = (n2 f2/K_J)/(R_K/p) = p n2 f2/(K_J R_K), since a Hall plateau has resistance R_K/p. n1, n2, p are integers.
6. m g u = p h n1 n2 f1 f2/4, using K_J² R_K = 4/h.
7. Hence mc²/(h ν_Cs) = p n1 n2 f1 f2 c²/(4 g u ν_Cs). g is measured on the spot (free fall against light and the clock), u likewise. The right side is made of measured ratios. The balance counts the Compton frequency of a macroscopic body in units of the caesium frequency. The electrical constants are only the intermediaries.

Artefact against balance:

8. An artefact of N atoms has mc²/h ∝ N m_at.
9. Caesium hyperfine frequency: ν_Cs ∝ α⁴ m_e (m_e/m_p) g_Cs × (function of α). g_Cs is a strong-interaction number that depends on quark masses over Λ. Define d ln g_Cs = kg d ln(v/Λ). kg is unknown here. ν_Cs: (2−fp+kg, fp−1−kg, 0).
10. Artefact read in SI kilograms, m_art c²/(h ν_Cs): (2fp−2−kg, 2−2fp+kg, 0). That is d ln = −(1.904 + kg) d ln(v/Λ) with fp = 0.048. If v/Λ rose and kg > −1.904, the same piece of metal would read lighter. kg is not known here.
11. Against a unit built on an optical clock, h ν_opt/c²: (fp−1, 1−fp, 0). No g_Cs.

So the "kilogram" realised by the balance and the kilogram of an artefact are different kinds in STO's sense: one is tied to a hyperfine clock, the other to nucleon mass.

Status **SILENT**. The formula determines K_J and R_K, which do not move. No STO proposition states them, and E1 (only dimensionless invariants are objective) does not give them. The weighed body is not in the formula, so rows 10 and 11 are extra rows and do not set the status. Held: α. With α free both constants move; this card says nothing about that. A silicon-sphere realisation (counting atoms) gives the same kind of statement, not derived here.

## F04 · D9-04 elastic modulus

1. σ = C ε ([FR35](../../reconstruction/FR35.md) for the conditions of Hooke's law).
2. C ~ (energy α² m_e)/(a0³) = κ α⁵ m_e⁴, κ pure.
3. C/m_e⁴: (0,0,0). C itself: (4,0,0).
4. Strain and Poisson's ratio are pure.
5. Length of a rod: ℓ = N a0 n', response (−1,0,0). Against an optical wavelength: ℓ ν_opt/c ∝ N/α, so (0,0,0). A solid cavity f = c/(2ℓ) ∝ α m_e against ν_opt ∝ α² m_e: (0,0,0). Nothing is seen at leading order. (With α free it would be seen; not treated.)

Status **SILENT**: nothing moves against the electronic unit, and STO has no premise for Hooke's law. Held: the change is slow against mechanical resonances. A fast oscillating v would not let the rod reach ℓ ∝ a0.

## F05 · D9-05 superconducting gap

1. Premise: phonon pairing. Simplest form Δ ≈ 2 ω_D exp(−1/λ), k T_c ≈ 1.13 ω_D exp(−1/λ).
2. ω_D ∝ c_s/a0 ∝ α² m_e sqrt(m_e/m_at): response of ω_D/(α² m_e) is half that of m_e/m_p.
3. The coupling: λ is electronic at leading order, but the effective coupling contains the Coulomb pseudopotential, which depends on ln(E_F/ω_D), hence on m_e/m_at. Strong-coupling corrections do too. So the coupling response is not zero in general and is **unknown** here.
4. Dimensional statement: with α fixed and nuclear sizes neglected, Δ/(α² m_e) = F(α, m_e/m_at, structure). The only scale-dependent argument is m_e/m_at. Define β_i = d ln F/d ln(m_e/m_at) (in the code: bi). It is the isotope exponent of the gap. For one element it equals the measured exponent −d ln T_c/d ln m_at only if 2Δ/(k T_c) does not change with the isotope mass (as in weak coupling).
5. Response of Δ/(α² m_e): (bi(1−fp), −bi(1−fp), 0). Of Δ/ω_D: (bi−1/2)(1−fp), which is the unknown coupling response. bi = 1/2 is the simplest BCS case. Δ itself: (1+bi(1−fp), −bi(1−fp), 0).
6. 2Δ/(k T_c) → 2π e^{−γ} in weak coupling: (0,0,0).

Status **RESPONDS**, conditional on bi ≠ 0. A material with bi = 0 would not respond. No measured bi was opened, so no size is given. STO is silent on pairing. For compounds bi is the sum of the partial exponents when all nuclear masses scale together. Response to v/Λ equals an isotope shift only if nuclear size, spin and binding play no part.

## Observations

- **A gap in the scope of S2 and S4.** See Points for the author of STO, below.
- **"Composition" is not chemistry.** A quartz resonator and an optical clock built from the same atoms drift against each other. S4's "one composition" must be read as the (a, b) of the rate.
- **Status depends on the reference.** Density against m_e⁴ responds; the modulus against m_e⁴ does not; modulus against ρc² responds (it is F02 squared). The precedence rule needs the reference written on every dimensional card.
- F01, F02 and F04 are one identity, c_s² = C/ρ. Their responses are not independent evidence.
- If bi is taken from isotope experiments, the gap's response is fixed by a laboratory measurement without any change of constants. This is dimensional analysis, not a new relation.
- The artefact coefficient −(1.904 + kg) and the optical one −0.952 differ because the caesium second itself follows m_e/m_p. A drift of the artefact "in kilograms" is partly a drift of the second.

## Points for the author of STO

**The premises of S2 and S4 are narrower than their conclusions.** S2 speaks of masses aΛ + bv, and the S4 proof uses rates a_iΛ_j + b_iv_j. A quartz rate ∝ m_e^{3/2} m_at^{−1/2} is not linear, and neither is the caesium hyperfine rate ∝ m_e²/m_p. The determinant identity does not apply to them.

Both are still homogeneous of degree one in (v, Λ) at fixed α and Yukawa couplings, gravity neglected. The extension is elementary (Euler):

1. v ∂R/∂v + Λ ∂R/∂Λ = R, so with f = ∂ ln R/∂ ln v one has d ln R = f d ln v + (1 − f) d ln Λ.
2. Subtracting two clocks, d ln(R_A/R_B) = (f_A − f_B) d ln(v/Λ).

So S2's formula and S4's conclusion (one shared time when f_A = f_B or v/Λ is constant) hold locally. Only the stated premises and the determinant are too narrow. Here f is not a Higgs-made mass fraction: for the quartz rate f = (3 − fp)/2 > 1. This is a missing case, not a contradiction.
