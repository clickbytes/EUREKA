# R222 · FR03 · Independent review

2026-12-24. The targets were derived from [PLAN.md](PLAN.md) before the author's notes were opened. Exact checks: [review_independent.py](review_independent.py). The author's `check.py` also passes. No external source was opened in this review. The published test values in F05 were not re-read.

## Outcome

The central results hold: the rate law of F01, the converse, the solution-mapping theorem of F02, the model formulas of F03 and both light-clock factors of F04. The faults are in the premise matrix: two verdicts are wrong as stated, and one needed premise is missing.

## Independent derivation

Write $G=KXH+g(P,J,\theta)$, which solves $\{G,P\}=KH$. Then $\{G,H\}=P$ gives

$$\partial_\theta g=\frac{P-KH\,\partial_PH}{\partial_JH}=-\frac{K\,\partial_P\big(H^2-P^2/K\big)}{2\,\partial_JH}.$$

The right side does not depend on $\theta$. A single-valued periodic $g$ has a derivative with zero mean. So $\partial_P(H^2-P^2/K)=0$, and $H=\sqrt{A(J)^2+P^2/K}$ on the timelike branch with $H>0$.

## Points attacked

**(a) Lemma.** The loop argument is correct. It needs a global generator, a single-valued $X$, $\{J,X\}=\{J,P\}=0$ and a winding number fixed by continuity. A canonical shift $X\to X-\partial_PF$, $\theta\to\theta+\partial_JF$ with $F(P,J)$ changes no frequency at fixed $P$. The global range of $P$ is not needed: the averaging argument above is local in $P$. The single-valuedness of $G$ does real work. Without it, $g=\theta\,(P-KH\partial_PH)/\partial_JH$ solves both brackets for every $H(P,J)$. Example with $K=1$: $H=J(1+P^2)$ has a local boost generator and a timelike branch, and its rate is neither Lorentzian nor universal.

**(b) Converse.** $L=-A_0(J)g(v)-h(v)$ is necessary and sufficient under the premises listed in F01: minimum at $P=0$, $\partial_P^2H>0$, one velocity range for all $J$, $\omega_0\ne0$, and a connected $J$ interval. The integration step and the conditions on $g$, $h$ are correct.

**(c) Closure and covariance.** They can be separated. See E1.

**(d) $K=0$, $M(J)$.** The classical model is consistent. $M$ is constant in time and commutes with $H$, $P$, $G$. It does not commute with $\theta$. The angle shift $\theta'=\theta-M'(vX+v^2t/2)$ and the transformed rate are correct. It does not contradict FR01/F03: there $m$ and $U$ are independent, and total mass is conserved in reactions. It is not a system of Newtonian constituents whose rest mass is their mass sum. In quantum theory the Bargmann superselection rule (standard result, source not opened) forbids observing the relative phase of levels with different mass while mass is a superselected parameter. See W3.

**(e) Light clock.** $z/\ln(1+z)$ at the rear and $z/[(1+z)\ln(1+z)]$ at the front are correct, with $z=Ka_1\ell$ and $\ell$ the Born-rigid length.

**(f) Independence of FR01.** Sound for classical periodic solutions under S2, which uses no energy relation. It is not shown for quantum internal levels (F02 says so). On the energy route, P2 already contains $E_0=A$ and $M=KA$, which is the FR01 conclusion. See G3.

## Findings

### ERROR

- **E1. "Closed clock with covariant $(H,P)$: needed as a pair, separation unresolved" (case page, F05 N1).** Covariance is needed by itself. F03 model A, read as a closed clock whose internal law has a preferred-frame term $B(J)$, satisfies P1 and P3 and breaks only P2. A medium is not required for that model. In the other direction, the F01 proof never uses closure beyond the canonical form $H(P,J)$. So "no external agent" is redundant once that form and P2 are given. Witness: a clock in a uniform Lorentz-scalar background, $H=\sqrt{A(J,\phi)^2+P^2/K}$, is open to $\phi$, covariant, and has the factor $\sqrt{1-Kv^2}$. Closure of a system with a shared law is a sufficient reason for P2, not an extra premise. The F05 table also lists both as separately NEEDED, which contradicts N1.
- **E2. "Energy zero $E_0=A$: redundant" (F05 N5).** $H=B_0+\sqrt{M^2+P^2/K}$ breaks P2 as written: $\{G,P\}=K(H-B_0)\ne KH$. A redundancy shown by a model outside the premises is not a proof. P2 in fact fixes the zero. Fix: either say that $E_0=A$ follows from P2, or weaken P2 to the affine form $\{G,P\}=K(H-B_0)$ and state that the rate law holds under it.

### GAP

- **G1.** The matrix omits the global premise. Add "single-valued boost generator: NEEDED", with the witness in (a).
- **G2.** The matrix omits P3. It is needed: $H=\sqrt{P^2/K-a(J)^2}$ satisfies both brackets and has rate $-a'\sqrt{Kv^2-1}$. State also that $H>0$ is used.
- **G3.** F05 says that route H needs from FR01 only $dM/dJ=K\,dA/dJ$. P2 gives the full $M=KA$. Say that route H assumes the FR01 conclusion as a premise, and that the independence of FR01 rests on route S for classical periodic solutions only.
- **G4.** Separating experiment. The two-clock ratio tests equality of $b_i$ and $K_i$. It is blind to a share or constant common to both clocks. "Shared symmetry gives no dependence" does not have a converse. The single-clock comparison is what tests the factor.
- **G5.** F02 preparation countermodel. The kick $\delta(t)\,\epsilon\sin\theta$ does not change $P$, so it does not set the clock in motion. Add $-\delta(t)\,\Delta P\,X$. The conclusion is unchanged.
- **G6.** F01, $K=0$. "$M$ central gives $M=M(J)$" skips a step. Centrality gives $M(P,J)$; the lemma then gives invariance of $J$; then $\{M,G\}=M\,\partial_PM=0$ gives $M(J)$. Assume $M>0$.
- **G7.** F01.py negative control only shows that the factor differs from $\sqrt{1-kv^2}$. It does not show dependence on $J$ at equal $v$.

### WORDING

- **W1.** Case page, section 4: "necessary and sufficient" needs the premises in (b).
- **W2.** F04 clock 1. The rate depends on the field $F$, not on acceleration: with $q=0$ the clock is at rest and still shifted. F04 sets the pendulum aside because it depends on an external field. Use one rule. Clock 1 does violate "velocity only", as a field effect.
- **W3.** Add to the $K=0$ statement: classical model; not a sum of Newtonian rest masses; no quantum beat under mass superselection.
- **W4.** $M$ is a mass in F01 and an energy in F03 model A and F05 N5.
- **W5.** "$K>0$ needed for slowing" is correct as a premise verdict (fixed mass at $K=0$ gives none). Keep next to it that $K=0$ with $\kappa>0$ also slows, so $K>0$ is not necessary in every model.

## Verdicts per row of the case-page table

| Premise | Author | Review |
|---|---|---|
| Clock postulate for inertial clocks | REDUNDANT | Agree |
| Constant light speed | REDUNDANT here | Agree; a finite $K>0$ is still assumed |
| Boost invariance of the action variable | REDUNDANT | Agree, given single-valued $G$ and $X$ |
| Energy zero $E_0=A$ | REDUNDANT | Disagree as stated (E2) |
| Hamiltonian structure and energy relation | REDUNDANT with S2, S3; NEEDED on energy route | Agree |
| Closed clock with covariant $(H,P)$ | NEEDED, pair | Split (E1): covariance NEEDED; closure REDUNDANT given $H(P,J)$ and P2 |
| One $K$ and one local symmetry | NEEDED | Agree |
| $K>0$ | NEEDED for slowing | Agree (W5) |
| Preparation of the boosted state | NEEDED | Agree; repair the countermodel (G5) |
| Velocity-only rate as an axiom | REDUNDANT for centre coupling; false in general | Agree (W2) |
| Missing: single-valued $G$ | not listed | NEEDED on the energy route (G1) |
| Missing: timelike branch P3 | not listed | NEEDED (G2) |

Other F05 rows: canonical pairing (N2), "invariant mass depends on $J$ only", S3 and R1 are agreed. N2 is a failure of "$H$ generates the angle motion", and should be named so.
