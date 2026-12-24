# R248 · independent review (FR28, fluids)

2026-12-24. [Plan](PLAN.md) · [check](review_independent.py) (`.venv/bin/python experiments/R248/review_independent.py`, ends with `PASS R248 review`). The targets were derived from the plan before the author's notes were read. The author's `check.py` passes. Soni et al. arXiv v1 was opened (PDF text). No other external source was opened.

**Result.** The central algebra is right: balance identities, the two viscosities, all counts, the entropy production, the Routh-Hurwitz cubic, the relativistic shear threshold and the BGK coefficients. Three verdict rows and the short answer are not right as written. Findings: 4 ERROR, 5 GAP, 3 WORDING.

## Own derivation

**Balance.** With `u=J/rho`, `g=J` and `P=Pi-rho u u` the three laws give the material form as an identity. With spin `s` and couple stress `m`, `P_ij-P_ji = d_t s_ij + d_k m_ijk`.

**Constitutive law.** A symmetric stress, linear in `grad u`, under O(d) has two constants. With SO(2) charges: stress {0, +2, -2}, gradient {0 (trace), 0 (vorticity), +2, -2}, so 4 invariants, 2 with mirrors. One axis: 12, and 7 with mirrors. These agree with F02. An isotropic heat flux has `grad T` and `grad rho`; in d=3 without parity also `curl u`.

**Sign.** `T Sigma = 2 eta s:s + zeta th^2 + kappa |grad T|^2/T + chi grad rho.grad T/T`. The pressure-volume work cancels. Positivity gives eta, zeta, kappa >= 0 and chi = 0. A current `h(T) curl u` cancels `c(T) curl u`. Stability of rest gives eta, the longitudinal viscosity and kappa only.

**Exits.** For `w tau v_tt + w v_t = eta v_xx` the mode at k=0 in a frame of speed V is `-w/[gamma (w tau - eta V^2)]`. Stable for every |V|<1 iff `tau >= eta/w`. This agrees with F04.

**Matrix.** BGK: `eta = p tau`, `Pr = 1`. This agrees with F05.

## ERROR

**1. The MFM countermodel does not keep the other premises; MFM is a theorem of them.** In the mass-diffusion model `P = Pi - rho u u` contains `u_i d_j rho`. It depends on the value of u. F01 says "So P is frame independent" and F02 derives from GAL that P does not depend on u. F01 itself notes that the boosted flux agrees only "up to a divergence-free tensor"; that is the failure.

Proof. Put `g = J + h`. Momentum boosts with mass, `g' = g - rho V`, so h is invariant. The kinematic boost gives `P' = P - h V`. If P is built from derivatives only (INS, GAL), then `P'=P`. Momentum balance in every frame needs `d_j (h_i V_j) = 0` for every V and every state. So h is uniform, and isotropy gives h = 0. This holds even if fluxes are free up to divergence-free terms. With a frame-independent tensor flux it is immediate in any d; symmetry of Pi in all frames gives it too for d>=2.

So the answer to "can the model be redefined into ordinary hydrodynamics" is yes. After `g -> g - D grad rho` the flux is `rho u_J u_J + P - D rho th_J 1 + O(D^2)`, which is Newtonian with a shifted bulk viscosity and a shifted internal energy. The verdict should be **REDUNDANT** (given CON, INS, ISO, GAL with `g' = g - rho V`). "NEEDED for given densities" is false. The unresolved part (choice of densities) is only the choice of variables.

**2. The CNM and momentum countermodels break Galilean invariance.** A source R(rho,T) with conserved momentum gives, in the boosted frame, a momentum source `-V R`. A force `c rho grad T` with conserved energy gives, in the boosted frame, an energy source `-V.f`. In general `E' = E - V.g + rho V^2/2`, and energy balance in every frame has coefficients: energy balance, minus momentum balance (order V), mass balance (order V^2). So within the listed premises, mass conservation follows from momentum conservation plus GAL, and both follow from energy conservation plus GAL. The row "mass, momentum, energy conserved: each NEEDED" holds for energy (the cooling sink is Galilean). For the other two it needs "with GAL dropped", or the verdict is REDUNDANT. Repair: state that the balance rows are relative to the balance premises only, and say that GAL links them.

**3. The short answer contradicts the table for d=3.** It asks for reflection symmetry only "in the plane" and then states "the single heat conduction coefficient" and `q = -kappa grad T`. In d=3 without reflections the listed premises and the second law leave `q = -kappa grad T + c(T) curl u`, as F03 proves and the table says. Require reflections for the heat law in d=3 too.

**4. The F02 countermodel "ideal gas with chi = kappa/2 ... is linearly stable" is false as stated.** The constant term is `k^4 (A K - rho0 b chi)`, with `A = R T`, `b = R`. It is negative for `chi > kappa T/rho`. At rho0=3, T0=1, R=1 the rest state is unstable. `chi = kappa/2` also lacks units. Use `chi = kappa T/(2 rho)`; then every rest state is stable. F03 checks only the state rho0=T0=1, which is stable.

## GAP

**5. AMC does not say "no couple stress", and without that the countermodel satisfies it.** For `P = eta_r omega eps` set `m = 2 eta_r (u_y, -u_x)`. Then `div m = P_xy - P_yx`, so `x g_y - y g_x` is locally conserved with no spin. Moreover `C = -2 eta_r (grad u^T - th 1)` is divergence free and `P + C` is symmetric: it is the Newtonian stress with `eta = eta_r`, `zeta = -eta_r` (d=2; in general `-2(1-1/d) eta_r`). The momentum equation of the countermodel is therefore that of a symmetric-stress fluid. It differs in the traction at a boundary, the energy flux and the entropy production. The verdict NEEDED stands if AMC reads "the angular-momentum flux is x times Pi, nothing else", and if the stress is fixed by traction, not only by its divergence. Both conditions should be written. Item 1 uses the divergence-free freedom in one direction and this row forbids it.

**6. The redundancy proof for the signs sets chi = 0.** Without the second law chi is not zero (the author's own countermodel). With chi the constant term is `(A K - rho0 b chi) k^4`, so "K<0 makes the constant term negative" fails, for example A=1, K=-1, rho0 b=1, chi=-2. The conclusion survives: `a2 = (C nu + K) k^2` and `a1 = K nu k^4 + O(k^2)` do not contain chi, and for every case K<0 or nu<0 one of them is negative at large k (nu=0, K<0 by a2). This repair also avoids A and g, so it does not use the Gibbs relation. That matters: `T ds = d eps - p d rho/rho^2` is bundled inside SLW, and F03 uses it to linearize. Split SLW into the Gibbs relation and non-negative production.

**7. The exits do not all keep the other premises.**
- Maxwell is written `tau_m d_t pi + pi = -2 eta sigma`. A partial time derivative breaks GAL. Use the material derivative (or the history integral of F02).
- With `s(rho,eps)` as in SLW the production is `-pi:sigma/T`, which has either sign when pi lags sigma. Memory and general-frame exits drop SLW in its stated local form, not only INS. An extended entropy is another premise. As a differential law Maxwell also adds a slow field (FLD).
- Capillary and power-law models are fine for what they claim. The capillary energy balance was not written; TRN is already covered by the cubic stress.

**8. The experiment is read too strongly.** In the opened v1 text, eta and eta_R come from edge flow and sedimentation of droplets on glass. eta_o comes from the wave damping of droplets on an air-water interface (Fig. 4d). The ratio 0.29 combines two set-ups; say so. The paper also says that the high-friction damping is fitted equally well with eta_o = 0, and that in this incompressible fluid odd viscosity acts only at the boundary (the bulk term is absorbed in the pressure). The case page should say that the separation is a boundary stress in one low-friction fit.

**9. The counts 12 and 7 assume a fully symmetric stress with rotations about one axis only.** Axial symmetry gives only one component of angular momentum, so only `Pi_xy = Pi_yx`. Then the SO(2) count is 16, not 12. The numbers are right under AMC as an added assumption; say that AMC is then not supplied by a symmetry.

## WORDING

**10.** The short answer omits `c_v > 0` and `(dp/d rho)_T > 0` for the stability route, and d>=2 for "two viscosities". "SLW REDUNDANT" means "replaceable by STB and TST", with STB a new premise.

**11.** In `c(T) curl u` a constant c is divergence free and has no bulk effect. The countermodel needs `c'(T) != 0`; then `div q = c' grad T . curl u`. It survives the second law (with the extra entropy current) and linear stability (the term is quadratic). Also, `kappa_H` produces nothing by itself; only `chi_H` needs the current.

**12.** "nematic" as the ISO countermodel: a real nematic has a director field, which also breaks FLD. Say "a fixed anisotropic medium".

## Verdicts

| case-table row | review |
|---|---|
| mass conserved (CNM) | not NEEDED as shown; follows from momentum conservation and GAL (2) |
| momentum conserved | not NEEDED as shown; follows from energy conservation and GAL (2) |
| energy conserved | NEEDED, confirmed |
| no sources (CLS) | no separate model is given; it restates the three rows above. UNRESOLVED as a separate row |
| MFM | wrong: REDUNDANT (1) |
| AMC | NEEDED, conditional on a flux premise (5) |
| FLD | NEEDED, plausible; the mixture is described, not checked |
| INS | NEEDED, confirmed |
| ANG | NEEDED, confirmed (power law) |
| TRN | NEEDED, confirmed (cubic stress) |
| GAL | NEEDED, confirmed. It is stronger than the table shows (1, 2) |
| ISO | NEEDED, confirmed (12) |
| PAR, d=2 | NEEDED, confirmed |
| PAR, d=3, stress | REDUNDANT, confirmed (no invariant tensor added by SO(3)) |
| PAR, d=3, heat | NEEDED, confirmed with c' != 0 (11) |
| SLW for eta, longitudinal, kappa | replaceable by STB and c_v>0; conclusion correct, proof incomplete (6) |
| SLW for zeta >= 0 | NEEDED, confirmed (zeta = -eta/2, d=3) |
| SLW for chi = 0 | NEEDED, confirmed at rho0=T0=1; use chi proportional to T/rho (4) |
| SLW for xi = 0 | NEEDED, confirmed (the linear system is triangular) |
| TST for kappa >= 0 | NEEDED, confirmed |

F04 shear threshold `tau >= eta/w`: confirmed, for the shear channel only. F05 kinetic values: confirmed. Long-time tails, Burnett instability, Bobylev, Kovtun eq. (4.6): sources not opened in this review.

**Weakest step.** The MFM row (1). It is the premise the short answer lists first, and the model offered against it violates the frame independence that the same run uses to derive the constitutive law.

## Second round (2026-12-24)

Read: the corrected F01-F05, F01-F03 checks, RUN-001, sources, FR28, `papers/P137` (source, final equations, registry, README, page images). `check.py` passes. The review script has new checks (items 9-12). The first round above is unchanged.

### The six questions

**1. g=J and the chain.** The theorem holds under its premises with `P = Pi - rho u u`, for d>=2 (or with reflections). In d=1, SO(1) is trivial and a constant h passes. The second reading also holds: `W = Pi - g u^T` is boost invariant for any h, and `Pi - Pi^T = h u^T - u h^T + W - W^T`, so symmetry forces h=0 for d>=2. But then momentum balance alone does not. A model with `h = D grad rho` and `W = P_0` conserves momentum in every frame with a non-symmetric Pi. See B1. The energy chain is correct: the boosted balance is energy, minus V.momentum, plus V^2/2 mass. It still holds if the boosted energy flux is left free, by taking several V.

**2. Sign proof.** Confirmed, also with the energy-equation coupling left free (no Gibbs relation). The k^2 coefficient and the k^4 part of the linear one contain neither chi, A nor that coupling. Every case with kappa<0 or nu<0 is covered. Only C>0 is used. Forward well-posedness follows the same way.

**3. Counts.** 16 and 9 are correct, and 10 and 7 for strain rate only. The assumption (one axial angular momentum, so only `Pi_xy = Pi_yx`) is stated.

**4. Angular momentum.** The premise now names the flux and the surface force, and the countermodel breaks only it. NEEDED is justified. The identity with a symmetric stress and the u-dependent couple stress are correct. The micropolar equations are consistent.

**5. Exits in words.** The linear Maxwell, capillary and power-law statements are justified as far as they go; F04 says the capillary energy balance is missing. The relaxation law's loss of the local second law is shown (`-pi:sigma/T`). The same statement for the general-frame theory is not shown (B5). The shear threshold is proved, for that channel only.

**6. Case page and paper.** No claim of novelty or measurement of our own. The experiment is now stated as the source supports it. The short answer is right, given its premises. It is readable without knowing the project, but hard: two sentences of about 110 and 80 words (C1).

### First-round findings

| no. | status |
|---|---|
| 1 MFM | resolved; new caveat B1 |
| 2 balance rows | resolved |
| 3 reflections for the heat law | resolved in the short answer and table; not in the abstract (B3) |
| 4 chi=kappa/2 | **not fully resolved** (A1) |
| 5 AMC | resolved |
| 6 sign proof | resolved |
| 7 exits | resolved, except B5 |
| 8 experiment | resolved |
| 9 counts | resolved |
| 10 c_v, d>=2 | resolved |
| 11 c' and kappa_H | resolved |
| 12 nematic | resolved |

### Remaining

**ERROR**

- **A1.** F02, "The heat flux has two coefficients", still says an ideal gas with `chi = kappa/2` "keeps every premise above and is linearly stable". F03, the case page and the paper are corrected; this line is not. Use `chi = kappa T/(2 rho)`.
- **A2.** P137, "Comparison of the alternatives": "The first-order law is recovered for slow and long-wave fields, except where fluctuations spoil the expansion." False for two listed exits. A power law with n<1 has a viscosity that grows without bound as the gradient goes to zero. Odd viscosity is first order and stays at long waves. Name the exits for which it holds (higher gradients, memory).

**GAP**

- **B1.** The row "momentum density = mass flux: REDUNDANT" holds for the choice `P = Pi - rho u u`. The force on a surface moving with the fluid is `Pi - g u^T`. With that tensor as the frame-independent stress, angular momentum and d>=2 are also needed. F01 and the paper mention the second reading; the case table and the abstract do not. Add it to the row. The same choice gives meaning to "Pi being the force on surfaces" in the AMC premise: say which surfaces.
- **B2.** FLD. The mixture's diffusion flux and cross terms change the heat flux, not the form of the stress: a scalar field adds only vector gradients, which cannot enter a symmetric tensor. It breaks "two viscosities" only if the viscosities depend on composition. Write that model: `d_t c + u.grad c = D lap c`, `eta = eta(rho,T,c)`. Then NEEDED is shown, for "two viscosities that are functions of rho and T". The same wording is needed for the Galilean and instantaneity countermodels, which keep two coefficients. My first round accepted the row as "plausible"; it should have said this.
- **B3.** P137 abstract: "A symmetric, local, instantaneous, first-order, isotropic law then has two viscosities." Reflections (for d=2), Galilean invariance and d>=2 are missing. "The second law removes one" heat coefficient holds in d=3 only with reflections.
- **B4.** Final equations, "spinning constituents: adds `eta_r omega eps`". That is the AMC countermodel without spin. With spinning constituents the term is `eta_r (omega - 2 Omega) eps`, as F01 and the source of the experiment have it.
- **B5.** "The general-frame and relaxation theories do not keep the local second law" (case page, F04, paper). Shown only for the relaxation law, and non-relativistically. Mark the general-frame part as not checked.

**WORDING**

- **C1.** Split the two sentences of the short answer: first the result, then the premises, then what needs the second law.
- **C2.** P137, symmetry paragraph: "Two conditions make it break A02" does not name them. State: no couple stress, and Pi fixed as the surface force.
- **C3.** P137, mass-diffusion paragraph: add "for 2 eta >= D rho" to the non-negative production and "to first order" to the rewritten form.
- **C4.** F01 has a doubled heading, "What symmetry of the stress needs". The g=J theorem should say d>=2.
- **C5.** Final equation F04 omits eta>0 and w>0.

**Verdict changes from round one.** MFM, mass and momentum rows now agree with the review, with B1. FLD: shown once B2 is written; until then UNRESOLVED as worded. All other rows stand.

**Weakest step now.** The FLD row (B2): it is still a description, and the reason given does not touch the stress.
