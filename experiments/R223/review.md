# R223 independent review

2026-12-24. The targets were derived from [PLAN](PLAN.md) before the author notes were opened. Checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## Result of the independent derivation

- F01. Agrees. For D≥2 the stabilizer of a timelike or null k fixes only the line of k. In 1+1 the stabilizer is trivial and a second direction survives.
- F02. Agrees. With h = λW + E0 the condition is (Dq)ᵀ∇W = 0. For radial W it gives q = ∇s with s homogeneous of degree one, also anisotropic s.
- F03. The rank conditions agree: N−1 for one configuration and species−1 for all. A connected graph is sufficient and not necessary.
- F04. E = Jω and P = Jk hold for each real-frequency plane-wave mode. The |φ|⁴ defect is −agV|A|⁴.
- F05. Universality needs unit counting and nondegeneracy. The number is free.

## Findings

### ERROR

**E1. Premise (E) is already inside premise (B).** F03 (B) says energy and momentum are conserved "with the same integers", Σ n_i p_i = 0. The (1,2,1) model has p1 + p2 − p3 ≠ 0 for n = (1,1,−1). It violates (B) as written. So it does not satisfy all other premises. The one-vertex proof uses only (A), (B), (C) and never (E). Repair: state (B) as Σ m_i p_i = 0 with transition integers m_i, and (E) as m = n. Then the countermodel satisfies (A), (B), (C), (D), rank and connectedness, and (E) is independent: the rank condition gives m_i λ_i ∝ n_i with m free. The F05 sentence on Manley–Rowe also needs a stated premise: quantum transfers ΔJ_i = m_i λ_i obey the classical relation.

**E2. The countermodel for premise (D) fails.** "λ_i = J_i" does not satisfy (B) with (C) and (E): J1 k1 + J2 k2 − J3 k3 ≠ 0 for unequal J. Classical waves have no units and conserve ΔJ, not J. Moreover, one nondegenerate configuration already forces the factors of its participants equal without (D). (D) is needed only to link configurations. A valid countermodel: the factor depends on a state label, common to all participants of one event, for example λ = ħ in one regime and 2ħ in another. It satisfies (A), (B), (C), (E) at every vertex, with rank and connectedness.

**E3. "Phase is a scalar: NEEDED" has no countermodel.** The cited K = 0 case drops K > 0 and keeps the scalar phase. It shows that no map exists, not that the premise is needed. The F01 countermodel table has no row for this premise. Mark it as a defining premise or UNRESOLVED.

**E4. The first answer on the case page is too strong.**
- "Coupled species must then share the step (given unit counting at the vertex)" is false. The threshold model has coupling and unit counting and unequal factors. Add "through a nondegenerate, connected set of vertices". The table row "REDUNDANT for coupled species, given steps, a vertex and unit counting" has the same omission.
- "Any linear wave with a translation-invariant action obeys it" is false for superpositions, which have no single ω or k (they obey E = Σ ω_n J_n). It is false for a secular zero mode (q = vt: ω = 0, E > 0). Say "each real-frequency plane-wave mode".

### GAP

**G1. Threshold countermodel and composed processes.** The premises are imposed only on the three-wave vertex. The same coupling also permits 1+2 → 1+2 through two vertices, with nonzero momentum transfer. If (A) and (B) apply to that event, λ1 = λ2, and then λ3 = λ1 from the threshold relation. The independent script gives an exact 1+1 example. State that (A) and (B) are assumed only for the elementary three-wave events. Otherwise the model does not show that the noncollinear premise is needed. A version with no composed process needs its own argument. The two-sector and the massless collinear examples should be checked the same way.

**G2. F04 general action.** The note proves one plane wave for a general quadratic action. The sum E = Σ ω_n J_n is checked only for complex Klein–Gordon. A proof for the general case: the symplectic product of two solutions is conserved; for two modes it carries e^{i(ω−ω')t} (or ω+ω'), so it vanishes unless the frequencies and wavevectors match. Excluded cases should be listed: complex ω, Jordan blocks (secular zero modes). Negative-energy modes are allowed and have J < 0 for ω > 0; "J any value" covers this but the note should say it.

**G3. Missing premises in the case table.** (i) E and p form a covector (FR01). (ii) The wave equation comes from an action and E, P are its Noether charges. F04 needs both; a damped linear wave is excluded only by (ii).

**G4. Recoil experiments.** F05 lists "momentum conservation" as an assumption and also varies λ_X alone. With phase matching, momentum conservation and p = λk, F03 forces λ_X = λ_photon. So the two assumptions cannot be used together. Recoil kinematics with phase matching alone measures k_photon/Δv = μ_X = m_X/λ_X. Say that momentum conservation is not assumed in the reading, or that the Rb–Cs figures test nothing about λ inside a consistent stated model. The closing sentence of "Separating experiment" also omits the rank and connectedness premises.

### WORDING

- W1. "At K = 0 a massive body has no scalar-phase map" needs D≥2. In D = 1, p = mω/k is equivariant.
- W2. F01, D = 1 null: there are four orbits (two directions, two signs of ω), not two. The past null cone for D≥2 is a second orbit with its own λ.
- W3. F01, D = 1 timelike: parity removes κ only if the labels are parity even.
- W4. "Velocity matching REDUNDANT once covariance holds" needs D≥2 or parity. In 1+1 the κ term gives p/E ≠ k/ω.
- W5. F03 graph version allows only one slot per species in an edge. It does not cover elastic scattering or a+a → b. The rank M statement does. Using net species wavevectors in the edge would cover both.
- W6. The case table tags equivariance "imported"; F01 tags the equivariant map "new".
- W7. "Connected" is necessary in the plain sense (species split into blocks give extra solutions). Only per-edge nondegeneracy is not necessary. Say this.

## Points attacked with no defect found

Stabilizer reduction and both boxed results of F01. The null-rotation calculation. K = 0 massless maps. F02 proof, radial solution, nonlinear example, relativistic and nonrelativistic particle cases. Rank N−1 and rank M = species−1. The massless collinear pair that refutes necessity. The phase-matching and momentum-conservation countermodels. The virial proof ⟨L⟩ = 0. The |φ|⁴ energy, momentum and dE = ω dJ. The Manley–Rowe signs as used (the source was not opened by the author or by me). The rescaling argument. The α arithmetic. The STO line references E3, F3, P1, O1 exist at the pinned revision; their use was checked by one-line reading only.

## Verdict per row of the case table

| Premise | Author verdict | Review |
|---|---|---|
| phase is a scalar | NEEDED | not shown (E3) |
| boost and rotation equivariance | NEEDED | confirmed |
| K > 0 | NEEDED | confirmed (K = 0 massless, D≥2) |
| D≥2 | NEEDED | confirmed; parity caveat stated correctly |
| velocity matching | REDUNDANT | confirmed for D≥2 or with parity (W4) |
| phase matching | NEEDED | confirmed |
| momentum conservation | NEEDED | confirmed |
| noncollinear vertex | NEEDED | conditional on elementary events only (G1) |
| species connected | NEEDED | confirmed, subject to the same event list |
| one unit per slot | NEEDED | countermodel fails as premises are written (E1); holds after repair |
| λ depends on species only | NEEDED | cited countermodel fails (E2); holds with the state-label model |
| linear wave equation | NEEDED for E = Jω | confirmed |
| relativity, for E = Jω | REDUNDANT | confirmed |
| action in steps | NEEDED | confirmed |
| separate "one ħ for all" | REDUNDANT | confirmed with nondegeneracy and connectedness added (E4) |
| premise fixing ħ | none | confirmed within the list |

Overall: F01 and F02 pass. F03 and F04 main theorems pass. F03 premise list, two countermodels and the case page headline need correction before evidence is issued.
