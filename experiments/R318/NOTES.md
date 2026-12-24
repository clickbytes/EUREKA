# R318 · Which rule for states can STO accept?

[Plan](PLAN.md) · [check](check.py) · [sources](sources.md). STO read at 27f8d868. This is a translation of known physics, not a new result. Units ħ = c = k = 1. Signature (−+++). β^μ = u^μ/T is the thermal vector, z = m/T.

## F01 · Candidates

| key | route | what it says |
|---|---|---|
| EW | equal weight | all states in a narrow window of a conserved total have one weight (FR18) |
| TY | typical states | a small part of most pure states of the window looks like the EW average (R296 F01) |
| PA | no work | no cycle draws work from copies of the state (FR49) |
| ME | maximum entropy | maximise entropy at a given mean energy (FR18, F03) |
| IT | imaginary time | KMS: correlations are periodic in imaginary time with period β |

A sixth route is kinetic: collisions with molecular chaos force ln f to be a sum of conserved collision quantities. It is used in F02 only.

## F02 · The five changes

Changes: 1 coordinates, 2 units (2a constant, 2b point-dependent), 3 reference clock, 4 labels, 5 renormalisation scale ([bridges](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/bridges.md), section 1). K keeps. C keeps only with the condition named below. No route has a flat clash.

| route | 1 | 2a | 2b | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| EW | C frame | K | C stat | C clock | K | K, counting physical levels |
| TY | C frame | K | C stat | C clock | K | K |
| PA | C frame | K | C stat | C clock | K | K |
| ME | C frame | K, with a reference measure | C stat | C clock | K | C variables |
| IT | C frame | K | C stat | C clock | C flow | K |

### 2b: the condition "stat"

Take a free classical gas with f = F(−β_μp^μ) and F′ ≠ 0. The Liouville equation reads p^μp^ν∇_(μβ_ν) = 0 for every momentum on the mass shell.

- m ≠ 0: rescaled mass shells fill the open cone, so ∇_(μβ_ν) = 0. β is a Killing vector.
- m = 0: ∇_(μβ_ν) = λg_μν. β is a conformal Killing vector.

Now change units point by point: g → Ω²g, m → m/Ω, T → T/Ω, u^μ → u^μ/Ω. Then β^μ = u^μ/T does not change. m²g does not change either. So the massive condition in objective form is

**L_β(m_a² g) = 0 for every massive species a, and L_β g ∝ g if there is massless matter.**

With several species this gives β·∂ ln(m_a/m_b) = 0.

- Flat expanding space, β = b ∂_η: a conformal Killing vector, not Killing. Light can stay in equilibrium with T ∝ 1/a. A gas of fixed mass has no exact equilibrium comoving with the expansion (β = b ∂_η; negative control). In the cold limit it stays Maxwellian with T ∝ 1/a² to leading order in p²/m². Special a(η), such as de Sitter, have another, non-comoving timelike Killing vector. If every mass goes as 1/a, the comoving gas can be in equilibrium: that is a static space in other units (E1, E2).
- A drift of v/Λ along β forbids exact common equilibrium of species in contact whose masses respond differently to v/Λ (electron 1, proton 0.048). Species that exchange no energy need no common β. A variation across β does not by itself forbid it.
- Running couplings give radiation a trace (A3). Then the conformal case is no longer exact.
- Static case: z(x) = β₀ m(x) √(−g₀₀). This is Tolman's law read as a clock law: z at two places is as the Compton clock rates m√(−g₀₀). Compare E9b.
- With no such β there is no exact equilibrium. Slow changes give approximate equilibrium only.

This was derived for the free classical gas. For EW, TY, PA, ME and IT the same condition is needed to have a conserved generator. For ME, in a general frame, ∇_μ(T^μ_νβ^ν) = Σ_a T_a^μν [∇_(μβ_ν) + g_μν β·∂ ln m_a]. It vanishes for arbitrary states of each species only if L_β(m_a² g) = 0. This is a classical identity, and "arbitrary states" is assumed. For quantum fields the massless case also needs conformal coupling and no trace anomaly (a minimally coupled massless scalar is not covered). The quantum statement stays unproved.

### 1: the condition "frame"

A thermal state singles out a timelike β. f = F(−β·p) and the phase-space measure are scalars. A boost moves β and T = 1/|β| is unchanged. But the energy of the premise must be the energy in the rest frame. Example (check.py): weight e^(−E) is not passive for the moving-frame Hamiltonian γ(E − vP). Two massless modes with E = 1, p = 1 and E = 0.8, p = −0.8 at v = 1/2 have the lower moving energy on the lower weight. So a moving observer can draw work. The frame must come from the matter itself (walls, or zero mean momentum). That is a relation between records, so STO can accept it. Confinement is needed ([Cubero et al.](https://arxiv.org/abs/0705.3328)).

### 3: the condition "clock"

- Constant rescaling: β'H' = βH. Nothing changes.
- General change τ' = f(τ): the generator becomes H/f′. It is conserved and time-independent only if f′ is constant. So each route must name the clock whose energy it uses. The relativistic parameter Hamiltonian vanishes (bridge B4) and gives no temperature.
- EW has a small extra freedom: a narrow window of H is also a window of h(H), with h monotone. Energy additivity, needed for Boltzmann weights, does not survive a nonlinear h.
- IT in reverse ([Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019), thermal time): every faithful state is KMS for its own modular flow. Check: a state with two temperatures passes. So "the state is KMS for some time" selects nothing. It selects only when the time is one that other clocks read. With that clock named, T is the rate of thermal time against it ([Rovelli and Smerlak](https://arxiv.org/abs/1005.2985)).

### 4 and 5

- 4: no route uses the labels of events. A constant N! does not change probabilities at fixed N. An order of events alone gives no one-parameter flow, so IT cannot be stated on row 4 data (inference).
- 5: an exact change of μ leaves H, its levels and e^(−βH) unchanged. This is different from removing variables. After removing variables, a Gibbs weight is still a Gibbs weight, but of an effective H that depends on T. So ME with "mean energy" as the only constraint depends on the chosen variables. Cutting off modes far above T is an approximation (standard result, source not opened).

## F03 · Price

| route | put in by hand |
|---|---|
| EW | the equal weight; one sharp conserved total; additive energies; independent bath states; a smooth bath count (FR18) |
| TY | quantum theory; the unitary-invariant measure; the window. The measure is EQW again (R296 F01). Settling needs level conditions, and settled is not thermal (R296 F02, F03) |
| PA | CPS, NZT, ALU, ICP and additive energies; independent start for heat engines (FR19, FR49). T is not forced to be finite or reached |
| ME | that the state maximises entropy; the entropy axioms; the choice of constraints; a reference measure (FR18) |
| IT | the KMS condition with a named clock. The one known case where periodicity follows (Unruh, Hawking; Bisognano and Wichmann) starts from a chosen vacuum state (memory, sources not opened) |
| kinetic | molecular chaos (independence before each collision) |

The measure in TY is unitary-invariant and so passes every change without a unit. The conditions sit entirely in the window.

**The five changes do not select a state.** For any positive F with a finite norm, F(−β·p) on a free gas passes changes 1 to 5 and solves Liouville under the same condition as the Jüttner function. Invariance fixes the argument, not the function. Collisions narrow F to the exponential, but only with molecular chaos.

### The premise that does select: independence

**Claim.** Let F₁, F₂, F₁₂ be positive, F₁ and F₂ measurable (continuity is enough), with F₁₂(E₁+E₂) = F₁(E₁)F₂(E₂) for all E₁ in an interval I₁ and E₂ in an interval I₂, both of positive length. Then F_i(E) = C_i e^(−βE) on I_i, with one β.

**Proof.** Put g = ln F. For small h, g₁(E₁+h) − g₁(E₁) = g₁₂(E₁+E₂+h) − g₁₂(E₁+E₂) = g₂(E₂+h) − g₂(E₂). The left side does not depend on E₂ and the right side does not depend on E₁. So both equal one D(h). D is measurable and D(h+k) = D(h) + D(k) near zero, so D(h) = −βh (Cauchy; standard result, source not opened). Intervals are connected, so this holds on all of I₁ and I₂. ∎

**Discrete spectra.** The equation then holds only on pairs of levels. More is needed. Two ladders with the same spacing and nonzero weight on every level are enough: each step of g₁ equals each step of g₂. A probe whose weight is already e^(−βE) on an interval longer than the level spacings (for example one forced by the claim with a second continuous system) also works. Without shared gaps nothing follows: if all sums E₁+E₂ are different, any F₁, F₂ pass (see also FR18, levels 0, 1, √2).

**Price.** (i) The product state: independence. (ii) The joint state depends only on the total energy. (iii) Weak coupling and additive energy, so that the total is E₁+E₂. (iv) No other exchanged conserved charge; with one, the same argument gives a weight exponential in each additive charge (for example e^(−βE+αN)). (v) The two systems exchange energy. β > 0 needs in addition a normalisable state with energies unbounded above. With four-momentum in place of energy the result is e^(β·P), with one β^μ.

## F04 · A temperature read by clocks

**Tick ratio.** Take all particles present at one box time, one reading each (a census), in three space dimensions with no external potential. For a gas particle the ratio of its own ticks to the ticks of a box clock at rest with the gas is 1/γ. Sampling equal amounts of particles' proper time would weight by 1/γ and change both the shape of the distribution and r. P2 counts exactly Σ m τ_i. For the Jüttner state (R308 F01)

r(z) = ⟨1/γ⟩ = K₁(z)/K₂(z).

**Monotonic.** The γ weight is e^(−zγ) times a z-independent factor. So dr/dz = −Cov(1/γ, γ). One variable falls and the other rises with γ, and γ is not constant, so the covariance is negative (Chebyshev). Hence dr/dz > 0. With ⟨γ⟩ = r + 3/z one gets dr/dz = r(r + 3/z) − 1. r runs from 0 (z → 0, r ≈ z/2) to 1 (z → ∞, r ≈ 1 − 3/(2z)). So one reading r in (0,1) gives one z.

**What this presupposes.** The Jüttner state. A gas with one single speed gives the same r = r(5) and is not thermal (check.py). Mean ticks alone cannot tell.

**Clocks can test the premise.** Take all particles present at one box time, one reading each, and read each ratio over an interval short against its collision time. This gives the whole distribution of γ. Jüttner demands

ln[ P(γ) / (γ √(γ² − 1)) ] = const − z γ,

a straight line with slope −z. No mass and no unit enters. The factor γ√(γ²−1) is the phase-space volume, so the test is of the exponential together with that measure. This is an idealised reading, not a proposed experiment.

**Two species in contact.** One T gives z_A/z_B = m_A/m_B. The masses are Compton clock rates, so both sides are read by clocks: r⁻¹(r_A)/r⁻¹(r_B) = ν_A/ν_B. In the cold limit (1 − r_A)/(1 − r_B) = m_B/m_A, which is equipartition read by clocks. This tests the common temperature (zeroth law). It is a test of known physics, not a new prediction.

**Meaning of z.** z = m|β|. It is the Compton phase, in radians, over one thermal period. It is unchanged by changes 2a, 2b, 4 and 5 (masses taken as physical). Change 3: r is a ratio of two clocks, so the parameter drops out. Change 1: the box clock fixes the frame.

**Answer.** Yes, conditionally. kT/(mc²) = 1/z can be defined by clocks alone, as r⁻¹ of a clock ratio. The definition is a thermometer only for a state already known or tested to be Jüttner. kT alone, with its dimension, is not defined. Light has no ticks (P3), so radiation temperature needs a massive detector. STO supplies the reading (P2, T1), not the state. Relativistic statistical thermometry is known (Cubero et al.).

## F05 · Gate G2

**No.** No route follows from the five changes, so each rule is put in by hand.

- Obstruction: the arbitrary F of F03. The changes are redundancies of description, and every function of the invariants respects them.
- The missing premise can be named: composition of independent systems (product state, joint state a function of the additive total). With it the exponential follows (F03). STO does not state it, and it is not one of the five changes; adopting it is an import. P2 adds ticks over particles; it does not make states independent. Change 4 gives at most exchangeability, and mixtures of product states leave F free. No independence postulate was found by a text search of the STO README and docs (by the reviewer; not a full reading). Complete passivity (copies) and molecular chaos are forms of the same premise.
- What STO can accept, as an import: any of the routes, with (i) a named clock, (ii) a rest frame given by the matter, (iii) a β with L_β(m²g) = 0, or a conformal Killing β for massless matter.
- What this is not: a proof that no other STO premise could select a state. Only the routes listed were tested. The work graph then points to "heat is imported".
- Kept from the box: the clock reading z of F04, under its premise, and the equilibrium condition in unit-free form. Both are restatements of known results.

**Weakest step.** The condition L_β(m²g) = 0 is derived for the free classical gas. Its use for the quantum routes rests on the need for a conserved generator and was not proved.

## Proposal to the author of STO

Accept independence as an added premise: two systems that exchange energy through a negligibly weak coupling have a product state, their energies add, and their joint stationary state depends only on that total (no other exchanged charge). It is an import, not a consequence of the five changes. Consequence: the weight is exponential in the energy, with one β. With a named clock, a rest frame, the condition on β of F05 and, in addition, a free classical massive gas with the phase-space measure (Jüttner), kT/(mc²) can be read from clocks (F04). Entropy was not treated in this run. It gives no new testable number.

## Corrections

2026-12-24, after [review](review.md). Fix 1: "a gas of fixed mass cannot" was too strong; now limited to comoving equilibrium. Fix 2: the drift statement now needs species in contact with different mass responses. Fix 3: the energy-current identity was given for one mass law only; now per species, classical. Fix 4: the independence premise is named and proved (F03, F05). Fix 5: the census condition is stated in F04. Fix 6: a comment in check.py overstated what was tested; the shape test and the two-species inversion are round trips and are not independent evidence.

## Limits and failed attempts

- First attempt at F02: test "temperature" under a change of clock by rescaling T alone. This misses that nonlinear changes make H time-dependent; replaced by the clock condition.
- A draft verdict "passivity clashes with change 1" was dropped: it holds only if the premise is demanded in every frame.
- Not treated: gravity of the gas itself, rotation, quantum statistics in F04 (the distribution and r change), chemical potentials (β·p gains a constant; the arguments for F are unchanged).
