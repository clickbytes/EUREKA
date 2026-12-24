# R273 independent review

2026-12-24. Reviewer: a separate worker, not peer review. Base 895b5d8. I derived F01, F02 and parts of F03 and F04 from the ledger and the case pages before opening the notes. Own checks: [review_independent.py](review_independent.py).

**Outcome.** The proofs for FR02, FR14 and the two partial results hold. The model for FR06 ACT does not keep a smooth weak-field limit. Several decisions rest on a new reading of a premise. I accept 12 of the 20 changed rows: 3 NEEDED, 9 REDUNDANT. The other 8 should stay UNRESOLVED. That gives 3 / 9 / 32 instead of 4 / 16 / 24.

## Findings

1. **ERROR · FR06 ACT. The model has no smooth weak-field limit.** Write $A_\mu=(-\phi,\mathbf a)$. The equations are $\nabla\cdot\mathbf E=\kappa\,\mathbf a\cdot\mathbf B$ and $\partial_t\mathbf E=\nabla\times\mathbf B-\kappa(\phi\mathbf B-\mathbf a\times\mathbf E)$. Every solution has $\mathbf E\cdot\mathbf B=0$. Keeping that in time fixes the potential:
   $$\kappa\phi=\frac{\mathbf B\cdot\nabla\times\mathbf B-\mathbf E\cdot\nabla\times\mathbf E+\kappa\,\mathbf B\cdot(\mathbf a\times\mathbf E)}{B^2}.$$
   This is of order one for arbitrarily weak fields. Exact data: $\mathbf E=0$, $\mathbf a=\varepsilon z\,\nabla(y+xz)$. Then $\mathbf a\cdot\mathbf B=0$, so Gauss holds, and $\kappa\phi=1/(1+z^2)$ for every $\varepsilon$. So $\partial_t\mathbf E$ differs from Maxwell at first order in $\varepsilon$. The potential is also undefined where $\mathbf B\to0$.
   - The case's result names "a smooth weak-field limit". That is what ANA is for. The model does not keep it.
   - "Small waves about $A=0$ still move at $1/\sqrt K$" (F01, reader page) is not shown. Only linearly polarised plane waves were checked. The corrections list in RUN-001 rejects the opposite claim without proof.
   - Existence of solutions near $A=0$ is not shown.

2. **ERROR · FR01 ACT. "CON has no meaning without it" is false.** CON can mean any frame-covariant, additive, conserved energy and momentum. Take free actions $-A_X\sqrt{1-v^2}$ ($K=1$, so $m=A$) and reactions that conserve $\sum w_XA_X\gamma(1,\mathbf v)$. A body with $A=3$, $w=1$ at rest gives two with $A=1$, $w=6/5$, $\gamma=5/4$. BOO, FIN, FST, STR, CLS and CON hold. The kinetic energy released is $1/2$, but $-\Delta\sum m=1$. So under this reading ACT is NEEDED. Under the author's reading it is redundant. The row is not decided. R232/F05 ("Fixed coefficients are part of ACT+") records the same mechanism.

3. **ERROR · FR15 SVO. The premise is hidden in CND, and the rule is applied unevenly.** CND speaks of "the rule on the conditional state". A rule that is a function of that state is SVO. R235/F05 says so: "part of the premises". The ledger row was open for this reason. F05 leaves OUT open because every other premise presupposes it. The same holds here. Keep UNRESOLVED; reading: "the rule" in CND is one function of the conditional vector and the measurement.

4. **ERROR · FR10 RAY. The open part is moved into another premise.** The clause "expanding slowly" means slowly against atoms (R229/F05 E9), and the case page's open item asks what happens otherwise. F05 assigns this to EVO ("the sources do not evolve"). That is a new reading of EVO. It also reads LGT ("massless, on the shared cone") as Maxwell's action, which the author notes. The conformal argument itself is fine for propagation between phases. Keep UNRESOLVED.

5. **GAP · FR09 MET and MIN.** The formula $E_{\mu\nu}=aG_{\mu\nu}+bg_{\mu\nu}$ uses neither. The right side does. R228/F05 defines the source law as "$T$ the stress of minimally coupled matter", so MIN is inside SRE as that run stated it. "The stress tensor" of one metric presupposes MET. F04 concedes that the meaning of $T$ uses MET. R231 also records "FR09 also uses MET, for all matter"; F05 does not mention this. The two rows stand only if $T$ means any symmetric tensor built from matter. Keep UNRESOLVED with that reading named. TOR is fine: the left side has no connection, and spin terms from torsion are not "the stress tensor alone".

6. **GAP · FR16 ZLA. Flat space does not force $\Lambda=0$.** De Sitter space has flat spatial slices and $\Lambda=(d-1)d\,H^2/2\neq0$ (checked for $d=2,3$). F04 uses a static vacuum. No listed premise says static. The step holds if FLT means "empty spacetime is flat". That is a reading. Keep UNRESOLVED.

7. **GAP · FR16 FLT.** Without FLT, KRE and FFX have no stated meaning on a curved space. The proof also adds "for a smooth space" near the charge, which is not listed. The argument is good under those two readings. Keep UNRESOLVED with them named.

8. **GAP · FR12 STR and LOC: the meaning of STR.** The ledger text says "The **free** action is strictly invariant". The model $-hT$ keeps that. It breaks strictness of the event term. The LOC proof needs the **whole** action strictly invariant. F01 (FR01) reads STR as free only. The FR12 page row ("strict rather than quasi-invariance, given boosts") does mean the whole action, so I accept both rows under that wording. The notes and the ledger text must say so. Also:
   - The STR witness needs $K=0$. R232/F05 already records it under the time-translation row. The page's "redundant for contact events" assumed $K>0$. The general-interaction question at $K>0$ stays open, and the correction should say that.
   - LOC needs a finite, differentiable $S_{\rm int}$ with no boundary term at infinity. Say so as a condition. "For fields the same two shifts apply" is not a proof for fields.

9. **GAP · FR14 PRJ and ONC.** The proof is correct. It uses ONC. The case marks ONC REDUNDANT "if boosts give one common phase", by a proof (R234/F02) that uses the phase law PRJ. The two REDUNDANT verdicts are therefore not established together. F05 should say so.

10. **GAP · FR18 CLS.** "Appears in no step" is not the whole argument. The proof needs ADE read as $E=\varepsilon_s+E_b$, with no third term. With that, CLS is redundant. Name it.

11. **WORDING · FR02.** "Group property gives linearity" (F05 table) is not true alone. HOM gives only additivity, and additive maps can be wild. What replaces continuity is U with the group: every change sends every line with velocity in $V$ to a line. F03 proves this correctly. Write it so. The result covers 1+1 dimensions and planes, as F03 says; the reader page should too.

12. **WORDING · FR21 FLB and FNC.** For FLB, state that "boson or fermion" now means the symmetry class of the wave, not the phase along an exchange path; the page's $\chi$ was a holonomy. For FNC, one particle now carries a continuous label. ONC is kept only in the sense in which spin 1/2 keeps it. Say so.

13. **WORDING · F03 step 2 (FR14).** "Multipliers that commute with it have spectrum in Π" is garbled. Meant: a function of $P$ that commutes with $f(X)$ is periodic under every $q$ in the spectrum of $f$.

14. **WORDING · checks.** In F03.py the line meant to show $n\cdot p>0$ never uses `np_`. In F04.py the FR34 check (`W - U` positive by construction), the FR16 check and the orbit-sum check for FLB are nearly tautologies. They do not test the arguments.

15. **WORDING · reader page.** It does not yet read without the project.
    - "Premise", "ledger", "case" and "verdict" are not explained. Each row is a premise **in one case**.
    - Cases appear as FR06 and so on, without names in the table. "One cone", "event term", "composition up to a phase" are not explained.
    - "Several decisions depend on how a premise is worded" is too weak. Give the reading in the table for each such row.
    - "Keep ... locality, bounded conserved energy" for FR06 must change (finding 1).
    - "Most open items are not hard calculations" is not supported. Several are (NBG, NOR, locality).
    - "Not reviewed yet" must be updated.

## The 20 changed rows

| row | author | my verdict | note |
|---|---|---|---|
| FR01 ACT | REDUNDANT | UNRESOLVED | reading: CON's energy is the free-action charge (2) |
| FR02 CTX | REDUNDANT | agree | proof checked (11) |
| FR02 CTV | REDUNDANT | agree | proof checked; $\lambda=1$ follows |
| FR06 ACT | NEEDED | UNRESOLVED | model breaks the smooth weak-field limit (1) |
| FR08 STA | NEEDED | agree | domain clause; "of every kind" read as composition at equal velocity; field momentum counted in CON |
| FR09 MET | REDUNDANT | UNRESOLVED | reading of $T$ in SRE (5) |
| FR09 TOR | REDUNDANT | agree | (5) |
| FR09 MIN | REDUNDANT | UNRESOLVED | inside SRE as R228 defines it (5) |
| FR10 RAY | REDUNDANT | UNRESOLVED | new reading of EVO and LGT (4) |
| FR12 STR | NEEDED | agree, with correction | page wording; $K=0$ only (8) |
| FR12 LOC | REDUNDANT | agree, with conditions | (8) |
| FR14 PRJ | REDUNDANT | agree | proof checked; not joint with ONC (9) |
| FR14 GAL | REDUNDANT | agree | GBO contains it; a duplicate entry |
| FR15 SVO | REDUNDANT | UNRESOLVED | hidden in CND (3) |
| FR16 ZLA | REDUNDANT | UNRESOLVED | needs flat empty spacetime (6) |
| FR16 FLT | REDUNDANT | UNRESOLVED | needs curved-space KRE, FFX and smoothness (7) |
| FR16 ISO | REDUNDANT | agree | neither bound invokes it; in $D=2$ the static exterior has constant lapse without isotropy |
| FR18 CLS | REDUNDANT | agree | name the reading of ADE (10) |
| FR21 FLB | REDUNDANT | agree | classification is right; wording (12) |
| FR21 FNC | NEEDED | agree | locality, positive norm and energy checked by hand |

## Open rows sampled

| row | my verdict |
|---|---|
| FR06 LOC | agree: no nonlocal model with a meaningful energy and no proof |
| FR07 FIN | agree: two readings of MET at $K=0$ |
| FR09 LOC | agree: hidden in the 2-jet reading of ORD. Same test as finding 3 |
| FR09 NBG | agree: no theorem or model |
| FR24 ACT | agree: the identity of the no-action equations checks ($c$ antisymmetric); no energy shown |
| FR24 DIM | agree. For $D\ge4$ only the free theory remains, which does not break the result; $D=1,2$ are open |
| FR32 MCP | agree: the withdrawn model was rightly withdrawn |
| FR44 ACT | agree: nothing listed says how the source responds |
| FR45 NWT | agree: see below |
| FR34 NOR | agree: see below |
| FR15 OUT | agree |

## The two partial results

- **Relativistic closed orbits: confirmed.** I get $\omega^2=3+rf'/f-s$ and the same equation for $s(\ln u)$. My own third-order expansion, including the change of orbit energy, reproduces the author's numerator: degree five in $s$, leading coefficient $\pm5\beta^4$, limit proportional to $(1-\beta^2)(4-\beta^2)$, and on $s=2-\beta^2$ a factor $6s^3-9s^2+6s-4$ with no rational root. C¹ is enough, because the first-order condition makes $f$ smooth. It excludes one law of motion only, as the note says.
- **Rotating massless gas: holds.** $|W|=3\int P+2T>U$ with $|W|\le(M/M_*)^{2/3}U$ gives $M>M_*$. The inequality is from R254 and existence is imported (Jang and Makino, not opened by me). The massless gas is not the case's star, so it rightly stays partial.

## Not checked

The spectral-synthesis and measurability details in FR14; universal coefficients and configuration-space cohomology beyond their standard statements; Lovelock's theorem; Jang–Makino; the FR24 kernel and projector claim; the FR44 projector claim; FR16 removal of FLT in $D=1$; rows FR07 NSG, FR09 SRE, FR17 (four), FR24 LOC, FR25 OUT, FR26 MGE, FR33 OPR, FR34 LFG, FR40 HOM.

## Weakest step

The FR06 ACT model (finding 1). Behind it: the verdicts decided by choosing a reading (FR01 ACT, FR15 SVO, FR10 RAY, FR16 ZLA and FLT, FR09 MET and MIN).

## Second round

2026-12-24. Read: the corrected notes, [RUN-001](RUN-001.md), F03.py, F04.py, [OPEN-VERDICTS](../../reconstruction/OPEN-VERDICTS.md) and [P162](../../papers/P162/paper.pdf) (all 8 pages viewed). `check.py` passes, including the two checks added to [review_independent.py](review_independent.py). The first round above is unchanged.

**Outcome.** I agree with 3 needed, 9 redundant and 32 open. No verdict changes. Two statements in the outward-facing text are wrong, one proof has a gap, and two rows cannot enter the register without a change of premise text.

### Conditions of the 12 changed rows

| row | condition checked | result |
|---|---|---|
| FR12 STR | whole action; $K=0$ | correct. The witness breaks strictness of the event term only. |
| FR12 LOC | whole action strictly invariant, finite, force dies out; bodies | correct as far as it goes; one more condition is hidden (G1) |
| FR14 PRJ | uses ONC; not joint with dropping ONC | correct and sufficient |
| FR18 CLS | ADE read with no third term | sufficient; this reads the text, it does not change it |
| FR21 FLB | "boson or fermion" is the swap symmetry of the wave | correct; it restates the conclusion, not a premise |
| FR21 FNC | continuous label; ONC as for spin 1/2 | sufficient. The case page puts the bundle premises in the first group only, so the link rows do not require one component. |
| FR02 CTX, CTV | 1+1 dimensions and planes | correct; the two hold together |
| FR09 TOR | form of the equation | correct. The 2-jet used here follows from ORD with the listed premise LOC; say so, since ORD alone is what keeps FR09 LOC open. |
| FR08 STA | every composition at equal velocity; field momentum | sufficient |
| FR14 GAL, FR16 ISO | duplicate; others kept | correct |

### The 8 rows set back

The named reading or missing step is right for FR01 ACT, FR06 ACT, FR09 MET and MIN, FR10 RAY, FR15 SVO and FR16 FLT. FR16 ZLA stays open, but the reason given ("no listed premise says static") is too strong, and so was my finding 6. R236/F05 words ATT as "a **static** isolated body attracts". That does not settle the row: a static body curves the space around it, so FLT can only speak of the empty background, and nothing says that background is static. The reading to name is "the empty background is flat and static".

### The new checks

- F04.py, rotating gas: the rotation identity and the integration by parts can fail (a wrong sign breaks them). The final inequality and $|W|\le(M/M_*)^{2/3}U$ are not checked; the second is imported from R254.
- F04.py, FR16: the static $G_{00}=0$ and de Sitter $G_{00}=H^2$ are real computations. The cone check is elementary but can fail.
- F04.py, FLB: the invariant rank with its $D=2$ control can fail. Good, for up to four particles.
- F03.py, $n\cdot p$: the identity is now about the right quantity. Its "control" is an identity of symbols and cannot fail in any informative way. Two of my own first-round lines (FR02 $\lambda$, FR21 Cauchy-Schwarz) are equally weak.

### Page and paper

- **Two partial results.** Both stand. I now opened Jang and Makino, Theorem 1: it assumes $6/5<\gamma\le3/2$, so $\gamma=4/3$ is covered, for small squared angular velocity. Compact support and the other properties are in Theorem 2. Proofs not checked.
- **Readability.** The page can now be followed without the project. Still unexplained: cosmological constant, metric, spin, gradient term, minimal coupling. The word list comes after the tables that use it.

### Remaining items

**ERROR**

- E1. **The paper overstates my first round** (P162, "Routes not independent"). I did not derive the action and locality entries before reading the notes. I wrote down four short observations (on ACT, FR14 PRJ, the relativistic circle frequency and FR09). The plan's requirement of a prior derivation of F01, F02 and five items was not met, and RUN-001 should record that. The orbit expansion was recomputed with separate code, after reading.
- E2. **The orbit result is stated without a needed premise.** The reader page says "no such force closes all orbits near every circle"; its FR45 row and F05 say "no force law with closed orbits"; the abstract and the P162 README say "no force law that closes all nearly circular orbits". Without the existence of a stable circle or of a bounded non-circular orbit these are false or empty: a repulsive force has no circle, and $k/r^3$ has no stable one. The body of the paper and F04 state the premise (EXS) correctly. Add it in the other four places and above the F04 box on the last page.

**GAP**

- G1. **FR12 LOC, changes of species.** Proposition 1 keeps the same bodies before and after. The case covers reactions. The proof extends: let a common event point $X$ join the incoming and outgoing lines. Stationarity in $X$ and $\dot p_a=F_a$ on each half-line, with invariance of the whole action under a shift of lines and $X$ together, give $\sum_{\rm out}p(+\infty)=\sum_{\rm in}p(-\infty)$; the time shift gives the energy. Add this, or add "no change of species" to the condition. The verdict stands with either.
- G2. **FR44, self-adjoint kernels.** P162 states it as fact. F01 says it was not opened and not checked by the reviewer. Say so in the paper, or drop the sentence.

**WORDING**

- W1. Page, FR12 row: "At no limiting speed" reads as "never". Write "With no limiting speed".
- W2. P162 tags: "GRP" means "frame changes form a group" here, but in the register GRP is date independence (FR14). The register tag for FR02 is REL, and for "PAR" it is ISO.
- W3. P162 F01: "Linear waves solve it" should be "linearly polarised plane waves".
- W4. P162 F04, flatness: smoothness at the charge is also needed (F04 names it).
- W5. F01.py docstring still says "countermodel".
- W6. FR16 ZLA reason, as above.

### First-round findings

| finding | state |
|---|---|
| 1 FR06 ACT | resolved (W3, W5 remain) |
| 2 FR01 ACT | resolved |
| 3 FR15 SVO | resolved |
| 4 FR10 RAY | resolved |
| 5 FR09 MET, MIN | resolved |
| 6 FR16 ZLA | resolved; reason to sharpen (W6) |
| 7 FR16 FLT | resolved (W4 in the paper) |
| 8 FR12 STR, LOC | resolved as to the reading; G1 is new |
| 9 FR14 and ONC | resolved |
| 10 FR18 CLS | resolved |
| 11 FR02 | resolved |
| 12 FR21 | resolved |
| 13 spectral sentence | resolved |
| 14 checks | mostly resolved ($n\cdot p$ control) |
| 15 reader page | mostly resolved (W1, unexplained words) |

### What can be written into the register

**As they stand (10),** with the condition recorded in the evidence note: FR02 CTX, FR02 CTV, FR08 STA, FR09 TOR, FR14 PRJ, FR14 GAL, FR16 ISO, FR18 CLS, FR21 FLB, FR21 FNC. For FR14 PRJ, note beside it that it is not joint with the existing REDUNDANT on ONC.

**Only with a change of premise text (2):** FR12 STR and FR12 LOC. The STR text says "the free action is strictly invariant". Under that text the STR witness keeps STR, and the LOC proof lacks its hypothesis. FR01 reads the same key as the free action, so do not rewrite it in place: add a separate FR12 premise ("the action of the whole process is strictly invariant") with a dated correction, or leave both rows UNRESOLVED. LOC also needs G1.

If the two FR12 rows are not rewritten, the register gets 2 needed and 8 redundant from this run.

### Not checked in this round

The new text of RUN-001 beyond its table and lists; the SVG and PNG of the last page separately from the PDF; `render.txt` hashes; the items listed as not checked in the first round. Jang and Makino was read only at the theorem statements.

**Weakest step now:** the FR12 pair, which depends on a premise text the register does not have.

## Third look

2026-12-24. Scope: the two steps added after the second round (F04, one orbit to a stable circle; F02, FR12 reactions), and the statements of E1 and E2 in RUN-001, OPEN-VERDICTS and P162. Read by hand. No new machine check. No verdict changes. No ERROR.

**F04 step: correct when "bounded" means $0<r_{\min}\le r(t)\le r_{\max}<\infty$ for all $t$.** Write $U_h=V+\sqrt{1+h^2/r^2}$. With $k(r)=r^3f\,\gamma$, $\gamma-1/\gamma=rf$ (so $k=h^2$ on circles), $U_h'$ has the sign of $k-h^2$. A bounded non-circular orbit has $U_h\le E$ on its range of radii, with equality at both ends (turning points or limiting circles) and smaller values inside. So there are $a<b$ with $k(a)<h^2<k(b)$. The mean value theorem gives a point with $k>0$ and $k'>0$, which is a stable circle. No Sard step is needed.

- G3. **"Bounded" is not defined in F04, P162, OPEN-VERDICTS or final-equations.** If it means only bounded above, the step is false: for $f=k/r^3$ there are orbits with $h\ne0$ that fall into the centre, and no stable circle exists. Say "stays between two positive radii for all times" (R266/F02 has this definition).
- W7. P162 and OPEN-VERDICTS omit "nonzero angular momentum", which F04 states. With $r_{\min}>0$ the conclusion still holds for a radial orbit (take small $h>0$), but F04's proof does not give that argument. Use the same wording in all places.

**F02 reaction proof: correct.** The signs of the two vertex equations and of the two shift identities agree, the offset $B$ is inside $E$, and the event term of the FR12 STR model gives $\Delta\sum E=h$, as it should.

- W8. "Several events are treated one point at a time" is not right: a shift moves all event points together, so invariance fixes only the sum $\int\sum F+\sum_kQ_{x,k}=0$ (likewise for time). The result still follows: add all vertex equations and all line integrals, and the internal lines cancel.
- W9. $Q_T$ is "at fixed lines", but the lines end at $T$. Define it by $\delta S_{\rm int}=\int\sum F\cdot\delta x\,dt+Q_x\cdot\delta x+Q_T\,\delta T$, with $Q_T$ containing the effect of moving the ends. Stationarity in $X$ and differentiability in $X$ should also appear in the list of conditions.

**E1: stated correctly** in RUN-001, OPEN-VERDICTS and P162. This withdraws the opening sentence of the first round above ("I derived F01, F02 and parts of F03 and F04 ... before opening the notes"): see E1 of the second round.

**E2: stated correctly** (the existence premise is present in RUN-001, F05, OPEN-VERDICTS, the P162 abstract, section, README, registry A05 and final-equations), apart from G3 and W7.
