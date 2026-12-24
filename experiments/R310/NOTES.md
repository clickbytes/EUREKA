# R310 notes: one moving value, all fields

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). Translation of known physics. No novelty claim.

**Premises (all targets).** Only v depends on the field. Λ follows by d ln Λ = (2/9) d ln v (R298/F01, one loop). The Planck mass M, the high-scale couplings and the Yukawas are fixed. ħ = c = 1. A nucleon-like body has d ln m/d ln v = a = 2/9 + (7/9) fp (R298/F02). fp is symbolic. Numbers use fp = 0.093 (FLAG sigma terms with the strange quark, R303 review). This departs from the plan's value 0.048; 0.093 is the later R303 figure. 0.048 (STO N5) and 0.109 are variants.

## F01 · One column

With v = 1, Λ = 2/9, M = 0, each reviewed response (v, L, M) with v + L + M = 0 becomes v + (2/9) L. 115 dimensionless rows were read from `translation/D*.json` through R307's reader. 36 do not move, 49 involve only v against Λ, 30 involve M. Main classes (per d ln v):

| Response | at fp = 0.093 | Examples (card) |
|---|---|---|
| 0 | 0 | optical ratios, α, temperature-ratio laws (36 rows) |
| ±(7/9)(1 − fp) | ±0.705 | m_e/m_p (D6-01), optical/molecular lines (D1-05), momentum ratios (D1-01) |
| (7/18)(1 − fp) | 0.353 | vibrational x (D4-02), c_s/c and quartz/optical (D9-02) |
| (7/18) | 0.389 | m_π/f_π, m_μ/m_π (D6-02) |
| (2 + 7fp)/9 | 0.295 | m_p/M (D6-01) |
| 2(2 + 7fp)/9 | 0.589 | G m1 m2 (D2-01) |
| (11 + 7fp)/9 | 1.29 | redshift, deflection, delay (D2-02, D2-03) |
| −(1 + 35fp)/9 | −0.473 | orbit period in ticks at fixed J (D2-04) |
| (1 − 7fp)/3 | 0.116 | orbit radius in rods at fixed J (D2-04) |
| contain unknown kg, kd, kn, kp, kc, kh, b, d, bi, μ factors | open | hyperfine, deuteron, lifetimes, stars, superconductors |

Limits. "Do not move" holds at fixed α only (F03: α moves by 0.0019 per d ln v). Nuclear g-factors and binding are left as symbols.

## F02 · Orbits against clocks

**Derivation (Planck units, G = M⁻² fixed).** A small body of mass m ∝ v^a circles a source Msrc ∝ v^a. The field is uniform and changes slowly.

1. No torque: J = 2π m r²/P is constant. So a + 2 ln r − ln P is constant.
2. Balance: m r (2π/P)² = G m Msrc/r². So 3 ln r − 2 ln P = a ln v.
3. Therefore d ln r = −3a and d ln P = −5a.

**In atomic units** (rod = c × tick). With tick frequency ν ∝ v^n (in Planck units), d ln r_atom = −3a + n and d ln P_atom = −5a + n.

- Electronic (optical) tick, n = 1: radius (1 − 7fp)/3, period −(1 + 35fp)/9. This matches D2-04.
- Caesium tick (the SI second), n = 2 − a = (16 − 7fp)/9 plus the g-factor response kg (set to 0 below): radius (10 − 28fp)/9, period (6 − 42fp)/9.

The radius in optical units vanishes at fp = 1/7. In caesium units, c × tick is the LLR metre, not the Bohr radius.

**Forces and frame.** No extra force from exchange of the v field is included (or it is constant and too small to matter). Without this premise, "no torque" and "G fixed" do not follow. The field is uniform in the cosmic rest frame. There momentum mV is conserved and a body at rest stays at rest. The relative orbit separates exactly when both masses scale together, so dropping the −(ṁ/m)V term is then correct.

**What "Ġ/G" means.** The LLR analysis puts G(t) = G0 (1 + (Ġ/G0) Δt) into an ephemeris with constant masses and barycentric (SI-linked) time (Biskupek et al., eq. 8, read). At fixed specific angular momentum h that model gives r ∝ 1/G and P ∝ 1/G². Pulsar timing reads it from the orbital period derivative, Ṗ/P = −2 Ġ/G (standard result; the Zhu et al. formula was not opened).

**The model does not fit this form.** h = r²/P changes by (7/9)(1 − fp) d ln v with an optical tick and (14/9)(1 − fp) with the caesium tick, because the inertial mass in atomic units changes. So one Ġ cannot give both the radius and the period trend (negative control in check.py). A coefficient needs a named observable. Four definitions:

| Definition | Ġ/G per d ln v/dt | at fp = 0.093 |
|---|---|---|
| period fit, SI caesium time: −(Ṗ/P)/2 | −(1 − 7fp)/3 | −0.116 |
| radius (range) fit, SI time: −d ln r | −(10 − 28fp)/9 | −0.822 |
| period fit, optical time | (1 + 35fp)/18 | 0.236 |
| force law d ln(G Msrc)/dt, optical units (not what an orbit fit returns) | (11 + 7fp)/9 | 1.29 |

(In caesium units the force-law figure is 2 + kg.)

**The g-factor.** With kg kept, the SI period row is −(1 − 7fp)/3 − kg/2, the range row −(10 − 28fp)/9 − kg and the force law 2 + kg. R302 quotes a Cs sensitivity of about 0.002 from Dinh et al. (second hand), which is negligible here.

**Which row.** The period row for SI time is still preferred for LLR. Over many orbits the phase term, quadratic in time, is larger than the linear range term by about the number of radians covered (times the orbit eccentricity where it is read through the range), and a range trend is hidden by tides. This is an estimate, not a refit. The SI period coefficient changes sign at fp = 1/7 and is −0.22 at fp = 0.048, so it is sensitive to fp.

**Ceiling.** Clocks give |d ln(v/Λ)/dt| ≲ 1.1·10⁻¹⁶ per year (R302 recombination of N5, rescaled from fp 0.048 to 0.093). Since d ln(v/Λ) = (7/9) d ln v, |d ln v/dt| ≲ 1.4·10⁻¹⁶ per year.

| | apparent \|Ġ/G\| ceiling per year |
|---|---|
| period, SI time | 1.6·10⁻¹⁷ |
| radius (range), SI time | 1.2·10⁻¹⁶ |
| period, optical | 3.3·10⁻¹⁷ |
| force law, optical | 1.8·10⁻¹⁶ |
| force law, caesium | 2.8·10⁻¹⁶ |

**Published.** LLR: (−5.0 ± 9.6)·10⁻¹⁵ per year (Biskupek, Müller and Torre 2021, read). |central| + 2 errors = 2.4·10⁻¹⁴, about 1500 times the SI-period ceiling, 200 times the SI-range ceiling, 130 times the optical force law and 85 times the largest figure (force law in caesium units). The same paper quotes (7.1 ± 7.6)·10⁻¹⁴ for Hofmann and Müller 2018. Pulsar J1713+0747: (−0.1 ± 0.9)·10⁻¹² (Zhu et al. 2019, abstract read), about 10⁵ times the ceiling. So orbits do not test the tie today. A published drift above about 3·10⁻¹⁶ would contradict the premises or the clock bound.

Limits. Composition differences (7/9)(fA − fB) are neglected. LLR fits tides and many parameters; a drifting-mass term was not fitted. Tidal recession swamps a radius trend. The neutron star's response is not fp: it includes self-gravity and nuclear forces, and is unknown. Cosmic expansion is ignored.

## F03 · The fine-structure constant

**Premise (replaces "α fixed").** Electroweak couplings are fixed far above v. One loop. d ln α/d ln v = (α/2π) Σ b_i (d ln m_i/d ln v), with b = (4/3) N_c Q² for a Dirac fermion and −7 for the W with its Goldstone modes.

- Charged leptons (e, μ, τ), c, b, t move as v. u, d, s are treated as one hadronic threshold moving as Λ (2/9). The W with its Goldstone modes contributes −7.
- Result: **d ln α/d ln v = 43α/(54π) = 1.85·10⁻³.**

The hadronic threshold is crude: pions move as (vΛ)^½. The hadronic part is 16/27 of a total 43/27, so treat the number as good to some tens of per cent.

**Ceiling.** |d ln α/dt| ≲ 1.85·10⁻³ × 1.4·10⁻¹⁶ = 2.6·10⁻¹⁹ per year. Measured: 1.8(2.5)·10⁻¹⁹ per year (Filzinger et al. 2023, read). |central| + 2 errors = 6.8·10⁻¹⁹, about 2.6 times the ceiling. No conflict. (The clock bound behind the ceiling used the older α value of Lange et al. in R302; its μ part changes little.)

**How good is "α fixed".** The α shift is 0.26 % of the (7/9)(1 − fp) signal. Cards marked "do not move" are blind only down to about 2·10⁻³ d ln v per power of α, times any large sensitivity. In the Yb⁺/Cs comparison, κ_α = −8.78 (R302) gives 0.016 per d ln v against 0.70. The sign is the same, so the clock bound tightens by about 2 %.

**Thorium.** With STO's quoted K_q = −1.19·10⁴ and K_α = −0.82·10⁴ (Fadeev et al., as quoted in STO N6; not opened here): K_q (7/9) = −9260 and K_α (1.85·10⁻³) = −15 per d ln v. α carries about 0.16 %. So under this model the α ambiguity that STO N6 names (limit at 10⁻¹⁵) drops out. This assumes the quoted sensitivities; other published K_α values differ, and the strange-quark part of K_q is not treated.

## F04 · Early times (signs only)

Take v larger in the past.

**Recombination.** B = α² m_e/2 rises with v. Recombination happens at a higher temperature, roughly in proportion to m_e, so z_rec rises (T0 fixed in Planck units; card D8-03 writes the same with an exponent d near 1). Thomson cross-section falls as v⁻². **Obstacle:** H(z) needs the response of the dark-matter mass, which no premise gives, and a full CMB fit with all inputs moved. Not done. The sound-horizon sign follows only if expansion is held.

**Helium.**
1. Weak rate G_F² T⁵ with G_F ∝ v⁻², against H ∝ T²/M. So T_f ∝ v^(4/3): freeze-out is earlier.
2. Q = q − e (quark part minus electromagnetic part). e follows Λ. With u = q/(q − e), d ln(Q/T_f) = (7u − 10)/9 (card D8-04).
3. BMW 2015: QCD 2.52(17)(24), QED −1.00(07)(14) MeV (as recorded in R303), u = 1.66. So Q/T_f rises and n/p at freeze-out falls. The sign flips if u < 10/7, that is e/q < 0.3; e/q here is 0.40. The margin is small.
4. Neutron decay: d ln τ = 4 − 5 − k (u + (1 − u)(2/9) − 1), with k > 0 the slope of the phase-space factor in Q/m_e. It is negative: the neutron decays faster.
5. So both push helium **down**, with the deuteron binding fixed either in Planck units or relative to Λ (kd = 0); the direction is the same in both. The margin u > 10/7 is about one standard error of the BMW split with the QCD and QED errors taken as independent (e/q = 0.40 ± 0.08). With the published error of the ratio QCD/QED it is about two (our arithmetic).

**Obstacle:** the deuteron binding response kd (D6-03) sets when nuclei form and is unknown. No abundance calculation was run. No bound is claimed. See also R309/F03.

## F05 · How to break it

**The pair: the drifts of α and of μ = m_p/m_e, from the same optical clocks.**

d ln α/d ln μ = −43α/(42π(1 − fp)) = **−2.6·10⁻³** (fp = 0.093).

No amplitude appears. Lange et al. publish both; the tighter α limit is Filzinger et al. Falsifier: a detected drift whose α/μ ratio differs from −0.0026 by much more than the F03 uncertainty, at the same epoch. This includes an α drift far below 0.0026 times a detected μ drift. With today's μ bound, any α drift above about 3·10⁻¹⁹ per year would exclude "only v moves". The measured value is 1.8(2.5)·10⁻¹⁹, so this needs a few times better α data.

What failure means: at least one premise is wrong. Another quantity moves too (a high-scale gauge coupling, a Yukawa, or a direct photon coupling), or the one-loop or hadronic-threshold estimate fails. It would not say which. The ratio carries the F03 uncertainty of tens of per cent, so only a large mismatch counts. Unified models in which the unified coupling moves predict |μ drift| of a few tens times the α drift (Calmet and Fritzsch; standard result, source not opened). Such a result would separate the two premises.

Second test with no free amplitude: (1 − γ)/|η(Ti,Pt)| of a few hundred (R298/F04). It needs a γ measurement near 10⁻¹², so it is not easier.

## What is known already

Early-universe effects of a varying v have been studied before, for example by Yoo and Scherrer 2003 (memory, not opened). Linking the drifts of α, masses and Λ is old: Campbell and Olive 1995, Calmet and Fritzsch 2002, Langacker, Segrè and Strassler 2002, and Uzan's reviews (standard results, sources not opened). That the apparent Ġ depends on which units are held constant is also standard. One web search on apparent Ġ in atomic units with drifting masses found nothing that gives these coefficients. That is not a search of the literature.
