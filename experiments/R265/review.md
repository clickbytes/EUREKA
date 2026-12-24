# R265 review · FR44

2026-12-24. Independent review of the plan, notes and case page. Exact checks: [review_independent.py](review_independent.py). The author's checks also pass (`check.py`).

Verdict: the numbers are right. The outcome CONDITIONAL is right. Fix findings 1–6 before the page is used.

## Own derivation (made from the plan alone)

Signature $(-,+,+,+)$, $\Box\bar h_{\mu\nu}=-16\pi GT_{\mu\nu}/c^4$, $\partial_\mu T^{\mu\nu}=0$, retarded solution, compact slow source.

- **F01.** $\int T^{00}$, $\int T^{0i}$ and the angular momentum are constant. $\int T_{ij}=\frac12\ddot I_{ij}$. The TT projector removes the trace. A helicity $\pm2$ wave has no $\ell=0$ or $\ell=1$ part.
- **F02.** Flux $(c^3/32\pi G)\langle\dot h^{TT}\dot h^{TT}\rangle$. Sphere average $\langle|\Lambda Q|^2\rangle=\frac25|Q|^2$. So $P=(G/5c^5)\langle\dddot Q\dddot Q\rangle$.
- **F03.** $\dot a=-64G^3\mu M^2/5c^5a^3$, $\dot f=\frac{96}{5}\pi^{8/3}(G\mathcal M/c^3)^{5/3}f^{11/3}$. One signal gives $(1+z)\mathcal M$.
- **F04.** With $T={\rm tr}\,\dddot I$: a scalar coupled to the trace gives $(G/c^5)(\dddot Q^2/30+T^2/9)$. A scalar coupled to rest mass only gives $T^2/36$ instead. A scalar dipole is $(G/3c^3)|\ddot D|^2$. The massive tensor as $m\to0$ is helicity 2 plus helicity 0 at one third of the static strength: $\frac15+\frac1{90}=\frac{19}{90}$, which is $19/18$ of $1/5$, and $19/24$ after $G\to\frac34G$. In $D$ dimensions the TT fraction is $(D-2)(D+1)/((D-1)(D+2))$ and $P\propto\omega^{D+3}$.

All of these agree with the author. The Peters–Mathews factor was recomputed exactly and agrees.

## Findings

1. **ERROR · the headline omits the imported step.** The first paragraph of [FR44](../../reconstruction/FR44.md) asks the reader to accept the power and orbit laws from the listed premises. Orbiting bodies in the plan's question are bound by gravity. For them the matter source is not conserved, and F02 §5 imports the total source (SLF). NSG and ACT are also listed as unresolved. Say in the first paragraph: "for bodies held together by their own gravity, one step is imported from the next order of the theory and is not proven here".
2. **GAP · the slow-motion witness is not isolated.** [F01](F01.md) states that the source occupies a bounded region. The witness in §4 has a Gaussian profile, which does not. The repair is easy. Take $b=(1-r^2/d^2)^4$ inside $r<d$ and zero outside, $f_{ij}=M_{ij}g\,z\,b$. Then $I_{ij}=0$ still holds and $\tilde f\propto k_z\int z^2b\ne0$. A static dust of the same support, denser than $|\partial\partial f|$, keeps $T^{00}\ge0$ (near the boundary it must fall off no faster than $\partial\partial f$). The dust is conserved without stress in the linear theory.
3. **GAP · the formula is a leading term, and the page does not say so.** The witness radiates at every $\omega d/c>0$, also at very small values, while $Q\equiv0$. So slow motion does not make $P=(G/5c^5)\dddot Q^2$ exact, and the sentence "relative corrections are of order $(\omega d/c)^2$" (F02 §3) fails when $Q$ vanishes or is suppressed. The correct statement is: $P$ equals the quadrupole term plus higher multipoles, which are smaller by $(v/c)^2$ than the generic size $G(Md^2\omega^3)^2/c^5$. Add "at leading order" to the short answer. The current quadrupole, which is one of these terms, is not mentioned in F01.
4. **GAP · two premises are missing from the table.** F02 §1 assumes an action with at most two derivatives. Without it the uniqueness of the action fails (higher-derivative terms add further states). It is folded into "GIT as used here", but the GIT text in `premises.json` does not contain it. List it, with verdict UNRESOLVED or NEEDED with a witness. ATT (attraction, and $G$ from the static force) is used in F02 and F04 and has no row.
5. **ERROR · FR08 is misquoted.** [F05](F05.md) says FR08 supplies "the static $1/r^2$ law that fixes $G$, attraction, $D=3$". [FR08](../../reconstruction/FR08.md) says geometry supplies neither the strength $G$ nor the sign, and it takes $D=3$ as a premise.
6. **ERROR · the limit on fitted masses is wrong for J1738+0333.** F05 says the masses come from timing effects computed in the tested theory; FR44 §5 says the masses are fitted within it. For J1738+0333 the white-dwarf mass and the mass ratio come from optical observations. The opened paper calls these constraints theory-independent. State the limit for the two double neutron stars only.
7. **WORDING · the tidal countermodel needs a spin state.** Tides can also move spin energy into the orbit (the Moon recedes). "$P_{\rm tide}>0$ and the period falls faster" holds for non-spinning or slowly spinning bodies. Say so. The NEEDED verdict then stands.
8. **GAP · the identity of F01 is applied to a source that is not compact.** Gravity's stresses in $\tau^{ij}$ reach to infinity, and field energy inside $\tau^{00}$ would have a divergent second moment. F02 §5 should say that the identity is used at leading order, with $\tau^{00}=\rho c^2$ and the Newtonian field stress, where it is the tensor virial theorem and the boundary terms do not change in time.
9. **WORDING · NSG has two meanings.** In F02 it says gravity's stresses are negligible and is a premise of the main proof. In FR44 it is "weak internal gravity of the bodies", UNRESOLVED for bound bodies, with a link to F02 §5, which does not treat it (the "Limits" list does). In F02, "weakly self-gravitating" means "not held together by gravity"; say that.
10. **WORDING · the role of the dipole.** A massless spin-2 wave has no dipole part whatever is conserved. Momentum conservation is what makes the source consistent and what removes the dipole in the scalar or vector exits. The sentence "Conservation laws remove the dipole, but it is the spin..." can mislead.
11. **WORDING · the dimension countermodel.** It also changes the static force to $r^{1-D}$, and there are no stable circular orbits for $D\ge4$. The inverse square is not a listed premise, so the verdict stands, but say it. Only the frequency power and a non-zero angular factor are derived, not the coefficient.
12. **WORDING · the orbit parameters are not only recalled.** `sources.md` says so, but $P_b$, $e$ (Table 2), both masses and the predicted $\dot P_b$ (Eqs. 22–23) are in the text of Weisberg and Huang. Nothing needs to be dropped; correct the depth. The ratio $0.9983\pm0.0016$, the Kramer sentence, the J1738 numbers and Poddar Eq. (2.29) at $m_g\to0$ were also found in the opened texts.
13. **WORDING · checks and labels.** `F03.py` and `F05.py` have no negative control, and `F05.py` only compares typed numbers. The table entry "scalar: $1/6$" is a ratio to $1/5$, while §4 quotes the factor $1/30$; write "1/6 of the law". The short answer uses $Q$ before it is defined. Einstein 1916/1918 in FR44 §1 should also be marked as recalled.

## Verdict on the premise rows

| premise | author | review |
|---|---|---|
| massless spin-2 with full gauge symmetry (GIT) | NEEDED | agree. Both witnesses keep attraction, $D=3$, retarded fields and a conserved source. The massive one keeps the inverse square only for distances far below its range. |
| no other long-range field (ONF) | NEEDED | agree. $(1+\alpha^2/6)/(1+\alpha^2)\ne1$ at equal charges. |
| slow motion (STA) | NEEDED | agree, after finding 2; the witness must be read at $\omega d/c\sim1$ (finding 3). |
| no incoming waves (NIW) | NEEDED | agree. |
| three dimensions (DIM) | NEEDED | agree, with finding 11. |
| conserved energy and momenta | REDUNDANT | agree; the proof is complete (gauge identity). |
| one coupling strength for linked species | REDUNDANT | agree; "linked" is essential (FR17) and is stated in the row. |
| positive wave energy | REDUNDANT | agree, given attraction and the two-derivative action (finding 4). |
| action (ACT) | UNRESOLVED | agree. |
| gravity's stresses in the source (SLF) | UNRESOLVED | agree; see findings 1 and 8. |
| weak internal gravity (NSG) | UNRESOLVED | agree as a verdict; repair finding 9. |
| nothing else drains the orbit (NDR) | NEEDED | agree, after finding 7. |
| adiabatic Newtonian orbit (ADB) | UNRESOLVED | agree. |
| attraction (ATT), two derivatives | absent | add rows. |

## Self-gravitating bodies: what is proven

Proven: if a conserved total source exists with $\tau^{00}=\rho c^2$ at leading order, then $\int\tau^{ij}=\frac12\ddot I^{ij}$, whatever the stresses are. Not proven here: that a consistent theory supplies this source with the same $G$, and that strong-field bodies enter with their total masses. Both are imported. This is the weakest step, because every system in §5 depends on it.

## Second round

2026-12-24. Reviewed: the revised notes, [FR44](../../reconstruction/FR44.md), [P154](../../papers/P154/paper.pdf) (all pages viewed at low resolution), its registry and README, and `check.py`, which passes and now also runs the review checks. New checks: §9 and §10 of [review_independent.py](review_independent.py). The first round above is unchanged.

The added numbers are right for the conventions they use. One sufficiency claim is too strong (S1), and one number uses a different $G$ from its neighbour (S2). Fix S1 and S2 before release.

### New findings

- **S1. ERROR · the premise list does not give the law.** Take the tensor with its two-derivative action and add a scalar of mass $m$ with its own two-derivative action, coupled to the trace at one third of the tensor strength. It keeps GIT (read, as in F04 §2, as a statement about the tensor), ONF (its range is finite), TWO, ATT, DIM, STA, NIW and ACT. For $\hbar\omega\gg mc^2$ the power is not the quadrupole law. It is the linear $R+\alpha R^2$ model written in other variables. So "the law follows if ..." in FR44, the paper abstract, registry A01 and README is false as stated. Repair: replace "no other long-range field" by "no other field that the source can radiate at its frequency" (in words: no other long-range field, and no other state lighter than $\hbar\omega/c^2$ that couples to matter). The equal-charge scalar stays a witness for it.
- **S1, consequence for TWO.** TWO is not an independent NEEDED premise. $R+\alpha R^2$ fails only because it has an extra radiated scalar, which in scalar-tensor variables has a two-derivative action. With the repaired premise the witness is excluded. Merge it into that premise, with $R+\alpha R^2$ as a second witness, and mark TWO as a separate premise UNRESOLVED. (Higher derivatives that add no state should not change the residue of the massless pole; this is a sketch, not a proof.) F04 §6 and P154 p. 5 already state the reading problem; the table, the short answer and the paper's verdict table do not.
- **S1, consequence for $G$.** The row "$G$ is the static-force constant, REDUNDANT given GIT, ONF, TWO" also needs the repaired premise. With the added scalar the static force at short range is $4G/3$.
- **S2. ERROR · $19/18$ uses the long-range $G$.** Radiation above threshold needs $\omega\gg mc^2/\hbar$. Slow motion needs $d\ll c/\omega$. So $md\ll1$: the source is deep inside the Yukawa range, where the static force is $4G/3$. F02 defines $G$ by the force between slow bodies, and the massive-tensor row matches $G$ at that short range ($19/24$). With the same convention $R+\alpha R^2$ also gives $19/24$. With $G$ measured at distances far beyond $\hbar/mc$ it gives $19/18$. The verdict survives either way. State which $G$ is meant, in F04 §6, FR44, P154 (p. 5 and the final table) and the registry.
- **S3. GAP · two imported steps, not one.** The short answer says that every observed case needs one imported step. Every system in §5 contains a neutron star, so it also needs the strong-field step (WIG row). Write "two steps are imported: gravity's stresses in the source and, for neutron stars and black holes, strong internal gravity". "Every observed case is held by gravity" is reasonable but has no source. The same sentence is in the paper abstract.
- **S4. WORDING · the action.** The short answer and the abstract say "the law follows if" without "the equations come from an action". The proof uses it, and its row is UNRESOLVED. Registry A01 includes it. "On the light cone" is also missing from the short answer.
- **S5. WORDING · the strong-field row.** "Bodies with strong internal gravity enter with total masses (weak internal gravity not needed, WIG)" states a claim as a premise. Write "weak internal gravity of each body (WIG): UNRESOLVED; dropping it is imported".
- **S6. WORDING · rows that need a holding force.** The repulsive and $R+\alpha R^2$ ratios in the final table are for a binary held by other forces (with $\kappa<0$ gravity cannot hold it). Say so there. The tidal countermodel is a gravity-bound binary, so it leans on the imported step; a rotor with friction would avoid that.
- **S7. WORDING · leftovers.** F05 still says "weakly self-gravitating". The RUN-001 bullet for F01 still says that conservation removes the dipoles, and the F04 bullet lacks the two new witnesses.

### The other points asked

- **Attraction.** NEEDED for a loss: agree. $\kappa<0$ keeps GIT, ONF, TWO, $D=3$ and retarded solutions, and reverses the sign. The signed formula with $G<0$ still holds, and the page says so. The merge with positive wave energy is right within TWO, since one $\kappa$ fixes both.
- **Compact source.** Correct. $b\in C^3$, $I_{ij}=0$, $\tilde f\propto k_z$, and $\partial_x\partial_y(zb)=48xyz(1-r^2/d^2)^2$, so the dust profile bounds $|T^{00}|$. Every premise except STA holds, and the formula fails at $\omega d/c\sim1$.
- **Leading term.** Correct as now stated.
- **Experiment text.** The numbers and the limits agree with the sources opened in the first round. "Predicted" for J1738+0333 means predicted by general relativity. No finding.
- **Paper.** The equations agree with the notes. No layout fault was seen. No claim of novelty or new data. Its open items are S1–S4 and S6.

### First-round findings

| # | status |
|---|---|
| 1 imported step in the headline | resolved; extended by S3 |
| 2 compact witness | resolved |
| 3 leading term | resolved |
| 4 missing rows | resolved; the new TWO row raises S1 |
| 5 FR08 | resolved |
| 6 J1738 masses | resolved |
| 7 tidal spin | resolved |
| 8 virial identity | resolved |
| 9 NSG | resolved in F02 and FR44; see S5 and S7 |
| 10 dipole | resolved in F01, FR44 and P154; see S7 |
| 11 dimensions | resolved |
| 12 orbit parameters | resolved |
| 13 checks and labels | resolved |

### Verdict on the changed rows

| premise | review |
|---|---|
| ONF | NEEDED, but too weak as worded: extend to every radiated field (S1) |
| TWO | merge with ONF, or UNRESOLVED (S1) |
| ATT, with positive wave energy | agree |
| $G$ from the static force | REDUNDANT only with the repaired ONF |
| WIG | UNRESOLVED: agree; reword (S5) |

The weakest step is still the passage to bound, strong-field bodies, on which every observation rests.
