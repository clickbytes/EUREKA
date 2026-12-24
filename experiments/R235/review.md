# R235 review · FR15

[Plan](PLAN.md) · [case page](../../reconstruction/FR15.md) · [reviewer checks](review_independent.py). The five targets were derived from the plan before the author's notes were opened. Replay `.venv/bin/python experiments/R235/review_independent.py`.

## Summary

The mathematics of F01, F03, the F02 cubic rule and trine, the signalling numbers and the F04 theorem holds. No hidden Born rule was found in F04. Three premise verdicts must change: STA (not established as NEEDED), local covariance and continuity (both REDUNDANT). One countermodel (CND) does not keep certainty as stated; a different model does, so the verdict stands and is stronger.

## Findings

### E1 · ERROR · "STA is NEEDED"

The plan requires a model that breaks the premise and keeps all the others. Non-equilibrium pilot-wave theory does not. It breaks DEN in route A (DEN says $P_i=f(\psi_i)$, so it contains STA), NCX in route B and NSG in route D. F05 says the model keeps only conservation, normalization and the node condition. The row in the case table is therefore wrong.

For routes B and B′, STA is in fact REDUNDANT. Take any preparation that passes the test $\Pi_\psi$ with certainty, with any hidden variables. If its outcome frequencies satisfy NCX and NRM, Gleason gives ${\rm Tr}(\rho\,\Pi)$, CRT gives $\rho=\Pi_\psi$, so the frequencies are $|\langle\phi|\psi\rangle|^2$. They depend on nothing else. That is STA, derived. In route A, STA is part of DEN. In route D, it is part of CND (the rule sees only the conditional state). So the sentences "none removes STA" (F05) and "every route assumes that one state vector fixes probabilities" (case page) need the same correction. What all routes keep is single outcomes with probabilities and the Hilbert-space structure.

The pilot-wave example may stay as: conservation, normalization and the node condition alone do not fix the density.

### E2 · GAP · Local covariance (COV) is REDUNDANT

COV is used only to get $q_j=1/N$ in step 1. It follows from NSG, CND and CRT.

All states $\Phi(\chi)=N^{-1/2}\sum_j|j\rangle_A|\chi_j\rangle_B|j\rangle_C$ are related by unitaries on $BC$. So Alice's record probabilities $q_j$ do not depend on $\chi_1,\dots,\chi_N$, whatever they are. By CND and NSG, $F_b=\sum_jq_jP(b|\chi_j)$. Reordering the $\chi_j$ does not change $\rho_B$, so it does not change $F_b$. Take $\chi_k=b$ and every other $\chi_j=b'\perp b$. CRT gives $P(b|b)=1$, $P(b|b')=0$. So $F_b=q_k$ for every choice of $k$. Hence $q_j=1/N$. $\square$

No relabelling symmetry and no basis symmetry is used.

### E3 · GAP · Continuity (CTY) is REDUNDANT

In step 2 let $\chi_j\in B\otimes R$ be purifications of arbitrary states $\rho_j$ of $B$. Then $P(b|\chi_j)=F_b(\rho_j)$, so
$$F_b\Big(\frac1N\sum_j\rho_j\Big)=\frac1N\sum_jF_b(\rho_j)$$
for all states $\rho_j$. $F_b$ is rationally affine and $0\le F_b\le1$.

Interior. Let $\rho_0$ have full rank, $\rho_0+x$ be a state for $|x|\le r$, and $G(x)=F_b(\rho_0+x)-F_b(\rho_0)$. Rational affinity gives $G(x/n)=G(x)/n$. So $|G(y)|\le1/n$ for $|y|\le r/n$. $F_b$ is continuous on full-rank states, hence affine there: $F_b(\rho)={\rm Tr}(E_b\rho)$.

Boundary. Let $\sigma$ be any state, for example a pure one, and $\tau=1/d$. Then $(\sigma+\tau)/2$ has full rank and $F_b\big((\sigma+\tau)/2\big)=\tfrac12F_b(\sigma)+\tfrac12F_b(\tau)$. Both other terms are ${\rm Tr}(E_b\,\cdot)$, so $F_b(\sigma)={\rm Tr}(E_b\sigma)$. $\square$

With E2 and E3 the theorem is: **STA, ENT, NSG, CND, CRT and normalized probabilities imply the Born rule in every finite dimension.** The rule need not even be the same on $A$ and on $B$.

### E4 · GAP · The CND countermodel breaks certainty; a better one exists

CRT is stated for every $\Pi$ whose range contains the state. The product-of-marginals model gives "both records agree" probability $1/2$ on $(|00\rangle+|11\rangle)/\sqrt2$. As stated it is not a countermodel. The case page hides this in "with CRT for single outcomes", and leaves open whether certainty on merged records makes CND redundant. It does not, for any fixed number $n$ of parts. The proof of the theorem uses four parts at most.

Single system: $g(a|\rho)=\rho_{aa}+\epsilon\sum_{a'}|\rho_{aa'}|^2(\rho_{aa}-\rho_{a'a'})$, $0<\epsilon\le1/n$. It sums to 1, is nonnegative, continuous, unitarily covariant, gives certainty, and is not Born.

Joint local records on $n$ parts, amplitudes $M$: start from $|M|^2$. For each part $X$ and each pair $a,a'$ of its outcomes, move $T=\epsilon|\rho^X_{aa'}|^2(p_a-p_{a'})$ from $a'$ to $a$, inside the columns $b$ (records of the other parts) in proportion to $m_b=\min(|M_{ab}|^2,|M_{a'b}|^2)$.

- Zero cells stay zero, because $m_b=0$ there. So every merged record that contains the state is certain.
- Other parts' marginals do not change. Part $X$ gets exactly $g(\cdot|\rho_X)$. So NSG holds.
- Positivity. $|\rho_{aa'}|^2\le(\sum_b\sqrt{m_b\max_b})^2\le(\sum_bm_b)(p_a+p_{a'})$. So the amount taken from the cell $(a,b)$ towards $a'$ with $p_{a'}>p_a$ is at most $\epsilon m_b(p_{a'}^2-p_a^2)\le\epsilon|M_{ab}|^2p_{a'}^2$. Summed over $a'$ and over parts, at most $n\epsilon|M_{ab}|^2$.
- CND fails: the joint probability is not $g_A\times g(\cdot|\chi_a)$.

So CND is NEEDED with full certainty. This model treats the split into labs as given, as the author's model does. An unbounded number of parts was not treated. The script checks the model exactly for up to four parts.

### W1 · WORDING · Premise list of route D

Normalization (outcome probabilities sum to 1) is used in steps 1 and 4 and is not listed. NSG also contains independence from remote unitaries and from uncorrelated extra parts; say so where it is named. STA is tagged "imported" in F04 and "new" in F01, F02 and the case page. "$N\ge\dim B$" in step 1 is not needed.

### W2 · WORDING · Kauten et al.

The quoted $(-1.1\pm1.6)\times10^{-3}$ is the raw value (Table I). The authors' final values, corrected for detector nonlinearity (Table II), are $(0.0\pm1.6)\times10^{-3}$ quantum, $(1.3\pm1.8)\times10^{-4}$ semiclassical and $(0.0\pm3.1)\times10^{-5}$ classical, all within one standard deviation of zero. F05 and the case page should say this. Opened and confirmed: the Table I numbers; Sinha's $0.0064\pm0.0119$, $0.0073\pm0.0018$ and "better than 0.01"; Sawant's $10^{-6}$, $10^{-3}$ and central-intensity normalization.

### W3 · WORDING · F02 "Any c+h(c) with h(1−c)=−h(c), small enough, does the same"

False as stated: $h=\epsilon(1-2c)$ is small and odd about $1/2$ but gives $\mu(\hat s)=1-\epsilon$. Require $h(0)=0$, $|h(c)|\le\min(c,1-c)$ and $h\ne0$. The displayed cubic is correct.

### W4 · WORDING · F03 and "which premise can be traded"

The marginal reading needs $g(1)=1$, a certainty premise that MRG does not contain. "HD3 is not needed if (PRD with DEN)" also needs NRM2. The F03 theorem itself is correct.

### W5 · WORDING · Small items

F04: the amplitude of $(-,1)$ is $+1/\sqrt6$, not $-1/\sqrt6$; the probabilities are unaffected. F01 table, real rotations only: the cross term $\gamma\,{\rm Re}\,z\,{\rm Im}\,z$ is also conserved. F02: NRM as written ($\mu$ a function of $\Pi$, additive) already presupposes NCX; the NCX countermodel keeps only additivity inside one measurement, so state NRM that way.

## Answers to the attack list

- (a) The relative state is linear algebra. $\rho_B$ is defined from $\Psi$ without probabilities, and real weights come from affinity, not from a Born weight. No countermodel exists under the listed premises; two of them are superfluous (E2, E3).
- (b) Correct. One fixed pair suffices. $N\ge3$ gives a spectator that lets $a+b$ take every value up to 1. $f\ge0$ with normalization gives $|G|\le1$, which gives linearity. At $N=2$ on unit states only $g(s)+g(1-s)=1$ remains. On states of every norm, two sites suffice.
- (c) The proof is correct. The product rule alone is not additivity: every normalized $p$ rule factorizes. Additivity enters through NRM2 applied to a bare local $g$ (DEN). The $p$ rules have no such $g$, so there is no conflict.
- (d) $c$ is the squared overlap. The cubic rule is nonnegative and noncontextual. The trine sum $1-\cos3\theta/8$ and the effects proof are correct.
- (e) $2/3$ and $8/9$ are correct.
- (f) STA: see E1. CND: see E4.
- (g) See W2.
- (h) Yes. The first paragraph, the table and "Open" say that no route explains single outcomes.

## Verdict per row of the case table

| Premise | Author | Review |
|---|---|---|
| STA | NEEDED | **Change.** REDUNDANT in routes B, B′; part of DEN (A) and of CND (D) |
| single outcomes exist | UNRESOLVED | agree |
| DEN (A) | NEEDED | agree |
| NRM on all states (A) | NEEDED | agree |
| NUL, one size | NEEDED | agree |
| NUL, two sizes | REDUNDANT | agree |
| three outcomes (A, B) | NEEDED for one system | agree |
| regularity of $f$ | REDUNDANT | agree |
| dynamics, linearity (A, given NRM) | REDUNDANT | agree |
| NCX (B) | NEEDED | agree (W5) |
| NRM (B) | NEEDED | agree |
| CRT (B) | NEEDED | agree |
| product rule, two outcomes only | NEEDED | agree |
| product rule, shared $g$ | REDUNDANT | agree |
| NSG (D) | NEEDED | agree |
| CND (D) | NEEDED, CRT for single outcomes | **Stronger.** NEEDED with full certainty (E4) |
| CRT (D) | NEEDED | agree |
| entanglement (D) | NEEDED | agree |
| local covariance (D) | UNRESOLVED | **Change.** REDUNDANT (E2) |
| continuity (D) | UNRESOLVED | **Change.** REDUNDANT (E3) |
| NCX (D) | REDUNDANT | agree |

E2 to E4 are the reviewer's own arguments and have not had a second reader.

## Second round (2026-12-24)

Read: the corrected F01–F05 notes, [RUN-001](RUN-001.md), [FR15](../../reconstruction/FR15.md), [P124](../../papers/P124/paper.tex) source, registry and final-equations page. The other PDF pages were not inspected by eye. `check.py` passes, including the extended [reviewer script](review_independent.py).

### 1. The restriction on E4

The author is right. In the extension, a transfer for part $A$ is spread over the joint records $(b,c)$ with weights that depend on $C$'s basis. So $\sum_ct_{bc}$, and with it the $AB$ table, depends on that basis. $A$ and $B$ can see it by comparing records. My first-round "NSG holds" is true for single parts only.

The verdict "CND is NEEDED (at most two measured parts)" is stated correctly and is the right one to publish. The theorem uses CND and NSG only for two measured parts, and the two-part model satisfies every premise in that domain. (Read literally, single-part NSG with up to four measured parts is also met by the extension. That is weaker than what relativity would ask, so nothing should rest on it. Unbounded numbers of measured parts are not treated.)

In the two-part model, "is not $p_a$ when there is coherence between outcomes of unequal weight" holds in general, not for every such state: for three or more outcomes the terms can cancel.

### 2. The premise list of the theorem

**N1 · ERROR · NRM is REDUNDANT, and its countermodel is wrong.** The model "every probability equals 1" does not satisfy NSG. Alice's marginal is $\sum_bP(a,b)=d_B$, not her local probability 1.

Normalization in fact follows. Take the product state $|a_0\rangle|\chi\rangle$ (ENT). CRT gives $Q(a_0)=1$. CND gives $P(a_0,b)=P(b|\chi)$. NSG says $\sum_bP(a_0,b)=Q(a_0)$. So $\sum_bP(b|\chi)=1$ for every state $\chi$ and every basis. $\square$

So the theorem is: STA, ENT, NSG, CND and CRT imply the Born rule. Probabilities are still assumed nonnegative. The D/NRM row becomes REDUNDANT, the trivial model goes, and the list changes in F04, F05, the case page, P124 (abstract, F04 boxes and countermodel table, final equations) and the registry. My first-round W1 asked for NRM to be listed and did not see this.

Premises used but not fully stated:

**N2 · WORDING.** Step 2 uses a unitary on $B$, $R$ and $C$ together. NSG must say that a part's probability ignores any **joint** unitary on all the other parts. "Unitaries applied there" can be read as separate unitaries in separate laboratories, especially with P124's definition of a part.

Nothing else is missing. The tensor product, orthonormal sets as measurements, and ancillas of every finite size are stated. Four parts and two measured parts are enough; lumping the remote factors covers the purification argument.

### 3. STA by route, and the NRM (D) model

- B and B′: REDUNDANT is correct. A and C: "contained in DEN, not tested" is correct.
- **N3 · GAP.** STA is in the theorem's premise list but route D has no STA row in the case table. Add "UNRESOLVED (built into CND; not tested separately)".
- NRM (D): see N1.

The table also has no DEN or NRM2 row for route C, although F03 gives both countermodels (normalized $p=4$; $g=s^2$).

### 4. Case page and paper

**N4 · ERROR · The short answer overclaims.** It says the rule follows from no signalling "together with certainty for a system already in the tested state". The conditional-state rule is missing, and the page's own table marks it NEEDED. Entanglement is only hinted at. Suggested text:

> Quantum theory says that the probability of a result is the squared size of its amplitude. This can be derived from other assumptions: for example, that one partner of an entangled pair cannot signal to the other by choosing what to measure, that after one partner's result the other is described by the matching quantum state, and that a system already in the tested state passes the test. The derivations here all assume that each measurement gives one result with some probability and that states are vectors with amplitudes; none explains why there is one result.

**N5 · GAP · The case page cannot be read on its own.** The table uses routes A, B, C and D, and only D is described. A (a probability depending on its own amplitude), B (Gleason) and C (product rule), their conclusions and their dimension limits are no longer stated anywhere on the page. ENT is not defined. Add one line per route before the table.

**N6 · WORDING.** P124 abstract (ii): say "in dimension three or more". The final-equations F04 heading omits the state-only premise. "FR14 (under review)" and "P123/F01 (under review)" are out of date (F01, F05, sources, reference [1]): FR14 has closed two internal review rounds.

**N7 · WORDING.** The three-path test does not separate most of the alternatives listed on the page. A constant offset $f_0$ cancels in $I_3$, and the qubit rule has no three-path form. Say that it tests the quadratic dependence only and that no listed alternative is ruled out by the quoted numbers here.

Otherwise the claims stay within the evidence. Novelty is disclaimed. The comparison with known work is honest about reading depth. It is short: it does not say which premises Gisin, Zurek or Barnum use in place of CND, and those sources were unopened or read in abstract only, so it should not say more without opening them.

### First-round findings

| Finding | Status |
|---|---|
| E1 STA | resolved; N3 is a missing row |
| E2 covariance | resolved |
| E3 continuity | resolved |
| E4 CND countermodel | resolved, with the author's restriction, which I accept |
| W1 premise list of D | resolved as asked; superseded by N1, and see N2 |
| W2 Kauten values | resolved |
| W3 condition on $h$ | resolved |
| W4 MRG, NRM2 | resolved |
| W5 sign, cross term, NRM of B | resolved |

### Remaining

- ERROR: N1 (NRM verdict and trivial model), N4 (short answer).
- GAP: N3 (STA row in D), N5 (routes undefined).
- WORDING: N2, N6, N7, and the "is not $p_a$" remark in section 1.
