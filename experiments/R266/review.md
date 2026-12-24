# R266 FR45. Independent review

2026-12-24. The derivation in part 1 was written from `PLAN.md` before the author's notes were read. Exact checks are in [review_independent.py](review_independent.py). No simulation.

## 1. Reviewer's derivation

**F01.** $d(x\times v)/dt=x\times a$. So vector areal velocity is constant exactly when $a\parallel x$. An inverse-square pull gives a conic with a focus at the centre, through $A=v\times h-\mu\hat x$. Then $T^2=4\pi^2a^3/\mu$ with $\mu=G(M+m)$. One constant for all planets needs equal fall and $m\ll M$. The second law holds for every central force (flat space, Newtonian motion).

**F02.** Circle: $h^2=r^3f$ with $f$ the inward pull. Small oscillation: apsidal angle $\pi/\beta$, $\beta^2=3+rf'/f$. All near orbits closed forces $\beta$ rational, continuous, so constant, so $f=cr^{\beta^2-3}$ on every radius. The next order in the amplitude $A$ is $\Phi=(\pi/\beta)[1+(1-\beta^2)(4-\beta^2)A^2/24]$. So $\beta=1$ or $2$. A vacuous case must be excluded: with no bounded oscillating orbit every law passes.

**F03.** $\dot A=(r^2f-\mu)\,d\hat x/dt$. So $A$ is conserved on all orbits exactly for $f=\mu/r^2$. A class of vectors must be fixed, since any central force has local or branched constants. Closure does not need $A$ (Hooke).

**F04.** $\Delta\omega=(\mu e)^{-1}\oint r^2\,\delta f\cos\nu\,d\nu$. Curved space with the flux law keeps closure. A uniform magnetic field closes every orbit without a central force.

**Converse.** A conic with a focus at O is planar through O, so in three dimensions $a\parallel x$ and then $\mu=-\lambda r^3=h^2/p$ is constant. In two dimensions this argument is empty, and a separate calculation is needed (finding 3).

## 2. Comparison and findings

The main results agree: F01 laws, the converse in three dimensions, F02 Steps 0, 1 and Route A, the precession table, the relativistic and curved-space formulas.

**Checked and found correct in F02.** Step 0: $g=r^3f$ is $C^1$ from $\mathbb R$ to $\mathbb R$, so Sard applies; a regular value $h^2$ in an interval gives a minimum with $U_h''>0$. Step 1: $f\in C^1$ makes $U_h\in C^2$, which is all that the limit $\Phi\to\pi/\beta$ and the continuity of $\Phi$ use. No third derivative is needed there. A continuous function with countably many values on a connected set is constant. $J$ is open and closed in $(0,\infty)$, so the power law holds at all radii. Route A uses Taylor terms only after $f$ is known to be a power. No error found.

### Findings

1. **ERROR. "Equal areas: CLS NEEDED" is false.** (Case page table and short answer: "with no other body"; F01 "RAD or CLS removed".) Given RAD, $\dot h=x\times a=0$ whatever the source. The thin uniform cloud that F01 itself uses, $\delta f=kr$, breaks CLS, keeps RAD and keeps equal areas. The uniform field breaks RAD and CLS together, so it is not a countermodel for CLS. Correct verdict: CLS REDUNDANT for areas. RAD stays NEEDED. Split the row.

2. **GAP. "All bound starts" can be empty.** The theorem assumes an open set of velocities at *every* point and time. F01 then says that "all bound starts" is enough because bound orbits are plentiful "when $\mu>0$". That assumes the result. For $a=+x/r^5$ no orbit is bound, so "all bound starts give focus conics" holds emptily, and the law is not an inverse square. The same is true of $a=0$. State the premise as: at every point and time, an open set of starts lies on focus conics. Or add attraction with that form. Fix the case page phrase "for every bound start".

3. **GAP (the open item can be closed). The two-dimensional converse holds without a central force.** Write $a=-g\hat x+\tau\hat\theta$ and $(u,w)$ for the radial and transverse velocity. A focus conic is $\hat x-\lambda Jv={\rm const}$, with $J$ the quarter turn. Its derivative gives $\lambda=-w^2/[r(gw+\tau u)]$ and $\dot\lambda=-\lambda\tau/w$. Consistency is a polynomial identity in $(u,w)$. Its coefficients give in turn $3r\tau^2=0$, $r\,\partial_rg=-2g$, $\partial_\theta g=0$, $\partial_tg=0$. So $a=-\mu\hat x/r^2$ with constant $\mu$ (part 2 of the script). The reviewer's result needs the same independent check before use.

4. **GAP. "Every bounded orbit closes" is stronger than the proof uses.** Step 1 and Route A use only orbits near the stable circles. So the theorem holds if, for every stable circle, all nearby bounded orbits close (with the existence premise). Far orbits and Route B are not needed. The $r^{-11/4}$ model correctly shows that *some* closure premise is needed, but the case page says "Every bounded orbit closes, not only the circles ... at all radii" as a need. Say: orbits near the circles must close; closure of the circles, or of the linear approximation, is not enough.

5. **ERROR. The Mercury reading uses the wrong fit and misdescribes it.** (Opened here: the NTRS PDF, same sha256.) The value $\beta-1=(-1.6\pm1.8)\times10^{-5}$ is the fit *constrained by the Nordtvedt relation* $\eta=4\beta-\gamma-3$. Its small error comes largely from that relation, that is, from a test of equal fall of self-gravitating bodies, not from the perihelion advance alone. So "Neither tests equal fall" is wrong for this number. The paper states that the unconstrained fit gives $\beta-1=(-1.43\pm1.47)\times10^{-4}$, $J_2=(2.10\pm0.15)\times10^{-7}$, with near-unity $\beta$–$J_2$ correlation. Quote that value, or both. The conclusion survives: with $\gamma=1$ the advance factor $(4-\beta)/3$ is 0 at $\beta=4$ and $1/6$ at $\beta=7/2$. Also say that the two excluded rows are not metric theories: they are excluded as values of the advance, mapped onto $\beta$, with $J_2$ and $\gamma$ held by the model.

6. **WORDING. The S2 bound.** Opened here (arXiv PDF 2004.07187): $f_{SP}=1.10\pm0.19$ (MCMC error 0.21), $\delta\varphi\approx12'$, $e=0.884649\pm0.000066$ (Table E.1). So nothing need be dropped. Replace "eccentricity from memory" and "abstract read" with the table and value. The bound $2\times10^{-4}$ is for a change of power *on top of* general relativity, is one standard error, and is centred on $0.10$, not zero: the interval is about $-0.7\times10^{-4}$ to $2.4\times10^{-4}$. Say so.

7. **WORDING. Short answer.** "Closed orbits alone leave two central laws" overclaims: they do so only with the other premises. "Reading $1/r^2$ back" omits Newtonian motion and flat three-space (also missing from the table rows "from conics"; the theorem uses both). "Open set of starts" is not readable without the project. After finding 1, remove "with no other body" from equal areas.

8. **WORDING. F05 road 2** omits the velocity-independence premise, which the table rightly marks NEEDED. Without it $\mu(h^2)/r^2$ passes.

9. **GAP, small. Third law and STA.** For a step in $\mu(t)$ the third law holds before and after the step. It fails only if periods from different epochs are compared. During a change no orbit is periodic, so the law has no subject. Say which of the two is meant. The verdict is fair in the first sense only.

10. **WORDING. The STA countermodel of F02** keeps a linear force and varies only its strength. It shows that the constant $k$ needs a static law, not that the radial shape does. The row "$C^1$ on all radii, and closure at all radii" removes only closure at all radii; $C^1$ is kept.

11. **WORDING. The curved-space rows depend on the reading of INV.** "FLT NEEDED" for the ellipse uses $\mu/r^2$ with geodesic distance. With the flux law $\mu/S^2$ (also an FR08 reading) the orbits close. Say that INV means the distance law here.

12. **WORDING.** (a) F02: with no sign assumed, a repulsive core allows bounded radial orbits, so "radial orbits are excluded" is not implied by the definition of bounded; the proof is unaffected. (b) F02 Step 0: a bounded orbit may also leave a circle and return to it (homoclinic); the minimum still exists. (c) F04: "magnetic fields destroy closure in general" — a uniform field alone closes every orbit, not about O. (d) F02 ISO model in three dimensions: state a direction function with no dipole part on any great circle, for example $1+(n_x^2-n_y^2)/4$. (e) The tag STA in `premises.json` reads "the sources are static or slow", which is not "the force does not depend on time".

## 3. Verdict on each premise row

| row | author | reviewer |
|---|---|---|
| areas: RAD | NEEDED | agree |
| areas: CLS | NEEDED | **disagree: REDUNDANT given RAD** (1) |
| areas: NWT | NEEDED | agree |
| areas: FLT | NEEDED | agree (sphere: area rate $\ell/(1+\cos r)$) |
| areas: INV, attraction, BOU, XPO, STA, ISO, PFF, LPL | REDUNDANT | agree |
| ellipse: INV | NEEDED | agree |
| ellipse: NWT | NEEDED | agree, for the Coulomb-like model |
| ellipse: FLT | NEEDED | agree, with INV as a distance law (11); $\beta^2=1+\tfrac23r^2+\dots$ confirmed |
| ellipse: STA | NEEDED | agree |
| ellipse: CLS | NEEDED | agree |
| ellipse: BOU | NEEDED | agree |
| ellipse: attraction, PFF, LPL | REDUNDANT | agree |
| third law: PFF | NEEDED | agree |
| third law: LPL | NEEDED | agree, for one constant |
| third law: INV | NEEDED | agree |
| third law: STA | NEEDED | conditional (9) |
| third law: CLS | NEEDED | agree |
| third law: NWT, FLT | NEEDED | agree |
| conics: focus at the Sun | NEEDED | agree |
| conics: all bound starts | NEEDED | agree that it is needed; the premise must not be vacuous (2) |
| conics: XPO | NEEDED | agree |
| conics: STA, RAD, ISO, equal areas | REDUNDANT | agree; also in two dimensions (3) |
| two laws: closure of every bounded orbit | NEEDED | some closure is needed; far orbits are redundant (4) |
| two laws: existence of bounded non-circular orbits | NEEDED | agree |
| two laws: at all radii | NEEDED | agree |
| two laws: ISO | NEEDED | agree |
| two laws: XPO | NEEDED | agree |
| two laws: STA | NEEDED | agree in the narrow sense (10) |
| two laws: FLT | NEEDED | agree |
| two laws: RAD given ISO, XPO, three dimensions | REDUNDANT | agree |
| two laws: action, attraction, dimension | REDUNDANT | agree |
| two laws: NWT | UNRESOLVED | agree |
| two laws: $C^1$ | UNRESOLVED | agree |
| extra vector, for closure | REDUNDANT | agree; "exactly $1/r^2$" holds for the form $v\times h-\lambda(r)\hat x$, which should be stated |

## 4. Weakest step

The experiment (finding 5): the headline number rests on a prior that the page does not name. In the mathematics, the weakest point is the wording of the "all bound starts" premise (finding 2). The proofs of F02 hold.

## Second round

2026-12-24. Read: the revised notes, the case page, `papers/P155` (source, registry, final-equations image) and the run record. The first round above is unchanged. New checks are in parts 8 to 10 of [review_independent.py](review_independent.py).

### A. The restated two-law theorem

It holds. Step 0 uses only the existence premise, no closure. Step 1 uses closure only in small boxes above the stable circles of $J$. Those orbits start close to the circle, so (near) covers them. Neighbouring boxes overlap, so $\beta$ is constant on $J$; then $J=(0,\infty)$ as before. Route A uses only small oscillations. Route B is now marked as needing closure of every bounded orbit. No step still uses far closure without saying so.

### B. Constant mass through $F=m(r)a$

The model keeps flat space, a position-only, static, isotropic $C^1$ force, existence and closure. Closure is not empty: the orbits are Kepler's. What fails is only a statement about $F$. The pull **per unit mass**, $F/m(r)$, is still $\mu/r^2$. The case page defines $f$ as the inward pull per unit mass, and Theorems 1 and 2 are about acceleration. So the displayed result does not fail. The verdict is acceptable only for the restated conclusion "the force is inverse square or linear". The model also postulates $F=m(r)a$: with $d(mv)/dt$, or with the Lagrangian $\tfrac12m(r)v^2-V$, the acceleration would depend on velocity. Finding 13.

### C. The static row, $k(t)x$

NEEDED is justified. The model closes **every** bounded orbit (period $2\pi$), and such orbits fill an open set. So it keeps closure in the strongest form, not only emptily, and keeps existence, isotropy, position dependence and Newtonian motion. It breaks the conclusion because $k$ is not constant. "No circles, so (near) holds emptily" is true but is the wrong reason to give. It shows nothing about the radial shape, as the notes now say. Finding 14.

### D. Flat space in the converse

Fair, and UNRESOLVED is not required, because the row states which meaning of "conic" it uses. The meaning can be made intrinsic. The spherical curve $d(x,O)+d(x,F_2)={\rm const}$, a conic with foci O and $F_2$, obeys $\cot r=A+B\cos\theta$ (and $\coth r=A+B\cos\theta$ on the hyperbolic plane; script part 8). So the orbits under $\mu/\sin^2r$ are conics with a focus at O by the two-focus definition too, not only after projection. Adding this removes the impression that the projection was chosen to make the model work. The literal polar curve stays a separate, open question.

### E. Mercury and S2

The numbers agree with the sources opened in the first round: both $\beta$ fits and both $J_2$ values, $\gamma$ fixed at 1, $f_{SP}=1.10\pm0.19$ (MCMC 0.21), $12.1'$, $e=0.884649$, and the interval $(-0.7,\,2.4)\times10^{-4}$. The statements of what they separate are now limited correctly. One small point: the factor $(2+2\gamma-\beta)/3$ need not be quoted from memory, since the GRAVITY paper states it (appendix on the PPN form).

### F. Claims and the short answer

The short answer is readable and names the premises of the first three statements. The last two statements are not complete (finding 15). The paper's theorems are stated with their premises; its abstract and summary lines are shorter than the theorems (finding 16).

### First-round findings

| no. | status |
|---|---|
| 1 | resolved |
| 2 | resolved |
| 3 | resolved; the two-dimensional proof was checked line by line, including $D=gw+\tau u\ne0$ and the coefficient $3r\tau^2$ |
| 4 | resolved |
| 5 | resolved |
| 6 | resolved |
| 7 | partly: "constant mass" replaced "Newton's law" in two statements (15) |
| 8 | resolved |
| 9 | resolved |
| 10 | resolved |
| 11 | resolved |
| 12 | (a) to (e) resolved |

### Remaining items

13. **GAP. Rows "constant mass NEEDED, for the force".** See B. Either reword to "needed to turn the law of acceleration into a law of force", and state that the displayed result about $f$ per unit mass does not fail, or remove the rows from the premises of the displayed results. The same applies to the "from conics" row.

14. **WORDING. Static row.** In F02 say "every bounded orbit closes, so closure holds in the strong sense" in place of "(near) holds emptily".

15. **ERROR. The short answer does not name Newton's law of motion in the last two statements.** "The planet's mass is fixed" is true of a relativistic planet with fixed rest mass. Theorem 2 is proved only for Newtonian motion, and the relativistic case is listed as UNRESOLVED. Write "Newton's law of motion holds", as in the first two statements. Also: Theorem 2 assumes a smooth ($C^1$) law, which the short answer no longer says (an UNRESOLVED premise is still an assumption of the result). "A whole range of starting speeds" should be "starting speeds and directions": the proof needs an open set of velocities (script part 10). "At every place" should add "and time".

16. **WORDING. Summaries shorter than the theorems.** The abstract's sentence on Theorem 2 omits flat space, Newtonian motion, smoothness and all radii; without flat space it is false by the paper's own hyperbolic model. Its sentence on Theorem 1 omits flat space and "at every point and time an open set". The final-equations headings for the converse and the closed orbits, and the README, shorten in the same way. The page says "conditional on the premises named", so name them.

17. **GAP. Registry IDs do not match the paper.** `registry.json` has F01 three laws, F02 converse, F03 closed orbits, F04 extra vector, F05 precession. The paper, its final-equations page and the run use F01 laws and converse, F02 closed orbits, F03 vector, F04 precession. So "P155 F02" names two different results. Fix before the atlas reads it.

18. **GAP. Reference [1] of the paper.** It cites STO at a commit, and the run records that no sibling module was opened. The house rule is to cite only what was opened. Open it, or cite FR08 for the statement about STO and drop [1].

19. **WORDING.** (a) "A single-valued [constant] restates closure" (F03, paper) is asserted and not proved; mark it as a remark. (b) F05 "Anisotropic $\phi(\theta)/r^2$: closed" needs "with no first harmonic". (c) In `premises.json`, CLS means that every participant is listed, not "no other body or field"; the run should use another tag, as it did for FTI. This was missed in round one.

### Verdicts changed since round one

All rows now agree with the reviewer except the two "constant mass" rows, which are acceptable only as statements about force (13). Theorems 1 and 2 and the other counter-models stand. The weakest step is now the constant-mass rows; no proof is affected.
