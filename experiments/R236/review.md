# R236 / FR16 · Independent review

2026-12-24 · Reviewer: separate worker. The five targets were derived from [PLAN.md](PLAN.md) before the author's notes, run record and case page were opened. FR06 and R226/F03 were read first, as inputs. Check: [review_independent.py](review_independent.py). The author's `check.py` also passes.

**Overall.** The main results hold. No false theorem was found. One sentence of the case page is wrong as stated (E1). The other points are gaps in scope or wording.

## Derived before reading, and compared

| Target | Reviewer result | Author | Agreement |
|---|---|---|---|
| F01 | `3V'/r+V''` has the sign of `4-D`; circles need `D>=2`; escape iff `D>=3`; closed orbits with a circle only at `D=3` | same | yes |
| F02 | bounded iff `D<=3`, or `D=4` with `Z<=1`; bound states in `D=4` depend on the extension; ground state with ionization iff `D=3` | same, with premise CTC | yes |
| F03 | sharp iff `D` odd `>=3`; shape kept iff `D=1,3` | same | yes |
| F04 | Weyl iff `D=3` (rigid scaling holds in every `D`); waves iff `D>=3`; unique iff `D<=3` | same | yes |
| F05 | single laws give bounds; `D=3` needs a pair or an extra premise | same, with one difference (G3) | mostly |

## (a) The finding against FR06

**Confirmed, as a statement about the listed premises.** For `L=-F^2/4-lam X^3`, `X=a^2-phi^2`, `n=3`:

- `[A]=1/2`, so `[X^3]=3` and `lam` is dimensionless. The term is a polynomial.
- The constraint is `div E=-6 lam phi X^2`. On it `H = E^2/2 + B^2/2 + lam X^2 (a^2+5 phi^2) >= 0`.
- H, L (one `K`), V, D=2, W, E, analyticity and rigid scale freedom all hold. The theory is not Maxwell's.

So `D` cannot be dropped from theorem 2. Three properties of the model are not stated in F04 or FR16 (checked in the reviewer script):

- The constraint does not fix `phi`. `phi (a^2-phi^2)^2` is not monotone; one `(a, div E)` can have three or more roots. The second-class bracket `6 lam X (5 phi^2 - a^2)` vanishes on `X=0` and on `a^2=5 phi^2`.
- The linearization about zero has one mode. About a generic background it has two. The vacuum is a degenerate point.
- The longitudinal mode has the characteristic cone `X k^2 + 4 (A.k)^2 = 0`. For a spacelike background along `x`, `v_x^2 = 5/K`. For a timelike one, `v^2 = 1/(5K)`. So signals can exceed the matter limit.

None of these is a premise of theorem 2, so the countermodel stands. FR06 names "one cone with `K>0`" among its premises. L is met by the Lagrangian, not by the signals. This should be said.

**Is "three dimensions" NEEDED there?** `D=2` breaks the theorem. Higher `D` does not. In `n` spacetime dimensions a term `A^p d^s` is scale free only if `p(n-2)/2+s=n`. For `n=5` and `n>=7` the only solution with `p>=2` is quadratic. For `n=6` the extra solution `A^3` has no Lorentz scalar. So for `n>=5` only `F^2` and `(d.A)^2` remain, and the energy argument of theorem 2 removes the second. Together with `n=4`, theorem 2 holds for every `D>=3`. The verdict NEEDED is right for the premise "3+1", but the content is "`D>=3` is needed", not "`D=3`". `D=1` also admits countermodels (`A` has weight zero).

## (b) F01

Sound. `D=1` has no circle and no escape, and this is stated. CLO is vacuous at `D=1`, and the note says "STB with CLO". At `D=4` the flux law has no bounded non-circular orbit that avoids the source, so CLO holds and STB is really needed there. The apsidal argument (rational and continuous, hence constant) is complete. The `H^2`, Yukawa, ball and core models each break one listed premise. The relativistic and exterior-metric brackets are monotone for `D>=4` as claimed. ISO and NWT are correctly left UNRESOLVED.

## (c) F02

Sound. `Z` has units length^(D-4) with `hbar^2/2mu=1`, also for `D=1,2`. The `D=4` extension is right: for `0<Z<=1` the s-wave is limit circle, and `K_nu` gives one state at an arbitrary energy. The compact bound is right: the singular part is `-2ZR/(r^2+y^2)`, four-dimensional Hardy gives `2ZR<=1`, the y-average is `-Z/r`, so `R<=1/(2Z)`, a quarter of the radius `2/Z`. The script's `limit(...).is_finite` is a weak test of the singular part; the claim itself follows from the expansion of `cosh-cos`.

## (d) F03

Sound in the class FWV. SHA is proved by matching `f'', f', f`. `D=1` is handled correctly. The class (second order, constant coefficients, isotropic) is stated. See G4 for the even-`D` massive case.

## (e) F04

Weyl versus rigid scaling is handled correctly. Waves and Lovelock uniqueness by dimension are right; Lovelock is imported. The Brans-Dicke row is true but not shown: in `2+1` vacuum, linearized about `phi0`, `R_ab = d_a d_b psi / phi0` with `box psi = 0`, so `R_tt = psi''/phi0 != 0` for `psi(t-x)`. This needs the usual `omega != -2`. These two lines should be in the note.

## (f) F05: does every pair rest on existence or observation?

Not shown, and not quite. Weyl invariance alone gives 3 and is law-like; the author says so. It is the premise `T=0` of FR06 and R226, not a new kind of premise. There is also a pair of law-type premises that F05 does not examine:

- upper bound: the atomic energy is bounded below **for every charge**. This gives `D<=3` with no weak-coupling exception.
- lower bound: Einstein's equation (FR09) must reproduce the nonzero static attraction of the flux law (FR08). In `n` dimensions `R_00 = kappa rho (n-3)/(n-2)`, which vanishes at `n=3`. So `D>=3`.

The conjunction gives `D=3`. One may object that a nonzero attraction is itself an observed fact (ATT), and that "bounded for every charge" is a premise about which charges exist. That is a fair reply, but it has to be argued. As it stands, "no single law selects 3" is proved and "three needs existence or observation" is not.

## (g) The quoted experiments

Opened on 2026-12-24 as PDF text.

- [Lee et al.](https://arxiv.org/abs/2002.11761): "any gravitational-strength Yukawa interaction must have lambda < 38.6 um" and "the largest extra dimension [2] must have a toroidal radius less than 30 um". The 95% level is from the abstract. Correct. Gravity only.
- [Pardo et al.](https://arxiv.org/abs/1801.08160): `D=4.02 +0.07/-0.10` (SHoES) and `3.98 +0.07/-0.09` (Planck), 68% credible intervals, for a screened non-compact leakage model. Numbers correct; the case page does not give the level.
- [LVK](https://arxiv.org/abs/1811.00364): `+20.81 +/- 0.08` and `+23.09 +/- 0.08`, sky position fixed, mixed modes left to future work. Correct.

## Findings

| # | Class | Finding | Suggested change |
|---|---|---|---|
| E1 | ERROR | FR16 section 2: "Three alone follows from ... exactly two polarizations in metric-only gravity". Second order is dropped. [New massive gravity](https://arxiv.org/abs/0901.1766) (abstract page read) is a metric-only theory in `2+1` of fourth order, linearly equivalent to massive spin 2, which has two states. | "... in second-order, massless metric-only gravity"; add the model to the ORD row. |
| G1 | GAP | "The verdict is NEEDED" for FR06 hides that theorem 2 holds for all `D>=3` (counting above). | State "`D>=3` is needed; `D=3` is not selected by theorem 2". Use this in FR06 and in premises.json. |
| G2 | GAP | The `2+1` countermodel has superluminal perturbations, a degenerate vacuum and a multivalued constraint. Not stated. | State them in F04 and FR16. Say that theorem 2 has no causality or well-posedness premise. |
| G3 | GAP | The two-law pair of section (f) is not examined. The two-sentence answer and F05 overstate the need for existence or observation. | Examine it, or write "no single law among those used" and list the pair as open. |
| G4 | GAP | F03: nonzero tails for `mu != gamma^2` are argued from `G_1`, so only for odd `D`. | One line for even `D`: `G_2 = cos(M sqrt(s))/(2 pi c sqrt(s))` and its descendants are not identically zero. |
| G5 | GAP | F04: the Brans-Dicke row is one unproved line. | Add the linearized lines above. |
| W1 | WORDING | FR16 answer and F05 call "two gravitational polarizations" an observation. F04 says the data do not count modes. | Call it an idealized observation premise; the data favour pure tensor over pure vector or scalar. |
| W2 | WORDING | FR16 answer: "an atom that can be ionized". The premise set also needs a ground state (and no contact term). | "an atom with a ground state that can be ionized". |
| W3 | WORDING | FR16 section 4: "`D>=5` atoms with a finite nucleus: ground state and continuum". Only for a large enough charge. | Add "for a large enough charge". |
| W4 | WORDING | F02: "for any smooth psi" in `D>=5`. The test function must vanish near the source. | Say so. |
| W5 | WORDING | F05 reuses key FLX (registry: "A flux is conserved in empty space") to include "the force is the flux". The new keys are not yet in premises.json. | Use a separate key or note the narrower meaning. |
| W6 | WORDING | F05.py only intersects hand-entered sets; the Lovelock test in F04.py only counts permutations. RUN-001 admits the second. | Say that F05.py checks bookkeeping only. |
| W7 | WORDING | Pardo intervals are 68%; the case page omits the level. | Add it. |

## Verdict per premise in the case page table

| Premise | Author | Reviewer |
|---|---|---|
| stable circular orbit | NEEDED | agree |
| some orbit escapes | NEEDED | agree |
| flat space | NEEDED | agree |
| massless flux law | NEEDED | agree |
| orbit outside a compact source | NEEDED | agree |
| no other force | NEEDED | agree |
| attraction | REDUNDANT | agree |
| isotropy, Newtonian motion | UNRESOLVED | agree |
| atom has a ground state | NEEDED | agree |
| atom can be ionized | NEEDED | agree |
| no contact term | NEEDED | agree |
| point charge | NEEDED | agree |
| kinetic term `-del^2` | NEEDED | agree (Hardy-Rellich imported, source not opened) |
| sharp signals | NEEDED | agree |
| shape-preserving signals | NEEDED | agree |
| no tail term | REDUNDANT given shape | agree |
| Weyl invariance | NEEDED | agree |
| one vector field | NEEDED | agree |
| quadratic action | NEEDED | agree (the model has unbounded energy; BND is not in the set) |
| gravity waves | NEEDED | agree |
| unique equation | NEEDED | agree |
| second order; metric only | NEEDED | agree; second-order row rests on an unopened standard result (TMG), metric-only row on G5 |
| law premises only (first set table) | DIM NEEDED | agree for the listed premises; bounded energy is not among them |
| FR06 theorem 2, "3+1" (section 4) | NEEDED | agree, with G1 and G2 |

## Not checked

Lovelock's theorem, the Hardy-type inequalities, the spectral theorems, the descent formula and the exterior metric in `D` dimensions are standard results; their sources were not opened. The STO and time-matters statements were checked by keyword search only.

## Second round

2026-12-24. Read: the revised F02-F05, RUN-001, FR16, and P125 (TeX, registry, final equations; the rendered PDF pages were not inspected). The first round above is unchanged. New checks are appended to [review_independent.py](review_independent.py); it and `check.py` pass.

**Overall.** The pair theorem holds. No false theorem and no ERROR remain. The most important open item is attribution (G6): the pair is already in the literature the run cites.

### 1. The pair theorem

**Upper half. Confirmed.** For `D>=4` the scaled test function away from the charge gives `E<=s<|p|>+kappa-Z s^(D-2)P`, which goes to minus infinity for every `Z>0`. `D=3` is bounded for `Z<=2/pi` (Kato, imported). `D=1` confines. In `D=2` the logarithm confines, and its negative part is weak against `|p|`. So `D<=3`, with `D=1,2` included.

**Lower half. Confirmed for `D>=2`.** For `n=3`, `R_00=kappa T_ii`. A static isolated body has `int T_ii d^2x=0`, so there is no `1/r` force. The result is stronger than stated: `T_ij` is then an Airy stress of compact support, `T_ii` is the Laplacian of a compact function, and the exterior field vanishes exactly, for round and other bodies. For `n>=4` dust gives the factor `(n-3)/(n-2)`.

**Is `D=1` excluded by the right premise?** Not quite. The proof uses "with a curvature term" (SRE). F05.md lists SRE. P125 (A05) and the registry do not, yet the paper says "against A05". SRE is also not needed: at `n=2` the allowed tensor is `b g`, `Lambda=0` makes it zero, so `T=0`, and no body exists to attract or be attracted. So ATT with the source law excludes `D=1`. Either argument works; the paper must use one that its premise list contains.

**Removal tests.** SSA, ATT, POI, KRE, FFX, ORD and MTO are sound. The `R+alpha R^2` solution was rederived: `Phi=-(kappa M/4 pi)K_0(mr)` attracts in proportion to `M`. The flux `|g|^2 g` gives `Phi ~ r^(-1/3)`, which is bounded against `|p|`. In the SAME model the **electric field** must be confined with the charges. If the field fills the extra directions and only matter is confined, `U ~ -1/r^2` at short range and the atom collapses.

**One UNRESOLVED row can be settled.** In `1+1` take the metric-only, second-order, local equation `R=kappa T` with `Lambda=0`. A static weak field has `R=-2 Phi''`, so dust gives `Phi''=kappa rho/2`: attraction, stronger for a larger mass. Electric flux and the relativistic atom are fine in `D=1`. The model drops only the form "symmetric tensor `E` with identically zero divergence, `E=kappa T`". So that form (DIV with the tensor source law) is NEEDED. Checked in the script.

**Is "masses attract" a law or an observation?** An observation, stated as a law. Einstein's equation in `2+1` is a consistent law without it; only experience rejects that case. The other premise also has an existence part: "for some charge" asserts a non-zero charge. P125 says this honestly ("observed law"; "both use a coupling known to be non-zero only from observation"). FR16's table calls the pair "two laws with non-zero couplings". "A stability law and an observed law" is more exact. The pair is weaker in assumptions than "an atom has a ground state", but it is not of a different kind.

### 2. Compact dimension with relativistic matter

**Confirmed, for every `R>0` and every `Z>0`**, with a point charge whose field and partner both use the compact direction. Near the charge `U=-2ZR/(r^2+y^2)+bounded`. A test function of size much smaller than `R` gives `<U> ~ -s^2`, while `<sqrt(p^2+kappa^2)> <= sqrt(<p^2>+kappa^2) ~ s`. P125 adds "a point charge and its partner fill". This is right for that idealized model only; a smeared charge escapes, as POI says.

### 3. The FR06 sentence

**Confirmed.** `D>=4`: the term counting is complete, and Step 2 of theorem 2 does not use the dimension. `D=2`: the `(A^2)^3` model. `D=1`: the model `-(1-c tanh A^2)F^2/4` is analytic, scale free and not Maxwell's, with the stated `H>=0` (rechecked). Two notes. In `1+1` there are no transverse waves, so the premise "`F^2` term" holds only formally (`alpha!=0`). The `D=1` model also has no mode about zero field and a degenerate constraint; the proposed sentence lists weaknesses only for `D=2`.

### 4. Case page and P125

- **Literature.** [Tegmark](https://arxiv.org/abs/gr-qc/9702052) (PDF text, abstract and section II) states both halves: more than three dimensions, no traditional atoms; fewer than three, no gravitational force in General Relativity, citing Deser, Jackiw and 't Hooft, Ann. Phys. 152, 220 (1984), and Misner, Thorne and Wheeler. The absence of a Newtonian limit in `2+1` is a long-known result. P125 cites Tegmark only for orbits and atoms, and its list of known arguments does not cover the pair. FR16 and F05 do not attribute it either. The relativistic form and the removal tests may be a sharper statement, but the pair itself must be credited.
- **Beyond the evidence.** Nothing else found. The experimental numbers and their limits are as checked in round one.
- **The short answer.** Right, but hard to read without the project. "A charged particle's energy has a floor (with relativistic kinetic energy)" hides that this is an atom bound by a point charge. "Gravity obeying Einstein's equation attracts" omits "without a cosmological constant". "Taken one at a time: most" sits beside a table row in which Weyl-invariant light selects three alone. A possible text:

> No single law of gravity, light or waves that we used fixes it, with one exception noted below (a special symmetry of light). Two ordinary requirements together do. An atom held by a point charge must have a lowest possible energy when the electron is treated relativistically; this fails above three dimensions. Masses must attract under Einstein's equation; this fails below three. The argument is known. It takes from observation that charge and attraction exist, and it assumes how the two laws look in other dimensions.

### First-round findings

| # | Status |
|---|---|
| E1 | Resolved (FR16, F04, P125). |
| G1 | Resolved in F04, FR16, P125 and the proposed sentence. FR06 and premises.json are not yet changed (coordinator). |
| G2 | Resolved. |
| G3 | Resolved: examined, proved, tested by removal. New items G6 to G8 concern its presentation. |
| G4 | Resolved. The parity argument is complete. |
| G5 | Resolved. |
| W1 | Mostly resolved. See W10. |
| W2, W3, W4, W6, W7 | Resolved. |
| W5 | Resolved in F05 (key FFX). Registration in premises.json is open (coordinator). |

### Remaining items

| # | Class | Item | Suggested change |
|---|---|---|---|
| G6 | GAP | The pair is not attributed, although Tegmark states both halves. | Cite Tegmark and Deser-Jackiw-'t Hooft (the latter via Tegmark, not opened) in F05, sources.md, FR16 and P125. |
| G7 | GAP | P125 and the registry exclude `D=1` through a premise that A05 does not contain. | Add "with a curvature term" to A05, or argue `E=0`, so `T=0`, so no bodies. |
| G8 | GAP (optional) | DIV and the source law are listed UNRESOLVED. | `R=kappa T` in `1+1` shows the tensor equation with identity is NEEDED. |
| W8 | WORDING | SAME model: "charges and matter confined". | "charges, their electric field and matter confined". Same in F05 escape list and P125. |
| W9 | WORDING | FR16: "two laws with non-zero couplings"; short answer not self-contained. | "a stability law and an observed law"; see the text above. |
| W10 | WORDING | FR16: "The last is an idealization: without second order ..." gives the wrong reason. | It is an idealization because data do not count modes. Second order is a separate, needed premise. |
| W11 | WORDING | `D=1` model for theorem 2: formal `F^2` premise, degenerate vacuum. | Say so next to the FR06 sentence. |

The page-table verdicts of round one stand. The new rows are agreed: the seven NEEDED pair rows hold (with W8 for "same space"), and the UNRESOLVED pair row can be split as in G8.
