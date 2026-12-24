# R305 · D8 cosmology, translated

2026-12-24. [Protocol](PLAN.md), [check](check.py), [cards](../../translation/D8.json). Translation of known formulas (card 05 is STO's own). No novelty claim. STO read at its pinned commit: docs/theory.md (E1, E2, E11, L16, D1, A3, T4, T5, C1, C3, G1, G3, H3, H4, H5, H8), proofs/selfconsistency.py.

Common conventions. ħ = c = k_B = 1. G = M^-2. α, Yukawa couplings and pure numbers fixed. m_e follows v. m_p follows v^fp Λ^(1-fp). Λ without a subscript is the strong scale in the response vectors; in F05 and in card formulas Λ is the cosmological constant, as in the source formulas. Response = powers (v, Λ, M), which add to the mass dimension.

## F01 · D8-01, Friedmann

Premises: homogeneous isotropic universe, Einstein's equations (imported), ratios v/M and Λ/M constant during the epoch considered. Why the field equation is needed: [FR27](../../reconstruction/FR27.md).

1. H² = (8πG/3)ρ − K/a² + Λ/3.
2. Divide by m_e² with G = M^-2: (H/m_e)² = (8π/3)(ρ/m_e⁴)(m_e/M)² − K/(a m_e)² + Λ/(3 m_e²).
3. Frame check. Under a → Wa, dt → W dt, m → m/W the products a·m and m·dt are unchanged. So ℋ = d ln(a m_e)/(m_e dt) is unchanged, and d ln a/(m_e dt) is not (check.py, negative control). ℋ = H/m_e when m_e is constant.
4. Dust of nucleons, n per Bohr volume fixed: n ∝ (α m_e)³, ρ = n m_p ∝ v^(3+fp) Λ^(1-fp). With K = Λ = 0, H ∝ ρ^½/M. So H/m_e: ((1+fp)/2, (1−fp)/2, −1).
5. Radiation, T/m_e and species fixed: ρ ∝ m_e⁴, H/m_e: (1, 0, −1).
6. Ω = 8πGρ/(3H²) is 1 in the flat one-component case and has response zero.

Status RESPONDS: the reference is m_e/M, which stands in the objective form. Held fixed matters: at fixed ρ/m_e⁴ the dust answer would be (1,0,−1), not step 4. STO is silent on the field equation: L16, E7 and T5 assume Einstein gravity. Limits: if the ratios vary in time, the law gets gradient terms ([FR10](../../reconstruction/FR10.md)) and L16 covers only φ' = 0. Dark matter is left out; its mass response is unknown. Electron mass in ρ is neglected.

## F02 · D8-02, redshift

Premises: flat FRW, geometric optics, comoving emitter and observer, photon not exchanged on the way (E11; [FR10](../../reconstruction/FR10.md)).

1. Frame with constant Planck mass. A null ray keeps the comoving frequency: ω_obs = ω_k(e) a_e/a_o, where ω_k(e) is the line frequency at emission.
2. 1+z_k = ω_k(o)/ω_obs = (a_o/a_e) · ω_k(o)/ω_k(e).
3. If all line frequencies follow one scale m: 1+z = a_o m(o)/(a_e m(e)). This is E11, and it is unchanged under a change of units.
4. Response to emission-era values, at fixed a_o/a_e and today's scales. Optical ω ∝ α² m_e, so in units of M: (−1, 0, 1).
5. Two kinds from one cloud. Molecular rotation ω ∝ α² m_e²/m_p. Hyperfine ω ∝ α⁴ g_p m_e²/m_p. So (1+z_rot)/(1+z_opt) = [ω_rot(o)/ω_opt(o)] / [ω_rot(e)/ω_opt(e)]: (−(1−fp), 1−fp, 0). For 21 cm add kp = d ln g_p/d ln(v/Λ): (−(1−fp+kp), 1−fp+kp, 0).
6. Control: (1+z_opt)·a_e m_e(e)/(a_o m_e(o)) = 1 identically.

Status REWRITTEN (E11). The strict reference rule counts only references inside the objective form 1+z = a_o m(o)/(a_e m(e)). Held at that input, one line has no response (step 6): there is no scale in 1+z unless the emission and observation values differ, and that difference is already in the input. Step 4 uses the Planck mass and step 5 a second line kind; both are brought in from outside and are extra rows. Step 5 is still a test: it moves when v/Λ at emission differs, and a common change of v and Λ leaves it at zero (S2). STO's quasar H₂ row in N5 is a measurement of this kind. The first pass of this note said RESPONDS; see the corrections in RUN-001.

## F03 · D8-03, recombination

Premises: Saha equilibrium for hydrogen ground state (standard result, source not opened), fixed ionised fraction x as the definition of T_rec, fixed η = n_b/n_γ, B = α²μ/2, μ = m_e m_p/(m_e+m_p).

1. x²/(1−x) = (1/n_b)(μT/2π)^(3/2) e^(−B/T). The translational factor is (m_e m_p/m_H)^(3/2); with m_H = m_e + m_p (binding neglected there) it is μ^(3/2).
2. n_b = η·2ζ(3)T³/π².
3. So the right side is π²(μ/T)^(3/2) e^(−B/T)/((2π)^(3/2)·2ζ(3)η).
4. μ/T = (μ/B)(B/T) = 2y/α², with y = B/T.
5. x²/(1−x) = [√π/(4√2 ζ(3) η)] (2y/α²)^(3/2) e^(−y). No mass is left.
6. Hence y at given x, η, α is a pure number y*, and T_rec = α²μ/(2y*) exactly. The "slowly varying logarithm" y = ln(...) + (3/2) ln y does not respond to any mass.
7. d ln μ = (1−d) d ln m_e + d·d ln m_p, d = m_e/(m_e+m_p). So μ: (1 − d(1−fp), d(1−fp), 0).
8. Blackbody temperature goes as 1/a on the way (photon number kept). So a_o/a_e = T_rec/T_0 = μ/(2y* T_0/α²). With T_0 in Planck units fixed: (1 − d(1−fp), d(1−fp), −1).
9. T_rec/m_e(e): (−d(1−fp), d(1−fp), 0). This is the only composition effect, of order 1/1836.

Status SILENT. STO gives no premise for Saha. Step 6 gives T_rec against B, the only scale in the objective form, and T_rec/B has no response. Step 9 counts against m_e (infinite-mass Rydberg α²m_e/2), which differs from B only by the reduced mass, about 1/1836. Step 8 needs today's temperature T_0, which the Saha formula does not contain. Both are extra rows. E11 bears on 1+z_rec, not on the law that fixes T_rec. Held fixed matters: at fixed n_b instead of η the logarithm does respond (check.py, negative control). η is a pure number and also holds n_b per photon; n_b per Bohr volume at recombination then follows.

Relation to F02: a line emitted at recombination and compared with the laboratory line has 1+z_line = (a_o/a_e)·m_e(o)/m_e(e) = (T_rec/m_e(e))·(m_e(o)/T_0). Up to d it does not move. The "redshift of recombination" moves only if the stretching is counted by the geometry and not by the atoms.

Limits: real recombination is not in equilibrium; the last-scattering surface also depends on the two-photon rate and on H, which carries m/M and ρ (not derived here). Helium ignored. STO's bridges.md uses a CMB+BAO bound on m_e alone (N5); it is not re-used here.

## F04 · D8-04, neutron freeze-out

Premises: instantaneous freeze-out, weak rate Γ = c_w G_F² T⁵ (high-temperature form), H = c_H T²/M, G_F = 1/(√2 v²), all standard results, source not opened. STO D1 gives the same T²/M dependence of the radiation-era time.

1. c_w G_F² T_f⁵ = c_H T_f²/M gives T_f³ = 2 c_H v⁴/(c_w M). T_f: (4/3, 0, −1/3).
   This is a weak premise. It needs Q and m_e much smaller than T_f, but Q = 1.29 MeV is above a freeze-out temperature of order 1 MeV (standard result, source not opened). The full rate is G_F² T⁵ f(Q/T, m_e/T), so the powers below are exact only in this model.
2. Q = m_n − m_p = Q_quark + Q_em. At leading order Q_quark ∝ v (hadronic matrix element held as a pure number times quark mass) and Q_em ∝ αΛ. With q = Q_quark/Q and 1−q the electromagnetic share (negative in nature, standard result): Q: (q, 1−q, 0).
3. x = Q/T_f: (q − 4/3, 1−q, 1/3). The sum is zero.
4. (n/p)_f = e^(−x): d ln(n/p) = −x d ln x.
5. Y = 2r/(1+r) with r = n/p: d ln Y = (1 − Y/2) d ln r.

Status RESPONDS: the references Q/v and M/v stand in the objective form. STO gives no weak rate, no freeze-out rule and no Q. Held fixed matters: q and 1−q are inputs, not computed here. [R303](../R303/NOTES.md) has q from opened sources, as q/(q−e) of card D6-05 (where q is a quantity in MeV, not a share): 1.59 from Damour and Donoghue eq. 67 with CODATA; its [review](../R303/review.md) gets about 1.67 from the BMW lattice split. Those sources were not reopened here. Then Q/T_f is about (0.26 to 0.34, −0.59 to −0.67, 1/3): the v response nearly cancels. Left out: neutron decay until deuterium forms (lifetime ∝ 1/(G_F² m_e⁵ f(Q/m_e)) and a time set by the deuteron binding, a strong-interaction unknown); corrections in Q/T and m_e/T to the rate; g_A; dependence of the hadronic element on light-quark masses. So the Y row is the freeze-out part only, not the response of the observed helium abundance. For response to M alone the direction is robust in this model: larger M gives lower T_f, larger x, less helium.

## F05 · D8-05, closure

Premises: STO postulate O5 in global form: T4 with ⟨R⟩ = 0, a consequence of sequestering (C1), history finite, space closed. This is STO's own equation, not established physics.

1. Dust: T = −ρ, κ = 8π/M², so Λ = −2π⟨ρ⟩/M² and Λ/m² = −2π (⟨ρ⟩/m⁴)(m/M)².
2. At fixed history average of the nucleon number per Bohr volume: ⟨ρ⟩ ∝ v^(3+fp) Λ_s^(1−fp). Λ/m_e²: (1+fp, 1−fp, −2). This is twice the dust row of F01, an identity of the two equations and not an independent result.
3. That input is not free: the history depends on Λ. For a closed dust history the self-consistent combination is a pure number (steps below), with response zero.

### The root condition behind H3

Units k = 1, turnaround a_max = 1, Λ = −3u.

4. H² = (1+u)/a³ − 1/a² − u. So (da/dt)² = (1−a)(u a² + u a + 1 + u)/a, and dt = a da/y with y² = R(a) = a(1−a)(u a² + u a + 1 + u) = −u a⁴ − a² + (1+u) a.
5. |Λ| = κ⟨ρ⟩/4 with κρ = 3(1+u)/a³ (the half history is enough by symmetry): 3u = (3/4)(1+u) ∫dt / ∫a³dt, that is 4u J₄ = (1+u) J₁, with J_n = ∫₀¹ a^n da/y.
6. d(a y)/da = (−3u a⁴ − 2a² + (3/2)(1+u) a)/y, and a y vanishes at both ends. So 3u J₄ = (3/2)(1+u) J₁ − 2 J₂.
7. **Condition: 3(1+u) J₁ = 8 J₂.** Exact, one equation in one unknown.
8. Legendre form. Put A = √(3+1/u), B = √(1+1/u), n = (A−B)/(A+B), m = (1−(A−B)²)/(4AB), g = 1/√(uAB), and a = B(1−cos φ)/(A(1+cos φ) + B(1−cos φ)), φ from 0 to π. Then da/y = g dφ/√(1−m sin²φ) and a = (1−n)(1−cos φ)/(2(1+n cos φ)). Let K, E be complete integrals of parameter m, and P = Π(−n²/(1−n²), m). With h = (1−n)/2:
   - J₁ = (g/n)[P − (1−n) K]
   - J₂ = (g h²/n²)[2K − 4(1+n) P/(1−n²) + (1+n)² W]
   - W = −[α₁·2P/(1−n²) − 2mK/n³ + 2(E − (1−m)K)/n]/α₀, α₀ = (1−n²)(mn² − m − n²)/n³, α₁ = −(2mn² − 2m − n²)/n³.
9. check.py compares J₁, J₂ with direct evaluation of the defining integrals to 1e-20 at u = 0.3, 0.938, 5, and solves the condition: u* = 0.9380036 (STO H3 quotes 0.938; matter term 1+u* = 1.938).

The third-kind integral does not drop out: a da/y has a simple pole at infinity, while a² da/y has none with nonzero residue, because R has no a³ term. My first expectation of a K, E form was wrong.

### The root is unique

Proof from the [R305 review](review.md), finding 2; steps rechecked here. Elementary; no novelty claim.

10. Put t = u/(1+u), 0 < t < 1, h₀ = a(a+1). Then u a² + u a + 1 + u = (1+u)(1 + t h₀).
11. The ratio g = |Λ|/(κ⟨ρ⟩/4) equals 4t⟨a³⟩, where ⟨·⟩ is the average over (0,1) with weight w = a^(1/2) (1−a)^(−1/2) (1 + t h₀)^(−1/2). This weight is dt up to a constant.
12. d ln w/dt = −h/2 with h = h₀/(1 + t h₀). So d⟨a³⟩/dt = −(1/2) cov(a³, h).
13. 0 ≤ h < 1/t and a³ ≥ 0, so cov(a³, h) ≤ ⟨a³h⟩ ≤ ⟨a³⟩/t.
14. Hence d ln g/dt = 1/t + d ln⟨a³⟩/dt ≥ 1/t − 1/(2t) = 1/(2t) > 0. g rises strictly from 0, so g = 1 has at most one root.
15. Existence. At t = 1, 1 + a + a² = (1−a³)/(1−a), so w = a^(1/2) (1−a³)^(−1/2). With s = a^(3/2) the two integrals are π/6 and π/3, so ⟨a³⟩ = 1/2 and g = 2. (The review states the limit 2; the value at t = 1 is worked here.) g goes continuously from 0 to 2, so there is exactly one root.

Status RESPONDS by row 1: the reference m/M stands in the objective form. Row 2, the self-consistent number, does not respond. Limits: dust only (H4: radiation shifts u* slightly), global form only (C5 adds a free constant), H8 bounds the residual against the observed Λ and is not re-derived here. All dust is taken as nucleons in row 1; the dark matter response is unknown.

## Observations

1. In Saha at fixed η the logarithm is exactly mass-independent. The only departure from T_rec ∝ m_e is the reduced mass.
2. F02 and F03 give two different "redshifts" for one epoch, a_o/a_e by the geometry and by the lines. They differ by m_e(o)/m_e(e). Which is held fixed decides whether a row responds; the strict rule counts only the references inside the formula.
3. Under global sequestering (G1, G3) one common factor sets all masses against M for the whole history. Then m/M cannot differ between emission and today inside one history, and only the v/Λ rows of F02 and F03 can be nonzero. The M entries are derivatives between possible histories or for models without sequestering. Worth the coordinator's eye.
4. A possible tension inside STO: H4 and C3 treat radiation as T = 0, while A3 says an interacting plasma has a nonzero trace above and near the electroweak epoch. The effect on ⟨T⟩ is weighted by 4-volume and is probably tiny; neither statement was quantified against the other in what was read.
5. E11's "every mass proportional to a" reproduces the redshift. For the dynamics the Planck mass must scale too ([FR10](../../reconstruction/FR10.md)).
6. D8-05 row 1 = 2 × D8-01 dust row: identity, not evidence.
