# R276 independent review (FR53)

Reviewer: separate worker. Targets F01 to F04 were derived from [PLAN.md](PLAN.md) before the notes were read. Checks: [review_independent.py](review_independent.py).

**Summary.** No mathematical error was found in the theorems or in the numerical witnesses. There is one tagging error. The open points are the premise LTN, the price table and several omissions on the case page.

## Derived before reading

- Slow frames with mv²/2+U: momentum, mass and energy follow. d+2 frames are needed, and they must not lie on one sphere or plane. This agrees.
- Finite K: (ΔE, Δp) is linear, so d+1 frames; a constant energy shift costs one more. This agrees.
- A conserved frame derivative of energy exists for any differentiable energy. This agrees.
- Stored energy: the slow result needs a potential that all frames read equally; at finite K totals taken at one time need locality. This agrees.

## Findings

1. **ERROR (tags).** `premises.json` gives `SEP` and `FIN` the origin **new**. [FR53](../../reconstruction/FR53.md), F01 and F02 call them imported. The plan asks for the register keys.
2. **GAP (LTN verdict).** LTN introduces the tensor T whose balance is the conclusion. Without LTN the conclusion "∂T=0" cannot be stated. The countermodel calls a particle count "energy", so it changes the meaning of EAF. A better model is at hand: bodies with E=mγ² and the contact collision of F02 §3. Energy balances locally in every frame, its density and flux are contractions of a rank-three object, and Σmγv jumps. The page should also say that LTN fixes the relation of energy flow to momentum. The plan forbids that relation as an unexamined premise. LTN is examined, but it is strong.
3. **GAP (global momentum).** F03 §3 needs vanishing flux at infinity for a constant total. It has no tag. The conserved momentum is then ∫T^{0i}, field included, and not the momentum of the bodies. The page says neither.
4. **GAP (price, SEP and SFM).** F04 gives FR01 and FR04 "1 → 1". The ledger lists neither SEP nor a same-formula premise for them. The plan counts a removal only if every replacing premise is in the list. F04 explains SEP (CON as a balance of body totals needs it too). It does not mention SFM. For FR01, SFM plausibly follows from "the same L serves in both frames" in the quasi-invariance premise ([R220 F01](../R220/F01.md)); say so. Also record that FR01 holds ACT as UNRESOLVED, and its register text already names "energy and momentum as its conserved charges".
5. **GAP (price, FR07 and FR08).** The replacement is listed as "EAF + SFV". It also needs the slow body energy mv²/2 and SFM. FR07 has the domain K>0, where F04 itself says SFV is only approximate. So for FR07 "can be traded" holds only as a slow-limit statement, and "1 → 2" is a lower bound.
6. **GAP (regularity).** The Σv theorem needs a continuous f. F01 states it; the page does not ("depends on speed, is not constant and grows no faster than a power"). F01 §1 needs a differentiable E. Neither has a tag.
7. **WORDING (answer form).** The brief asks for a two-sentence answer first. The page opens with two paragraphs of about six sentences. "Energy is conserved for every observer" with mγ² holds for suitable collisions; say which.
8. **WORDING (TWB).** The short answer omits "at the same speed". This is harmless, and it can be proved. If the outgoing pair is ±w with any speed, the leading boost term gives γ_w^N g_w(n·ŵ) = γ_v^N g_v(n·v̂) for all n. Both g have minimum 2 when d≥2, so γ_w=γ_v. The premise |w|=|v| in F02 §4 is redundant. State it or leave it; the theorem is correct either way.
9. **WORDING (NCE at finite K).** With F constant, a=0 and "Δ Σaγv=0" holds trivially. The countermodel breaks "F=aγ+b with a≠0" and the balance of Σγv. Say which conclusion fails.
10. **WORDING (F03 §1).** "Bodies of constant mass" assumes mass conservation, a forbidden input. It is not needed: the V² coefficient of dE_V/dt gives dM/dt=0. Remove the assumption.
11. **WORDING (F03 §1, cosine model).** "External forces do this" sounds like a breach of completeness. No force law is among the premises. Write that v₁=t, v₂=t+π is a kinematic history with constant total energy in every frame.
12. **WORDING (F05 matrix, page §4 and §5).** The row "slow, one kind, d≥2" lists only polynomial growth; NCE and ISO are also needed, and number is conserved only for a non-trivial collision. "A quartic energy still gives momentum conservation" needs "one kind". The page's experiment omits the limits that F05 states (only the component along V, only tested processes). "At order v²/c²" for field momentum (F03) is not derived.
13. **GAP (coverage of checks).** F02.py checks none of the EAF, SFM, SEP, CLS or IDB countermodels of F02 §5. F02.py checks G only in one dimension. The models hold on inspection; SEP (known form) and IDB were checked here.

## Points pressed

- **Frames and rank.** Correct. General position is assumed and stated in the right form: no common sphere or plane (slow), no common affine hyperplane of the four-velocities (finite K). Affine general position is not enough: four points on a circle have rank 3 in d=2. The d+1 witnesses reproduce.
- **Unknown-energy theorem.** Complete for continuous f of polynomial growth. The support argument, the quadric continuation for d≥2, the dominance estimate and the derivative step are sound. Several kinds are correctly left UNRESOLVED. The 1 − cos v model is valid in d=1. TMP can probably be removed: spectral synthesis for radial mean-periodic functions (Brown, Schreiber and Taylor) with the same argument on the null cone would give it. Source not opened, so UNRESOLVED is the right verdict.
- **γ² model.** All invariants recomputed. N, Σy, Σ1/y agree. The full tensor Σu^μu^ν is equal in 3+1 dimensions, and energy balances for a symbolic boost velocity and direction. Σγ and Σγv both change. It is allowed in three dimensions; only kinematics is used. Two identical γ² bodies cannot deflect.
- **Finite-speed theorem.** Correct.
- **During interaction.** F03 §2 is correct: totals at one frame time force q=0 and δ₁=0 for two separated simultaneous kicks without a store.
- **Loops with FR01.** None found. The body energy of R220 F01 comes from the action and quasi-invariance, not from CON. R220 F02 used CON only for the reaction balance. With EAF in d+2 frames it returns Δp=0 and ΔB=0.
- **FR04.** Uses (B) with p=λk. EAF gives (B) given the covector premise with no constant. FR04 imports that premise and does not take it from CON.
- **FR07, FR08.** The cited runs (R224 F04, R227 F02) use the momentum of a static pair, as F04 says. See finding 5.
- **Novelty and confirmation.** No such claim. No measurement is quoted.

## Verdict per premise row

| rows of FR53 §2 | review |
|---|---|
| CON momentum half, low speed: REDUNDANT | agree |
| low speed: EAF, SFM, SEP, CLS, EFB NEEDED | agree |
| low speed: GAL UNRESOLVED | agree |
| Σv: EFB REDUNDANT | agree (state continuity) |
| Σv: EAF, SFM, SEP, CLS, ISO, NCE, DGE2 NEEDED | agree |
| Σv: TMP, IDB UNRESOLVED | agree |
| speed limit: EAF, SFM, SEP, CLS, EFB NEEDED | agree |
| EFB replaced: REDUNDANT | agree |
| theorem: TWB, IDB, NCE, EAF, SFM, SEP, CLS NEEDED | agree (finding 9 for NCE) |
| theorem: PLY UNRESOLVED | agree |
| slow interaction: SFV, EAF, SFM, EFB NEEDED | agree |
| local balance: EAF NEEDED | agree |
| local balance: LTN NEEDED | not established as written; a better model exists (finding 2) |
| Price: FR01, FR04 momentum half REDUNDANT given EAF | agree on the physics; bookkeeping gap (finding 4) |
| Price: FR07, FR08 would need SFV | agree; premise count is a lower bound (finding 5) |

## Not checked

- R248 F01 beyond its balance identity, FR12, FR28, FR09, FR44 and their verdicts.
- The historical remarks in §1 (recalled by the author from memory).
- The distribution-theory facts and Noether's theorem, taken as standard.
- The experiment with a real error budget.

## Weakest step

The finite-speed interaction result (F03 §3). Its premise LTN nearly contains the conclusion's content, and its countermodel is not an energy.

## Second round

2026-12-24. Read: the revised notes and checks, [RUN-001](RUN-001.md), [FR53](../../reconstruction/FR53.md), [P165](../../papers/P165/paper.tex), its registry and final equations. The first round is unchanged. [review_independent.py](review_independent.py) has new checks 8 to 10 (equal speeds, the NFI model, the LTN model). `check.py` passes.

### The points asked

1. **LTN row and NFI.** Both hold. The energy current of the mγ² bodies is quadratic in the frame vector, so it is no component T^{α0}. It balances at the contact event, and the body momentum current does not. So NEEDED is now established. The NFI model conserves T locally, has a finite ∫T^{00} = −2t and a flux at infinity. NEEDED is established. The tag is stated; positivity of energy is correctly disclaimed.
2. **Equal speeds.** The proof is correct. It needs both pairs moving, neither outgoing velocity on the line of v, and d≥2. The minimum of each side is 2γ^N, so γ_w=γ_v for every N≥1. Check 8 tests it.
3. **Recount.** By the register and the case page: FR01 1 → 3 and FR04 1 → 4 are arithmetically right. EAF, SFM, SEP (and CLS for FR04) are each needed by the trade, and none is a direct row of the case. Two remarks. For FR01, F04 says SFM is contained in quasi-invariance, which is stated on the FR01 page; under F04's own definition of "listed" ("in premises.json or on its page") that would give 1 → 2. And R220 F02 itself says that incoming bodies turn into outgoing free bodies, so SEP is used there though not listed. The cautious count is acceptable, since nothing is claimed as removed. For FR07 and FR08, EAF, SFV, SFM and mv²/2 are needed (F03 §1). CLS is not in F03's premise list; it is defensible only because the isolation in the replaced pair premise has to be kept. Say that, or give "up to 1 → 4 or 5". "Implicit premises not counted" reproduces 1 → 1 and is labelled as a second reading.
4. **New checks.** The three-dimensional G check and the LTN, NFI and mass checks are sound. In F02.py the block "unequal outgoing speed is refused" declares `gv, gu`, never uses them, and only asserts that g(0)=2. It tests no refusal. The assertion for `store2` is true by definition.
5. **Page and paper.** The short answer is right, has two sentences first, and names every NEEDED premise (EAF, SFM, SEP, CLS, EFB; ISO, NCE, dimension; TWB; SFV, LTN, NFI). No claim of novelty, confirmation or peer review was found. One overclaim is in the paper (item 14).

### First-round findings

| finding | state |
|---|---|
| 1 tags | resolved in notes and page |
| 2 LTN | resolved |
| 3 NFI, field momentum | resolved |
| 4 price, SEP and SFM | resolved |
| 5 price, FR07 and FR08 | resolved; see item 17 |
| 6 regularity | resolved (CTE, DFE) |
| 7 answer form | resolved |
| 8 equal speeds | resolved, with the right conditions |
| 9 NCE | resolved |
| 10 constant masses | resolved |
| 11 cosine history | resolved |
| 12 summaries | resolved |
| 13 check coverage | mostly resolved; see item 18 |

### Remaining items

14. **ERROR (paper, overclaim).** F05 of P165: "one elastic two-body scattering of identical particles with deflection rejects mγ² ... It rejects every higher polynomial too." The run proves the first sentence for any deflection, but the second only when the pair comes in head-on and leaves head-on along another line in one frame (TWB). Without momentum conservation, a general deflected collision need not be of that form. [F05.md](F05.md) states this correctly. The registry entry F05 ("deflected elastic scattering excludes higher polynomials in gamma") needs the same "head-on".
15. **GAP (paper, origin tags).** The "Premises" section of P165 marks no premise as imported or new. The project rule asks for it.
16. **GAP (final equations).** The F03 boxes do not name EAF; the first also omits SFM and mv²/2, and the F02 heading names no premise. Read alone, "stored energy frame independent: dP/dt=0" is false. Add the premises to the headings.
17. **WORDING (price).** The paper's table gives FR07 and FR08 only "at least 1 → 2", under a header that promises both readings; F04 gives 1 → 5 by the register. The page omits it too.
18. **WORDING (checks).** Repair or delete the two empty assertions of point 4 (check 8 here covers the speeds).
19. **WORDING (SFM and REL).** The register has `REL`, "all inertial frames are equivalent for all processes". SFM* is close to a special case of it. The plan asks for register keys where they fit; say why REL was not used, or that REL implies SFM. FR04 has a REL row, which bears on its count.
20. **WORDING (page and abstract).** γ is used in the short answer and defined below it. In the FR53 table, "given EAF and the next five rows" counts EAF twice. The abstract's "It follows when the energy of a free body is known" omits the same formula, the complete list and the free bodies.

### Verdicts

All rows of FR53 §2 are now supported as written, including LTN and NFI. The price rows stand, with item 17.

### Not checked

The page layout of P165 except its last page; P121 and P137 beyond their registry lines; the items listed in the first round.

### Weakest step

LTN remains the weakest premise: it is strong, and the page now says so. The weakest sentence is the one in item 14.
