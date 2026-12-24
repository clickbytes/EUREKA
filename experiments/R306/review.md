# R306 · independent review (D9, condensed matter and metrology)

2026-12-24. Reviewer worker. The five responses were derived before `translation/D9.json`, NOTES.md and check.py were opened; only the brief and the plans had been read. The scalings are textbook ones, so this is not a blind derivation. Status is judged by the strict reference rule. STO was opened at theory.md (S1 to S4) and `proofs/scale.py` (S4). `check.py` gives `PASS R306`; `tools/translation.py` passes. No solid-state or metrology source was opened.

## Findings

### 1. ERROR · D9-03 sign claim with an unknown number

NOTES.md step 10 says that if `v/Λ` rose, the metal would read lighter. The coefficient is `−(1.904 + kg)` with `kg` unknown, so the sign is not fixed. Fix: "If v/Λ rose and kg > −1.904, the same piece of metal would read lighter. kg is not known here."

### 2. WORDING · D9-03 status sentence

"If a reviewer counts the balance equation as part of the card, the status would be RESPONDS." Under the strict rule the weighed artefact is brought in from outside `K_J`, `R_K` and `K_J² R_K = 4/h`. Fix: replace with "The weighed body is not in the formula, so rows 10 and 11 are extra rows and do not set the status."

### 3. WORDING · D9-03 Hall resistance

Step 5 and check.py use a resistance `p R_K`. A Hall plateau is `R_K/p`. `p R_K` needs a series array of devices. Fix: use `R_K/p`; then `I = p n2 f2/(K_J R_K)` and `mc²/(h ν_Cs) = p n1 n2 f1 f2 c²/(4 g u ν_Cs)` (same change in step 6 and in the check), or say "series array". No response changes.

### 4. GAP · S2 and S4 and nonlinear rates

The claim is right as worded, but it is narrower than it sounds. S2 speaks of masses `aΛ + bv`. The S4 proof (`proofs/scale.py`) uses rates `a_iΛ_j + b_iv_j`. A rate `∝ m_e^(3/2) m_at^(−1/2)` is not linear, so the determinant identity does not apply to it. The caesium hyperfine rate `∝ m_e²/m_p` is not linear either. At fixed α and Yukawas every such rate is homogeneous of degree one in `(v, Λ)` (gravity neglected), so `d ln(R_A/R_B) = (f_A − f_B) d ln(v/Λ)` with `f = d ln R/d ln v` holds at once. `f` is then not a Higgs-made mass fraction: for the quartz rate it is `(3 − fp)/2 > 1`.

Fix: add to the first observation: "The extension is elementary (Euler): define f = d ln R/d ln v. S2's formula and S4's conclusion then hold locally; only the stated premises and the determinant are too narrow. The same applies to hyperfine clocks."

### 5. WORDING · D9-05 exponent

`bi` is defined from the gap, `d ln F/d ln(m_e/m_at)`. The isotope exponent is normally defined from `T_c`. They agree only if `2Δ/kT_c` does not depend on the isotope mass (weak coupling). Fix: in the card `held` and NOTES.md step 4, write "bi is the isotope exponent of the gap; equal to the measured T_c exponent only if 2Δ/kT_c does not change with mass".

### OK

- **Density.** `ρ/m_e⁴ = nα³ m_at/m_e`, response `(fp−1, 1−fp, 0)`. The formula holds both `m_at` and `a0` (hence `m_e`), so RESPONDS stands. Counted against `m_at/a0³` it is blind by construction; the reference `m_e⁴` must stay written on the card, and it is.
- **Sound.** `c_s/c ∝ α sqrt(m_e/m_at)`, response `±(1−fp)/2`. Resonator against an optical clock is the same. The resonator alone has `((3−fp)/2, (fp−1)/2, 0)`, dimension 1.
- **Electrical constants.** `R_K c ε0 = 1/(2α)`, `K_J = e/π` in natural units, `K_J² R_K = 4/h`. All blind at fixed α.
- **Kibble balance, rederived in SI.** `h` and `ν_Cs` are fixed by definition, so a reading in kg is `m c²/(h ν_Cs)` times a fixed number. Artefact `(fp, 1−fp)`. `ν_Cs ∝ α⁴ g_Cs m_e²/m_p`: `(2−fp+kg, fp−1−kg)`. Difference `(2fp−2−kg, 2−2fp+kg, 0)`. Against an optical unit `(fp−1, 1−fp, 0)`. Card correct. Nuclear size is neglected and said so.
- **Modulus.** `C ∝ α⁵ m_e⁴`; rod and cavity against an optical clock are blind. SILENT is right: `ρc²` is not in Hooke's law.
- **Gap.** All four rows and the sum rule agree. RESPONDS is conditional on `bi ≠ 0`, and the card says so.
- F01, F02 and F04 are one identity. NOTES.md says so.

## Final status and silent_on

| Card | Status | silent_on | Pass 1 | Pass 2 |
|---|---|---|---|---|
| D9-01 | RESPONDS | why a solid has a spacing of a few Bohr radii (the many-electron Schroedinger problem and the existence of the crystal) | accept | accept |
| D9-02 | RESPONDS | lattice dynamics: the Born-Oppenheimer separation and elasticity | accept | accept |
| D9-03 | SILENT | the Josephson relation, the quantized Hall conductance and the charge of the pair | accept after fix 2 | accept after fix 1 |
| D9-04 | SILENT | Hooke's law and the electronic origin of the elastic constants | accept | accept |
| D9-05 | RESPONDS (if bi is not zero) | pairing, the BCS law and the value of the effective coupling | accept | accept after fix 5 |
