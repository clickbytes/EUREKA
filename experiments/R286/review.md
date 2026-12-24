# R286 review (case FR62)

2026-12-24. Internal review by a separate worker. Not peer review. Outcome: the loop theorem holds. One statement on the case page is false (finding 1). One countermodel breaks a second premise (finding 2). Exact checks: [review_independent.py](review_independent.py).

## Derived before reading the author's notes

I had read only the brief and [PLAN.md](PLAN.md).

- F01. `dΓ/dt = ∮ D_t u·dx`, because `∮u·du = 0`. It vanishes on all loops iff `D_t u` is a gradient of a single-valued function. Premises: the loop moves with the matter, Newton's law, pressure and potential forces only, `p(ρ)`, smoothness. Mass conservation is not used.
- F02. Noether's first theorem (functions of labels, not of time). It needs an action and an energy of density and entropy, with uniform entropy or loops on one entropy surface. `f(ρ,∇ρ)` has the symmetry too. The action gives force balance, so the routes are not independent.
- F03. `∮h u_μ dx^μ`; the condition is uniform entropy or a loop on an entropy surface. `p(ε)` is a different barotropy. Charged fluid: add `qA_μ`.
- F04. At 1394edc only FR41 uses ADV and INC, and only FR28 uses GIL. Galilean invariance alone does not fix `c`, since `u' = u − V/c` keeps the equation.

Not derived beforehand: the `NWT + MVL` argument, the countermodels, the ADB case, and anything about the experiment.

## Findings

1. **ERROR. F03, case page: wrong `h` in the barotropic branch.** BAR allows `p(ε)` with any entropy per particle. The note then redefines `h` by `d ln h = dp/(ε+p)`. That `h` is not the enthalpy per particle `(ε+p)/n`. The page says the velocity is replaced by the momentum of each particle, with stress depending "on the energy density alone", and "`h` the enthalpy per particle". This is false. Take `p = ε/3 = 1+y`, `n = 1+x`, at rest. The fluid satisfies PFT and `p(ε)`, but `d∮h u_μdx^μ/dτ = c²/2` with `h = 4ε/(3n)`. The conserved weight is `ε^{1/4}`. Fix: write two cases. (a) Isentropic on the loop: `h = (ε+p)/n`, with number conservation. (b) `p(ε)` only: weight `f = exp∫dp/(ε+p)`, which is not a momentum per particle. Consequences:
   - The charged-fluid statement "under BAR" holds only in case (a). The coupling is `qn`, so in case (b) `q n/(ε+p)` does not match `f`.
   - The low-speed limit `h/c² → m` holds only in case (a).
   - "Number conservation REDUNDANT" holds only for case (b). The same page key BAR also covers "or σ is the same on the loop", which needs `n`.
   - The F03 BAR countermodel (`n = 1+x`, `p = 1+y`) must say that `ε` is not a function of `p`. With `ε = 3p` it is barotropic.
2. **ERROR. F02, ACT countermodel breaks ADB.** Viscous shear flow dissipates `ν(∂_x u_y)² = ν e^{-2νt}cos²x` per unit mass. Parcels heat unevenly, so they do not keep their entropy, and UNS fails later. RLB also has no stated meaning without an action. A repair: `D_t u = −∇p/ρ + κ ∇·(∇ρ⊗∇ρ)/ρ` with `p(ρ)`, entropy uniform and kept by stipulation. It depends on local fields only, is not the variation of an energy, and its curl is not zero (checked for one density field). State RLB there as invariance of the equations.
3. **GAP. F02 independence needs a locality premise that is not listed.** "`RLB ⇔ e = e(ρ)`" holds for a local first-gradient energy. A capillary energy `f(ρ,∇ρ)` has RLB and keeps every circulation, but it is outside ISP and BAR. So "ACT+NWT+RLB+PTF give NWT, ISP, BAR, PTF" is false as written. The page repeats "the same premise as energy depends on density only", while its section 4 cites the capillary fluid. Add the key (energy local in `F`, no higher derivatives). The converse, from force balance to an action, also needs conservation of mass, which F01 lists as not used. The symmetry route uses it too (`dm = ρ0 d³a`).
4. **GAP. F04: NWT is needed only if Galilean invariance is left off the list.** F04 itself shows that with MVL (`u' = u − V`), covariance forces `c = 1`. No NWT is used. So `{MVL, Galilean invariance}` is a second replacement for ADV. The NWT countermodel (momentum carried at `cu`, `c ≠ 1`) keeps MVL and breaks Galilean invariance. The page lists "Galilean invariance REDUNDANT given NWT and MVL" beside "NWT NEEDED". State that each of NWT and Galilean invariance is redundant given the other and MVL. This also answers the plan's question on the invariance clause directly.
5. **GAP. F04: the replacement is a split of ADV, not a removal.** The implication is correct: by the chain rule, a parcel's acceleration is `(∂_t + u·∇)u`. It is a real step, because it also needs NWT. But [R262/F01](../R262/F01.md) already words ADV as "`c = 1`: the field `u` is the velocity that carries it". MVL is the second half of that sentence, and the `u = v/c` countermodel is the one R262 used for ADV. The page should say this. It should also carry over the condition on FR41's ADV verdict: both FR41-level countermodels use model A, with a force that depends on `ν`. FR41 stars that verdict; the FR62 rows for MVL and NWT do not.
6. **GAP. F04: ledger changes are only counted as keys.** At 1394edc: 292 keys before and after is right. Also say: FR41 drops ADV and gains NWT and MVL; NWT's text ("a body") needs "or a parcel"; ADV has class law. If MVL is filed as a definition, laws go 115 to 114 and definitions 24 to 25. If filed as a law, no class count changes. The other new FR62 keys add to the ledger total, so "net change zero" is about the FR41 trade only. The page's "Price" paragraph should say so.
7. **GAP. Case page, short answer: a needed premise is missing.** The second paragraph lists what the symmetry route needs. It omits the single-valued potential for outside forces (PTF), which is NEEDED. Section 2 also has no SMF row for the symmetry and relativistic results, although both notes assume it.
8. **WORDING. MVL holds two statements.** "`u` is the velocity of matter" and "the loop moves with it". The F01 countermodel (fixed circle) breaks only the second, which is part of what the theorem claims. The first is broken by the F04 model `u = v/c`. Say which half each model breaks.
9. **WORDING. ADB and UNS.** The ADB countermodel has one entropy on the loop only at the start. So define UNS as "at the start". Read as "at all times", UNS would make ADB redundant.
10. **WORDING. Smaller points.**
    - Page section 4: "the acceleration is a gradient" needs "of a single-valued function". The PTF axis model shows why.
    - F01: "energy conservation (`Φ` and nothing else may depend on time)" is garbled.
    - F01: "BAR contains incompressible flow as a limit" holds only for uniform density.
    - F02: `e(ρ,s,|∇s|)` also assumes rotation invariance. Without it the direction of `∇s` may enter.
    - F02: the elastic energy `½c²(tr FᵀF − 3)` has a stressed rest state. Calling it neo-Hookean without that remark may mislead.
    - F02 mentions "the coordinator's hint". A note should not.
    - The page does not explain "action", "entropy" or "labels" to an outside reader.

## Verdict per premise row

| result | premise | author | review |
|---|---|---|---|
| loop theorem | NWT | NEEDED | agree; model checked, keeps the others |
| loop theorem | MVL | NEEDED | agree, with finding 8 |
| loop theorem | ISP | NEEDED | agree (viscous flow as a barotropic momentum equation) |
| loop theorem | BAR | NEEDED | agree |
| loop theorem | PTF | NEEDED | agree; all three models |
| loop theorem | SMF | UNRESOLVED | agree |
| loop theorem | mass conservation and the other unused items | REDUNDANT | agree for the theorem; not for the converse (finding 3) |
| symmetry route | ACT | NEEDED | verdict likely right, **evidence fails** (finding 2) |
| symmetry route | NWT | NEEDED | agree |
| symmetry route | RLB | NEEDED | agree; the shear wave is exact and keeps the others |
| symmetry route | UNS | NEEDED | agree |
| symmetry route | ADB | NEEDED | agree, with finding 9 |
| symmetry route | PTF, MVL | NEEDED | agree |
| symmetry route | ISP as a separate premise | REDUNDANT | agree; F02 proves it for `e(ρ,s,\|∇s\|)`, and Noether's argument covers invariant actions |
| relativistic | PFT | NEEDED | agree |
| relativistic | BAR | NEEDED | agree, once the model fixes `ε` (finding 1) |
| relativistic | particle number | REDUNDANT | only for the `p(ε)` branch with weight `f` |
| coefficient one | ADV | REDUNDANT given NWT, MVL | agree as an implication; see finding 5 |
| coefficient one | MVL | NEEDED | agree, conditional as FR41's starred verdict |
| coefficient one | NWT | NEEDED | only without Galilean invariance in the list (finding 4) |
| coefficient one | Galilean invariance | REDUNDANT given NWT, MVL | agree |
| price | INC, GIL stay | | agree; users FR41 and FR28 confirmed |

## Other points asked

- "Exactly when the acceleration is a gradient": correct for all material loops at all times, with a single-valued potential.
- FR41's `u` is the velocity in a bulk incompressible flow in `R^d` or a periodic box. It is not a flow along a surface. The replacement applies in that domain. No loop arises: FR45, the other user of NWT, does not use ADV.
- Galilean insufficiency (`u' = u − V/c`): confirmed.
- First and not second Noether theorem: agree. The relabellings do not depend on time.
- Novelty: no claim of novelty or confirmation found on the page.
- Experiment: I opened the Hegde et al. PDF. It says water ring circulation "remains nearly a constant" in free motion and falls in polymer solutions, blamed on viscosity. The page matches. The text is about one impulse setting (L100 V500) in that passage. I saw no uncertainty on the circulation in the lines I searched.
- Chen et al.: the abstract page supports "numerical work reports failure". It also reports conservation in an average sense and in two dimensions. The runs are viscous turbulence, so the page is right to call it no proof.

## Not checked

Zieve's review and the Weigand–Gharib search result. Historical remarks and dates (memory, as labelled). The whole Hegde text. The imported theorems behind FR41's model A. F05's use of FR33 beyond its premise list. The repair in finding 2 was checked only for a nonzero curl, not for existence of solutions. The author's `check.py` passes; I did not audit each assertion in it.

## Weakest step

The relativistic form (finding 1): one symbol `h` serves two different conditions, and the page states the wrong one. Next weakest is the removal of ADV, which restates part of ADV as MVL.

## Second round

2026-12-24, after the author's corrections and [P175](../../papers/P175/paper.pdf). The first round above is unchanged. Outcome: the ten findings are answered. One sentence in the case page's short answer is false (R1). The rest is minor. New checks are at the end of [review_independent.py](review_independent.py).

### Status of the first-round findings

| finding | status |
|---|---|
| 1, two relativistic weights | resolved in F03, page, paper and registry; see R5 |
| 2, ACT countermodel | resolved; see R2 |
| 3, locality and mass conservation | resolved in F02 and the paper; **not** in the page's short answer (R1) |
| 4, two lists for coefficient one | resolved |
| 5, split of ADV, condition on the force | resolved |
| 6, ledger effect | resolved |
| 7, PTF and smoothness rows | resolved; a relativistic MVL row is still missing (R3) |
| 8, two halves of MVL | resolved; see R6 |
| 9, UNS at the start | resolved |
| 10, wording | resolved |

### The points asked

1. **`D_t u = −∇h + λ(∇×u)×u`.**
   - NWT holds, with the new term read as a force. ADB holds: the force does no work, and entropy is kept by stipulation. `p(ρ)` holds. The equation is unchanged by relabelling. The loop rate is `λ` for `u = (y, x²)`.
   - ISP does not hold, since there is a second force. ISP is not a premise of this route, so this is allowed. PTF holds only if the term counts as internal (R2).
   - "No action" is shown in the needed sense: no relabelling-invariant action with the NWT kinetic term, because Noether would keep `Γ`. It is not shown that no action of any kind gives it.
   - The linear speeds `U_k ± c_s` and `(1−λ)U_k` are right, and real and separated for `λ|U| < c_s`.
   - The remark on my stress model is right. With frozen coefficients about a density gradient `g`, `ω² = −2iκ(g·k)k²`, so growth rates are unbounded. Withdraw that model as a solution-level countermodel.
2. **Relativity.** Both branches and both weights are right. `ε = nmc² + 3p/2` breaks BPE and UNS and keeps PFT and CNM. It breaks branch B because `∇×a ≠ 0` excludes every weight; F03 and the paper should say that this is the reason. The particle-destruction model is consistent initial data. Rows: CNM NEEDED in A and REDUNDANT in B, agreed. CNM UNRESOLVED in the symmetry route and the converse, agreed.
3. **Two lists.** Right. Each list has its own countermodels, and the `ν` condition matches FR41's star. R262's model is carried over correctly.
4. **FGR and CNM.** Right in F02 and the paper. The capillary fluid breaks FGR and keeps the symmetry. The ledger's FGR ("Stress depends on first gradients only", used by FR35) fits.
5. **Bookkeeping.** "Splits ADV, no gain" is right. 292 keys, and 115/24 to 114/25 under the definition reading, confirmed. The register is not changed.
6. **Page and paper.** No claim of novelty, confirmation or peer review found. The paper's statements match the notes. Sources: Zieve's PDF, which I now opened in part, gives Vinen's vibrating-wire detection of the quantum `h/m` in helium-4, so the paper's `h/m_4` stands. The Hegde statement stands as in round one. No number is taken from the unopened Weigand–Gharib source on the page or in the paper. Helmholtz 1858 and Kelvin 1869 are labelled as memory.

### Remaining items

- **R1. ERROR. Case page, second paragraph.** "It says the same as the first derivation if one more condition holds" (local energy). Two more conditions are needed: one entropy **throughout the fluid**, not only along the loop, and conserved mass for the converse. With FGR alone, a gas with non-uniform entropy and a loop on one entropy surface meets every symmetry premise but breaks BAR. F02, the paper and the registry state this correctly. Suggested text: "It says the same as the first derivation if three more conditions hold: the whole fluid has one entropy, no mass is created or destroyed, and the energy does not depend on how the stretching changes from place to place."
- **R2. GAP. F02 and F04 read the same equation in two ways.** `D_t u = −∇h + λω×u` is identical to `∂_t u + (1−λ)(u·∇)u = −∇(h + λ|u|²/2)`. That is the equation F04 uses as "NWT broken, momentum carried at another speed". F02 reads the term as an internal force, so NWT holds and ACT is broken. F04 fixes the list of forces, so the same term is on the acceleration side and NWT is broken. F01 counts a term `−2Ω×u` as a failure of PTF. State the convention once: in F02 the term is an internal force produced by the flow; in F04 the forces are those of FR41's equation. The verdicts stand under these readings. They do not stand without them.
- **R3. GAP. MVL in relativity.** F03 lists MVL as a premise. The page table has no MVL row for either branch, and the paper's F03 does not name it. Add the row (NEEDED for a fixed loop, or UNRESOLVED if no model is given).
- **R4. WORDING. Final equations page.** The F03 box shows two integrals and never says they are constant. Add "= const". The F02 heading could name the Newtonian kinetic energy and the potential.
- **R5. WORDING. Relativity on the page.** The short answer says what replaces the velocity only for the second case; say that the first uses a different weight. Section 4 writes "(one entropy)" for branch A and omits conserved particle number. Branch A also assumes an equation of state `ε(n,σ)`, which defines `σ` and `T` and is not listed. The letter `f` means both a force and a weight; `h` means enthalpy per mass, per particle and Planck's constant.
- **R6. WORDING. MVL, half (a).** F01 points to `u = v/c` without a loop rate. One line suffices: for `u = (y, x²)` as initial data, the loop carried with `u` on the unit square has `dΓ/dt = 1 − c`.
- **R7. WORDING.** The origin column has "ledger" for FGR. The plan allows STO, imported or new; the ledger gives FGR as new. The page says the ACT force "comes from no action"; write "from no such action with relabelling symmetry". The paper's ACT line should give that reason, which it now omits. "Entropy measures the heat disorder" reads oddly.

### Verdicts

All rows of the current page are agreed, under the readings of R2. The first-round disagreements (ACT evidence, particle number, NWT) are removed.

### Not checked in this round

PDF pages 1 to 6 as images (I read the source and the final page only). The SVG. The author's new F03 check line by line. Vinen's original work. The imported existence theory for the hyperbolic system.

### Weakest step

The ACT countermodel: it rests on calling a velocity-dependent term a force (R2). The only other model offered is ill-posed.
