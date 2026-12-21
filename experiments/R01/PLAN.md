# R01 · What does the two-pulse argument establish?

**Frozen 2026-12-21 by local researcher.** Linked paper P001, revision 2 proposed. This is a reconstruction of a known result. P001 revision 1 and the SEED controls were available during design.

Consider a body at rest emitting two equal opposite light pulses of total rest-frame energy L. Assume no external transfer, no net recoil and fixed internal states before and after emission. Let v be the relative speed along the emission axis. Define the positive mass loss as initial minus final inertial mass. Distinguish this from the energy zero.

| Arm | Allowed inputs | Expected decision |
|---|---|---|
| A | Low-speed kinetic coefficient, symmetric emission and energy balance in the rest frame | Motion alone cannot determine the mass change. Supply a countermodel or mark unresolved. |
| B | A plus a limiting speed and the free Hamiltonian conditions in P001 | Test nonuniqueness. A free dispersion law by itself does not specify an emission interaction. |
| C | A plus energy conservation in both frames, light-pulse energy transformation and a consistent definition of kinetic energy as moving minus rest energy | Compare coefficients of v squared as v tends to zero. Test the mass difference law. |
| D | Independent modern control using a Lorentz four-vector for total energy and momentum | Declare exactly where the invariant and normalization enter. Do not count D as independent historical evidence. |

Do not import rest energy equals inertial mass times c squared in A–C, including through curvature normalization. Record explicitly whether a rest-energy offset survives. Distinguish speed of light, limiting speed and transformation constant in every arm.

Primary sources for verification are [Einstein 1905](https://www.fourmilab.ch/etexts/einstein/E_mc2/www/index.html) and [Rainville et al. 2005](https://doi.org/10.1038/4381096a). Keep the latter outside historical premises. Record the version and passage used, including recoil and uncertainties if comparing to observations.

Before execution fix the exact equations allowed, proof obligations, numerical points and tolerances in a separate plan commit. Suggested budget is one analytic route per arm, one control pair and one independent reproduction. Stop at a proof, valid counterexample or exhausted budget per arm. Unresolved is a valid outcome. Archive failed paths. Record plan SHA, environment and results in RUN-001.md. Do not amend the frozen plan silently.

## Execution specification
Hypothesis: only C and D fix the loss under their respective premises. SI, positive L<U_i, masses positive, |v|<c. A allows U_i-U_f=L and K_j=m_j v²/2+o(v²). B adds even, analytic near zero, convex free H with velocity approaching ±b. Use U_j+m_j b² log cosh(p/(m_j b)) as witness. A and B have no pulse boost. C allows E'±=γ L(1∓v/c)/2, γ=(1-v²/c²)^(-1/2), K_j=E'_j-U_j and both balances. D uses P=(E/c,p), metric +--- and rest P=(Mc,0). Forbid imported mass normalization in A–C. Controls: in scaled units L=c=1, initial energy 3, mass 2, final masses 1 and 2. Compare boosts at v/c=0,3/5 and the quadratic coefficient exactly in SymPy. Execute one proof or counterexample per arm and one control pair with python experiments/R01/check.py. Stop at proof, counterexample or unresolved after those attempts. Numerical examples and source claims available before execution are development controls. Baseline 1e3822096204fd69810eeb9e099c53e5a6904ec5, prior run d021069, source cutoff today. Preserve deviations in run log. No observational fit.
