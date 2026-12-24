# R255 independent review

2026-12-24. Reviewer derived F01–F04 from [PLAN.md](PLAN.md) before reading the notes. Checks: [review_independent.py](review_independent.py).

## 1. Derivation before reading

**F01.** Even f(m,t), smooth, one minimum at t=0, f = f0 + a t m^2/2 + b m^4/4 - h m, a,b>0. Then m^2 = -at/b, chi = 1/(at) and 1/(2a|t|), h = b m^3 at t=0, and the second derivative of the minimum jumps by a^2/2b. So (alpha, beta, gamma, delta) = (0, 1/2, 1, 3). Even C^4 is enough; an even C^4 function is a C^2 function of m^2. A cubic term at a=0 is excluded by a continuous transition. A cubic term that does not vanish there gives a first-order jump at a = 2c^2/9b. b=0, a(t) with a higher zero, two equal minima, or a non-smooth term change the result.

**F02.** Homogeneity f(lambda^p t, lambda^q h) = lambda f gives alpha+2beta+gamma=2 and gamma=beta(delta-1). Homogeneous correlations plus the fluctuation formula with a convergent space integral give gamma = nu(2-eta). Only 2-alpha = D nu uses D, and it needs a further premise. C_H - C_M = T(dM/dT)^2/chi and C_M>=0 give Rushbrooke as an inequality for the total heat capacity.

**F03.** Spherical model: t+m^2 is proportional to r^((D-2)/2), h = r m. So for 2<D<4: beta=1/2, gamma=2/(D-2), delta=(D+2)/(D-2), alpha=(D-4)/(D-2), nu=1/(D-2). Below T_c the gap r is zero, so for D<4 the susceptibility is infinite there. D>4 gives mean field; D=4 has logarithms. Gaussian spin wave in D=2: eta = p^2 kT/2 pi J. Eight-vertex exponents are imported.

**F04.** An exact map with a hyperbolic fixed point, one relevant thermal and one relevant field eigenvalue, transverse controls and a finite nonzero scaling function give equal leading exponents. It does not give equal full scaling parts, because the irrelevant variables differ. On a diamond lattice only the zero-field free energy is closed under decimation. Nonzero singular amplitude is not obvious.

## 2. Comparison

The algebra of the exponents agrees everywhere. The spherical, long-range, Lifshitz, Potts, decimation, spin-wave and helium numbers agree. The problems are in countermodels, in what the common-core statement covers, and in the ordered side of the spherical model.

Sources opened by the reviewer (PDF converted, passages read): Lipa et al. (alpha = -0.0127 +- 0.0003, A+/A- = 1.053 +- 0.002, 2 nK, -0.0012 +- 0.0019, -0.0022 +- 0.0005; all match; a table in the same paper prints +-0.0027 for the first). Chester et al. (Delta_s = 1.51136(22), 8 sigma tension; matches). Krčmár and Šamaj eq. (7) (matches).

## 3. Findings

1. **ERROR. F01, the C^4 countermodel breaks two premises.** For t m^2 + |m|^(7/2) + m^4 one has f(0,m) = |m|^(7/2) + m^4. This is not f(0,0) + b m^4 + o(m^4). QRT fails too. Reading "b" as the coefficient of m^4 changes the premise. Repair, checked: f = t m^2 + m^8/(m^4 + |t|^(3/2)). It keeps f(0,m)=m^4, f_mm(t,0)=2t, evenness and the unique minimum, is not C^4, and gives beta=5/12, gamma=1, alpha'=1/6. The NEEDED verdict then holds.

2. **ERROR. F01, the odd-term estimate is false under C^4.** "The two minima differ in depth by O(|t|^(5/2)) and coexist on h = O(t^2)". The term m|m|^(7/2) is C^4 and keeps every listed premise. It gives a depth difference of order |t|^(9/4) and h of order |t|^(7/4). The claim needs C^5, or must read o(t^2) and o(|t|^(3/2)). For alpha with odd terms one must also assume that one branch stays the lower one. A C^4 odd term can switch branches infinitely often. beta, gamma and delta are unaffected.

3. **ERROR. F02, the FDT countermodel breaks CRF.** G_q = 1/(|q|(r+q^2)) diverges at q=0 for every r. So the space integral of G(r) diverges, and CRF requires it finite. Repair: use noise that gives G_q = 1/(r+q^2)^2, with response 1/r. Then eta=-2, nu=1/2, gamma=1, and nu(2-eta)=2. The integral is finite.

4. **ERROR. F04 and the case page, the common core gives only the heat-capacity exponent.** f_i(t) = c_i F(u_i(t)) + analytic says nothing about the field or the correlations. So beta, gamma, delta, nu and eta do not follow. Countermodel: on a bipartite lattice the ferromagnet and the antiferromagnet have the same zero-field free energy (c=1, u=t), but the uniform susceptibility diverges only for the ferromagnet (standard result; the script checks the identity and the difference on a 4-ring). Also -(t^6+h^4)^(1/2) and -(|t|^9+h^4)^(1/3) have equal f(t,0) and delta = 1 against 3. The premise needs the field variable, f_i(t,h) = c_i F(u_i(t), k_i h) with k_i != 0, and for nu and eta the same statement for the correlation of corresponding observables. The decorated-diamond proof treats h=0 only. It proves equality of the heat-capacity singularity and nothing else. The case page's first sentence and boxed equation claim all six.

5. **ERROR. F04, the flow route does not give the common core as stated.** Two systems with one fixed point have different irrelevant variables. Their singular parts are not c F(u(t)) exactly. Only leading terms agree. The same holds for two Landau functions with different higher terms. "The same singular part" and "three ways to get this" must say "the same leading singular part", or the flow and mean-field routes are not ways to get it.

6. **ERROR. F04, "all exponents of f_D are multiplied by 2" is false.** With u proportional to (beta-beta0)^2, 2-alpha, gamma and nu double. So alpha becomes 2 alpha - 2 (-3.35, not -1.35). The field exponent delta does not double. Since u<0 on both sides, both sides are disordered: no spontaneous order and no beta. Write "doubles 2-alpha". The case row "doubles the exponents" needs the same change.

7. **GAP. The spherical ordered side is missing.** For 2<D<4, h = c m (t+m^2)^(2/(D-2)), so dh/dm = 0 at the spontaneous m: the susceptibility below T_c is infinite. The boxed gamma, nu and alpha are values from above T_c. Below T_c, C = k/2 exactly (Phi_-(0)=0), and r=0 gives no finite correlation length. Say this in F03 and on the case page. Consequences in F02: (a) in the SHF countermodel "NZA holds term by term" is false for part B; (b) "Rushbrooke is strict (3>2)" joins alpha' from below with gamma from above; (c) "the spherical model ... satisfies SHF and CRF" for D>4 is true for CRF only above T_c, since G_q = kT/q^2 in the ordered phase. The SHF verdict survives through Widom above T_c (gamma=2, beta(delta-1)=1). The HSC verdict survives if restricted to t>0, or with a hypothetical mean-field free energy with Ornstein–Zernike correlations.

8. **GAP. NZA NEEDED is not shown.** In the example Phi'(0+) = Phi''(0) = 0. So the part has no beta and no gamma. No relation between existing exponents is violated. NZA is a condition for the exponents to exist. Mark it "needed for the exponents to be defined" or UNRESOLVED. The unchecked concavity is true: -(t^6+h^4)^(1/3) is jointly concave (Hessian checked). NZA also omits Phi_+(0), which HSC and alpha above T_c use.

9. **GAP. Listed premises are not sufficient.** (a) "Exactly one relevant thermal and one relevant field eigenvalue" is used in the flow derivation and is not in the premise table. With two relevant thermal directions, a shared fixed point and transverse controls do not fix which power leads. (b) CVX is absent from the case table. The Rushbrooke inequality also uses three one-sided power bounds, not only CVX. (c) The inequality is about the total C_H. For alpha<0 with a regular background it does not bound the singular alpha.

10. **GAP. CFP NEEDED and the symmetry entry rest on an unproven amplitude.** Different y_t gives different alpha only if the singular amplitude is nonzero. F04 says this is not proved. So CFP is CONDITIONAL, and "symmetry: yes, derived" in F05 is "derived for y_t, conditional for exponents". The reviewer could not prove the amplitude either. Positivity of the recursion does not settle it. It must stay a premise, or be imported from a theorem on hierarchical lattices that was not opened.

11. **GAP. The NDI countermodel is not inside the flow route.** It is a Landau function, and "both are governed by the Gaussian point" is imported. It does not exhibit FRG, CFP or TSV. The mechanism is standard. Mark the verdict CONDITIONAL on the imported flow.

12. **ERROR. "FRG: REDUNDANT for equality given an exact map between models" is not a redundancy.** CFP, HYP and TSV cannot be stated without the map R. The proof replaces the whole route by a different premise (an exact map), and only for alpha (finding 4). Remove the row or call it "replaced, for the decorated family".

13. **WORDING. The condition in the case answer is close to the conclusion.** The page says so, which is good. It is a sufficient condition. State that the non-trivial content is where it is proved: the spherical class (all exponents, above T_c) and decorated diamond lattices (heat capacity).

14. **WORDING. Case page.** "Three ways" (finding 5). "Not yet reviewed" to update. Long-range gamma = sigma/(D-sigma) needs sigma<D<2 sigma, 0<sigma<2. "Any nondegenerate finite-range coupling" needs "nonnegative, zero only at q=0". "A mean-field jump (A+=0 above T_c)" in F05 is unclear: say that mean field has a finite jump and no power-law term. The short answer is readable if "singular part" is explained once, as the part that is not smooth at the transition. F03: for D<3 the heat capacity has no cusp in the sense of a slope jump. F02: a pure-power SHF excludes logarithms, so "allowed by the limit definition" needs a weaker SHF. UMN repeats f_mm(0,0)=0, which TLN already gives.

The Harris criterion is correctly marked heuristic. The helium paragraph is correctly limited. The F01 first-draft correction is correct.

## 4. Verdict table

| premise | author | reviewer |
|---|---|---|
| LFE, C^4 | NEEDED | NEEDED, only with a new countermodel (1) |
| analyticity beyond C^4 | REDUNDANT | REDUNDANT |
| UMN | NEEDED | NEEDED |
| TLN | NEEDED | NEEDED |
| QRT | NEEDED | NEEDED |
| NLT | NEEDED | NEEDED |
| EVN given NLT | REDUNDANT | REDUNDANT (alpha needs one lower branch, 2) |
| SHF, equalities | NEEDED | NEEDED (Widom above T_c; repair the text, 7) |
| SHF, Rushbrooke inequality | REDUNDANT | CONDITIONAL on power bounds and total C_H (9) |
| NZA | NEEDED | UNRESOLVED as worded (8) |
| CRF | NEEDED | NEEDED (hypothetical fields) |
| FDT | NEEDED | NEEDED, only with a repaired countermodel (3) |
| HSC | NEEDED | NEEDED (on t>0, 7) |
| FRG given an exact map | REDUNDANT | not a redundancy proof (12) |
| CFP | NEEDED | CONDITIONAL on amplitude (10) |
| TSV | NEEDED | NEEDED, conditional on amplitude; wording wrong (6) |
| NDI | NEEDED | CONDITIONAL on imported flow (11) |
| HYP | UNRESOLVED | UNRESOLVED |
| NDM | NEEDED | NEEDED |
| HMG | NEEDED | NEEDED (the singularity disappears) |

Outcomes: F01 PROVEN after findings 1 and 2. F02 PROVEN for the relations; countermodels need repair. F03 COUNTEREXAMPLE stands. F04 CONDITIONAL; equality proven for all exponents only in the spherical class (above T_c), and for the heat capacity only in the decorated family. F05 CONDITIONAL.

Weakest step: the common-core statement used as the case answer (findings 4 and 5).

## Second round (2026-12-24)

Read: the revised F01–F05, RUN-001, sources, check.py, FR36 and P144 (text, registry, README, final-equations image). check.py passes, including the reviewer script. The reviewer script has new checks for this round.

### Checks requested

1. **Common core.** Correct as a sufficient condition for alpha, beta, gamma, delta, with nu and eta from correlations. The proof is a change of variables and is enough, since derivatives are assumed. With u'(0)<0 the two sides swap, so beta of the second system lives at t>0. F04 says this; the case page and P144 do not. The first sentence of FR36 does not state the correlation condition clearly (item S2).

2. **New countermodels.**
 - Widom: valid. Both parts are stable and gamma is read above T_c.
 - Strict Rushbrooke: valid. The added -|t|^(3/2) is concave, breaks homogeneity and breaks both equalities.
 - Convexity: valid. All three power bounds hold (C_H -> 0 as h -> 0+) and only concavity in T fails. At small h>0 the toy C_H is negative unless a regular background is added. It is labelled hypothetical.
 - Flows: the recursions are exact. NDI is correct: eigenvalues 2, -1, -4 and 7/2 for the field at D=5, and beta = 1/2 against 1/4. NZA, ONR and TSV break the stated premise. See S3–S5 for the field direction, the CFP wording and the TSV example values.

3. **Repaired countermodels.** The C^4 model and the response model G_q = (r+q^2)^-2 are correct and keep the other premises.

4. **Spherical model below T_c.** Correct: for D<4 the susceptibility is infinite, r=0 and C=k/2. For D>4, chi = dm/dh is finite while G_q = kT/E_q. So the fluctuation formula also fails there, since the multiplier responds to h. The countermodels now use t>0 only.

5. **REDUNDANT rows.** Analyticity beyond C^4: proven. EVN given NLT: proven for beta, gamma, delta, and for the alpha jump with the stated one-branch assumption. SHF for the Rushbrooke inequality given CVX and three bounds: proven. The FRG row is gone.

### First-round findings

| finding | status |
|---|---|
| 1 C^4 countermodel | resolved |
| 2 odd-term estimate | resolved |
| 3 FDT countermodel | resolved |
| 4 common core without field | resolved in F04 and the box; residue S2, S3 |
| 5 leading part | resolved |
| 6 tuned bond | resolved |
| 7 spherical ordered side | resolved |
| 8 NZA | resolved |
| 9 premise lists | resolved for ONR, CVX, total C_H; one more premise is missing (S3) |
| 10 amplitude | resolved |
| 11 NDI countermodel | resolved |
| 12 FRG redundancy | resolved |
| 13 wording of the condition | resolved |
| 14 case-page wording | resolved |

### Remaining items

No ERROR remains.

- **S1. GAP. The spherical "all exponents" claim lacks its dimension range.** F04 and the final-equations table give or imply 2<D<4. The P144 abstract, P144 README, registry F04 domain and FR36 section 4 say "all exponents" with no range. There is no transition for D<=2, D=4 has logarithms, and F04 does not treat D>4 for general couplings. Add "for 2<D<4". The abstract's "nondegenerate" should also say "nonnegative, zero only at q=0".
- **S2. GAP. Short answer on FR36.** "Two materials share the exponents if their leading behaviour, as it depends on temperature and on the field..." "The exponents" includes nu and eta, and the free-energy condition does not give them. "Their" can be read as the free energy and the correlations, but a new reader will not see this. Suggested: "...two materials have the same exponents if the leading behaviour of both, the free energy and the correlations, depends in the same way on temperature and on the ordering field after a change of scale; agreement at zero field alone fixes only the heat-capacity exponent." "Do not flatten either variable" is hard to read; the box already says u'(0) != 0. Add that a negative u'(0) swaps the sides.
- **S3. GAP. The flow route needs a condition on the field.** F04 says CFP and TSV give the common core in (t,h). This needs u_h(t,0)=0 and du_h/dh != 0. A transverse map u_t=t, u_h=h+t satisfies TSV as written and moves the path h=0 off the symmetric line. With a mean-field scaling function beta along h=0 is then 1/3 (the F01 NLT model). Add the condition to TSV and to A04.
- **S4. WORDING. CFP countermodel.** It uses two different maps whose fixed points both sit at u=0. FRG speaks of one map. Use one map with a label, R(u,s) = (b^(y(s)) u, s), s = 1,2. It then has two fixed points. The first three flows also have no field coordinate, while ONR asks for one field direction; say "zero field" or add a passive u_h.
- **S5. WORDING. Power-law flows.** |u|^(D/y) is singular only if D/y is not an even integer, and for u=t^3 the same must hold for 3D/y. State it. At the script values D=2, y=3/4 or 3/2, the TSV partner is t^8 or t^4, which is analytic. The text's generic statement is right; choose for example y=7/5 in the check.
- **S6. WORDING. P144.** The Rushbrooke paragraph omits "T<T_c, branch h->0+". In final-equations, the F02 heading lists homogeneity and amplitudes only, but gamma=nu(2-eta) also needs correlation scaling and the fluctuation formula, and the stability inequality is not shown. The bipartite ferromagnet/antiferromagnet statement is a standard result and is missing from the list of standard results in sources.md and P144. The reviewer script checks only the partition-function identity on a 4-ring.

### Verdict rows after revision

The reviewer agrees with every row of the revised FR36 table. CFP, ONR, TSV and NDI are NEEDED within the model flows, subject to S3–S5. HYP and FRG are UNRESOLVED. The short answer is right in substance and needs S2 to be read correctly by someone new to the project.

Weakest step now: the passage from the flow premises to the common core in (t,h) (S3).
