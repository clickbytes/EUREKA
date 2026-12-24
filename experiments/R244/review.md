# R244 · FR22 · Independent review

2026-12-24. Separate worker. The plan was read and the targets derived before the notes. Internal review, not peer review. Checks: [review_independent.py](review_independent.py). The author's `check.py` passes.

## 1. Own derivation (short)

Units $\hbar=c=1$. Premises: complex linear, $i\partial_t\psi=h(-i\nabla)\psi$ with every initial value, $h$ polynomial, conserved norm $\int\psi^\dagger M\psi$ with constant $M>0$, frequencies $E^2=k^2+\kappa^2$.

- F01. $h$ is $M$-Hermitian, so $h^2=(k^2+\kappa^2)1$. A Hermitian matrix polynomial with this square grows linearly, so it has degree one. $\alpha_i,\beta$ anticommute. Least size 1, 2, 2 without mass and 2, 2, 4 with mass (complex components). With $n$ real functions the same algebra gives $n\ge4$ real for $D=3$ with mass.
- F02. Klein–Gordon, the square root, Weyl with or without a Majorana mass, and constrained forms. With rotation covariance there is no constrained first-order model below four components (section 3, G1).
- F03. Positivity is a premise. A polynomial in $(E,k)$ that vanishes on $E=+\sqrt{k^2+\kappa^2}$ vanishes on $E=-\sqrt{k^2+\kappa^2}$.
- F04. $(\alpha\cdot\pi)^2=\pi^2-q\Sigma\cdot B$, so $g=2$. A Pauli term gives any $g$. A Galilean first-order system gives $g=2$ if it is written with $\sigma\cdot p$ and $g=0$ if it is written with $p_i$.

The notes agree with this except for the points below. F01 and the F03 proof are correct. The F03 proof uses only the minors, so a singular leading matrix and constraints are covered. The Majorana countermodel, the three-component determinant and branch orthogonality, the Duffin–Kemmer energy norm and the signs of the moment are correct.

## 2. Findings

### ERROR

**E1. F04, "So $g=2$ comes from a first-order equation plus MCP, at $K=0$ as at $K>0$ … The common premise is 'first order in the derivatives'".** This is false. The note's own Duffin–Kemmer copies are first order, use MCP and give $g=0$. The Galilean analogue does the same (G2). The correction at the end of the note states a narrower claim, but the body still asserts the wide one. Say instead: two particular systems, Dirac and Lévy-Leblond, give $g=2$. No common premise that forces it at both $K$ has been shown.

**E2. Case page, verdict "EVF NEEDED" beside "rotations and boosts REDUNDANT".** The three-component countermodel breaks rotation covariance, which the table lists as a premise. The plan counts NEEDED only if all other listed premises are kept. If rotation covariance is kept, EVF is in fact not needed for the lower bound (G1, under NDF and first order in time). Each of the two rows is true only when the other premise is not assumed. State this, or give the verdict "NEEDED if rotation covariance is not assumed; with it, four components still follow".

### GAP

**G1. The open item "rotation-covariant constrained equation with fewer than four components" can be closed: there is none**, for first order in time, a finite polynomial in space derivatives, any number of constraint equations, $D=3$, $\kappa\ne0$.

Proof. The components carry a representation of $SU(2)$ of dimension at most three: $0$, $0+0$, $0+0+0$, $\tfrac12$, $\tfrac12+0$ or $1$. Take $k=(0,0,s)$. Rotations about $k$ commute with the system, so it splits by helicity. In $\tfrac12$, $\tfrac12+0$ and $1$ each helicity occurs once. A wave of that helicity obeys rows $a(s)E+b(s)=0$. If they hold for $E=\pm\sqrt{s^2+\kappa^2}$, both signs being forced by F03, then $a=b=0$, and that component is free, against the relation. If all components are scalars, write a solution as $u=v(q)+Ew(q)$ with $q=k^2$ and polynomial $v,w$ (cofactors reduced by $E^2=q+\kappa^2$). The derivative-free norm makes the two branches orthogonal, so $|v|^2=(q+\kappa^2)|w|^2$. At $q<-\kappa^2$ the two sides have opposite signs unless both vanish. So $v=w=0$. ∎

The scalar case uses NDF. The other cases do not. The author should verify this before using it.

**G2. The open item "do all first-order Galilean spin-1/2 equations give $g=2$" has the answer no.** Take $\varphi\in\mathbb C^2$, $\chi_i\in\mathbb C^2$:
$$E\varphi+p_i\chi_i=0,\qquad p_i\varphi+2m\chi_i=0 .$$
It is first order, local, rotation covariant with $\varphi$ a spinor, and Galilei covariant ($\chi_i\to\chi_i+v_i\varphi/2$). Its norm $\int|\varphi|^2$ is positive. With MCP it gives $E'\varphi=\pi^2\varphi/2m$, so $g=0$. It has eight components where Lévy-Leblond has four. So the minimal size, or the choice of $\sigma\cdot p$, carries the result. Checked in R3.

**G3. A premise for $g$ is missing: that the internal states are exactly one spin 1/2 (or $n=4$).** "With copies each copy gives $g=2$" assumes that rotations do not act on the copy label. The label commutes with $h$ and keeps the norm, so rotations may act on it too. With a copy spin $j=1$ the total-spin-1/2 states have $g=-2/3$ (R7). The same point is needed for the Duffin–Kemmer countermodel: $g=0$ is a statement about spin 1/2 only if rotations are declared to act on the label $\sigma$ by $\sigma/2$. The note does not say how they act. With that declaration the countermodel holds: $\chi$ is a spinor, $D^2+m^2$ is covariant and there is no $\sigma\cdot B$ term.

**G4. NRM has no verdict row.** It is listed among the keys. It cannot be dropped alone, because NDF presupposes it. Say so. F01's two-component $h$ with $k_x^2+k_y^2+\kappa^2$ is the model that drops both.

### WORDING

1. Case page, "**No** finite local linear system of any order has one sign". Without its hypotheses this is false (Schrödinger's equation). Add "with the relativistic frequency relation (massive, or $E=c|k|$), constant coefficients and a wave for every $k$".
2. Short answer, "Each of these conditions can be dropped to get another consistent equation or another $g$". No example drops the norm alone or the frequency relation, and for complex linearity no other $g$ is shown. Say "several of these".
3. Short answer, "$g=2$ itself does not need relativity, because a first-order Galilean equation gives it too". The Galilean equation has a constraint, so it breaks a condition of the same sentence, and G2 gives $g=0$ under the same description. Say "relativity is not necessary: one Galilean equation with a constraint, chosen with $\sigma\cdot p$, also gives 2".
4. The short answer omits "free, the same at all places and times" (constant coefficients).
5. "Four components" means complex components. The Majorana countermodel has four real functions, and the four-component Dirac field has eight. Say "complex". For a real-linear equation REL-ω must be read as "every solution obeys Klein–Gordon", since a single complex exponential is not a solution.
6. NRM and NDF are premises on the free equation. The norms of the NDF and EVF countermodels for $g$ are conserved in a static $B$ but not in a general field.
7. F05 and the case page quote "1 part in $10^{12}$" without the reason given in the source: the two best $\alpha$ values disagree by $5.5\sigma$, and agreement is to about $\delta(g/2)=0.7\times10^{-12}$. Quote that number for the limit on a Pauli term.
8. F05 calls R241 "under correction at the time of writing". FR21 now records two review rounds. Update.
9. F02 and F03: the three-component model is the Klein–Gordon field in light-front variables. After the constraint is solved its norm is $\int u_0^*(1+p_\perp^2/\kappa^2)u_0+|u_1|^2$, which has derivatives (R5). One sentence would help: NDF holds there only because the constrained component is counted as a component.

## 3. Verdicts

| Premise (case table) | Author | Review |
|---|---|---|
| CLN (four components) | NEEDED | agreed (countermodel keeps the rest; see W5) |
| EVF (four components) | NEEDED | agreed only without rotation covariance (E2, G1) |
| NDF (four components) | NEEDED | agreed |
| LOC (four components) | NEEDED | agreed |
| mass $\ne0$ | NEEDED | agreed |
| $D=3$ | NEEDED | agreed |
| first order in space | REDUNDANT | agreed, proof complete |
| Hermitian matrices | REDUNDANT | agreed, proof complete |
| rotations and boosts | REDUNDANT | agreed while EVF is kept (E2) |
| NRM | no row | joint with NDF (G4) |
| MCP | NEEDED | agreed; covariance of the Pauli term checked for all six generators (R4) |
| EVF ($g$) | NEEDED | agreed once the spin action on $\sigma$ is stated (G3) |
| NDF ($g$) | NEEDED | agreed; the countermodel rests on one spelling of $p^2$, which MCP allows |
| LOC ($g$) | NEEDED | agreed, same remark |
| CLN ($g$) | UNRESOLVED | agreed |
| finite invariant speed | UNRESOLVED | agreed; narrow the sentence about relativity (W3) |

## 4. Experiment and short answer

The arXiv abstract page and the PDF text of 2209.13084v2 were opened. $g/2=1.001\,159\,652\,180\,59\,(13)$ matches. The source states agreement with the Standard Model to 1 part in $10^{12}$, limited by the $\alpha$ discrepancy. The experiment shows $g\ne2$ and limits an extra moment beyond the Standard Model terms. It tests none of EVF, NDF, LOC or CLN, as the case page says. It does not test the premises' $g=2$ without quantum field theory, also as stated.

The first sentence of the short answer is right after W4 and W5, and a reader can follow it. The second needs W2 and W3.

**Outcome.** CONDITIONAL stands. The weakest step is the claim about what $g=2$ needs: it rests on which minimal first-order system is chosen and on an unstated spin premise (E1, G2, G3).

## Second round · 2026-12-24

Checked: the revised notes, the case page, P133 (source and last page) and the run log. New checks R8–R11 are in [review_independent.py](review_independent.py).

### The theorem "nothing below four with rotation covariance"

**It holds.** I found no gap that changes the result, and no counterexample.

- *Orthogonality.* The diagonal terms of the norm are constant. Replacing $b$ by $ib$ shows that the cross term $C(t)=\int a^*b\,u_+^\dagger Mu_-e^{2i\omega t}d^3k$ is itself constant. It tends to zero as $t\to\infty$ (absolutely continuous frequency spectrum), so $C=0$ for all packets.
- *Representations.* Dimensions up to three give exactly $0$, $0+0$, $0+0+0$, $\tfrac12$, $\tfrac12+0$, $1$. $M$ need not be invariant and $D$ need not be unitary. State that $D$ is continuous.
- *Helicity step.* $V$ is a sum of weight spaces. This covers half-integer spin and the zero-helicity sectors of $\tfrac12+0$ and $1$. Some $e_h$ lies in $V(\omega,s)$ for infinitely many $s$, so the polynomial identity follows, and then the other branch. Rotating gives a set of $k$ of positive volume, which the a.e. orthogonality needs.
- *Scalar step.* $s^2+\kappa^2$ is not a square for $\kappa\ne0$, so the functions on the curve form a field. Vanishing of the minors at all $s>0$ gives a nonzero kernel over it. The stacked matrix of $P(E,s)$ and $P(E,-s)$ has the rank of $P(E,s)$ at infinitely many points, so the two kernels agree over the field. The reduced echelon basis is then fixed by $s\to-s$, whose fixed field is $\mathbb C(E)$. A zero in the field is a zero in the coordinate ring, so $u(\pm\omega(s))$ solves for every $s$. The evaluation at $x=iy$ is right.
- *Singular leading matrices and higher orders.* No step uses a leading matrix or the order in $E$.
- *Attempt to break it.* The three-component model read as three scalars fails ROT: its kernel is not even in $k_z$ (R10).

The author is right that my first-round scalar step was incomplete. Cofactors are polynomials in $k_z$, not in $k^2$, and I did not justify the reduction.

### G4, partial rejection

**Accepted. My sentence was wrong.** $M(k)=h^\dagger h+\omega^2$ is positive and $Mh=h^\dagger M$ (R8). The two-component model keeps a positive norm with derivatives. It drops only the derivative-free norm. No model that drops norm preservation alone is needed for the table.

### The premises for $g=2$

At $K>0$, the list CLN, the relation, EVF, NDF, LOC, mass, $D=3$, SPN, MCP is sufficient. EVF with NDF and LOC gives the Clifford form, SPN gives $n=4$, and MCP then has no ordering choice. SPN needs no separate rotation premise: at $n=4$ only scalars commute with $\alpha_i,\beta$, so the spin action is fixed (R9).

The SPN countermodel is formal. The total spins $\tfrac12$ and $\tfrac32$ of $1\otimes\tfrac12$ are degenerate, and $B$ mixes them (R11). So $-2/3$ is the diagonal value of the moment in the spin-$\tfrac12$ block, not a Zeeman splitting. The verdict stands, because no single $g$ exists for that multiplet.

"No single list covers $K=0$ and $K>0$" is shown for the lists with EVF: at $K=0$, EVF allows $p^2$ or $(\sigma\cdot p)^2$. It is not shown for every list. The note itself leaves open whether the smallest number of components selects $\sigma\cdot p$. The paper says "no single premise list here", which is right.

### The Galilean system with $g=0$

Confirmed. Rotations and boosts are represented, boosts compose by adding velocities, MCP has no ordering choice, and at each momentum there is one spin-$\tfrac12$ doublet of positive energy. It shares with Lévy-Leblond: first order, locality, covariance, the norm $\int|\varphi|^2$, SPN, MCP. Neither satisfies EVF as written. Only the field content differs (8 against 4 components). No listed premise separates them. F04 says this.

### First-round findings

| Finding | State |
|---|---|
| E1 | resolved |
| E2 | resolved |
| G1 | resolved and extended; proof verified above |
| G2 | resolved |
| G3 | resolved (see the degeneracy remark) |
| G4 | resolved; the rejection is correct |
| W1 | resolved on the case page; returns in a paper heading (N3) |
| W2, W4, W6, W7, W8, W9 | resolved |
| W3 | mostly resolved (N2) |
| W5 | partly: "complex" added; the reading of the frequency premise for a real-linear equation is still not stated |

### Remaining items

**ERROR.** None.

**GAP**

- **N1.** Case page, table. "Common premises" is never defined, and the frequency relation is in neither the key list nor the $g=2$ list. Add a key (for example REL-ω: every plane wave has $E^2=c^2(k^2+\kappa^2)$, and every $k$ has a wave with $E=+\omega$) and list the common premises: CLN, REL-ω, NDF, LOC, mass, $D=3$.

**WORDING**

- **N2.** Short answer. "Has waves with the relativistic relation" is weaker than the premise. Write "all of whose waves have". "With no constraint" should be "In the first of these two cases" (first order in time is needed for $g=2$). "Relativity is not necessary: one Galilean equation also gives 2" should add "while another gives 0". The first sentence has about ninety words; split it. Otherwise the answer is right and readable.
- **N3.** P133, page heading "No local equation with one sign" lacks "with this frequency relation".
- **N4.** P133 abstract, P133 README and the case-page displayed equation omit "first order in time" beside "no constraint". The F02 box on the last page does too. Without it the hypothesis is not the one proved.
- **N5.** F02 note: "Rotation covariance removes this and every other model below four components". Klein–Gordon and Majorana–Weyl are covariant and below four. Add "that keeps the other premises".
- **N6.** The label F05 means "premises and experiment" in the notes and the paper pages, but "Galilean systems" in the registry and the final equations.
- **N7.** P133 F04: "with $\int|\varphi|^2\ge0$" should say that it is conserved.
- **N8.** P133 and RUN-001 say the corrections were not reviewed again. Update after this round.
- **N9.** F05 note: the legend under the matrix is given twice, and "yes" is not defined.

### Outcome

CONDITIONAL stands. No claim in the paper goes beyond the evidence once N3 and N4 are fixed. The weakest step is now the physical reading of $g=2$ without relativity: it rests on one chosen Galilean system, and what selects it is unresolved, as the author states.
