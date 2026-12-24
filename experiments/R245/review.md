# R245 / FR27 · Independent review

2026-12-24. [Plan](PLAN.md) · [checks](review_independent.py). The targets were derived from the plan before the author's notes were read. `check.py` passes. No finding overturns a displayed law.

## 1. Own derivation

**Symmetry.** Rotations about the line joining two comoving observers force their relative velocity along that line: `v(y)-v(x)=s_xy (y-x)`. This needs `d>=3`, or `d=2` with reflections. The triangle identity makes `s` one number if three non-collinear points exist. So `v=H(t)x+b(t)` for `d>=2` with no regularity. In `d=1` only Jensen's equation follows. For the metric: isotropy of the field `u` kills acceleration, vorticity, shear and the spatial gradient of the expansion; Schur gives constant curvature.

**Newtonian dust.** `div(Dv/Dt)=3(H'+H^2)=-4 pi G rho`. This one line gives the acceleration law and also shows that `rho` is uniform. The frame term drops out. Isotropy of the motion sets the tidal part of `grad g` to zero, so no condition at infinity is needed. Then `rho ~ a^-3` and the first integral has one free constant.

**Pressure.** With `d(rho a^3)=-(p/c^2) d(a^3)`, the identity `d(rho a^2)/dt=-a a'(rho+3p/c^2)` links `a''` with source `rho+3p/c^2` to `a'^2=8 pi G rho a^2/3-kappa`. The converse needs `a'!=0`, up to closure.

**Other laws.** `H^2=F(rho)` with conservation gives `H'=-(3/2)F'(rho)(rho+p/c^2)`. Nothing is inconsistent.

**Matching.** `E^2=1-Kr^2` and `H^2+K/a^2=2GM(r)/(a^3 r^3)`.

**Averaging.** `a_D''/a_D = sum f_i a_i''/a_i + 2 f1 f2 (H1-H2)^2`. The witness gives `-1/6+2/9=+1/18`.

## 2. Findings

### ERROR

E1. **`D=3` "NEEDED for the form" is wrong** (F02 table; case table). For `D=4` the law is still `H^2=const*rho-kappa/a^2` and `a''/a` is still linear in `rho`. F02 itself says it matches Einstein's law after a choice of `G_D`. Only the coefficient changes, and `G_D` changes units. The countermodel for the form is `D=2`, where the first integral contains `ln a`. Fix the verdict text and the evidence.

E2. **F02, screened gravity: "the gradient of the equation gives `mu^2 q=0`" is false** unless uniform density is assumed. With Gauss's law dropped nothing gives uniform density. Take `a''/a=q=C/a^5`, `rho=rho0/a^3+mu^2 q |x|^2/(8 pi G)`, `Phi=-(4 pi G rho+3q)/mu^2`. It solves screened Poisson, mass conservation and `g=q x`, with `q!=0`. The chosen uniform countermodel stays valid, so the verdict NEEDED stands. Say "for uniform density".

E3. **F04, Palatini: "`G[g]=kappa T+` terms in derivatives of `T`" is false.** For constant `T` all derivative terms vanish and, with `R=-kappa T`, `f'=1-2 alpha kappa T`,
`G = kappa T/f' - g alpha kappa^2 T^2/(2 f')`.
The source is also algebraically nonlinear in `T`. The case page ("a source with derivatives of `T`") should say "a nonlinear function of `T` and its derivatives".

E4. **Short answer: "the value of that constant" comes from the field equations.** They give the meaning `kappa=Kc^2`, not a value. The constant stays initial data. Write "the meaning of that constant as spatial curvature".

### GAP

G1. **F02, pressure and uniform density.** The premise table has no uniform medium, although the plan says "a uniform pressureless medium". The derivation writes "continuity with uniform `rho`" before `rho` is shown uniform. The divergence step proves it, so put it first. "DUS is redundant because a uniform pressure has no gradient" assumes a uniform pressure, which no listed premise gives. The valid reason is that NOF already forbids every pressure force. If NOF is read to allow pressure gradients, DUS is NEEDED: the static Plummer sphere (`v=0`, so IEO holds; `rho ~ (r^2+b^2)^(-5/2)`, `p ~ (r^2+b^2)^-3`) has Gauss's law and mass conservation, and `a''=0` with `rho!=0`. State which reading is meant.

G2. **Palatini and the FR09 premise list.** Decision in section 3. The case table omits FR09's row "torsion-free metric connection; minimal coupling" (UNRESOLVED). The Palatini theory, in its own variables, has a connection that is not the metric connection of `g`. The case page mentions only the "second field" reading. Add this row and state that the NEEDED verdict is for premises read as statements about the equation in `g`.

G3. **Matching uses the interior radial Einstein equation in disguise.** By Gauss–Codazzi, `G_nn` of the surface depends only on its induced metric and extrinsic curvature. So JUN plus EXV force the interior `G^r_r=0` at the surface. For FRW this is `-(d/dt)[a(a'^2+K)]/(a^2 a')=0`, whose first integral is the dust law. The argument is not circular, since the constant still needs the mass rule. But "No interior field equation is used" overstates the independence: none is assumed, and one is implied by JUN and EXV. Say so in F04 and in the short answer. The matching must also hold for the small ball of SBM, or every `r`.

G4. **JUN is not UNRESOLVED.** A countermodel is immediate. Keep vacuum exterior, FRW inside (`K=0`) and `M=4 pi rho R^3/3`. Take `a=t`, at times with `a r>2M` at the surface, and let a surface layer carry the jump in extrinsic curvature. Then `rho ~ t^-3` and `H^2=t^-2 != 8 pi G rho/3`. The dynamics of the layer need not be solved: dropping JUN removes that condition. The layer may need strange stresses; say that no energy condition is imposed. Verdict: NEEDED.

G5. **BBN, `S^2=1/2`.** Two premises are missing. (i) `C/a^2` is not negligible by itself. `C` is free, and unlike the standard case no present measurement fixes it in this argument. (ii) Without the pressure source, `H^2=4 pi G rho/3+C/a^2` holds only while `rho a^4` is constant. `e+-` annihilation falls inside the 1–0.07 MeV window and changes `rho a^4`, With `A=rho a^4` the first integral is `a'^2=(4 pi G/3)[A/a^2 - int A' da/a^2]+const`, so `S` is not one constant. State "`C` negligible and `rho a^4` constant" as assumptions, or argue that no `C` fits both freeze-out and deuterium burning. The exclusion is very likely to survive, but it is not shown.

G6. **F01, metric premise.** "A local isometry that fixes the event and `u`" must preserve the vector field `u`, not only its value at the event. Under the literal reading Minkowski space with any accelerated congruence satisfies it, and the acceleration does not vanish. Also state the smoothness of the metric; "no regularity" is proved for the flow only.

G7. **F04, "a non-vacuum exterior gives any `F(rho)`".** The mass rule is a weak-field statement. The exterior `f=1-R^2 F` keeps the Newtonian weak field only if `F -> 8 pi G rho/3` at small `rho`. The bounce does, so EXV is still NEEDED.

### WORDING

W1. "Two decelerating regions can have an accelerating mean" (case page, RUN). The volume mean of the local `a''/a` is `-1/6`. What is `+1/18` is `a_D''/a_D` of the domain scale factor `a_D=(V1+V2)^(1/3)`. Say "their combined volume scale factor accelerates". The domain is two separate balls, stated at one instant; the instant is enough because the volume acceleration is local. Nothing follows about the observed universe.

W2. F05: "`H_D^2=1/9 != 8 pi G rho_D/3`" is no evidence. One closed region alone already breaks it through `kappa`. The evidence is the sign of `a_D''`.

W3. Table group "linear in `rho`: IEO". The average is still `-4 pi G rho_D/3` plus `Q`. What fails is that the mean obeys a law in `rho_D` alone.

W4. F01: IEO is worded with rotations, then the theorem claims `d>=2`; `v=(H+omega J)x` contradicts it as worded. Define IEO with `O(d)`. The key `ISO` in `premises.json` names reflections for one dimension only.

W5. Keys: `CON` and `NOF` are "new" in `premises.json` and tagged "imported" here; the registry `CON` is conservation in every frame, not the first law.

W6. `D` means spatial dimension here and spacetime dimension in FR09 ("Gauss–Bonnet, `D=4`"). Say "four space dimensions".

W7. F03: the closed history that waits at maximum size is only `C^1` (`a''` jumps). F04 Palatini: add `f'=1+2 alpha kappa rho>0`. F05 frame law: it also assumes `Lambda=0`. Brans–Dicke: add "identity on the scalar equation", as FR09 does; the power law is one solution.

Sources: Table 2 of [Yeh et al.](https://arxiv.org/abs/2207.13133) was read here. BBN+Yp+D gives `2.889 +- 0.229`; CMB+BBN+Yp+D gives `2.898 +- 0.141`; the paper uses `Delta G/G=(7/43)(N-3)`. `S^2=0.982+-0.037` is right. Other external sources were not reopened.

## 3. Palatini and `E=kappa T`: decision

After the connection is eliminated, `R+alpha R^2` Palatini reads `G[g]=kappa tau[T,g]`.

| FR09 premise | kept? |
|---|---|
| metric as the only gravitational field | yes in the eliminated equation; no independent data |
| four dimensions, locality, no fixed background, symmetry, action, `a!=0` | yes |
| left side: at most second order, identically divergence-free | yes, `G` |
| matter minimally coupled to `g` and conserved | yes |
| source `E=kappa T` | **no** |
| torsion-free **metric** connection | **no** in the variables of the action; empty after elimination |

So it is a fair countermodel to `E=kappa T` when the premises describe the field equation in `g`, which is how Lovelock's theorem is stated. **Verdict: NEEDED, on that reading.** On the reading "premises describe the variables of the theory", it drops the connection premise too (or, as a Brans–Dicke theory with `omega=-3/2` and a potential, "metric only"; standard result, source not opened), and `E=kappa T` stays UNRESOLVED as in FR09. "Second order" then holds for the left side only: `tau` contains derivatives of the matter fields above those of `T`.

## 4. Verdict for each premise in the case table

| premise | author | review |
|---|---|---|
| IEO, for flow and metric | NEEDED | agree |
| homogeneity, given IEO | REDUNDANT | agree (flow and metric) |
| continuity or measurability, given IEO | REDUNDANT | agree (flow only) |
| one-observer isotropy; homogeneity | NEEDED | agree |
| isotropy, dust law | NEEDED | agree; pancake checked |
| local Gauss law | NEEDED | agree; fix E2 |
| no other force | NEEDED | agree |
| mass conservation | NEEDED / REDUNDANT | agree |
| pressureless | REDUNDANT | agree only because NOF forbids pressure forces (G1) |
| condition at infinity; uniform `g` | REDUNDANT | agree |
| `D=3` for the form, Newtonian | NEEDED | **disagree** as argued: use `D=2`; `D=4` shows the coefficient only (E1) |
| flat space, Newtonian kinematics | UNRESOLVED | agree |
| active mass `rho+3p/c^2` | NEEDED | agree |
| energy conservation | NEEDED | agree |
| `Lambda=0` | NEEDED | agree |
| `a'!=0` for the converse | NEEDED | agree |
| field equations for `kappa=Kc^2` | UNRESOLVED | agree |
| IEO, for linear in `rho` | NEEDED | agree; relabel (W3) |
| `D=3` (space), linear | NEEDED | agree |
| metric only | NEEDED | agree, with FR09's restatement |
| second order | NEEDED | agree |
| `E=kappa T` | NEEDED | conditional agreement (section 3) |
| `a!=0` | NEEDED | agree |
| energy-momentum conservation | REDUNDANT | agree (inherited) |
| divergence identity, locality, background | UNRESOLVED | agree |
| connection; minimal coupling | missing | add, UNRESOLVED (G2) |
| vacuum exterior | NEEDED | agree (G7) |
| mass rule | NEEDED for coefficient | agree |
| smooth junction | UNRESOLVED | **disagree**: NEEDED (G4) |

## 5. Short answer and weakest step

The first sentence is right and readable. The second needs E4, and should say that the matching uses the vacuum field equation outside and, through the junction, the radial equation inside (G3). "Hubble flow", "dust" and "isotropic" deserve a few words for an outside reader, for example "matter without pressure".

The weakest step is the upgrade of `E=kappa T` to NEEDED: it depends on how FR09's premises are read, and its stated equation has error E3. Next weakest is the selection by matching (G3, G4).

## Second round (2026-12-24)

Read: the revised notes, [FR27](../../reconstruction/FR27.md), [P134](../../papers/P134/paper.pdf) (source and all nine pages), its registry and final equations. `check.py` passes, including the three checks added here. The first round above is unchanged.

### The six points

1. **Dimensions.** Correct. `a''/a=-Omega_{D-1} G_D rho/D` for every `D`. The first integral is affine in `rho` for every `D!=2`, including `D=1` with the sign reversed; `D=2` gives `ln a`. This is a Newtonian statement. The "`D=3` needed" row for linearity belongs to the field-equation group (Gauss-Bonnet), and the table says verdicts hold within a group.
2. **Two readings.** Stated correctly in F04, FR27 and P134. On reading A, `E=kappa T` is NEEDED; on reading B it is UNRESOLVED. I accept both. The constant-`T` formula is right.
3. **Matching.** Correct. Vacuum exterior NEEDED, smooth junction NEEDED, mass rule NEEDED for the coefficient. The implied equation `G^r_r=0` is stated honestly in F04, FR27 and P134. Pressurelessness is derived, not assumed.
4. **Experiment.** The text now claims only a test of the normalization, that is of `G rho`, at one epoch, and says the pressure source is not tested. Numbers as before.
5. **Two regions.** Correct. "So the mean obeys no law in `rho_D` alone" follows once one compares with a homogeneous ball of the same density, which has `-1/6` against `+1/18`. One sentence saying so would close the step.
6. **Overclaims.** One error (R1 below). Otherwise the claims stay within the evidence.

### First-round findings

| finding | status |
|---|---|
| E1, E2, E3, E4 | resolved |
| G1, G2, G4, G5, G6 | resolved |
| G3 | resolved in the body; the short answer and abstract still do not say it (R2) |
| G7 | resolved in F04 and P134; the case table omits the condition (R4) |
| W1, W2, W4, W5, W6, W7 | resolved |
| W3 | resolved in P134 and RUN; the case table group still reads "linear in `rho`" (R5) |

### Remaining items

**ERROR**

R1. **Linearity is not something only Einstein supplies.** The short answer says Newton's gravity gives the dust law and then that Einstein's theory "supplies ... the linear dependence on density". The dust law `-4 pi G rho/3` is already linear, and F02 and the case table now say so for every `D`. The same sentence is in the P134 abstract and the P134 README. I missed this in the first round. Suggested: "Einstein's theory supplies the role of pressure and the reading of that constant as the curvature of space; symmetry and energy conservation alone would allow any law `H^2=F(rho)`."

**GAP**

None that changes a verdict.

**WORDING**

- R2. The short answer's parenthesis "joining a ball of matter smoothly to the empty space around it" sounds free of field equations. It uses Einstein's empty-space solution and the Newtonian mass of a small ball. Say "to Einstein's solution for the empty space around it, with the Newtonian mass". The P134 abstract should say "the pressureless law" for "the law".
- R3. "The separating experiment" separates none of the alternatives listed in section 4 by any calculation made here. Add that sentence; it separates laws with a different constant normalization at that epoch only.
- R4. Case table, vacuum exterior: "gives any `F(rho)`" should add "with the Newtonian limit at low density".
- R5. Case table: rename the group "linear in `rho`: IEO" to "a law in `rho` alone for averages: IEO".
- R6. JUN countermodel: `a=t` has units. Write `a=t/t0`.
- R7. FR09 still lists `E=kappa T` as UNRESOLVED, while FR27 gives NEEDED on reading A. This is for the coordinator: a cross-reference in FR09 would avoid an apparent conflict.

The short answer is otherwise right. Its first sentence is readable without knowing the project. The second is long and should be split.

### Weakest step

Still the reading-dependent verdict on `E=kappa T`. It is now labelled as such.
