# R241 review · FR21 (exclusion and the link with spin)

2026-12-24. The five targets were derived from [PLAN.md](PLAN.md) before the notes, the run record and [FR21](../../reconstruction/FR21.md) were opened. Check: `.venv/bin/python experiments/R241/review_independent.py`. Author replay `check.py` passes.

**Verdict.** The main results agree with the independent derivation. The outcome CONDITIONAL is right. One cell of the F05 matrix is wrong. F03 has a real gap for neutral fields.

## Findings

### ERROR

E1. F05 matrix, row "exclusion from sign -1", column "positive norm": "yes, a Hilbert space". The note defines "yes" as: the proof uses it and a countermodel shows it is needed. There is no countermodel, and the F02 identity $\langle f\otimes f|\psi=0$ is linear algebra. It holds with any nondegenerate metric. The cell should be "no".

### GAP

G1. F03, neutral fields. FFD allows a Hermitian field. The bilinear identity needs $[\psi,\psi]_\mp=0$, which is not stated and fails when $\psi^\dagger=\psi$. For a Hermitian spin-0 field with anticommutators, $\phi(x)^2$ is a number. So the non-derivative bilinear commutes and shows nothing. A current or the energy density is needed. [Greenberg](https://arxiv.org/abs/hep-th/9707220) (PDF text, section 1) says that currents and the energy density of exactly this field fail to be local. The review check confirms it for a current-like bilinear. Fix: state "complex (charged) field", or add the derivative bilinear for the neutral case.

G2. F03, spin 1/2 with commutators. The note shows that the field bracket is nonzero and gives a general identity, but no nonzero element. Worked element (review check), $\rho=\psi^\dagger\psi$, equal time, $x=(0,0,d)$, $y=0$, $\langle p|$ with momentum $k\hat z$, $|q\rangle$ at rest, spin up:
$$\langle p|[\rho_x,\rho_y]|q\rangle=-4imk\Big(mdW+\frac{W'}{m}\Big)+O(k^2),\qquad mdW+\frac{W'}{m}=\frac{m}{4\pi^2d}\big(mdK_1(md)-K_2(md)\big),$$
with $W=mK_1(md)/(4\pi^2d)$. It is nonzero at $md=2$.

G3. F01 and case page, coincidences. "NEEDED for the minus sign" holds only if a wave is a section of a line bundle over the topological quotient. Antisymmetric functions on $\mathbb R^{DN}$ with no point removed are a consistent Hilbert space (the equivariant or orbifold reading). F01 mentions this reading, but the case page does not. Its first sentence reads as if fermions required the removal. State the reading in the table row. "Needed for anyons" stands.

G4. F03, one bracket type. It is assumed and "mixed choices were not analysed". For the complex spin-0 field it can be closed. Take $a$ and $b$ mutually commuting with different statistics. The one-particle element of $[\rho_x,\rho_y]$ (fermionic $a$) or the one-antiparticle element (fermionic $b$) is nonzero at $W(x-y)=W(y-x)$. All bosons give zero. See the review check. Mutually anticommuting $a,b$ and spin 1/2 were not checked.

G5. F04, spin-orbit coupling is not discussed. It does not change the result. A two-body term $f(r)\,\mathbf L_{\rm rel}\cdot(\mathbf S_1+\mathbf S_2)$ uses the relative momentum, so it commutes with boosts and with exchange, for either sign. A one-body coupling to an external field breaks boost invariance. Also, "spin here is the internal SU(2)" should say that spatial rotations act on it together with the positions.

### WORDING

W1. Case page, first two sentences. A new reader meets "one-component", "$K=0$" and, below, $\chi$ without definitions. "Flat" is omitted. The link is proven only for free complex fields of spin 0 and 1/2 in 3+1 dimensions, and the second sentence says only "free fields". Say "with no finite invariant speed (Galilean relativity)" for $K=0$.

W2. Case page section 4. "Two or more components: parastatistics" needs an irreducible type of dimension at least two, so $N\ge3$. "Anyons, with ground energies between" was shown for two anyons.

W3. F04, $|n\rangle=\sum n_i|i\rangle$. The claim is correct: smooth, parallel, odd. But two spin-0 particles have a one-dimensional spin space. $|n\rangle$ lives in an auxiliary spin-1 space (the $m=0$ state along $n$). Say so: the example works because a transported basis in an enlarged space is allowed, as in Berry-Robbins.

W4. F03, "BND is redundant". The proof covers the two-term free field. The general spin-locality theorem uses the spectrum condition. In the ghost model "bounded below" refers to the spectrum of $H$, not to $\langle\psi|H\psi\rangle$ in the indefinite metric.

W5. F05 and case page. Say what $\beta^2/2$ is: an assumed probability that a fresh electron and the atom are in the wrong symmetry. F05 calls arXiv:1705.02165 both "first result" and "2018 text"; the opened version is v2 of December 2017.

W6. Keys. `DIM` in premises.json means "three dimensions", not $D\ge3$. F03 tags `FIN` as imported; premises.json and the case page say new.

W7. F02. Anyon states are not in $\mathfrak h\otimes\mathfrak h$, so "between" refers to the exchange phase, not to an occupation number. Say it once.

W8. F04.py, the "flat sign line" control `-(-1)**n != (-1)**n` cannot fail. F01 to F03 have real controls.

## Attacks that failed

- $\pi_1$ for $D\ge3$, $D=2$, $D=1$: agree. The $S_3$ doublet satisfies the other premises.
- F02 equivalence by polarisation: complete. One basis is not enough.
- Parafermion mode, two-anyon energies and the irregular branch: agree.
- Spin 1/2 with commutators and negative-energy quanta: local. All 16 entries of the F03 table agree with the hand derivation.
- Ghost and negative-norm antiquanta: they satisfy the other premises.
- Galilean fields with either bracket at any spin: equal-time locality, $H\ge0$, positive norm and boost covariance hold.

## Sources reopened

- [Porcelli et al. 2025](https://doi.org/10.1038/s41598-025-25444-z) (web page, partly): $2.47\times10^{-43}$, $4.94\times10^{-43}$, $\tau_E\approx3.5\times10^{-17}$ s, article 41544. Match.
- [VIP-2 first result](https://arxiv.org/abs/1705.02165) (PDF text): $4.2\times10^{-29}$ at 99.7% CL, scattering count, "no established model". Match.
- [English et al.](https://arxiv.org/abs/1001.1771) (PDF text): $\nu<4.0\times10^{-11}$ at 90% CL, barium, collinear equal frequencies. Match.
- [Greenberg](https://arxiv.org/abs/hep-th/9707220) (PDF text): see G1.
- The Galilean papers were not reopened.

## Case page table, verdict per premise

| Premise | Author | Review |
|---|---|---|
| permuted positions are one configuration | NEEDED | agree |
| coincidences removed | not needed for other phases; NEEDED for minus sign and anyons | agree for phases and anyons; minus sign depends on the reading (G3) |
| one component | NEEDED | agree |
| $D\ge3$ | NEEDED | agree |
| flat exchange bundle | UNRESOLVED | agree |
| spin, energy, relativity, locality, dimension for exclusion | REDUNDANT | agree (and positive norm, E1) |
| one-particle state includes every label | NEEDED | agree |
| local bilinears commute | NEEDED | agree |
| positive norm | NEEDED | agree |
| energy bounded below, spin 1/2 | NEEDED | agree |
| energy bounded below, spin 0 | REDUNDANT | agree, within the two-term free field (W4) |
| $K>0$ | NEEDED | agree |
| free fields | UNRESOLVED | agree |
| finite number of components | UNRESOLVED | agree |

F03 is PROVEN for complex fields. For neutral fields it is not shown in the notes (G1).

## Second round · 2026-12-24

Read: the revised notes, [FR21](../../reconstruction/FR21.md) and [P130](../../papers/P130/paper.tex) (source text; the rendered PDF was not inspected). `check.py` passes, including the extended review check.

**Verdict.** No ERROR remains. The new results are right. What is left is one small GAP and some wording.

### The five points

1. **Mixed statistics.** The argument is correct. The one-particle intermediate state has no antiparticle. In the three-particle one, $b_y^\dagger$ passes two operators of the other kind, so the cross signs cancel for either rule, and only the vacuum value of $bb^\dagger$ is left. The antiparticle sector works the same way. It holds for any number of field components, so it covers Dirac spin 1/2. For spin 0 a second element (vacuum to pair) agrees: fermions are non-local with either cross rule. The statement is one of necessity, which is what the verdicts use.
2. **Explicit elements.** Neutral spin 0 was rederived by hand: $[J_x,J_y]=2W\pi_x\pi_y-2U\phi_y\phi_x$ between the states, with $U=(m^2-\nabla^2)W=W'/r$. This gives $-2ikd\,(m^2W+W'/d)$. The Bessel form and the value at $md=2$ agree. The spin-1/2 particle element matches the first-round one. The antiparticle element agrees in sign and value.
3. **Removed coincidences.** The two readings are now stated in F01, FR21 and P130. Correct.
4. **Spin-orbit and $K=0$.** $\mathbf L_{\rm rel}\cdot(\mathbf S_1+\mathbf S_2)$ is even under exchange and boost invariant. The bound $|f|\le1/(2smr^2)$ is enough: $|f\,\mathbf L\cdot\mathbf S|\le l(l+1)/(mr^2)$ for $l\ge1$ (checked for $2s\le8$, $l\le11$). The counterexample stands.
5. **Claims and short answer.** The short answer is right. A reader outside the project can follow it. No claim of novelty or of a new measurement was found. See R1 to R5.

### First-round findings

| Finding | State |
|---|---|
| E1 | resolved |
| G1 | resolved for neutral spin 0; neutral spin 1/2 is marked UNRESOLVED |
| G2 | resolved |
| G3 | resolved |
| G4 | resolved, and further than the first round asked |
| G5 | resolved |
| W1 | resolved; see R3 for a small rest |
| W2 to W8 | resolved |

### Remaining

**ERROR.** None.

**GAP**

- R1. FR21 section 2 and the paper rest on "modes of one kind share one bracket" (A03). This premise has no row in the case page table. Green's parafields are outside it. Add it to the "free fields" row, as UNRESOLVED.

**WORDING**

- R2. F03, "Field bracket and observables" and the full table. The local entries need the particle-antiparticle rule to be of the same type as the common bracket, so that $[\psi,\psi]_\mp=0$. A03 allows both rules. Say that the local models in the table use the matching rule. Locality of the other rule was not analysed for Dirac fields.
- R3. FR21, second sentence: "It does not say" has no clear subject; "Exchange alone does not say" is clearer. The "follows from" list leaves out "free fields with finitely many components" as a stated condition; "free" is there. In section 5, "an assumed probability" with a limit on it reads oddly: it is a parameter, the probability of the wrong symmetry.
- R4. P130. The abstract says "The sign $-1$ alone gives exclusion" without "when the one-particle state carries every label". In the last-page table, "no" in the column "spin tied to sign?" for $D=2$ and for parastatistics means "not by these premises". Relativistic theories of those cases were not studied. The P130 README first sentence omits "flat bundle", and its second omits $K>0$.
- R5. P130, RUN-001 and FR21 say the corrections were not reviewed again, or point to the first review only. Update after this round.
