# R304 · D7 notes

2026-12-24. [Plan](PLAN.md). Cards: [D7.json](../../translation/D7.json). STO at its pinned commit. This is a translation of known results, not a derivation from nothing. The astrophysics below is recalled (standard result, source not opened). No measured number is used except `fp = 0.048`, which is quoted in STO bridges.md N5.

Units `ħ = c = 1`, `M = G^(-1/2)`, responses `(v, Λ, M)`. `m_e ∝ v`; `m_p` responds as `(fp, 1−fp, 0)`; every nucleon gets mass `m_p` (binding and the neutron-proton difference neglected). The electronic clock has frequency `∝ m_e α²`; the Bohr radius responds as `(−1,0,0)`. `σ_T = 8πα²/(3m_e²)`. "∝" drops pure numbers only.

Meaning of "held N". The responses compare worlds with different constant scales that contain bodies with the same nucleon number. They are not the history of one body while the scales drift.

## F01 · D7-01, Chandrasekhar mass

**Premises.** Cold ideal electron gas, relativistic; Newtonian gravity; fixed mass per electron `μ_e m_p`. See [FR34](../../reconstruction/FR34.md) for the full premise list and [FR58](../../reconstruction/FR58.md) for the general-relativity version (bound slightly lower; its value tends to M_* as `m_e/μ_e m_p → 0`).

**Derivation (scaling).**
1. N nucleons, radius R, electron number `∝ N/μ_e`.
2. Relativistic kinetic energy `E_k ∝ (N/μ_e)^(4/3)/R`.
3. Gravity `E_g ∝ −G N² m_p²/R`.
4. Both go as 1/R. They balance at `N^(2/3) ∝ 1/(G m_p² μ_e^(4/3))`, so `N_* ∝ (M/m_p)³/μ_e²` and `M_* = N_* m_p ∝ M³/(μ_e m_p)²`.
5. Electrons become relativistic at `N/R³ ∼ m_e³`, so at fixed `M_s/M_*`, `R ∝ N_*^(1/3)/m_e = M/(m_p m_e)`.
6. Then `G M_s/R ∝ m_e/m_p`.

**Objective form.** `N_* ∝ (M/m_p)³`.

**Response.** `N_*`: `(−3fp, −3+3fp, 3)`. `R/a0`: `(−fp, −1+fp, 1)`. Compactness: `(1−fp, −1+fp, 0)`, no M.

**Status RESPONDS.** STO is silent on the gas law, the gravity law and the existence of a limit. E9b treats a cold one-species star's clock rate and gives no maximum.

**Held fixed.** `μ_e` (composition). A nuclear reaction that changes `μ_e` (electron capture thresholds depend on `v/Λ`) is excluded. Radius and compactness are at fixed `M_s/M_*`; at exactly the limit the ideal radius goes to zero.

**Limits.** Ideal model; Coulomb, rotation, fields, temperature, composition left out.

## F02 · D7-02, luminosity and lifetime of a star

**Premises.** (a) hydrostatic balance; (b) ideal gas, mean particle mass `∝ m_p`; (c) energy carried by radiative diffusion; (d) Thomson opacity; (e) homology (same density profile shape); (f) hydrogen burning supplies the power, a fixed fraction `f` of the fuel is burnt.

**Derivation (fixed N, `M_s = N m_p`).**
1. `dP/dr = −G M_s(r) ρ/r²` gives `P ∝ G M_s²/R⁴`.
2. `P = n kT`, `n ∝ N/R³`, so `kT ∝ G M_s m_p/R`.
3. `L = 4πr² (c/(3κρ)) |d(a T⁴)/dr|`, `κρ = n σ_T`, `a = π²/15`. So `L ∝ R² · R³/(N σ_T) · T⁴/R = R⁴T⁴/(N σ_T)`.
4. Insert step 2: `L ∝ G⁴ M_s⁴ m_p⁴/(N σ_T) = G⁴ m_p⁵ M_s³/σ_T = G⁴ N³ m_p⁸/σ_T`. R has cancelled.
5. So `L ∝ α^(-2) N³ m_p⁸ m_e²/M⁸`. Mass dimension 2, as a power must have.
6. Energy per nucleon `Q`, with `kn = d ln Q/d ln(v/Λ)` unknown: `Q` responds as `(kn, 1−kn, 0)`.
7. `t = f N Q/L`, lifetime in ticks `m_e α² t`.

**Response.** `L/m_e²`: `(8fp, 8−8fp, −8)`. Lifetime in ticks: `(kn−1−8fp, −7−kn+8fp, 8)`.

**Status RESPONDS.** S2 supplies how `m_p` and `m_e` follow the scales. STO is silent on the stellar structure.

**Held fixed and why it matters.** N, `f`, composition. The radius is set by the nuclear reaction rate, whose response is unknown; L does not need it only because the Thomson opacity does not depend on density or temperature. The check has a control: with a Kramers-like opacity R does not cancel. At fixed `M_s/M_*` instead of fixed N, `L/m_e²` responds as `(−fp, −1+fp, 1)` times pure numbers (from `L/L_E ∝ (M_s/M_*)²`), a different answer.

**Limits.** Order-of-magnitude homology, not a stellar model. Valid where the star stays radiative, gas-pressure dominated, hydrogen burning, with free-electron opacity. Real stars near one solar mass do not all satisfy this. A large change of `v/Λ` can change which reactions run at all.

## F03 · D7-03, Hawking temperature and lifetime

**Premises.** Schwarzschild hole; Hawking temperature; Bekenstein-Hawking entropy (both imported, see [FR26](../../reconstruction/FR26.md)); emission law `dM_h/dt = −g M⁴/M_h²` with g constant (STO E5b); the hole was formed with `M_h = N m_p`.

**Derivation.**
1. `kT = 1/(8π G M_h) = M²/(8π M_h)`.
2. `S = 4π (M_h/M)²`.
3. Multiply: `S (kT/M)² = 1/16π`.
4. `M_h = N m_p`: `kT ∝ M²/(N m_p)`; `S ∝ N² (m_p/M)²`.
5. Lifetime in the hole's own ticks `∫ M_h dt = ∫ M_h³ dM_h/(g M⁴) = M_h⁴/(4g M⁴) = S²/(64π²g)` (STO E5b, E5c).
6. Lifetime in coordinate time `M_h³/(3g M⁴)`; in electronic ticks multiply by `m_e α²`.

**Response.** `kT/m_e`: `(−1−fp, −1+fp, 2)`. Own ticks: `(4fp, 4−4fp, −4)`. Electronic ticks: `(1+3fp, 3−3fp, −4)`. Entropy: `(2fp, 2−2fp, −2)`.

**Status REWRITTEN** (corrected after [review](review.md); first written as RESPONDS). The formulas contain only `T`, `S`, `M_h`, `M`, `t`. E5, E5b, E5c restate the lifetime as a pure number of `M_h/M` in the hole's own ticks. STO does not state the temperature or the entropy law. The rows that move need an outside premise (`M_h = N m_p`) or an outside electronic unit.

**Held fixed and why it matters.** N at formation. A real collapse radiates part of the mass, so `M_h = N m_p` is a premise, not a law. A hole has no nucleons afterwards. If instead `M_h/M` is held, S and the own-tick lifetime do not move at all, and only `kT/m_e` moves, as `(−1,0,1)`. g changes if a species threshold crosses kT.

**Limits.** Semiclassical; non-rotating, uncharged; no accretion.

## F04 · D7-04, Eddington luminosity and time

**Premises.** Fully ionised hydrogen; spherical; radiation force on electrons by Thomson scattering equals Newtonian attraction on protons.

**Derivation.**
1. Force per electron out: `L σ_T/(4πr²c)`.
2. Force per proton in: `G M_s m_p/r²`.
3. Equal: `L_E = 4π G M_s m_p c/σ_T`.
4. `M_s = N m_p`: `L_E = (3/2α²) N m_p² m_e²/M²`.
5. `t_E = M_s c²/L_E = σ_T c/(4πG m_p) = (2α²/3) M²/(m_e² m_p)`. N cancels.
6. In electronic ticks `m_e α² t_E ∝ M²/(m_e m_p)`.

**Response.** `L_E/m_e²`: `(2fp, 2−2fp, −2)`. `t_E` in ticks: `(−1−fp, −1+fp, 2)`.

**Status RESPONDS.** STO is silent on Thomson scattering and the force balance.

**Held fixed.** One proton per electron. `t_E` needs no N. The growth time of an accreting hole is `t_E` times a pure efficiency factor (standard result, source not opened), so its e-folds in ticks respond the same way if the efficiency is a pure number.

**Limits.** Photon energy far below `m_e`; no pairs, no heavier ions.

## F05 · D7-05, heaviest neutron star, scaling only

**Premise A.** The equation of state has a single mass scale, the nucleon mass: `ε = m_p⁴ F(n/m_p³)` with F free of `v` and `Λ`. This is a strong assumption. The pion mass and the neutron-proton difference are separate scales that depend on quark masses.

**Derivation.**
1. The general-relativistic balance equations contain only G and `ε(P)`.
2. Put `ε = m⁴ ε̃`, `P = m⁴ P̃`, `r = r̃ M/m²`, `mass = μ̃ M³/m²`. G and m drop out of the equations.
3. So `M_max = C_n M³/m²`, `R ∝ M/m²`, compactness a pure number.
4. Without premise A write `M_max = (M³/Λ²) F(m_p/Λ, m_π/Λ, ...)`. With α and Yukawas fixed the arguments follow `v/Λ`. So `k_h = d ln(M_max Λ²/M³)/d ln(v/Λ)` is unknown.

**Response.** `M_max/m_p`: `(kh−fp, −3−kh+fp, 3)`. Under A, `kh = −2fp` and `kc = 0`. Ratio to the white-dwarf limit: `(kh+2fp, −kh−2fp, 0)`, zero under A.

**Status RESPONDS.** The M response is 3 whatever `kh` is. STO is silent on dense matter and on the maximum. E9, E9b, E10 are about balance and clock readings inside a given star.

**Held fixed.** Cold, static, non-rotating. A causal, stable maximum is assumed to exist.

## Observations

1. `L/L_E ∝ (M_s/M_*)²` with all `α, m_p, m_e, M` cancelling. It is an algebraic consequence of the premises of F01, F02, F04 up to pure numbers, not an independent check. It rests on the same `m_p` setting gas particle mass, degenerate mass and Eddington mass. It is standard (Eddington's quartic relation at low mass; standard result, source not opened).
2. Hence at fixed `M_s/M_*`, `t/t_E ∝ f Q/m_p (M_*/M_s)²`: only the nuclear yield per rest mass is left, `(kn−fp, −kn+fp, 0)`. The same algebra, again not independent.
3. `S (kT/M)² = 1/16π` is an identity: both are functions of `M_h/M` only.
4. `M_max/M_*` is a fixed pure number only under premise A.
5. **A point to put to the author of STO: a choice stated in the e5 docstring but not derived from O2, E6 or E10; not an arithmetic error and not a contradiction.** The docstring of `e5_black_hole_lifetime_in_ticks` (STO `proofs/correspondence.py`) says: "The radiation has T = 0 and carries no duration (O2); the hole's own clock is its Compton phase." E5 counts a hole's lifetime in "its own Compton ticks", with frequency `M_h`. O2 says duration carried by matter is accumulated trace, and a vacuum Schwarzschild hole has `T = 0` (meant outside the singularity; STO leaves the singularity and interior open). E10 also separates the trace reading from the total mass when gravity is strong. E6 (clock reads total mass) is stated for negligible gravitational binding. So the hole's "own tick" is a chosen reference frequency, and is not supplied by O2. Counted in an outside electronic clock the exponent is different (`1+3fp, 3−3fp, −4`).
6. The white-dwarf limit responds through `m_p` only, while its radius and compactness bring in `m_e`. The heaviest neutron star has no `m_e` at all.

## Failed or dropped

- A radius of the main-sequence star in Bohr radii was considered and dropped: it needs the response of the burning temperature, for which no premise or source is at hand.
