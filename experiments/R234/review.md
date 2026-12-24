# R234 / FR14 review

2026-12-24. Reviewer worker. Targets were derived from [PLAN](PLAN.md) before the notes were read. Exact checks: [review_independent.py](review_independent.py) (`.venv/bin/python experiments/R234/review_independent.py`, PASS). The author's `check.py` also passes.

**Summary.** The main identities hold: Stone, the Galilean dispersion, the square root, the covariant |F|^2 term, the signalling number. One countermodel is wrong (rotations). One verdict rests on a model that breaks other premises (finite speed). One UNRESOLVED premise can be decided (translations). The positive F04 result uses the forbidden commutator and should not count.

## Findings

### ERROR

E1. **F02, ISO countermodel.** The anisotropic model does not satisfy RAY. RAY includes the composition of rotations with boosts. Here R B_v R^-1 has phase (Mv)·R^-1 x and B_{Rv} has phase (MRv)·x. They differ by an x-dependent phase unless RM = MR. So "RAY, TRA, DEN hold" is false. The verdict NEEDED survives with another model: g = |k|^2/2mu + b·k with b != 0. The boost phase is mu v·x - t(mu v^2/2 + mu b·v). At t = 0 the rotation, translation and boost operators obey the Galilei law. Only rotation invariance of the evolution fails. Alternatively: with RAY, ISO is needed only to remove b.

E2. **F02 / case page, "two or more" real components.** The proof treats n = 2 only. For n = 3 no real J with J^2 = -1 exists (det). "With two or more, the boost phase supplies J" and "the state needs an even number of real functions" are not proved. Write "exactly two". n >= 3 is UNRESOLVED.

E3. **F03, FIN verdict (and the PHA premise at K = 0).** PHA says the plane-wave phase is a scalar. At K = 0 that means omega' = omega - v·k with k' = k (up to the sign of v). No function g(k) satisfies g(k) - v·k = g(k). So the countermodel g = |k|^2/2mu breaks PHA: its boost phase is not scalar. In fact FIN is REDUNDANT here. The covector law on the graph gives K g grad g = k. K = 0 gives k = 0. K < 0 gives g^2 = C - |k|^2/|K|, which is not positive for all k != 0. So PHA with POS already forces K > 0.

E4. **F03, invariant norm** (ERROR if a(k) is the Fourier coefficient of psi, else GAP: a(k) is not defined). For a scalar field psi with Fourier coefficient a, the invariant norm is the integral of 2 omega |a|^2, not of |a|^2/(2 omega). Then phi = F^-1[sqrt(2 omega) a]. The formulas are right only if a is the covariant amplitude 2 omega (F psi). Define a. Related: PHA says the boosts are unitary, but a scalar psi is not unitary for the integral of |psi|^2. Say in which norm they are unitary.

### GAP

G1. **F04, forbidden input.** KIN is [x, mv] = i lambda for the kinetic momentum. PLAN forbids [x,p] = i hbar as an input. It is also not merely "close to" the result: the minimal form implies KIN, and KIN implies the minimal form. They are equivalent on one component. So "KIN NEEDED", "GAU REDUNDANT given KIN" and "GCO REDUNDANT given KIN" carry no independent content about potentials. Recommended outcome: COUNTEREXAMPLE (gauge and boosts do not fix the form, proved), and the minimal form UNRESOLVED from admissible premises. State the KIN theorem as an equivalence, not as a derivation. The case page and RUN-001 should say "equivalent to the commutator", not "close to assuming" or "carries most of the result". A symmetry reading (the free boost operator e^{i mu v·X} still shifts the velocity when forces act) is the same equation and does not escape this.

G2. **F04, "for any real beta".** The operator is symmetric for any real beta. A dynamics needs self-adjointness (F01). For mu > 0 take beta >= 0. For beta < 0 the principal symbol |k|^2/2mu + beta |k×B|^2/mu^2 vanishes where beta B^2 = -mu/2, and it changes sign beyond. For beta >= 0 and bounded smooth fields the form is nonnegative apart from a0; say which extension is meant. The counterexample itself is sound with beta > 0: F' = F under the boost, F is gauge covariant, the term is second order, local and rotation scalar, and it breaks only KIN.

G3. **F02, two real components.** The argument is circular and can be shortened. It uses mu != 0 "by the argument of step 4", and step 4 assumes complex linearity. It also assumes that the composed rotation is the same at all times. Repair: rotations and translations alone suffice. With trivial rotation action on the pair, A(k) is anti-Hermitian, even, and A(-k) = A(k)^*. So A(k) = a(|k|) J, real and antisymmetric. Hence [A, J] = 0 without any boost. Then run steps 1–4 with J as i; mu = 0 is excluded there. Boosts are still needed to tie J to the boost phase.

G4. **F02 / case page, translations UNRESOLVED.** It can be decided, once RAY is made precise. (a) If RAY is read on the operators at t = 0 (which is all step 2 uses), TRA is NEEDED. Model: G = (-i grad - grad lambda(|x|))^2/2mu with lambda smooth and radial, not constant. The boost B_v(t) = exp i[mu(v·x - v^2 t/2) + lambda(|x|) - lambda(|x - vt|)] times the shift is unitary, continuous in v, takes solutions to solutions and moves the density. Evolution commutes with rotations. The t = 0 operators obey the Galilei law. Translations do not commute with the evolution. The model is the free particle in another phase convention, so TRA fixes a convention and not new physics. (b) If RAY is required at every t, the boost phase is linear in x at every t. That is the author's special case, plus a time-dependent linear coefficient that still needs treatment. State which reading is meant. The same ambiguity affects the DEN countermodel: B_v = 1 obeys the Galilei law only if time translation is not part of RAY.

G5. **F03, several masses.** "Block by block" assumes that h(k) is block diagonal. The eigenvectors may depend on k. Use the trace instead: tr h = sum of c sqrt(|k|^2 + kappa_a^2). On a line it grows as +N c|s| at both ends, so it is no polynomial (for kappa = 0 it is N c|k|). This needs no Hermiticity and no first-order assumption, so the result is stronger than stated.

G6. **F05, signalling premises.** Collapse at a distance is not needed for the model as written. In the joint equation with ln|Psi(a,b)|^2, a local basis rotation by A at t = 0 gives B the same <sigma_y> = (24/25) sin(beta t ln(16/9)), against 0 without it. So the needed premise is different and should be named: the nonlinear term acts on the joint configuration amplitude (or on each conditional state), not on B's reduced density. A nonlinearity built on reduced density matrices avoids the signal (Polchinski; see the Mielnik comment the author cites). The Born rule is still needed to read <sigma_y>. The witness also neglects the kinetic term, as the note says.

G7. **Case page, K = 0 "NEEDED".** The square-root model changes the meaning of BOO and DEN. A scalar psi under a Lorentz boost does not keep the integral of |psi|^2, and F03 itself says DEN is not available for phi. So the model does not keep all other F02 premises. Either restate DEN for K > 0 or mark this as "K > 0 gives a different G" without a NEEDED verdict.

### WORDING

W1. F05 and the case page call the Shull result "interferometer". The opened source (Jordan, section II) says "two-slit experiment". Numbers confirmed there: b < 3.4e-13 eV and b < 3.3e-15 eV (Fresnel). I opened the Jordan PDF. The copy of Gähler et al. at the institute returned 404. A search result also shows the 3.3e-15 value. Neither original was read.
W2. Section 5 describes the attenuator test, then quotes limits from two other set-ups (two-slit and diffraction, per the source). Say that no attenuator bound is quoted.
W3. F04: give units of beta (m^2 s for F^dagger F in G). The ell in beta/(1 + ell^2 F^dagger F) has units m s, not a length; define it.
W4. F02: the sign of mu is not fixed. mu < 0 is a convention for one species only; relative signs matter for two. "Mass" m = lambda mu is not shown to be positive.
W5. F05: the Gaussian needs beta mu > 0 (stated mu may be negative in F02).
W6. F05: the functional-analysis caveat can be closed. The inequality |Im[(z2 ln|z2|^2 - z1 ln|z1|^2)(z2 - z1)^*]| <= 2|z2 - z1|^2 gives L^2 Lipschitz dependence (standard result, source not opened).
W7. F01: the generator statement from LIN and CTY also uses HOM. CTY in the TRP route should be continuity of transition probabilities. Wigner's theorem for non-surjective maps gives isometries; surjectivity comes from HOM with REV.
W8. PLAN asked to use keys of premises.json where they fit. ISO there means reflection symmetry and HOM means space and time homogeneity; here they are used for rotations and for the group law. Use separate keys.
W9. Several checks do not test the claim they sit under (F05.py: log(p+q) line and |phase| = 1; F04.py: the derivative of mu - 1/m). No check covers the two-component argument.

## Checked and correct

- F01: the half-line shift is linear, isometric, continuous, a semigroup; deficiency indices (1,0). The logarithmic flow is a group and keeps |psi|. The decaying component breaks only all-state norm. Additive discontinuous phase is fine. Linearity on rays from TRP is complete with W7.
- F02 steps 1–4 for complex psi: correct, including the almost-everywhere solution without differentiability. DEN plus linearity does give a phase times a shift. BOO countermodel |k|^4 is fine.
- F03: graph argument, K -> 0 phase, density -1/2, Dirac both signs.
- F04: the proof from KIN and the covariance of the |F|^2 term.
- F05: symmetry table, separability, rescaling, transition probabilities, witness number.

## Verdict per premise (case page table)

| Premise | Author | Review |
|---|---|---|
| linear evolution | NEEDED | agree |
| linear evolution given all transition probabilities | REDUNDANT | agree, on rays (W7) |
| norm for every state | NEEDED | agree |
| negative times | NEEDED | agree |
| continuity | NEEDED | agree |
| date independence | NEEDED / REDUNDANT | agree |
| rotations | NEEDED | agree, but replace the model (E1) |
| boosts exist | NEEDED | agree |
| boosts move the density | NEEDED | agree, if RAY has no time translation |
| composition up to a phase | UNRESOLVED | agree |
| translations | UNRESOLVED | NEEDED with RAY at t = 0 (G4); otherwise state the reading |
| K = 0 | NEEDED | UNRESOLVED as stated (G7) |
| one component | REDUNDANT | agree, with the common-phase condition |
| complex psi | REDUNDANT given >= 2 rotated components | REDUNDANT for exactly 2 (E2, G3); more: UNRESOLVED |
| positive frequency | NEEDED | agree |
| position-velocity relation with forces | NEEDED | not admissible; equivalent to the conclusion (G1) |
| gauge covariance given that relation | REDUNDANT | true but inherits G1 |
| Galilean covariance given that relation | REDUNDANT | true but inherits G1 |

The F03 table (not on the case page): FIN should be REDUNDANT given PHA and POS (E3); PHA with boosts and POS: agree.

## Second round (2026-12-24)

Read: the corrected F01–F05, their checks, RUN-001, [FR14](../../reconstruction/FR14.md) and the P123 text (TeX and final-equations page; other PDF pages not inspected visually). `check.py` passes, including the extended [review_independent.py](review_independent.py). No mathematical error found in the corrected derivations.

### Checks requested

1. **F02.** Drift model: correct. It keeps TRA, BOO, DEN and the t = 0 law and breaks only rotation invariance of the evolution. Two real components: correct and no longer circular. A(k) is real antisymmetric from norm, reality and rotations alone; boosts enter only afterwards. Translations: correct with RAY at t = 0. A stronger model removes the doubt about the reading: take Lambda = C|x|^2/2 with C != 0. The boost phase is then linear in x at every t, so T_a and B_v(t) compose up to an x-independent phase at every t, and translations are still not a symmetry. So TRA is NEEDED under that reading too. My G4(b) is settled by this. Only if the phase must also be independent of t does the model fail. The bounded-derivative condition on Lambda is not needed, because G is a unitary conjugate of the free G.
2. **F03.** FIN redundant: correct. The scalar phase does the work: it excludes the Galilean mass phase. Invariant norm int 2g|f|^2 and state F^-1[sqrt(2g) f]: correct. Trace argument: correct for any masses and any eigenvectors.
3. **F04.** Counterexample with beta > 0: correct. G − a0 is nonnegative and uniformly elliptic. The commutator equivalence is clearly marked as not counting in the note, the case page and the paper. One sentence in F04.md is inexact (N3).
4. **F05.** Witness without collapse: correct, 24/25 sin(beta t ln 16/9) with A's rotation and 0 without. JNT is named. The L^2 inequality and its proof are correct, including the zero case. Gronwall gives ||d(t)|| <= exp(2|beta t|) ||d(0)||. It gives continuity and uniqueness for smooth solutions, not existence, and the note claims no more. I opened the Mielnik comment: it does dispute Polchinski's recipe.
5. **Case page and paper.** The short answer is right in substance. It omits one premise that the proof needs (N1). See N2 to N8.

### First-round findings

| Finding | Status |
|---|---|
| E1, E2, E3, E4 | resolved (one leftover sentence for E2, N2) |
| G1 | resolved |
| G2 | resolved; new small point N3 |
| G3, G5, G6, G7 | resolved |
| G4 | resolved; can be strengthened (item 1) |
| W1–W7 | resolved |
| W8 | resolved (keys GRP, TRA, ROT) |
| W9 | resolved; the F05 boost check is near tautological but harmless |

### Remaining items

**ERROR**

- N2. P123, "Why complex": "the two real functions and J are [forced]". Only "at least two" is shown (n = 1 is static). n >= 3 is unresolved on the same page. Say: one real field is static; with exactly two, J follows.

**GAP**

- N1. FR14 short answer: the free law also needs "translations, rotations and boosts compose as the Galilei group up to a constant phase". The case page lists this as UNRESOLVED, and the mass mu comes from it. Without it the first sentence claims more than was proved. Add it, with "continuous" and "every norm".
- N3. F04.md: "Gauge and boost unitaries map that extension to the corresponding one." A boost is not a plain conjugation of the generator: G' = U G U† + v·(−i grad) − mu v^2/2 (checked at t = 0). Use essential self-adjointness from uniform ellipticity, with all field derivatives bounded; then there is only one extension. Or delete the sentence.
- N4. FR14 table and P123 F03: "scalar phase NEEDED (any g(|k|))" drops the boosts altogether, not only the scalar rule. Write "boosts with a scalar phase".

**WORDING**

- N5. FR14: the first sentence uses K = 0, mu and lambda before saying what they are. Say "Newtonian (K = 0) boosts" and "lambda, the imported action constant". Section 1 contains an unintroduced result formula inside the history text.
- N6. P123 F05: "keeps ... the Galilean symmetries" holds for W = 0 (or an invariant W). The statement that Gisin's argument uses collapse rests on a source not opened; attribute it. The experiment paragraph should say two-beam interferometer, field-free flight.
- N7. P123 abstract: "Linearity is independent of the other symmetries". Linearity is not a symmetry. Say "of norm conservation and Galilean symmetry".
- N8. RUN-001: the first bullets and the "Unresolved" paragraph still state withdrawn claims (F04 PROVEN, collapse, translations unresolved, kept commutator). The corrections section does override them, but a short "superseded, see below" mark on those lines would help.

A short answer that would satisfy N1 and N5: "Partly. Linear, reversible, continuous evolution that keeps every norm has the form i d_t psi = G psi. For a free Newtonian particle, translations, rotations and boosts that carry |psi|^2 along and combine like Galilei transformations up to a constant phase give G = −grad^2/2mu + E0. Symmetry does not give linearity, the value of hbar, or the usual coupling to fields."
