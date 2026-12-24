# R322 · Heat in STO if independence is accepted

[Plan](PLAN.md) · [check](check.py) · cards [D4](../../translation/D4.json) (not edited). Units k = ħ = c = 1 unless written. This is textbook statistical physics ("standard result, source not opened", except the reconstruction notes named). **No new testable number arises.** No STO premise below yields heat. Every premise is an import.

**Read this first. For coupled continuous systems the independence premise IND is equivalent to the Boltzmann weight.** IND gives exponential weights with one β, and such weights are a product that depends only on E₁+E₂. So D4-02 is not derived from a weaker ground. IND is the weight restated as a rule for composing systems.

## Premises

| key | premise |
|---|---|
| IND | [R318](../R318/NOTES.md): two systems that exchange energy through a negligibly weak coupling have a product state, their energies add, their joint stationary state depends only on that total (no other exchanged charge) |
| STA | which states there are and how they are counted |
| PRB | discrete spectra only: equal ladders, or a probe already exponential (R318 F03) |
| NOR | normalisable state, energies unbounded above, so β > 0 |
| TMP | the name kT = 1/β |
| REST | matter gives the rest frame; a named clock; stationary conditions (R318 F02) |
| PSM | free classical particles, count d³x d³p, velocity v = ∂E/∂p, confining walls, fixed N |
| LAD | a field mode of frequency ω has one state at each energy nħω, n = 0, 1, 2, …; no offset counted |
| MOD | mode count: ω² dω/(π²c³) per volume, two polarisations, large empty cavity |
| NQN | no conserved photon number |
| UNI | unitary (measure-preserving) motion of engine plus baths |
| IST | engine and two baths start uncorrelated; baths not in contact |
| CYC | engine returns to its state; additive energy at start and end; β_c > 0 |
| SLW | slow reversible changes |
| CEL | cells of size h³ and division by N! (from quantum states and Bose or Fermi symmetry, dilute limit) |

**What IND already contains.** "The joint state depends only on the total energy" gives equal weight to all joint states of one total. So IND does not remove equal weight (FR18). It replaces FR18's large bath by an exact product state. It needs STA before it says anything.

## F01 · Populations (D4-02) and gas law (D4-01)

**D4-02.** Premises: IND, STA, PRB, NOR, TMP, REST.

1. IND gives F₁₂(E₁+E₂) = F₁(E₁)F₂(E₂) for the weight per state.
2. With PRB, F(E) = C e^(−βE) (R318 F03).
3. A level i has g_i states (STA), so P_i = g_i e^(−βE_i)/Z.
4. P_i g_j/(P_j g_i) = e^(−(E_i−E_j)/kT).

IND carries the result: without it any positive F(E) passes (R318), and with it the exponential follows in one step. The converse is immediate, so IND is the Boltzmann weight restated as a rule for composing systems, not a weaker ground for it. Its gain is that it names no temperature and no exponential, and serves more than one card. The levels and g_i come from matter theory. The card's response is unchanged: the law does not move.

**D4-01.** Premises: IND, PSM, NOR, TMP, REST; dilute, no interaction.

1. Particles that exchange energy have a continuum, so IND gives f ∝ e^(−βE(p)) per d³x d³p. No PRB is needed.
2. ∫∂_{p_i}(p_i e^(−βE)) d³p = 0, so ⟨p·v⟩ = 3kT, for E = p²/2m or √(p²+m²).
3. Wall momentum flux (mechanics): p = n⟨p·v⟩/3.
4. p = nkT.

IND does **real work** for the exponential. The count d³p does equal work: a count |p|^a d³p gives ⟨p·v⟩ = (3+a)kT and no gas law (check). No h and no mass value enter. The tick rate K₁/K₂ of R308 follows from the same state.

## F02 · Radiation (D4-03)

Premises: IND, PRB, LAD, MOD, NQN, NOR, TMP, REST. The walls or matter must exchange energy with the modes.

1. Weight of state n of a mode: e^(−βnħω). Z = 1/(1−e^(−x)), x = ħω/kT.
2. Mean mode energy E = ħω/(e^x−1).
3. u = ∫E ω² dω/(π²c³) = (kT)⁴/(π²ħ³c³) ∫x³/(e^x−1) dx.
4. The integral is 6ζ(4) = π⁴/15. So u = (π²/15)(kT)⁴/(ħc)³.

**The fourth power** does not need IND. FR20 gets T^(D+1) from pressure u/D, u depending on T only (universality, which has its own premises) and the second law (an entropy V s(T), a thermodynamic T), if u is finite. These are other imports, not fewer. Here it follows from step 3: one ħ, no mass scale, three dimensions. IND with a classical count of mode states gives kT per mode and an infinite total.

**The constant** needs LAD, MOD, NQN. Controls: at most one quantum per mode gives 7/8 of it; one polarisation gives 1/2 (from the mode count; not tested in check.py).

IND does a **small part**: only the factor e^(−βE) over a ladder that is put in.

## F03 · Carnot (D4-04)

The exponential weight alone does not give the bound. Missing: UNI, IST, CYC.

Premises: UNI, IST, CYC, STA, and each bath canonical at the start (IND with NOR, or passivity, FR49); TMP and REST to name the temperatures. FR19 calls IST "IND"; it is not the IND of this run.

1. ρ = ρ_S ⊗ ρ_h ⊗ ρ_c. UNI keeps the total entropy.
2. So β_hQ_h + β_cQ_c = ΔS_S − I − Σ D(ρ_i′‖ρ_i) (baths i), with Q_i the energy lost by bath i and I the final total correlation. I, D ≥ 0 (FR19).
3. CYC: ΔS_S = 0, so the right side is ≤ 0. With W = Q_h + Q_c: for Q_h > 0, W/Q_h ≤ 1 − T_c/T_h.

**IST is not IND.** IND speaks about systems that exchange energy, and then they have one β. Two baths at different temperatures do not exchange energy. That they, and the engine, start uncorrelated is one more premise.

Control (check): two qubits, equal gaps, thermal marginals (excited 1/3 and 1/4), correlated start, unitary. The hotter qubit gains energy with no work. Known (FR19; Micadei et al. as quoted there).

IND does a **small part**: it only supplies the bath states.

## F04 · Entropy (D4-05)

**Definition.** S/k = −Σ P ln P over the states counted by STA. For independent systems it adds; here IND (product state) is used. For a canonical state dS = (dU − Σ P dE)/T = δQ/T (check). So it agrees with the heat definition for SLW. That definition fixes S only up to a constant.

Premises for the formula: IND, PSM, CEL (which includes STA), NOR, TMP, REST; monatomic, no internal degeneracy, nλ³ ≪ 1, nonrelativistic, large N. SLW is needed only for the link to δQ, not for the value.

1. One particle: Z₁ = ∫d³x d³p e^(−βp²/2m)/h³ = V/λ³, λ = h/√(2πmkT).
2. N identical particles: Z = Z₁^N/N!.
3. S/k = ln Z + U/kT, U = (3/2)NkT, ln N! ≈ N ln N − N.
4. S/(Nk) = ln[1/(nλ³)] + 5/2.

Without N! the entropy is not extensive (check: doubling gives an extra 2N ln 2).

IND does a **small part**: the weight and additivity. The constant is the count (h, N!).

## F05 · Price

| card | premises used | share of IND | imported or proposed | consequence that could be tested |
|---|---|---|---|---|
| D4-02 weight | IND, STA, PRB, NOR, TMP, REST | carries the result (equivalent to it, coupled continuous systems) | IND proposed; levels and counts imported | textbook population ratios; nothing new |
| D4-01 gas law | IND, PSM, NOR, TMP, REST | real work, equal to the d³p count | IND proposed; PSM imported | p = nkT and K₁/K₂ ticks (R308, R318 F04); nothing new |
| D4-03 radiation | IND, PRB, LAD, MOD, NQN, NOR, TMP, REST | small in the constant; not needed for T⁴ | partial, conditional: only u ∝ T⁴ proposed, with imported second law and universal finite u(T); constant not proposed | u ∝ T⁴, known; nothing new |
| D4-04 Carnot | UNI, IST, CYC, STA, bath states, TMP, REST | small | not proposed; all but IND imported | known bound; nothing new |
| D4-05 entropy | IND, PSM, CEL, STA, NOR, TMP, REST (SLW for δQ/T) | small | not proposed; count imported | known entropy; nothing new |

No card's status or response vector follows differently: the laws still do not move. Status SILENT stands for STO as written.

## Proposal to the author of STO

**D4-02.** Add IND as a premise, marked as imported; it is equivalent to the weight it yields. Then you may state: for systems with given states, normalisable, in the rest frame of the matter and with a named clock, P_i/P_j = (g_i/g_j) e^(−(E_i−E_j)/kT), kT defined as 1/β. Discrete levels also need a partner already exponential over more than the level spacing (or, for equal ladders, a second ladder). STO gives neither the levels nor their count.

**D4-01.** Conditional extension: with IND and, as a second imported premise, free classical non-interacting particles in a container, counted by d³x d³p, p = nkT in the gas's rest frame. STO's own part stays T1 and P2: what the trace of this gas counts.

**D4-03.** Partial, conditional. STO gives p = u/3 and no ticks. With the imported second law and a universal u(T), finite, u ∝ T⁴. The constant is not proposed: it needs the field's energy ladder, mode count and no photon number, which is quantum theory that STO does not have.

**D4-04.** Not proposed. The bound follows from imported premises only (unitary motion, independent start, cycle, canonical baths). It is a ratio of energies and no STO statement enters. Cite it as outside physics.

**D4-05.** Not proposed. The formula follows if the count of states (h³, N!) is also imported. IND does not supply it and no STO statement enters.

## Weakest step

That D4-02 counts as derived. Its premise is equivalent to its conclusion for coupled systems, and nothing shows that a system reaches a state satisfying it (FR49). The honest statement is that independence is a choice of composition rule that names the weight once, for use in D4-01 and D4-02. Also: p = n⟨p·v⟩/3 and the mode count are used as standard results, not derived here.

## Limits and failed attempts

- First try of the correlated control used an imaginary coherence with a real rotation. The cross term vanished and the assert failed. Replaced by a real coherence.
- Not treated: interactions, internal degrees of freedom, Fermi and Bose gases, chemical potentials, gravity, finite cavities.
- UNI, the relative-entropy identity and ζ(4) are standard results, sources not opened. The check verifies the identity only for a two-qubit swap engine.

## Corrections

2026-12-24, after [review](review.md).

1. The equivalence of IND and the Boltzmann weight is now stated at the top and in F01. The earlier "real work" wording overstated what was derived. "Smooth state count" became "exact product state".
2. The FR20 route to T^(D+1) was misquoted (it is not adiabatic invariance). Corrected in F02.
3. F03: added Q_h > 0 and the premises STA, NOR, TMP, REST.
4. F04 and price table: added REST and STA.
5. Proposals D4-02 and D4-01 replaced by the review's texts.
6. The three refusals applied a stricter rule than the two proposals. D4-03 is now partial and conditional; D4-04 and D4-05 are "not proposed".

Also: the factor 1/2 for one polarisation is not tested in check.py; the text now says so.
