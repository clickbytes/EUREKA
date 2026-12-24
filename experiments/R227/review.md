# R227 · Independent review

2026-12-24. Reviewer pass on [PLAN](PLAN.md), F01–F05, [RUN-001](RUN-001.md) and [FR08](../../reconstruction/FR08.md). The five targets were derived from the plan before the author's notes were opened. The review brief named the linearity lemma and the other points to attack, so the derivation was not blind to them. Checks: [review_independent.py](review_independent.py) (passes). The author's `check.py` also passes.

**Outcome.** F01 and F03 hold. F02 holds. One verdict is wrong as stated: "flux vector is the force (linearity) is REDUNDANT". It has a countermodel. It can be repaired by naming one premise. One published bound was missed.

## ERROR

**E1. `J=g` is not redundant under the listed premises** (FR08 table row 5, F05 row P5, F04 section C, RUN-001 line F04).

Take `ℓ>0` and

$$\varphi=-\frac{GM}{r}\left(1-e^{-r/\ell}\right),\qquad g=-\nabla\varphi,\qquad J=g-\ell^2\nabla(\nabla\cdot g).$$

This is the static fourth-order (Bopp–Podolsky type) law `(1−ℓ²∇²)∇²φ=4πGρ`.

- `J=−GM n/r²` exactly. So `∇·J=0` in vacuum, `J` is local, and its flux `4πGM` is additive.
- `D=3`, flat, isotropic.
- The force is `Gm_Xm_Y[1−(1+r/ℓ)e^{−r/ℓ}]/r²`. It is attractive, equal and opposite, a product of masses, and universal for every pair. The theory is linear, so composites are covered.
- The force is not inverse square, and `g` itself is not conserved.

So P1–P4, P6–P8, additive inertia and a local flux source all hold, and the target fails. Only `J=g` fails. The model is even linear. "Linearity" and "`J=g`" are different premises.

The massive mode of this model has negative energy. Positive energy is not on the premise list. A positive-energy variant exists: `φ=−GM(1+αe^{−r/ℓ})/r` with `α>0` (massless plus massive scalar) has the same conserved `J`. Its source then contains a `∇²δ` contact term with zero total charge. Both are checked in the script (general `α`).

**What F04 C does prove.** Assume in addition

- **P5a.** `J=j(|g|) n_g`, with one continuous increasing `j`, `j(0)=0`, that depends on nothing else: not on position, the source, derivatives of `g` or the potential.

Then, with `h_M=G f(r) M` from P6 and P7 on an isolated pair, `∮J=qM`, isotropy, and a continuum of masses `M`: `j` is linear and `f∝r^{1−D}`. The proof is correct. It does not show that `J=g` follows from P1–P4 and the pair premises. It shows that a **universal algebraic** flux law must be linear.

Suggested rows: "flux law is a universal algebraic function of `g` (P5a): NEEDED (countermodel above)". "Linearity of that function: REDUNDANT given P5a, P6, P7, additive mass and source". The sentence in F04 C "`J=g` and superposition of co-located sources are the same premise" needs the same qualifier; without P5a it is false.

**E2. The compactification bound is published and tighter** (F05 "Tests", sources.md). Lee et al. 2002.11761, last paragraph before the acknowledgements: "the largest extra dimension must have a toroidal radius less than 30 µm". The reviewer read this in the PDF text. F05 derives `R<38.6 µm` and says it is not a published bound. Cite `R<30 µm` (95%) instead. The author's number is weaker, not wrong as an inequality.

## GAP

**G1. "A range `≥38.6 µm` with strength `≥1` is excluded"** (F05). The abstract's number is the point where the limit curve crosses `|α|=1`. One short-range experiment does not exclude arbitrarily long ranges. The statement needs the combined curves of the paper's Fig. 5 and other experiments, or an upper end.

**G2. Central forces are missing from the F05 list.** F02 uses M1 (force along the joining line). The matrix has isotropy but not centrality. The isotropy countermodel (quadrupole) also breaks centrality. It satisfies everything on the F05 list, including `ΔV=0` and `r²>6|b|` for radial attraction, so the NEEDED verdict stands within that list. State that isotropy plus spinless bodies is what gives M1.

**G3. F03 necessity, one step.** "`k`, `β` do not depend on the radius" needs `U` non-constant on the overlap `r>max(a,a′)`. It holds: solutions of `ΔU=kU+β` are analytic, so a non-constant one is not constant on any tail. Add the sentence.

**G4. Checks.** The sign block in F04.py asserts the sign of `±I` with `I>0`. It cannot fail for the physics. The note says so. F02.py's main assertion is an identity by construction. Neither is evidence beyond the written proof. F04.py does not check section C's step from the flux law to `f∝r^{−2}`.

## WORDING

- **W1.** FR08 §2 and F05: "shells act strictly as points leaves `1/r` and `r²`" lists potentials. The next sentence, Bertrand, lists forces `1/r²` and `r`. Say "potentials `1/r`, `r²` and their sums (forces `1/r²`, `r`)".
- **W2.** `|δ|≲3×10⁻¹¹` should read `3.2×10⁻¹¹`. The label "read by us" is correct.
- **W3.** FR08 §4: `√(Ga₀M)/r` is an acceleration. The force is `m` times it.
- **W4.** FR08 §4, `D=4`: add that there `g∝M^{2/3}`, so comparable masses do not fall alike with equal and opposite forces. Only test-body data leave the dimension open.
- **W5.** F01 point 3: "without G4, G3 says nothing" holds for an unrestricted `J`. A universal `J=j(|g|)n` with monotone `j` still forces `|g|` to decrease monotonically.
- **W6.** F02 "co-located sources superpose exactly": the composite is treated as a point body in the zero-size limit. Say so.
- **W7.** F02 and F05: superposition of **separated** sources does not follow. The potential `m₁m₂m₃W`, with `W=r₁₂²r₁₃²r₂₃² e^{−Σr²}`, keeps momentum and free fall of each body, vanishes in force when two coincide, and is not a sum of pairs. F02 already says superposition is separate. Do not read the row "`J=g` (linearity, superposition)" as covering it. To get it from a flux law one also needs the law for any density, `∇×g=0` and a boundary condition.
- **W8.** The lemma uses additive mass only to get `q` constant. A real composite has binding mass, so "additive inertia and source" is an approximation there. F02 says this; FR08 should too.

## Attack points

| point | result |
|---|---|
| (a) lemma | E1. No problem from external field effect or two-body use of the flux law: the flux law is used only for one isolated source, the pair law only for an isolated pair. Three-body forces: W7. Binding: W8. Composites are not actually needed for the linearity step; a continuum of masses is. |
| (b) Milgrom | Opened arXiv:1311.2579. Eq. 23 reads `F=(2/3)(A₀^{1/2}/ℓ)[(m₁+m₂)^{3/2}−m₁^{3/2}−m₂^{3/2}]`, `A₀=Ga₀`. It matches the note. Domain: isolated point masses, deep limit. |
| (c) shells | Correct for `V∈C²(0,∞)`, `D≥2`, all radii. Constants, `λ` factors, the oscillatory zero at `qa=π` and the interior statement check. The interior proof needs no assumption at the origin. G3 only. |
| (d) flux identity | Correct, with W5. |
| (e) `D=4` | Correct: `g^{3/2}∝r^{−3}` gives `g∝r^{−2}`. W4. |
| (f) conversions | Lunar: the review's eq. 38 uses `ω` as the orbital frequency, so `δω/ω=δ/2`. Correct, W2. Range: E2, G1. |
| (g) signs | Spin 0: like charges attract. Spin 1: like charges repel. Both follow from the stated static `H`. Unlike charges reverse. Spin 2 is correctly marked imported. |

## Verdicts on the FR08 table

| premise | author | reviewer |
|---|---|---|
| three spatial dimensions | NEEDED | agree (`D=4` satisfies the rest) |
| flat space | NEEDED | agree (`H³`) |
| isotropy | NEEDED | agree, G2 |
| flux conserved in vacuum | NEEDED | agree (Yukawa) |
| flux vector is the force (linearity) | REDUNDANT for full law / NEEDED for test bodies | **disagree**: `J=g` is NEEDED (E1). Only linearity of a universal algebraic `j` is redundant. Test-body part agrees. |
| free fall for every pair | NEEDED | agree (`mm+qq`) |
| equal and opposite | NEEDED for product | agree (`λ_Y`) |
| attraction | NEEDED | agree (`G<0`) |
| source charge is mass | REDUNDANT | agree (F02 proof) |
| superposition, for product form | REDUNDANT | agree (F02 proof) |
| static sources | UNRESOLVED outside | agree |

**STO section.** `related/` theory text does state that three dimensions are not derived and that L8's amplitude is free. No further check of L8 was made.

**Not checked.** McGaugh and Hees numbers, the Bertrand summary page, and the Schwarzschild statement beyond the author's script.
