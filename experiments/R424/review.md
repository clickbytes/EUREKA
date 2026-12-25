# R424 · Independent review

**Outcome: the main results hold. Fix two statements (MUST), then tighten wording.**

Rederived by hand and agreed: c_s² = 1/3 and δP = hθ_t; η_t = −∂_rθ; σ[η_tt + (l−1)(l+2)η/R²] = hθ_t; the mode equation with hR/σ = 8; the conserved H and Q; the l = 0 bound 3σSη²/R²; E″η²/2 = 12πσ η²; boost momentum E V; w_t = 0, both F03 field equations, the split θ_s + θ′, the r(t) formula; D = 4C, G = 4C(1−α), speed² = b(1−α). `check.py` passes (3 s).

"A growing mode needs H = 0 and Q = 0" is valid: e^{2 Re λ t}H and e^{λt}Q are both constant. With l ≥ 1 the terms are nonnegative after integrating over the sphere, and H = 0 then forces θ_t = η_t = 0.

## Findings

1. **MUST. Boundedness is only modulo drifts.** H does not control η at l = 1 (boost, uniform drift), and data with Q ≠ 0 give θ ∝ t. H is also negative on that charge mode, so it is positive only after Q is removed.
   - Verdict 2: replace "the wall and the medium fields stay bounded" with "the lines add no growth to the wall or the medium velocity and pressure beyond the uniform drifts of F02".
   - F02: replace "With Q = 0 the energy norm stays bounded apart from the zero modes." with "First subtract the neighbouring equilibrium (θ ∝ t, η constant) that carries Q. Then the energy norm stays bounded. It does not bound a uniform translation or boost (l = 1), which grows linearly."
   - With lines, total momentum includes ρWA∫w, so this drift can be needed even if the wall starts at rest.

2. **MUST. The example ripple breaks the wall condition.** w = w₀ sin(Kz) has w_r ≠ 0 on the sphere. Replace "For w = w₀ sin(Kz)" with "For a ripple w ≈ w₀ sin(Kz) e_z cut off smoothly well inside the ball".

3. SHOULD. Say where w_r = 0 comes from. It needs two conditions. The total shift current is (4CH³ − ρW)n, so for J ≠ 0 the wall asks n·N = 0, which is η_t = −∂_rθ. No crossing asks u·N = 0. Add: "Together these give w_r = 0. Since w_t = 0, it is a restriction on initial data."

4. SHOULD. "Expand the exact R417 line action −W∫H ds" is loose. R417's line action contains Q and e. Write: "Use the reduced line action −W∫H ds, with W fixed on each line. It gives the same path and field equations." Add the premise "uniform line density and weight in the background".

5. SHOULD. The momentum identity is a consistency check, not a derivation. Replace "This fixes the wall inertia σ." with "This agrees with wall inertia σ (surface energy σ, in-plane enthalpy zero, only normal motion counts)."

6. SHOULD. The κ control changes h but keeps c_s² = 1/3 and drops the balance. Write: "As a formal control with c_s² = 1/3 kept, breathing is stable only for κ > 2."

7. SHOULD. Verdict 1: replace "no growing mode" with "no exponentially growing mode", and add "(uniform linear drifts remain)".

8. SHOULD. Verdict 3: add "This is shown in the bulk only; the wall problem with this pressure is not solved." In F04, "the drift in ρ is gone" holds because b(1−α) < 1/3, so the w–R wave cannot resonate with the sound wave. One clause saying so would help.

Not checked: completeness of modes, well-posedness, literature.
