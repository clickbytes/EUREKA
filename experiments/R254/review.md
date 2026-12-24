# R254 · Independent review of FR34 (white dwarf mass)

Reviewer: separate worker. The derivation in part 1 was made from [PLAN.md](PLAN.md) before the author's files were read. This is an internal review, not peer review. Replay `.venv/bin/python experiments/R254/review_independent.py`.

## 1. Own derivation (short)

- **F01.** At high density the electron energy is $\int Cn^{4/3}$, $C=\tfrac34(3\pi^2)^{1/3}\hbar c$. Under $n\to\lambda^3n(\lambda x)$ both it and Newtonian self-energy scale as $\lambda$. An inequality $\tfrac G2\iint\rho\rho'/|x-x'|\le(M/M_*)^{2/3}\int C n^{4/3}$ with a sharp constant then gives bounded energy iff $M\le M_*$. Without a fluid model, $1/|x|\le(\pi/2)|k|$ bounds the energy for small $N$ for any statistics, and trial states give collapse at large $N$. A static bound $M<M_*$ does not follow from the virial identity alone: it needs a further step.
- **F02.** $M_*=(\sqrt{3\pi}/2)\,\omega\,(\hbar c/G)^{3/2}/(\mu_em_u)^2$, with $\omega$ from the $n=3$ Lane–Emden equation.
- **F03.** Non-relativistic electrons: $N^{5/3}/R^2$ against $N^2/R$, no limit. Bosons: a limit $N\sim\hbar c/Gm^2$ remains. $D=4$: every $N$ collapses. $D=2$: no limit. Yukawa with the same short-range form: same boundedness threshold, but the Newtonian shell theorem is lost.
- **F04.** General relativity, Coulomb lattice and electron capture lower. Heat at fixed entropy per electron raises the $n^{4/3}$ coefficient; at fixed temperature it does not. Uniform rotation raises slightly; differential rotation can raise much more.

The author's main results agree with this. The transport proof of $M<M_*$ is stronger than what I had, and I find its algebra correct: $|\Omega_1|$, the integration by parts, the boundary terms for bounded $\rho$ and $\phi$, the factor $s^4-4s+3$, and the amplitude step. My own enclosure gives $\xi_1=6.896848619\ldots$, $\omega=2.018235951\ldots$, inside the author's intervals, and $1.4563\,M_\odot$ for $\mu_e=2$. The Kato count, the cube trial states, the monotonicity in $N$, $\beta=0.0151$ for carbon and the TOV comparison are correct. Sirius B $1.018\pm0.011\,M_\odot$, $0.008098\pm0.000046\,R_\odot$, the ZTF J1901+1458 numbers and the rotation factors in Ghosh–Wheeler match the opened sources.

## 2. Findings

1. **ERROR** (case page §4). "A finite-range attraction: the same threshold" is false as stated. A square well has finite range and energy $\ge-V_0N(N-1)/2$ for every $N$, so it has no threshold. The proof covers a Yukawa potential, or more generally an attraction that keeps $Gm^2/r$ at short distance and is never stronger.
2. **GAP** (F03 and table row "inverse square at large distance"). For Yukawa only the energy threshold is proved. The balance theorem does **not** apply: the inward field of a Yukawa star is at most $Gm(r)/r^2$ (the interior factor is $\le(1-e^{-2x})(1+x)/2x\le1$, and outer shells pull outward), so $-P'\le G\rho m/r^2$, the wrong direction. Whether static Yukawa stars stay below $M_*$, and whether any exist below $M_*$ for a short range (the energy infimum can be dispersal), is not shown. F03 defines "limit" as a largest mass of cold static matter. Mark E and V "REDUNDANT for the energy threshold; static stars unresolved".
3. **GAP** (table row SRM). The redundancy holds only as an upper bound on static stars. In the energy sense, one of the two meanings in F01, it fails: with mass-energy as a Newtonian source, squeezing gives $\lambda U-b\lambda(M_0+\lambda U/c^2)^2\to-\infty$ for every $N$. The column E also asks for a **nonzero** limit: say that TOV stars of this gas exist at small central density. Put both in the row.
4. **GAP** (F01 A, case page short answer and §2). The many-body model has one species with kinetic mass $m_e$ and gravitating mass $\mu_em_u$. It uses NEU and SRM, which the sentence "the premises used are QKE, KRE, the potential and its sign, $D=3$" omits. Separate nuclei and Coulomb forces are not treated. The collapse half extends easily (equal-profile neutral trial states); the lower bound for neutral relativistic matter would need an imported stability theorem. For bosonic charges electric forces alone may collapse the matter first. Say "in a one-species model".
5. **GAP** (table row FXC, E "UNRESOLVED"). It can be proved REDUNDANT for the upper bound. The balance theorem uses only the pointwise inequality. For any composition, radius by radius, with $A\ge Z$ (so $\mu_e\ge1$ up to binding), $P\le K(\mu_e{=}1)\rho^{4/3}$, hence $M<M_*(1)\approx5.8\,M_\odot$, within electron-supported matter.
6. **GAP** (F01 B, theorem statement). Continuity of $P$ is not assumed. With upward jumps, $-P'\ge G\rho m/r^2$ almost everywhere does not express balance and the integration by parts fails. Add "$P$ locally absolutely continuous" (or balance as measures). Also state in F01's "two meanings" that the static result is for spherical stars of finite radius and bounded density.
7. **GAP** (F04 and case page §4, temperature). "Raises" is proved for the massless gas at fixed entropy per electron only. F04 marks the massive gas as not proved, yet the outcome line says signs PROVEN for temperature. At fixed temperature the thermal pressure is of order $n^{2/3}T^2$ at high density and leaves the threshold unchanged. The case page line "Temperature ... higher" needs "at fixed entropy per electron".
8. **GAP** (F04 rotation). $E_{\rm rot}\propto\lambda^2$ halts a **uniform** squeeze. It does not by itself bound the energy. Say so.
9. **GAP** (premise list). Only long-range repulsion is classified. A short-range repulsion (a core with $P$ growing faster than $\rho^{4/3}$) also removes the Newtonian threshold and is part of NOF. Add it, or say the short-distance row covers it.
10. **GAP** (checks). Several assertions in F03.py and F04.py would not fail if the claim were false: `[D for D in range(2,9) if D-2==1]==[3]`, the Yukawa limit, the softened-potential value at 0, $(G-k)^{-3/2}\to\infty$, $2\cdot\tfrac23=\tfrac43$. They are illustrations, not checks.
11. **WORDING** (row QKE). In the many-particle reading, $\hbar=0$ leaves $N=1$ bounded and $N=2$ not, so a finite nonzero largest number (one particle) exists formally. State that "mass" means a fluid star: then no static star of positive mass exists. XCL is empty here, and so is LFG.
12. **WORDING** (row XCL, value). The boson countermodel also drops LFG, which is defined with XCL. A cleaner witness is $g=4$: all other premises hold and $M_*\to M_*/\sqrt2$.
13. **WORDING** (case page, short answer). It should name the objects and terms: "white dwarf", "electrons", "Pauli exclusion", and say that bosons are a hypothetical replacement. "About $10^{11}$ kg": the proven interval for $m_b=2m_u$ is $1.8\times10^{11}$ to $2.7\times10^{12}$ kg.
14. **WORDING** (F02). $56/26$ uses the mass number. With atomic masses iron gives $\mu_e=2.151$, $1.259\,M_\odot$, and oxygen $1.457\,M_\odot$. "Independent bracket" is an upper bound only.
15. **WORDING** (F03). $D=4$ proves "no ground state"; "largest stable mass is zero" uses stable in that sense. For $G<0$ the bound is simply $E\ge0$.
16. **WORDING** (common.py, `start`). The comment "f decreases with y" should say that $f$ increases with $y$ and $y$ decreases with $r$. The code is right.

## 3. Verdict table

E: a finite nonzero largest mass exists. V: it has the stated value.

| Premise | Author E / V | Review E / V | Countermodel keeps the others? |
|---|---|---|---|
| KRE | NEEDED / NEEDED | agree / agree | yes |
| QKE | NEEDED / NEEDED | agree (fluid sense) / agree | yes; finding 11 |
| XCL | REDUNDANT / NEEDED | agree (one-species model) / agree | bosons drop LFG too; use $g=4$ |
| DIM | NEEDED / NEEDED | agree / agree | yes |
| ATT | NEEDED / NEEDED | agree / agree | yes |
| no long-range repulsion | NEEDED / NEEDED | agree / agree | yes |
| inverse square, short distance | NEEDED / NEEDED | agree / agree | yes |
| inverse square, large distance | REDUNDANT / REDUNDANT | energy threshold only; static stars UNRESOLVED | not applicable (proof incomplete for static sense) |
| LFG | REDUNDANT / UNRESOLVED | agree (one-species) / agree | not applicable |
| Newtonian gravity and SRM | REDUNDANT (upper bound) / NEEDED | upper bound on static stars only; fails for the energy sense / agree | yes for V |
| CLD | NEEDED (one limit for all states) / NEEDED | agree / agree; said correctly | yes, massless gas, fixed entropy |
| NMG | NEEDED (one limit for all states, idealised) / NEEDED | agree / agree; said correctly | yes, within the isotropic idealisation |
| NOR | UNRESOLVED / UNRESOLVED | agree / agree | not applicable |
| FXC | UNRESOLVED / NEEDED | REDUNDANT for the upper bound (finding 5) / agree | yes for V |

**Weakest step.** The "inverse square at large distance: REDUNDANT" row. It rests on the energy threshold alone, and the static theorem that carries the rest of the case does not apply to it.

**Overall.** The core (F01 B, F02, the GR bound) is sound. Fix finding 1 and narrow the scope of findings 2 to 4 before publication. CONDITIONAL is the right outcome.

## Second round (2026-12-24)

Read after the author's corrections: F01–F04, the run record, the case page and paper P143 (all eight pages viewed). The first round above is unchanged. `review_independent.py` has a short new block; `check.py` passes.

### The new claims

| claim | result |
|---|---|
| fixed entropy, massive gas | **Correct.** At fixed density and entropy the energy is a minimum over states, and $H_0-Nm_ec^2\le H_m\le H_0$ holds state by state. The corollary of F01 with $K(s)=\hbar cC(s)/3$ then gives the threshold. |
| $D=2$, static stars of every mass | **Correct.** $(\xi\theta')'=-\xi\theta^2$ forces a zero. For the massive gas $\rho\propto\eta^2+2\eta$ exactly ($\eta$ is the enthalpy over $mc^2$), so the low end gives a $J_0$ profile with mass tending to 0, and the high end the quadratic profile with mass growing without bound. |
| short-range repulsion | **Correct** (energy). The exponent $\vartheta=1/3(\gamma-1)$ and the bound are right. |
| composition, $5.8\,M_\odot$ | **Correct.** Mass per charge is at least $1\,m_u$, and the balance theorem is pointwise, so layering does not matter. |
| relativistic stars at small central density | **Correct** as a standard ODE argument. In the enthalpy variable the rescaled equation is regular at the surface. |
| static stars with a frozen field | **False as stated** (finding S1). |

### Findings

S1. **ERROR** (F04, magnetic fields). "The gas with this added pressure has static stars of every mass below $M_*(1+b/C)^{3/2}$, by the continuity argument of F01." The frozen field acts at **all** densities. At low density it dominates the gas pressure ($n^{4/3}$ against $n^{5/3}$), so the low end of the continuity argument is not mass 0. It is the $n=3$ star of the field pressure alone, with mass $M_*(b/C)^{3/2}>0$. No static star is lighter: $|\Omega|=3\int P>3K_B\int\rho^{4/3}$ with $K_B=Kb/C$, and $|\Omega|\le(M/M_*)^{2/3}\,3K\int\rho^{4/3}$, so $M>M_*(b/C)^{3/2}$. For $b=C$ the static masses lie between $M_*$ and $2.83\,M_*$; there is none at $M_*/2$. Correct text: "static stars with masses from $M_*(b/C)^{3/2}$ to $M_*(1+b/C)^{3/2}$". The table verdict NEEDED in all three senses survives, because stars above $M_*$ still exist. The paper does not repeat the false sentence.

S2. **GAP** (case page, short answer). "The Pauli exclusion principle is not what makes a limit exist" and "without it the limit would be below about $3\times10^{12}$ kg" are stated without the model. They are proved for the energy sense in a one-species model with $m_b=2m_u$; static stars without exclusion are UNRESOLVED in the table. Add "in a simplified model with one kind of particle".

S3. **WORDING** (verdict tables, column V). The footnote marks only the R entries. The N entries for short-range repulsion and short distance also rest on the energy threshold alone (S is U there). Say that V refers to the energy threshold wherever S is U.

S4. **WORDING** (table row CLD). F04 gives static stars of mass $M_*[C(s)/C(0)]^{3/2}$ for the massless gas, which the first round accepted as a countermodel. S is "U" in the table. This is conservative (the massive case is not constructed); one half sentence would explain it.

S5. **WORDING** (symbol $C$). $C(s)$ is dimensionless in the temperature paragraph ($u=\hbar cn^{4/3}C(s)$). In the magnetic paragraph $C=3K(\mu_em_u)^{4/3}=\hbar cC(0)$ has units. F04.md does not define the second one. Rename or define it.

S6. **WORDING** (paper final page). The heading of F01a names Newtonian attraction and $D=3$ but not relativistic kinetic energy, which is needed. "The first two bound static stars; the last holds for any composition profile" should say that the last bounds static stars too. Page 4, "shares A01, A02 and A04": the many-body route also uses A05–A07.

S7. **WORDING** (SRM, static). Redundancy is shown for two replacements only: a Newtonian source with internal energy (where the force must also act on that energy) and general relativity. The evidence cell names them; the text should not suggest any other source.

S8. **WORDING** (leftovers). F04.py still asserts the old iron value from $56/26$ (1.256) next to the new one. F03.py keeps a comment on the $D=2$ static profile with no assertion under it. F05.md says FR08's Yukawa alternative "keeps $M_*$"; say "keeps the energy threshold".

### The verdict table, entry by entry

Every N and R entry has a countermodel or proof in its own sense, with the qualifications of S3 and S7. In particular: DIM static rests on $D=2$ (now constructed); ATT static holds because $P'\ge0$ forbids a surface; SRM energy rests on the collapse with a mass-energy source, static on the two replacements; composition static on the $\mu_e\ge1$ bound; total-$J$ rotation energy on $E_{\rm rot}\ge0$ plus the distant small mass. The U entries are honest. I found no entry that claims more than its evidence.

The Yukawa statement is now correctly limited to the energy threshold, and the reason why the balance theorem does not apply is right. The two rotation rows are right.

### Case page and paper

Apart from S2 the short answer is right and readable without knowing the project. The paper's statements stay within the evidence; its abstract states the model and calls the results conditional. The rendering has no visible layout fault.

### First-round findings

| finding | status |
|---|---|
| 1 finite range | resolved |
| 2 Yukawa static | resolved |
| 3 SRM, existence of stars | resolved (S7 is wording) |
| 4 one-species model | resolved in F01 and §2; open in the short answer (S2) |
| 5 composition | resolved |
| 6 continuity of $P$ | resolved |
| 7 temperature | resolved |
| 8 rotation squeeze | resolved |
| 9 short-range repulsion | resolved |
| 10 empty assertions | mostly resolved (S8) |
| 11 $\hbar=0$ | resolved |
| 12 $g=4$ witness | resolved |
| 13 short answer | resolved, except S2 |
| 14 atomic masses | resolved (old assertion left, S8) |
| 15 $D=4$, $G<0$ | resolved |
| 16 code comment | resolved |

**Remaining.** One ERROR (S1), one GAP (S2), six WORDING (S3–S8). After S1 and S2 are fixed the case is fit to close as CONDITIONAL.
