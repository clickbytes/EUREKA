# R274 review

Independent reviewer, separate worker. F01–F04 were derived from [PLAN.md](PLAN.md) before the notes were read. Checks: [review_independent.py](review_independent.py) (`.venv/bin/python experiments/R274/review_independent.py`). The author's `check.py` also passes. Internal review, not peer review.

## Own derivation, before reading

- F01: equidistant point by the intermediate value theorem, then sphere transitivity. Isotropy read on directions needs a chain of small midpoints. Two centres suffice unless each is fixed by the other's rotations.
- F02: with finite $c$, two different rotation groups generate the Lorentz group, then shifts. With $K=0$ boosts still follow and time shifts do not.
- F03: scalar couplings constant, vectors zero, symmetric tensors a constant times the metric.
- F04: isotropy about every point contains ISO and space HOM, and needs flatness to give shifts. No saving expected.

The mathematics agrees with the notes in all main results.

## Findings

**1. ERROR · F03, FR51 (graded medium).** The model $\partial_t^2u=\nabla\cdot(c^2\nabla u)$ does not satisfy the weakened premise "no preferred direction in the coefficients at each point". Expanded, it is $c^2\nabla^2u+\nabla(c^2)\cdot\nabla u$. The first-order coefficient is a nonzero vector. Repair: use $\partial_t^2u=c(\mathbf x)^2\nabla^2u$, whose only coefficient is $c^2\delta_{ij}$. For $c^2=1+x^2$ it is invariant under the full rotation group about no point (checked). Alternatively, weaken the premise to the principal (second-order) coefficient only and say so. The verdict NEEDED survives either repair. The glass sentence needs the same care: in graded glass the index gradient is a local preferred direction.

**2. ERROR · F04, FR51 (price of FR06).** "HOM can be traded in FR06" is wrong for the case's premise list. FR06 has HOM twice: directly, and through BOO → FR02. F04 itself says that FR02's HOM cannot be traded. So HOM does not leave FR06. ISE and FLT enter. ISO, also inherited through FR02, is implied by ISE; FR02's derivation can use it from ISE, but the note never says so. As entries are listed the change is +2. It is +1 only if ISO is struck as implied, and 0 only if ISE and FLT are also written as one, which the note's own "one stronger entry" reading does not cover. "The total rises by one, or stays" is therefore not established for FR06. The same table row "total +1 (same if bundled)" should be corrected, and `F04.py` should test what remains after the trade. FR12 and FR24 are not affected: HOM is only direct there.

**3. GAP · F04 (FR24, FR12).** FR24 has no BOO or REL entry. Its Lorentz invariance sits in FIN and ONE. The step "time HOM follows from boosts already listed" should name them. FR12 needs only one kind of translation. Time translation alone needs no flatness of space, so "their HOM carried flatness" is true of FR12 only for the space-translation route. In FR06 and FR24 flatness is also part of the stated framework (fields in $3+1$ with the flat signature form). The ledger text of HOM, "homogeneous", does not by itself contain flatness (F01, Limits). The claim "carried" holds for how the cases use HOM, as shifts, and the page should say it that way. CNX is a new key and is not counted in the price; in flat $\mathbb R^D$ it is automatic, which should be said.

**4. GAP · F02, FR51 (Galilean countermodel).** "Not time-shift invariant if $g$ is not constant" is false under the note's own definition ("the map takes solutions to solutions"). For $g=g_0e^{t/\tau}$ the map $\psi(t,x)\to e^{s/2\tau}\psi(t+s,x)$ takes solutions to solutions (checked). Choose a generic coupling, for example $g=g_0(1+t^2/\tau^2)$, for which no constant rescaling works (checked). Other field maps were not classified. The verdict NEEDED survives. `F02.py` does not check the Galilean covariance of this model; the independent check does, in one space dimension.

**5. GAP · F01, FR51 (completeness).** The metric-space proof is complete: $d(m,p)=d(m,q)$ exists by the intermediate value theorem, and ISE is exactly transitivity on that sphere, connected or not, in one symmetry. But ISE is that strong form. A physicist reads "no preferred direction" as transitivity on directions. The note proves directions ⇒ spheres only with completeness (Hopf–Rinow), then lists completeness as REDUNDANT. It is redundant for the direction form too, but the proof is missing. Supply: in a convex normal neighbourhood take the midpoint $m$ of a short geodesic $pq$; a symmetry fixing $m$ that reverses the direction swaps $p$ and $q$; chain over the connected manifold. This gives homogeneity, and completeness follows. Only one direction of the claimed equivalence "ISE is the same as direction transitivity" is shown (the converse is easy through the exponential map).

**6. GAP · F03 (scalar coupling in curved space).** "No smoothness and no flatness is used" needs a space in which the rotations about each point exist and act transitively on spheres (geometric ISE). The law premise alone says nothing if the space has no such rotations.

**7. GAP · F03 and FR51 table, "flat space, for two centres to suffice".** The model $\cos\chi$ on $S^3$ uses antipodal centres. Those are exactly the mutually fixed pair of F01 theorem 2. By that theorem any pair that is not mutually fixed gives a transitive group, hence a constant coupling, in curved space too. So the row is NEEDED only against this premise list. It should read "flat space, or centres not fixed by each other".

**8. GAP · F02 (premise ISV and de Sitter).** ISV is defined as $x\to p+R(x-p)$ on $\mathbb R^4$. The de Sitter row and the $K=0$ rows use other definitions of "rotation in the rest frame". The notes should state the curved and Galilean forms as separate premises. The REDUNDANT verdict for finite $c$ (equal moving frames) compares the Lorentz and the Galilean form; it covers $K>0$ and $K=0$, so it assumes $K\ge0$. Key MET in the ledger means "all matter follows one metric", not flat $\mathbb R^4$ with $\eta$; key FLT means flat space, not flat space-time.

**9. GAP · F01, F02 (one missing line).** "Differences span $\mathbb R^4$, so all shifts are obtained" (and the same for space) goes from a linear span to a generated group. No continuity of the law is used, so say why: sums of a few such differences fill an open set, and a subgroup with interior is everything.

**10. WORDING · F05.** "Isotropy about every comoving observer of one flow gives homogeneous space" (R245) is a local statement: R245 uses local isometries. Say "locally homogeneous", in line with this run's own F01.

**11. WORDING · FR51 short answer.** It never says that the moving frames become equivalent (boosts), which is half of the question in F02. "Time is different. It needs ..." does not say what "it" is. The time statement holds under flat space-time; "straight shifts need flat space-time" reads as a side remark, not as a premise of the two-observer result. Both observers must have the symmetry at both events. "Coupling ... constant" means a scalar or symmetric coefficient. Otherwise the answer is readable, names the NEEDED premises in plain words, and claims no novelty or confirmation.

**12. WORDING · F02.** "Two observers and two events suffice" is correct but not minimal: $(u,p)$, $(u',p)$, $(u,q)$ already give all of the Poincaré group when $q-p$ is not along $u$ (checked). No claim of minimality is needed.

## Points pressed and found sound

- Theorem 1 (F01) is correct. Theorem 2 is correct, without completeness, given the cited properness of the isometry action. It also works for any $D\ge2$ with $SO(D)$.
- Flat Klein bottle × line: locally isotropic at every point, not globally isotropic, not homogeneous. It breaks only the word "whole".
- Two spheres: a metric space, ISE holds, not homogeneous. It breaks only connectedness.
- Two-pole sphere: smooth at both poles ($f$ is odd about each), non-constant radial curvature.
- F02 theorems 1 and 2, and the countermodels for the second observer and the second event.
- Overlap with FR27/R245 F01 is declared and not claimed again.
- Lange et al.: the two quoted numbers agree with the abstract page (read through a fetch tool).

## Verdict per premise row (FR51 table)

| row | review |
|---|---|
| ISE at every point | NEEDED: accepted |
| symmetries of the whole space | NEEDED: accepted |
| space in one piece | NEEDED: accepted |
| dimension three, smoothness, completeness | REDUNDANT: accepted for metric-space ISE; direction form needs finding 5 |
| $D\ge3$ for curvature isotropy | NEEDED: accepted (local conclusion; Schur not re-proved) |
| second centre | NEEDED: accepted |
| centres not mutually fixed | NEEDED: accepted |
| second observer | NEEDED: accepted |
| second event or non-meeting worldlines | NEEDED: accepted |
| finite $c$ for time | NEEDED: accepted after replacing $g$ (finding 4) |
| finite $c$ for equal moving frames | REDUNDANT: accepted for $K\ge0$ with the Galilean form of ISV (finding 8) |
| flat space-time for commuting shifts | NEEDED: accepted, with finding 8 |
| the rotated law is the same law | NEEDED: accepted only after repairing the model (finding 1) |
| two centres for a law | NEEDED: accepted |
| $D\ge2$ for two centres | NEEDED: accepted |
| flat space for two centres | narrow (finding 7) |
| flatness, smoothness for constant coupling | REDUNDANT: accepted with geometric ISE (finding 6) |
| price paragraph | not accepted for FR06 (finding 2) |

## Weakest step

The price (F04). It is bookkeeping, not proof, and it is wrong for FR06 as the premise list stands. Among the mathematical steps, the weakest is the graded-medium countermodel.

## Not checked

Schur's lemma, Hopf–Rinow, Myers–Steenrod, van Dantzig–van der Waerden, Whitehead's lemma and maximality of $SO(3)$ in the Lorentz group (standard, sources not opened). The de Sitter curvature was not recomputed independently. The F04 rows for cases other than FR06, FR12 and FR24 were not checked against their case pages. FR08, FR16, FR28, FR35, FR39, FR40, FR45, FR46, FR48 and FR50 were not opened. R221, R226 and R227 evidence was not re-reviewed. Sibling modules were not opened.

## Second round (2026-12-24)

Same reviewer. Read: the revised notes F01–F05, RUN-001, `check.py`'s output, the four author checks, [FR51](../../reconstruction/FR51.md), and [P163](../../papers/P163/paper.pdf) (source, all eight pages, registry, final equations). [review_independent.py](review_independent.py) was extended and passes, also inside `check.py`. The first round above is unchanged. **No ERROR remains.**

### The points asked

1. **New models.** The wave equation $u_{tt}=c(\mathbf x)^2\nabla^2u$ has no coefficient with a direction, lives on flat space, and is invariant under the full rotation group about no point. It breaks only exact invariance. The pair force with $k=k_0(1+t^2/\tau^2)$ is kept by the Galilean rotations of every observer about every event (checked again, including the time dependence of $\mathbf x_w$). No shift $s\ne0$ keeps it. A constant linear map of the positions does not help, since it cannot change $k$. It breaks only the finite speed, within the Galilean form of the list (item G1).
2. **Direction form without completeness.** The proof is complete. The midpoint symmetry reverses a geodesic of a convex neighbourhood, so orbits are open, and connectedness leaves one. The span-to-group step is also complete: the sum map has full rank somewhere, so the group has an interior point (rank checked for $d$ timelike, null and spacelike).
3. **Three settings and FLS.** The Lorentz, Galilean and curved forms of ISV are now stated separately. FLS is a new key with its own meaning. One residue, G1.
4. **Recount.** Recomputed from `premises.json`: FR06 14 → 16, FR12 6 → 7, FR24 12 → 13, and 17 → 19 with the boost entry. All agree. HOM stays in FR06. I accept the reason for not striking ISO: the ISO that FR06 inherits is the reflection of the family of frame changes (R221/F01, premise P), which ISE does not give. This corrects my first-round remark that ISE implies it. R239/F01 does use BOO, which the FR24 row does not list. That mismatch is for the coordinator.
5. **Page and paper.** The short answer is right and names every NEEDED premise. It says what follows for moving frames. Neither page nor paper claims novelty or confirmation. I found no claim beyond the evidence. The paper ends in its equations, with references before them.

### First-round findings

| finding | status |
|---|---|
| 1 graded medium | resolved |
| 2 price of FR06 | resolved |
| 3 FR24, FR12, flatness | resolved |
| 4 Galilean model | resolved |
| 5 direction form | resolved |
| 6 curved couplings | resolved |
| 7 flat space for two centres | resolved |
| 8 ISV and keys | resolved, except G1 |
| 9 span to group | resolved |
| 10 "locally homogeneous" | resolved in F05 and P163; one place left, W6 |
| 11 short answer | resolved; smaller points in W2 |
| 12 three pairs | resolved |

### Remaining items

**ERROR.** None.

**GAP**

- **G1 · F02, FR51, P163.** FLS is defined with $\eta={\rm diag}(-c^2,1,1,1)$, so it presupposes FIN. The Galilean countermodel cannot "keep FLS". It keeps a flat Galilean space-time, which is not stated as a premise. Add one sentence: at $K=0$, FLS is replaced by flat Galilean space-time, as ISV is replaced by its Galilean form. No verdict changes.

**WORDING**

- **W1 · FR51 box.** The displayed implication is false without ISE. Add "(ISE)" to the condition. The final equations carry it in the heading.
- **W2 · FR51 short answer.** "A symmetry of the whole space turns any direction into any other" should add "while keeping that point fixed". "Two centres are enough" does not say for what, or what a centre is. "Flat space always does this" reads better as "In flat space any two different points do". "Paths that never meet can replace the two events" does not say whose paths. "Each sees ... around two separate events" means the same two events for both. "Straight shifts" means shifts that can be done in any order.
- **W3 · P163 theorem 4.** State $u\ne u'$ again. With $u=u'$, parallel lines never meet and give only dimension 6, as the paper's own verification lists.
- **W4 · final equations.** The F02 heading omits the premise itself, invariance under the rest-frame rotations. "$K=0$: ... no time shifts" should read "time shifts do not follow". The F04 heading and the registry say "HOM replaced", but in the light case HOM stays.
- **W5 · F04, P163.** "ISE is stronger than ISO" holds for ISO used about one place. It is not shown for the ISO of FR02, as F04 itself says further down. Say which ISO is meant.
- **W6 · F02, "Geometry without assuming flatness".** "Homogeneous space, no law for time" should read "locally homogeneous".

### Verdicts, second round

All rows of the FR51 table are accepted, with G1 as the stated condition on the two finite-speed rows. The price paragraph is accepted. **Weakest step:** the price count, because it depends on how the ledger rows are written (FR24 gives 13 or 19). Among the proofs, Theorem 2 rests most on cited results that were not opened.

Not checked, as before: the cited standard theorems; the F04 rows for cases other than FR06, FR12 and FR24; sibling modules.
