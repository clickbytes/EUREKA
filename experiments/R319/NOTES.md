# R319 notes: which laws for v/Λ does the principle allow?

2026-12-24. [Plan](PLAN.md) · [check](check.py) · [sources](sources.md) · [run](RUN-001.md). Reserved evidence: E-274 (not appended here). Translation of known physics. No novelty claim.

Notation: M = reduced Planck mass, χ1 = ln(v/M), χ2 = ln(Λ/M), u = χ1 − χ2 = ln(v/Λ), signature (−+++).

## F01 · Allowed form

**Premises.** (P0) Local action, one metric, at most two derivatives. (P1) The two ratios v/M and Λ/M are carried by two real scalar fields and by nothing else. (P2) Invariance under point-dependent units: g → Ω²g, (M, v, Λ) → (M, v, Λ)/Ω. (P3) The Yukawa couplings, the low-energy α and pure numbers are fixed. The high-scale strong coupling is **not** fixed: an independent Λ/M means that g3 at a fixed high scale depends on χ. At one loop, with the heavy thresholds and μ_h ∝ M, χ2 = const + (2/9)χ1 − (2π/9) τ, τ = 1/α_s(μ_h) (check.py). The regulator follows the masses (STO B7). Matter depends on χ only through masses and one common metric: there are no derivative couplings of χ to matter currents. P3 is not part of the principle.

**Derivation.**
1. ĝ = (M/M*)² g does not change under units (M* a constant that only names the unit). χ1, χ2 do not change either.
2. So an invariant action is any action built from ĝ, χ^a and matter fields.
3. A coefficient F(χ) of R̂ is removed by ĝ → Fĝ. Terms G(χ)□χ are total derivatives up to terms of the kinetic form. So

   **S = ∫d⁴x √−ĝ { (M*²/2) [R̂ − K_ab(χ) ∂χ^a ∂χ^b] − M*⁴ V(χ) } + S_m[ψ; ĝ, m_A(χ)]**, a, b = 1, 2.

4. In any units (checked identity): M*²√−ĝ R̂ = √−g [M² R + 6(∂M)²] + total derivative. So

   S = ∫d⁴x √−g { ½[M²R + 6(∂M)² − M² K_ab ∂χ^a∂χ^b] − M⁴V(χ) } + S_m[ψ; g, m_A = M e^{χ2} F_A(e^u)].

5. Fixing the unit frame M = M* gives back step 3: a two-field scalar-tensor theory.
6. Matter coupling, from m_A = Λ F_A(v/Λ) and f_A = d ln F_A/du: **∂ln m̂_A/∂χ1 = f_A, ∂ln m̂_A/∂χ2 = 1 − f_A.** The sum is 1.

**Count.** Free: K11, K12, K22 and V, **four functions of two variables in the visible sector, plus one, m(χ)/M, for every further independent mass ratio** (dark matter, a neutrino scale). The rest of this note counts the visible sector. The fields cannot be redefined to simplify K without moving the freedom into the coupling, because χ^a are defined by the masses. Fixed: the matter couplings (given f_A) and no direct coupling to the photon term (by P3, not by the principle). A coupling to the gluon term at the high scale is present; it is what makes χ2 independent of χ1. Without P3, α(χ), every Yukawa y_i(χ) and the other high-scale gauge couplings are further free functions. They are dimensionless, so P2 allows them. So are derivative couplings ∂χ·J to matter currents that are not conserved.

**Weak field, massless case.** G_AB/G = 1 + 2 α_A K⁻¹ α_B with α_A = (f_A, 1 − f_A). So every test reads K at today's point. Masses of the fields come from the Hessian of V. The history u(t) also needs V, K and initial data, and the coupling of dark matter, which no premise gives.

K positive definite (no ghost) is a further premise. It fixes signs, not sizes.

## F02 · Premises that could cut the freedom

### A · Exact global scale symmetry

Point-dependent units are a redundancy. A physical scale symmetry is something more: fields φ^i with no intrinsic constant, M² = Σξ φ², a potential homogeneous of degree four, invariant under one constant rescaling.

1. Take three fields (σ, h, s): h gives v, s gives Λ, σ is a spare. Then U = σ⁴ u(h/σ, s/σ) and V = U/M⁴.
2. Rescaling all three leaves V unchanged. Rescaling h alone does not (check.py).
3. So the one flat direction is the **overall scale** ρ. It is not a ratio. V(χ1, χ2) is still an arbitrary function, and so is K. ρ adds K_ρρ and K_ρa. The redefinition ln ρ → ln ρ + g(χ) costs nothing in the coupling and removes one function, leaving **six**: K_ρρ, the curl of K_ρa/K_ρρ, three components of γ_ab = K_ab − K_ρa K_ρb/K_ρρ, and V. The conserved shift current lets ρ be eliminated: in a homogeneous history, once the charge has redshifted away, the ratios see γ_ab and V, again **four** (check.py). For fields that vary in space this holds at linear order only, because a nonzero curl does not let the current vanish everywhere.
4. Matter masses in ĝ depend on the ratios only. ρ appears only through derivatives.
5. Exact scale symmetry leaves the ratios rolling on V. They relax toward a minimum if V has one; u is then constant up to a density-dependent shift and the remaining oscillation, both small for a heavy field. A valley along u = const can also hold u, if K and the matter source do not push across it. ρ then decouples from matter (Ferreira, Hill, Ross 2016; Blas, Shaposhnikov, Zenhäusern 2011). That is ordinary physics. The symmetry does not supply the minimum.
6. With only two fields (M made from h and s alone) there is one ratio θ = h/s. Then v/M and Λ/M lie on a curve, and K(θ), V(θ) stay free. u still moves unless θ relaxes to a minimum.
7. With renormalisable terms only (constant ξ, canonical kinetic terms, quartic U) the functions become a few numbers. That is a further premise, and it treats Λ as a vacuum value s. In QCD Λ comes from running. If instead the regulator follows a field (Shaposhnikov–Zenhäusern, memory for this point), Λ is a fixed multiple of that field.
8. Remark, not worked out: a rolling ρ with field-dependent K_ρρ(χ) adds to the effective potential of the ratios a term P²/(2K_ρρ a⁶), which falls as a⁻⁶. It needs one initial number.

### B · Sequestering as STO uses it

STO G1–G3: matter couples to λ²g, λ is one constant for the whole history, every mass scales by λ, v/Λ does not depend on λ.

1. λ is not a local field. It fixes the value of the overall ratio m/M once per history. It does not make any ratio constant that was free to move.
2. v/Λ is untouched (STO G3 says so). No function of u is removed.
3. It removes the constant part of the vacuum energy from the source (C2). That is one number in V, not K and not the shape of V.
4. When u varies, one must still say which combination of v/M and Λ/M stays put. STO does not say. That is the same choice as in D.

So: functions of u left free are K(u), V(u), and the unstated common factor Λ(u)/M.

### C · No new dimensionful constant

1. Weak reading: V = M⁴ × (dimensionless function of the ratios). Every V above already has this form. **Nothing is removed.** Four functions.
2. Strong reading: no potential at all (V = 0, or a constant). Three functions K_ab. u is then massless and generically moves; with free K and a free dark-matter response the cosmic source along u can vanish. This reading is stronger than the principle.

### D · The link d ln Λ = (2/9) d ln v

Premise (R298): high-scale strong coupling, Yukawas and α fixed in Planck units; one loop.

1. χ2 = const + (2/9)χ1, so u = (7/9)χ1. One field. **v/Λ moves freely.**
2. Free: K(χ1) and V(χ1), two functions of one variable.
3. Couplings are fixed: α_A = a_A = 2/9 + (7/9) f_A.
4. It gives relations with no free amplitude for a massless linear field: (1 − γ)/|η(Ti,Pt)| ≈ 273 (R298/F04), and d ln α/d ln μ ≈ −2.6·10⁻³ (R310/F05). Both sides are consistent with zero today. These follow from "only v moves", not from STO.

### E · Least coupling

1. Read as "no direct coupling beyond the masses": this is P3, already used. It leaves K and V.
2. Read as Damour–Polyakov or Damour–Nordtvedt (matter coupling vanishes at a point the field is drawn to): the masses e^{χ2}F_A(e^u) have derivatives (f_A, 1 − f_A), which never both vanish. So the ratios themselves have no such point. One needs a **hidden** field φ with χ1(φ), χ2(φ) stationary at the same φ*. That is a new premise with two new functions.
3. Then u → u* + ½c(φ − φ*)², driven to a constant. The late value is ordinary physics. The remaining motion is quadratic (as in STO N12) and needs c and the initial displacement. No number is predicted.
4. Read as "K very large": the field freezes. Ordinary physics.

### F · Coupling to the trace only (STO L8, L15)

STO L8 obtains its Model B from a coupling (φ/M*)T. L15 records that in the Damour–Donoghue form a pure trace coupling is d_mi = d_g and leaves v/Λ unchanged at linear order, and leaves the reading to the author.

1. All masses move together. u is not sourced by matter at linear order, provided the coupled field does not mix kinetically with u.
2. K and V of u are not fixed. So u is not determined, only undriven. No free number is needed to keep it constant at a point of rest.
3. If instead u is not a field at all, this conflicts with the rule that v/Λ be a field.
4. It is **not a postulate**: O1 names T but states no field coupling.

### What in STO was checked for a restriction on K or V

The selection rule with F1–F3; O4, F2 and D4 (conditions on Standard Model couplings at the Planck scale); O5 and the H rows (the H10 potentials are examples); L4 (sourcing through gravity); N4 and N7–N12 (prices of chosen models). None was found to fix K or V. This is a reading of theory.md and bridges.md, not a proof.

## F03 · Known relatives

See [sources](sources.md) for what was opened.

| Theory | What it is here | Difference |
|---|---|---|
| Damour–Donoghue dilaton | the massless linear point of F01 (STO N1) | free d_g, d_m are the entries of K⁻¹α |
| Damour–Nordtvedt, Damour–Polyakov | E2: attractor toward zero coupling | needs a common extremum, which the principle does not give |
| Wetterich, variable gravity | one field χ with M and all particle masses ∝ χ | ratios constant; variation only as small deviations from proportionality, chosen by hand |
| Shaposhnikov–Zenhäusern, Blas et al.; Ferreira–Hill–Ross | A: exact scale symmetry, ratios set by the potential | dilaton decouples; no drift of ratios at the minimum |
| Brax and co-workers (screening) | a choice of K, V and coupling that hides the field locally | further functions; not opened beyond search results |

## F04 · Against the map

| Premise set | Free functions for the ratios | What v/Λ may do | Predicts a number? | Survives the limits? |
|---|---|---|---|---|
| Principle + P3 (F01), visible sector | 4 (K11, K12, K22, V), two variables; +1 per further mass ratio | anything | no | some choices do, by choosing K, V |
| Principle without P3 | 4 + every dimensionless coupling | anything | no | as above |
| A scale symmetry | 4 (6 with the spare field before ρ is eliminated) | rolls; relaxes to a minimum if V has one | no | near a minimum (ordinary physics) |
| A, two fields only | 2 (K, V of θ) plus curve | as above | no | as above |
| A + minimum of V, fields relaxed (added premise) | 0 for u(t) at late times | u ≈ const | u ≈ const (value not predicted) | yes for a heavy field; ordinary physics |
| B sequestering | K(u), V(u), common factor | anything | no | by choice |
| C weak | 4 | anything | no | by choice |
| C strong (V = 0) | 3 (K) | driven by matter | no (K free) | if K⁻¹ is small enough |
| D link | 2 (K, V) | anything along one line | ratios of null effects only | by choice |
| E minimal coupling | same as F01 | anything | no | by choice |
| E attractor (hidden φ) | χ1(φ), χ2(φ), V | tends to a constant | no | yes late; early value free |
| F trace coupling only (not a postulate) | K, V of u unfixed | not sourced by matter | no | yes if at rest |
| Added by hand: D + V = 0 + constant K | **1 number** (β); dark-matter coupling set equal by hand | slow logarithmic fall in the matter era | a relation, below | yes |

**The last row.** Premises: D; V = 0; K constant; dust era; field at rest before it; **all matter including dark matter couples with the same a**; a of the source equals a in the pair test (about 0.30).

φ'' + (3/2)φ' = −3β gives φ' = −2β per e-fold. With η(Ti,Pt) = 2β²Δa/a:

**Δu(past) = +(7/9) N |η|/Δa**, N = ln(1+z), Δa = 0.0022.

With |η| ≤ 7·10⁻¹⁵ and z = 1100: Δu ≤ 1.7·10⁻¹¹. The bound holds only for a_DM = a; another a_DM rescales it by a_DM/a_Earth, which η does not bound. a = 0.30 for the Earth is the R298 approximation. Far below the history limits on the map (about 10⁻² to 4·10⁻⁹). v was larger in the past; the size is unmeasurable by any route on the map. It is the textbook massless dilaton, not a law of STO. Radiation-era mass thresholds and dark energy are ignored; this is an order-of-size statement.

## F05 · Gate G3

**No.** The principle leaves four free functions of two variables in the visible sector, plus one for every further mass ratio (more if α and Yukawas may move). There is no measured non-zero change of v/Λ. So every limit on the map is met with no free number by ordinary physics, where u is a constant and not a field. No allowed law with a moving u is singled out by the principle or by any premise tested here. A one-number law does exist once D, V = 0 and constant K are added by hand (F04).

STO says the same of its own rule (theory.md, "What is not proved"): the demand "cannot be refuted by a null result, since a field may couple arbitrarily weakly".

**Exact missing premise.** A premise that fixes the field-space metric K_ab(χ) and the potential V(χ) of the ratios, that is, a dynamics for them. It must also say which high-scale quantity is fixed (the link) and how dark matter's mass and every further mass ratio respond. STO's rule asks that the ratios be fields. It says nothing about K, V or dark matter.

A candidate the author could accept or refuse: "no preferred value of any ratio" (V = 0, K constant). It is not implied: constant K is itself a choice of constants. Even accepted with D and equal dark-matter coupling, it gives a change too small to see; its most sensitive test found here is the equivalence-principle signal already searched for (the same β also gives the relations with γ and α in D).

**In plain words.** STO treats ratios of scales, such as the Higgs value compared with the strong-force scale, as quantities that should be fields. It fixes how matter would respond if their ratio v/Λ varied: clocks and free fall would show the same number. It does not fix how the ratio varies: not its stiffness, not whether it has a preferred value, and not how dark matter responds. So it predicts no non-zero change of v/Λ; that needs a law of motion as a new assumption. This conclusion is about v/Λ only. STO's optional global closure makes separate claims (closed space, a future recollapse, a transient dark energy), which this work does not test.

## Limits

- Two-derivative local actions only. Non-local, higher-derivative (including Gauss–Bonnet couplings), extra vectors or torsion are outside; each adds freedom.
- Two scalar carriers assumed. More fields add functions.
- No derivative couplings of χ to matter currents (P3); allowing them adds functions.
- "Premises that cut the freedom" were tested one at a time, plus one combination. This is not a proof that no premise exists.
- One-loop link. No quantum stability analysis of any V.
