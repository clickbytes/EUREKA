# R271 review (independent)

Reviewer: separate worker. 2026-12-24. Known physics; this is not peer review. F01-F04 were derived from [PLAN](PLAN.md) before the author's files were read. Checks: [review_independent.py](review_independent.py) (imports no author code).

## Own derivation

**F01.** Massless gauge vector, conserved source, no incoming wave. Far zone: $\mathbf A=(\mu_0/4\pi r)\int\mathbf J(t-r/c+\mathbf n\cdot\mathbf x/c)\,d^3x$ and $dP/d\Omega=\mu_0|\mathbf n\times\partial_t\!\int\mathbf J|^2/16\pi^2c$. Slow source: $\int\mathbf J=\dot{\mathbf d}$, and $\int\sin^2\theta\,d\Omega=8\pi/3$ gives $P=|\ddot{\mathbf d}(t-r/c)|^2/6\pi\varepsilon_0c^3$. Point charge: in the momentary rest frame $q^2a^2/6\pi\varepsilon_0c^3$. The pattern carries no momentum there, so energy per unit emission proper time is invariant: $q^2\gamma^6(a^2-|\boldsymbol\beta\times\mathbf a|^2)/6\pi\varepsilon_0c^3$. Per unit reception time the angular power differs by $1/\kappa$ direction by direction.

**F02.** $A=A_{\rm ret}+A_{\rm in}$ with $A_{\rm in}$ free. Half retarded plus half advanced gives a real kernel and no mean loss. An incoming wave can do positive work on the charge. Slow motion is not needed for a point charge. A rigid shell with form factor $\sin kR/kR$, moved with period $T$ and $2R=mcT$, has no radiating harmonic.

**F03.** A massless wave of spin $s$ has helicity $\pm s$, so $\ell\ge s$. Conservation removes leading moments above that: charge (spin 1 monopole), energy, momentum, angular momentum (spin 2 sources). This agrees with R265 F01 and F04, including the spherical term of the universal scalar.

**F04.** Balance fixes only the work integral: $\int\mathbf F\cdot\mathbf v=\int m\tau_0\dot{\mathbf a}\cdot\mathbf v$ when $[\mathbf v\cdot\mathbf a]=0$. Total derivatives stay free. Uniform acceleration has zero Lorentz-Dirac force and nonzero far flux (Schott term).

The author's formulas agree with these, including all numerical factors.

## Answers to the pressed points

1. **Rate.** Factors, $\kappa$ powers, retarded time and emission-time meaning are correct.
2. **Born-Infeld.** The power really changes at first order in $1/b^2$. At a turning point of $s(t)$, $P/P_{d}=1+5W/(3\pi b^2s^3)$, with $P_d=|\ddot{\mathbf d}|^2/6\pi$ (units $\varepsilon_0=c=1$). Regime: shell radius well above the Born-Infeld radius $\sqrt{q/4\pi b}$ (so the expansion holds), $s\gg R_s$, $\omega s\ll c$ with $(\omega s/c)^2\ll W/b^2s^3$. The countermodel is sound. It depends on $\mathbf d$ meaning the dipole of the charge put in; with the dipole of $\varepsilon_0\nabla\cdot\mathbf E$ the formula still holds.
3. **Shell.** Exact for every path of period $T$ with speed below $c$, also relativistic. It is rigid in the laboratory frame, not Born rigid. More than zero power: all harmonics $n\ne0$ vanish everywhere outside the region swept by the shell (sphere mean of $e^{ik|x-y|}/|x-y|$). A static field remains. The path must be periodic.
4. **Lowest moment.** Correct and consistent with R265/FR44. The boxed quadrupole factor $1/80\pi\varepsilon_0c^5$ is correct for $Q=\int\rho(xx-\delta r^2/3)$.
5. **Reaction.** Average identity, covariant term (the coefficient $-3/2$ is right) and uniform acceleration are correct. See findings 3, 4, 7.
6. **One radiator, other field.** See findings 2 and 6. The two ONF verdicts concern two different statements and are both correct as statements.
7. **Half advanced, standing wave.** Correct, including the threshold $\omega^3d_0/6\pi\varepsilon_0c^3$.
8. **Experiment.** PDF opened and converted to text. Table 1 and the sentence "agree (< 3%)" are as reported. The bare row is $10/287=3.5\%$ ($3.4\%$ of the measured value), so the paper's own sentence does not hold for it. The paper gives no uncertainty and no explanation. It tests the relativistic transverse formula $\gamma^4$, not any slow formula. Other sources: abstracts of Nielsen et al., de Almeida and Saa, and Gralla et al. agree with what is claimed.

## Findings

1. **ERROR.** Row "one massless vector field with gauge symmetry ... (VEC, LGT, GAU): NEEDED". The only countermodel (massive light) drops masslessness and gauge symmetry together. It does not show that GAU or VEC is needed with the other kept. R249 F01 §4 says that in the quadratic two-derivative family bounded energy and masslessness already give the identity, so GAU is not independent there. Split the row: LGT NEEDED; GAU REDUNDANT in that family or UNRESOLVED; VEC (one vector) UNRESOLVED or tied to ONF. "Finite $c$" has a separate exit ($c\to\infty$) that the row does not cite.
2. **GAP.** SNG against PNT. F01 states PNT as "the source is a point charge". Then another radiating charge already breaks PNT, and SNG adds nothing. F03 says the equal pair keeps "all premises of F01", which is false under that wording. Restate PNT as "the charge in question is point-like; other sources may exist". Then the SNG countermodel is valid.
3. **ERROR (explanation).** F04 §2: the extra energy "is stored in the field near the charge and returned". For a given path and NIW the Maxwell field is unique and does not depend on $k$. The store must be in the particle's own momentum (its model). The countermodel survives if stated so.
4. **ERROR.** F04 §2: "A magnetic-like force $\mathbf v\times\mathbf h$ is another". It does no work, but for constant $\mathbf h$ it adds momentum $\Delta\mathbf x\times\mathbf h$ between two rest states. That breaks CON (momentum). Delete it, or restrict it.
5. **GAP.** The case table lacks ONF for the average reaction. F04 uses it: with the scalar charge of F03 the reaction work is $\tfrac32$ of the light value at $g=q$. Add a NEEDED row. The short answer also omits it for the back-force.
6. **WORDING.** `premises.json` defines VEC as "... and no other field present". Under that key the ONF countermodel breaks VEC, and ONF for light is part of VEC. Say that VEC is used here without that clause. Also `sources.md` says NIW is a new key not in the file; it is in the file.
7. **GAP.** Row "local force: a model of the near field: NEEDED". F04 shows that balance does not fix the force. It does not show that the missing premise must be a model of the near field. A rule such as "no derivative of the force above $\dot a$" would also remove the countermodel. Say "some further premise" and name the model as one choice. Also "A definite force at each instant also needs a model" in the short answer.
8. **WORDING.** MCP is labelled needed for "rate". The built-in electric dipole breaks only the $q^2a^2$ form; $|\ddot{\mathbf d}|^2$ with the total $\mathbf d$ still holds. A built-in magnet adds a higher-order term, which leads only when $\ddot{\mathbf d}=0$.
9. **GAP.** The short answer is a sufficiency statement but omits flat, open space. F01 uses it and calls curved space UNRESOLVED. Add it.
10. **WORDING.** "Average back-force": only the average work is fixed, not the average force.
11. **WORDING.** F01 §2 cites F04 for "at finite $r$ the flux has extra terms that are total time derivatives". F04 does not show this. Prove it, cite it or drop it.
12. **WORDING.** Case page §4: say the shell is rigid in the laboratory frame only. F05 "percent-level test of $\gamma^4/\rho$": one ring and one energy test the absolute value, not a scaling. The case page should say that the experiment tests the relativistic point-charge formula only and separates none of the listed alternatives.
13. **WORDING.** F04 §3 "a finite bare mass, a local force, no runaway and no early response do not hold together": the bare mass comes from the shell model, the last two from the equation. Separate them. F04 §2 "the local force $\tfrac23$-law" is garbled. The bracket in $P_{E2}$ is not defined there (time average).
14. **WORDING.** F02.py "negative control" $\sin(\pi/2)\ne0$ tests nothing about the model.

A remark, not a finding: for one isolated slow Born-Infeld charge, inversion symmetry makes $\mathbf d_{\rm eff}-q\mathbf X$ vanish at uniform velocity, so the correction likely starts with higher time derivatives. This is a heuristic. UNRESOLVED remains the right verdict.

## Verdicts on the premise rows

| row | author | review |
|---|---|---|
| VEC, LGT, GAU, finite $c$ | NEEDED | agree for LGT only; GAU, VEC not shown (finding 1) |
| LIN, slow source | NEEDED | agree |
| LIN, point charge | UNRESOLVED | agree |
| BND | NEEDED | agree |
| DIM | NEEDED | agree (frequency power only) |
| MCP | NEEDED | agree for the point-charge form (finding 8) |
| NIW | NEEDED | agree |
| PNT | NEEDED | agree |
| STA | NEEDED | agree (the shell shows that small size is needed; slowness follows from the $\gamma^6$ formula) |
| slow motion, point charge | REDUNDANT | agree, proof complete |
| SNG | NEEDED | agree after PNT is restated (finding 2) |
| CHG | REDUNDANT | agree |
| REL | REDUNDANT | agree (contained in Maxwell's equations) |
| ONF, light output | REDUNDANT | agree |
| ONF, total loss | NEEDED | agree (finding 6) |
| ACT, TWO, FLT | UNRESOLVED | agree |
| CON | NEEDED | agree |
| NDR | NEEDED | agree |
| ONF, average reaction | missing | add, NEEDED (finding 5) |
| local force: model of the near field | NEEDED | some further premise is needed; this particular one UNRESOLVED (finding 7) |
| local force: which model | UNRESOLVED | agree |

## Verdict

CONDITIONAL is the right outcome. The formulas are correct. Before the case page is final, fix findings 1 to 5. The weakest step is the premise bookkeeping of the first row, and then the reaction statements of F04 §2.

## Second round

2026-12-24. Read: the revised F01-F05, F02.py, RUN-001, sources, [FR50](../../reconstruction/FR50.md), [P160](../../papers/P160/paper.pdf) (text of all pages and final equations), registry. `check.py` passes. [review_independent.py](review_independent.py) has checks 8-10. The first round above is unchanged, but I retract one of its verdicts (REL, item A).

### Answers

1. **Scalar light.** The rejection is right. With the same static strength, $P=q^2a_\mu a^\mu/12\pi\varepsilon_0c^3$, half. The model keeps relativity, masslessness, finite speed, linearity, positive energy, dimension, NIW, PNT, SNG, action and two derivatives. The particle's $q$ is constant. There is no conserved current: $\int\rho_s=q/\gamma$. That is allowed, because CHG is not an independent premise; it follows from the vector field and its symmetry. MCP holds only in the reading "coupling through the charge alone". VEC: NEEDED, accepted.
2. **Gauge symmetry.** Not redundant given the listed premises. Relativity is missing from them. See item A. R269 (reviewed) lists REL as NEEDED for exactly this statement, and also "all states admitted" and "no other field".
3. **$d(v^2\mathbf v)/dt$.** Right. Its work is $d(3v^4/4)/dt$. So my first-round remark that an order limit alone would remove the countermodel was wrong without covariance. It is a legitimate counterexample for periodic motion: a velocity dependence of the particle's momentum. Its impulse is $[v^2\mathbf v]$, so between different end speeds the store does not return (NDR), and it is not Galilei or Lorentz covariant.
4. **Stored momentum.** Complete under its stated assumptions. A covariant vector built from $u$ and $a$ alone is $f(s)u+h(s)a$. For $s>0$, $\dot s$ is independent of $s$, so $h=0$ and $f'=0$. The condition $u\cdot dB/d\tau_p=0$ is not an extra premise: the external Lorentz force and the Lorentz-Dirac combination are both orthogonal to $u$. It does rest on the imported Dirac balance.
5. **Finite speed.** UNRESOLVED, not NEEDED. At $c\to\infty$ the formula $q^2a^2/6\pi\varepsilon_0c^3$ gives zero, which is what the model radiates. The formula does not fail. Only "the loss is nonzero" fails. Several kept premises hold only vacuously. R265 F04 §8 declined to use this model for that reason.
6. **Average reaction.** The three rows are correct. The uniform-acceleration text in F04 §4 is correct for Lorentz-Abraham-Dirac. The unqualified "no reaction force" elsewhere is not (item C).
7. **Case page and paper.** Item A affects the short answer and the abstract. Items B-E below.

### First-round findings

| finding | state |
|---|---|
| 1 bundled field row | partly: split done; VEC rejection accepted; GAU not resolved (A); FIN open (B) |
| 2 PNT and SNG | resolved |
| 3 stored energy | resolved |
| 4 $\mathbf v\times\mathbf h$ | resolved |
| 5 ONF for average work | resolved |
| 6 VEC clause, NIW | resolved |
| 7 further premise | resolved; rejection accepted |
| 8 MCP | resolved |
| 9 flat space | resolved in FR50; the P160 abstract still omits it (D) |
| 10 average work | resolved |
| 11 finite radius | resolved |
| 12 shell and experiment | resolved |
| 13 wording | resolved |
| 14 empty control | resolved; the three radii give $1$, $4/\pi^2$, $0$ |

### Remaining items

- **A. ERROR** (F01 §1 and §4, FR50 table and short answer, P160, registry A01, RUN-001): relativity is not in the premises. The family $-\frac\alpha4F^2-\frac\beta2(\partial\cdot A)^2-\frac\gamma2A^2$ is the Lorentz-invariant one. Countermodel: $L=\frac12\dot{\mathbf A}^2-\frac{c_T^2}2(\nabla\times\mathbf A)^2-\frac{c_L^2}2(\nabla\cdot\mathbf A)^2+\frac12|\nabla A_0|^2-\rho A_0+\mathbf J\cdot\mathbf A$, $A_0$ auxiliary (units $\varepsilon_0=1$). It is a vector field, massless, linear, with finite wave speeds, positive energy, Coulomb static force, two derivatives, an action, three dimensions, charge coupling and retarded waves. It has no gauge symmetry. A slow point charge radiates
  $$P=\frac{q^2a^2}{6\pi c_T^3}\Big(1+\frac{c_T^3}{2c_L^3}\Big).$$
  Even with one cone, $c_L=c_T$, this is $\tfrac32$ of the rate. So: GAU is not redundant without REL; REL is NEEDED for the rate; and the short answer's list is not sufficient. The row "REL redundant, given Maxwell's equations" covers only the invariant form. Used with the GAU row it is a loop, which the plan forbids. Fix: add REL to the premises, with a NEEDED row for the rate and this witness. Name it in the short answer ("the laws are the same for all inertial observers") and in the abstract. In the GAU row add REL and "all states admitted" (ALLS), and state "no other field" as R269 does. My first-round "REL: agree" missed this.
- **B. GAP** (FIN row; F01 §4; P160): mark UNRESOLVED, or restate the result as "needed for a nonzero loss". The key FIN in `premises.json` means "a finite invariant speed exists", which is part of relativity. FR50 uses it for "light's speed is finite".
- **C. GAP** (FR50 §4; F05 §2 table): "uniform acceleration: no reaction force" holds in the Lorentz-Abraham-Dirac model only. The page itself calls the local force unresolved, and the countermodel $G^\mu$ is not zero there. Move "in the Lorentz-Abraham-Dirac model" to the start of the sentence.
- **D. GAP** (FR50 short answer; P160 abstract): the derivation also uses an action with at most two derivatives (ACT, TWO, both UNRESOLVED). The short answer names only flat, open space. The abstract names neither.
- **E. WORDING** (FR50 short answer): say "A charged shell of a special size, moved periodically". "Very slow oscillations" should be "oscillations below a threshold frequency set by the mass". "Couples only through its charge" should be "has no built-in dipole or magnet". "Back-force" should be "the force of its own radiation on it".
- **F. WORDING** (F04 §2): state the domain of the $v^2\mathbf v$ example (periodic motion or equal end speeds), that the momentum sits in the particle, and that it is not covariant. State that $\dot s$ is free where $s>0$ and where $u\cdot dB=0$ comes from.
- **G. WORDING** (F01 §4, scalar witness): the list of kept premises omits MCP (in its restated sense), ACT, TWO, SNG and FLT. Say that current conservation goes with the vector field.

### Verdict rows that change

| row | author | review |
|---|---|---|
| REL, rate | absent | add, NEEDED (two-speed witness) |
| GAU | REDUNDANT | REDUNDANT only with REL, ALLS and no other field added to the list |
| FIN | NEEDED | UNRESOLVED |
| VEC | NEEDED | agree |

All other rows: agree. Outcome CONDITIONAL stands.

### Weakest step

The premise list of the field itself. The formulas are right. The claim of which premises suffice is not, until relativity is in the list.
