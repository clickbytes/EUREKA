# R287 · Independent review of FR63

2026-12-24. Reviewer: a separate worker, not peer review. Checks: [review_independent.py](review_independent.py), replay `.venv/bin/python experiments/R287/review_independent.py`.

## What was derived before the notes were read

From [PLAN.md](PLAN.md) alone.

- Reciprocity: screen-space deviation equation on metric null geodesics; determinant of the transfer matrix equal to one gives the area relation for any tidal matrix; a first-derivative term with nonzero trace breaks it; symmetric tidal matrix gives the matrix identity; $d_s=(1+z)d_o$.
- Brightness: $D_L=(1+z)^2d_o$ from conserved quanta, and also from a conserved $T^{ab}=\mathcal A^2k^ak^b$ without quanta.
- No gravity equation and no symmetry used. Optical metric of a medium at rest: $D_L=(1+z)^2(c_o/c_s)d_o$.
- $f(\phi)F^2$ keeps the field's energy balance. Five space-time dimensions give $(1+z)^{5/3}$.

Not derived beforehand: any torsion countermodel, the dispersion countermodels, the price, the data values, the reading of Hees et al.

## Findings

1. **ERROR. "No dispersion on the way" is not shown to be NEEDED** (F02, F05 matrix, FR63 table and bullet list). The massive-quanta model has massive light everywhere, also at both ends. It therefore breaks "same cone at both ends", and it breaks EIK, whose phase obeys a cone equation. It does not keep the other premises. Its failure comes only from the end speeds: $d\tau_o/d\tau_s=(a_o/a_s)(v_s/v_o)$, and the path drops out. Give the quanta a mass only in a middle stretch of the same expanding space: $v_s=v_o=1$, the rate is $a_o/a_s=1+z$, $d_s/d_o=a_o/a_s$, and $D_L=(1+z)^2d_o$ holds although there is dispersion on the way (check 5).

2. **GAP. The same premise sits inside EIK.** EIK says the phase obeys the cone equation of *a* metric $h$. One $h$ moves all colours alike. So, as worded, "no dispersion" follows from EIK and cannot be broken while EIK is kept. Two repairs are possible. (a) Drop the row and say that EIK carries it. (b) Weaken EIK along the way to "the phase obeys some dispersion relation" and use a model with massless ends. One such model exists (check 6): a region with mass $m=3$ between a wall at rest at $z=1$ and a wall at $z=2+t/5$, with $E-Up$ conserved at each wall. A quantum with $\omega_s=5$ arrives with $\omega_o=21/4$, so $1+z=20/21$, while $dt_o/dt_s=16/15$. In the paraxial limit $p_\perp$ is conserved and $d_s/d_o=1+z$ still holds. So $D_L\ne(1+z)^2d_o$. The reviewer checked this kinematics only, not the wave field or the walls' dynamics.

3. **GAP. "The area relation needs only that no first-derivative term survives" is incomplete** (F01). The identity $\det M=1$ is right, including the sign $(-1)^m$. But a cross-section is the same for all observers only if $k\cdot\xi=0$. That holds here because the central ray is a geodesic of the metric: in general $d(k\cdot\xi)/d\lambda=a\cdot\xi$, where $a^a=k^b\nabla_bk^a$ with the metric connection. If a torsion bends the central ray away from a metric geodesic ($a\not\propto k$), $k\cdot\xi$ grows, screens of different observers give different areas (check 3), and $d_o$ is not defined without naming the observer at the source. State three conditions: central ray with $k\cdot\xi=0$ preserved, a screen basis that stays orthonormal (metric compatibility), and no trace of the first-derivative term. The sentence on rotating torsion needs the same conditions. The torsion countermodel itself has a straight central ray and is not affected.

4. **GAP. The torsion countermodel for EIK does not keep PHA as worded.** Its rays $x''=x'$ are not geodesics of $g$ under any parametrisation (check 4), so they are the rays of no phase on the cone of $g$. PHA and the F02 wording of EGN both refer to "the phase". The model can be repaired: space and time translations are intact and source and observer are static, so any clock-rate definition gives $z=0$. Say that the model takes the frequency from the ray's momentum, and that PHA and EGN cannot be stated apart from the phase. The rest is sound: the connection preserves $g$, the rays stay null, both distances are defined by the same rule, and $d_s/d_o=e^{L/2}$.

5. **GAP. EIK is probably not independent of the register.** FR06 derives free Maxwell theory from registered entries; with MIN and the short-wave limit this gives null geodesics of $g$. Registered entries near this route are VEC or VEF, LIN, LOC, GAU, ACT, FST, MIN and RAY. The torsion model lies outside it, because its light is not coupled to the metric alone. F04 counts EIK and says the list was not checked. Counting it is the cautious choice and is acceptable. "EIK is needed" must not be read as "EIK is new physics input".

6. **WORDING. "NEEDED; REDUNDANT if …" is two verdicts from two premise lists** (PHN). Give one verdict, NEEDED, for the quantum list, which is the one priced. Describe the TLC route below the table. Under TLC the energy of a quantum (EGN) is also unused, so qualifying only PHN is uneven. With the TLC list priced instead, TLC would be a new entry.

7. **GAP. Minimal coupling marked UNRESOLVED for $D_L$** (F05, FR63). F02 proves $D_L$ from RAY, EIK, LGT, PHA, EGN, PHN, DIM and never uses minimal coupling. By that proof it is REDUNDANT. What is open is whether a given coupling $f(\phi)F^2$ keeps PHN, EGN and the meaning of the source power. Say that instead.

8. **WORDING. LGT in two halves.** Splitting one key into two rows with different verdicts is not usable by the register, which holds one verdict per key and case. One row "LGT: NEEDED" is supported by the $c(t)$ model. The end condition is weaker than the registered text ("massless and moves on the shared cone"), and the page should say so. The second half belongs to EIK (findings 1 and 2). F02 lists "light massless also along the way", which conflicts with "only the ends matter"; its derivation uses only one non-dispersive cone.

9. **WORDING. F04 table, row "COS, field equations", says it agrees with FR10.** The register has COS NEEDED in FR10. No contradiction, since FR10 also claims $1+z=a_o/a_e$, but the row must say this.

10. **WORDING. Page.** "Tired light: $D_L=(1+z)^{1/2}d_o$" reads $1+z$ as the quantum's energy ratio; in the F02 model the wave frequency does not change at all. "A medium at rest at the ends: $d_s=(1+z)(n_s/n_o)d_o$" needs "non-dispersive and isotropic at rest". Section 1 cites [sources](sources.md) for Tolman, who is not listed there. The status line "Not yet reviewed" needs updating.

## The other points pressed

- **$(c_o/c_s)$ formula.** Confirmed. It needs source and observer at rest in the frame where $h$ is isotropic at that end; F01 and the page say so. "Only the ends matter" is right for one smooth non-dispersive metric cone along the way.
- **Quanta and energy-tensor routes.** Both confirmed.
- **EGN model.** It keeps RAY, EIK, LGT, PHA, PHN, DIM. NEEDED stands.
- **$f(\phi)F^2$ and Hees et al.** The paper's eqs. (7c), (8) and (10) were read in the PDF text. $\eta=\sqrt{h(\phi_0)/h(\phi(z))}$ and keeping reciprocity are quoted correctly. The author's statement about the field's own tensor is right, and leaving the conflict open is right.
- **Five dimensions.** $(1+z)^{1+2/3}=(1+z)^{5/3}$. Confirmed.
- **Price.** 309 to 310 reproduced from the register at b12abec (check 8).
- **Page.** The short answer is right and readable. The bullet "light of all colours follows the same paths in the same time" rests on finding 1. No claim of novelty or confirmation was found.
- **Data.** $\eta_0=-0.052\pm0.066$ (DESI and DES-Y5) and $-0.098\pm0.052$ (Pantheon+ with one calibration prior) match the PDF of Li et al. The Afroz and Dinda statements match their abstract pages as returned by a fetch tool; the depth stated in sources.md for Dinda is right.

## Verdict per premise row of FR63

| row | review |
|---|---|
| EIK | NEEDED stands after finding 4; independence from the register not shown (5) |
| symmetry of the tidal matrix, areas | REDUNDANT, confirmed, under the conditions of finding 3 |
| LGT, ends | NEEDED, confirmed |
| LGT, no dispersion on the way | **not supported** (1, 2) |
| EGN | NEEDED, confirmed |
| PHN | NEEDED in the quantum list; reword (6) |
| DIM | NEEDED for $D_L$, REDUNDANT for $d_s$, confirmed |
| RAY, PHA | UNRESOLVED, agreed |
| one cone along the way | REDUNDANT if non-dispersive, confirmed; the condition is missing on the page |
| field equations, homogeneity, isotropy, one metric for matter, torsion (given EIK), motion of the ends | REDUNDANT, confirmed |
| minimal coupling | REDUNDANT for $d_s$; for $D_L$ also REDUNDANT by the listed proof (7) |

## Not checked

- Imported identities: pair symmetry of Riemann, Gordon's metric, Fermat's principle, the short-wave limit of Maxwell's equation.
- Etherington's and Tolman's papers. STO.
- The sheared-image remark, wave corrections, moving media beyond the model of check 6.
- Li et al.'s analysis itself, and the full PDFs of Afroz and Dinda.
- The register verdicts of other cases, except those quoted above.

## Weakest step

The NEEDED verdict for "no dispersion on the way". Its model breaks the premises at the ends, and the premise is already part of EIK.

## Second round

2026-12-24. Read after the first round was applied: F01–F05, FR63, sources.md, RUN-001.md, check.py, F02.py and [P176](../../papers/P176/paper.pdf) (source, registry, final equations, extracted text). The first round above is unchanged. Checks 9 and 10 were added to [review_independent.py](review_independent.py).

### New finding, and a correction to the first round

**11. ERROR. The massive models in expanding space omit a term** (F02 "Dispersion that does or does not spoil the law", F02.py, P176 "Dispersion alone", FR63 section 4, RUN-001 correction 1). The rate $(a_o/a_s)(v_s/v_o)$ compares two quanta with the same comoving momentum $P$. A source of fixed local frequency sends quanta with $P=p_sa(t_s)$, so $dP/dt_s=PH_s$, where $H_s=\dot a/a$ at emission. Where quanta are massive, the travel time depends on $P$. With massless ends and a massive middle stretch,
$$\frac{dt_o}{dt_s}=a_o\Big(\frac1{a_s}-H_s\,P\frac{\partial M}{\partial P}\Big),\qquad P\frac{\partial M}{\partial P}=\int_{\rm middle}v(1-v^2)\frac{dt}{a}>0,$$
where $M$ is the comoving length covered in the middle. So the rate is **not** $1+z$ unless $H_s=0$ (check 9: $107a_o/125$ instead of $a_o$ for one choice of numbers). "A mass in a middle time interval: the law holds" is false as stated. **First-round finding 1 and check 5 made the same mistake.**

Repair: take $a(t)$ constant while the source emits. Then $P$ is the same for all quanta, the redshift is still $a_o/a_s$, and the law holds with dispersion on the way. The massive-everywhere formula $D_L=(a_o/a_s)^2d_o$ needs the same condition. With it, the conclusions stand: the massive-everywhere model fails only at the ends, and dispersion on the way need not break the law. No verdict changes.

The moving-wall model is not affected. Its background is static apart from the walls, and all quanta have the same energies.

### The points asked

1. **EIK with no dispersion inside.** Consistent. "All colours alike" is written in F02, the registry, the page and the short answer, but not in the EIK definition of the F01 table or of P176 "Premises". There, "one wave phase … for a Lorentzian metric $h$" does not yet exclude one $h$ per colour. **The wall model** keeps RAY, LGT at the ends, PHA (the phase is continuous, since $E-Up$ is conserved), EGN, PHN and DIM, and breaks EIK. PHN needs the wall to be smooth on the scale of a wavelength, so that nothing is reflected; say so. $E-Up$ and $p_\perp$ stay conserved for a smooth profile $m(z-Ut)$, so $d_s/d_o=1+z$ and the failure of $D_L$ remain. NEEDED for EIK in B stands on this model as well as on the torsion one. **The middle interval:** finding 11.
2. **Area relation.** $d(k\cdot\xi)/d\lambda=a\cdot\xi$ is right, and $a\propto k$ keeps zero. The three conditions are sufficient. "Three things are needed" claims more: no model was given against (i) or (ii), and (iii) only has to hold integrated from source to observer. **Torsion model:** now stated honestly. F05 carries the reservation on PHA; the premise matrix in P176 does not, although P176 defines "needed" as keeping the other premises.
3. **Verdicts.** One verdict per row and target. LGT has one row. The other part of the registered text appears as "the cone on the way is that of clocks and rulers (given EIK)", REDUNDANT, which is clear. Minimal coupling is REDUNDANT for both targets, and F01, F03, F05, FR63 and P176 agree. No TLC verdict is mixed into the quantum list.
4. **Price.** 309 to 310 stands. The caution is worded correctly in F04, FR63, the registry and P176: EIK probably follows, was not checked entry by entry, and is counted.
5. **Page and paper.** No claim of novelty or empirical confirmation. Every number comes from a source listed as opened: the two $\eta_0$ values (matched to the PDF text of Li et al. in the first round) and the "about one" and "about three" standard deviations (abstract of Dinda et al.). Etherington and Tolman are marked as recalled. The short answer names all NEEDED premises: EIK, LGT, EGN, PHN, DIM. It is right and readable. The "assumed and not tested" line names rays but not PHA, the other UNRESOLVED premise. Beyond the evidence: only finding 11.

### State of the first-round findings

| finding | state |
|---|---|
| 1 dispersion row | resolved: row withdrawn. The replacement text has finding 11 |
| 2 premise inside EIK | resolved; wording of the EIK definition, item 12 |
| 3 conditions of the area relation | resolved; "needed", item 13 |
| 4 torsion model and PHA | resolved in F01, F05 and P176 text; item 14 |
| 5 EIK and the register | resolved |
| 6 PHN, one verdict | resolved |
| 7 minimal coupling | resolved |
| 8 LGT row | resolved |
| 9 COS | resolved |
| 10 page wording | resolved on the page and in sources; the final-equations page repeats two points, item 15 |

### Remaining items

- **11 ERROR.** Fixed-frequency source in expanding space (above). Fix F02, F02.py, P176, FR63 section 4 and RUN-001. The F02.py line for the middle interval sets $m=0$ everywhere, so it tests nothing about a middle interval.
- **12 WORDING.** Add "the same $h$ for all colours" to EIK in F01 and in P176 "Premises".
- **13 WORDING.** "Three things are needed" should read "three conditions suffice" (F01, P176).
- **14 WORDING.** P176 premise matrix: mark the PHA reservation on the torsion model. Say that the wall is smooth (F02, P176).
- **15 WORDING.** Final-equations page: "tired light $D_L=(1+z)^{1/2}d_o$" needs "$1+z$ read as the energy ratio"; the $c_o/c_s$ formula needs "ends at rest where the cone is isotropic"; the medium needs "isotropic".
- **16 WORDING.** FR63: name PHA with the untested background.

No GAP remains that changes a verdict. Weakest step now: the text on dispersion that does not spoil the law (finding 11). Among the verdicts, the weakest is NEEDED for EIK in reciprocity, which rests on the torsion model alone, with PHA not separable from it.

Not checked in this round: page layout of the PDF as images, the other papers cited in P176, and the wave field of the wall model.

## Third round

2026-12-24. Checked: the premise FRE and its screen model, the price, the agreement of F02, F04, F05, FR63 and P176, and items 11 to 16. Check 8 of [review_independent.py](review_independent.py) now prices EIK and FRE; check 11 is the screen.

**The miss.** Both earlier rounds passed a brightness list that had no premise against scattering. It was found in the review of R293.

- **Screen model.** It keeps LGT, EGN, PHN and DIM as worded, and also RAY and PHA. Frequencies and the arrival rate are unchanged, $d_o=r$, and $D_L=\sqrt2\,r$. FRE is NEEDED for $D_L$. EIK is kept when read ray by ray: each quantum is always on a ray of a wave with the cone of $g$. In front of the screen two such waves overlap.
- **Area relation.** FRE is REDUNDANT: the proof in F01 uses no quanta.
- **Price.** 309 at b12abec, plus EIK and FRE, is 311. Confirmed.
- **Agreement.** F02, F04, F05, FR63 and P176 (text, registry, final equations) give the same verdicts, list and price.
- **Items 11 to 16.** All resolved. The F02.py test of the middle interval now differentiates the arrival time and fails for $H_s\ne0$, as it should.

Remaining, all **WORDING**; no verdict or number changes.

- **17.** FRE as worded ("passes from one ray or frequency to another") can be read to forbid a redshift, which changes every quantum's frequency. F02 explains that the common change along a wave does not count; the premise text should say so. The list of premises kept by the wall model in F02 omits FRE, which it does keep.
- **18.** The screen is a sharp layer, at which a ray splits. Say this where the model is stated, since the wall was required to be smooth so as not to reflect.
- **19.** RUN-001 says that check 8 still computes 310. It now computes 311.
