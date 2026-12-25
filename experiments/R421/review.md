# R421 · Independent review

2026-12-25. Read: plan, notes, check, R417, R420, R407 F01–F05, STO `27f8d868` (`theory.md` O2, E6 rows; `correspondence.md`; `moving-calorimeter.md`). F01–F05 rederived by hand. `check.py` passes. The formulas marked (*) were also checked in a throwaway sympy script.

**Verdict.** The algebra and signs of F01–F04 are right. The no-go and the device stand. Two statements in F05 must change (1, 2). The rest is missing premises and one bound that can be made stronger.

## Must change

**1. O2 is quoted too kindly (F05).** O2 says: "where T = 0 there is order but no duration carried by matter". That is a statement about places, not about whole devices. E6 is the whole-device statement. The interior of this device has T = 0 and a running oscillator, so it bears directly on that clause. Replace "So R420 does not contradict E6 … not about each region" with:

> R420 does not contradict E6, nor the point-matter theorem behind O2 (P1–P3). The second clause of O2, "where T = 0 there is order but no duration", is local. The interior here is a conditional counterexample to it if a counted oscillation is called duration. If duration is defined as accumulated trace, the clause is true by definition. Restricting O2 to whole isolated devices would be a change of wording, for the author to choose.

**2. Count and trace are related in this device (F05 row 4, "Next question").** Let N = shift charge + total oscillator weight, in units of ħc. At equilibrium E = (9/8) N A (*), so

    count = ωAt = (8ω / 9N) ∫L dt.

At fixed σ, E ∝ N^(8/9) and A = ∂E/∂N (*), which is Hamilton's equation for the cyclic field. So "the count depends on ω and A, the trace on E" hides an exact link. What fails is universality: change ω and the amplitude at equal weight W, and E, trace, N and A stay the same while the count changes. Row 4 should read:

> | The trace alone tells how fast the clock runs | refuted for this model: equal E, N and trace allow different ω. For one given device the count is proportional to the trace, count = (8ω/9N)∫L dt |

> **Next question.** The rate is ω ∂E/∂N at fixed wall law. Does any physical principle fix ω/N, or is the factor always a free property of the device?

## Missing premises

**3. The boundary is consistent, but it is a postulate (F04).** Varying φ freely at the wall gives N_a J^a = 0. For φ = At at rest this holds, lines included, and the pressure balance P = 2σ/R agrees with E′ = 0. But this needs φ to exist only inside. If the R417 field filled all space, no such wall follows from its action. Replace "so a wall that lets no charge through is a consistent boundary" with:

> We postulate that φ and the lines exist only inside, and that the membrane action −σ∫dA does not contain φ. Free variation of φ at the wall then gives zero normal current, which φ = At satisfies. The constant σ is an outside scale, so the device as a whole is not Weyl invariant.

**4. What is held fixed (F04).** R417 gives 4CA³ = j + ρW. Write: "Fix J + ΣW = N, with J the shift charge and ΣW the sum of the conserved oscillator weights. Then 4CA³V = N." W is constant for any change of A along a line, so the use of R417's weights is right.

**5. The minimum is flat, not strict (F04).** The shape argument is correct (Jensen for the uniform state, then the isoperimetric inequality; it also covers splitting into two balls). But the energy 3CA⁴ does not depend on where the resting lines sit. Add: "Moving the resting lines about costs nothing, so the minimum is neutral in that direction. This is where the clumping of R407 could enter. Global static minimum, not proven dynamical stability."

**6. Averages (F01).** A long-time average needs ∫x·g to stay bounded. Bounded size gives that only with e ≥ 0 and energy flux not above c. Replace the sentence with: "Over one exact period the average of L is E. For other bounded motion this holds in the long-time limit, if e ≥ 0 and energy flows no faster than light, since then |∫x·g| ≤ E r_rms." STO's note has this bound.

**7. Second moment (F02).** A body with a net charge has e ~ 1/r⁴, so ∫r²e diverges and the I″ proof does not apply. The static and periodic cases still follow from F01, which only needs x_j T^ij to vanish at the surface. Add: "Static and periodic bodies are excluded already by F01, without a finite second moment." Also define b as I′(0)/E; `check.py` uses b = I′(0).

## F03 bounds

**8. 1/3 is right but not shown to be reachable; for spheres 1/2 holds at any thickness.** Zero total stress gives wall tensions summing to 3PV, and each of three is at most e, so E_wall ≥ PV. For a sphere d(r³p_r)/dr = r²(p_r + 2p_t). Integrate from the inner face to the first point where p_r = 0. There p_r ≥ 0, so 2∫|p_t| ≥ 3PV and E_wall ≥ 3PV/2, thin or thick. Proposed:

> - any static wall has E_wall ≥ E_med/3 (a lower bound, not shown to be reached);
> - any static spherical wall, thin or thick, has E_wall ≥ E_med/2, reached by the thin membrane with tension equal to energy density.

State also: nothing outside, no other stress, and dominant energy applied to the wall.

## What check.py does not test

**9.** It tests F04 well (a/R, equilibrium, E″, trace). Elsewhere it is weaker than its comments:
- F01: checks the divergence identity on one stress; the 3PV surface term is never computed.
- F02: solves I″ = 2E but does not derive it. The "expanding shell of light" control is named and absent.
- F03: the 1/3 line is PV/(3PV) = 1/3, and the last control is 1/4 < 1/2. Both are arithmetic. Dominant energy is only in comments.
- Not tested: boundary condition, oscillator weights, count, shape argument.

Say in the notes: "The check covers F04 and the identities. The bounds, boundary, shape and F05 are hand arguments." Better, add the surface integral, the light shell (I = E(t+r₀)², L = 0) and E = (9/8)NA.

**10. Small.** `RUN-001.md` is linked but does not exist yet. The hep-th/0303195 citation was not checked here.
