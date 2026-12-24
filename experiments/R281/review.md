# R281 internal review

2026-12-24. Separate worker, not peer review. Checks: [review_independent.py](review_independent.py) (exact identities and intervals, plus floating-point RK4 quadrature; it imports no R281 code). The author's `check.py` also passes.

**Derived before opening the author's notes** (from PLAN, FR34, FR08, FR09, FR27, and the earlier R254 F01, F02, F04 notes): the weak-field equations with source $\rho+3p/c^2$; the need for $p\ll\rho c^2$, which fails as $x_c\to\infty$; that R254 F04 already gives $M<M_*$ in general relativity from $\rho\ge\rho_0$; that the change to FR34's claim drops the senses in which FLX was marked NEEDED; the first-order numbers $a=5.495$, $\beta=2.962$, $1.414\,M_\odot$, $2.6\times10^{10}$ g/cm³, 1124 km.
**Not derived beforehand:** the two-region bound $0.99431$, the limit argument of F02 B, the countermodels, and the $+2\epsilon$ term of finding 1 (found while checking the source of F02 D).

## Verdict

**FLX can leave only conditionally**, namely if the owner accepts a different claim for FR34. It is not a substitution. The mathematics of the bound and the limit holds. The price and the loop check hold. Findings 1 to 5 should be corrected before evidence is written.

## Findings

1. **ERROR (F02 D, case page, F05).** The first-order formula for the gravitational mass misses a term, and the stated remainder is wrong. For fast electrons $u-3p\to-n m_ec^2$, so the total density is $n(\mu_em_u-m_e)+3p/c^2$. The electron rest mass drops out of the source. This gives $M/M_*=1-a/x_c^2-\beta\epsilon x_c+2\epsilon+\dots$. The term $2\epsilon$ is far above the claimed $\epsilon^{4/3}$. Full quadrature of the static equation gives the constant $(M-M_N)/\epsilon M_*+\beta x_c\to2$. It also gives a maximum of $0.9727\,M_*=1.4166\,M_\odot$ near $x_c=23$ (about $2.3\times10^{10}$ g/cm³), not $1.414\,M_\odot$ at $x_c=23.8$. The rest of the gap is second order and the $x^{-4}\ln x$ term, which has a large coefficient. Print "about $1.42\,M_\odot$, about $2.5\times10^{10}$ g/cm³", or add the term and state an error of about $0.003\,M_\odot$. The radius was not rechecked beyond first order. Also: the energy method at fixed electron number gives a number of particles. It equals the gravitational mass only up to order $\epsilon$. Say which mass the formula is for.
2. **ERROR (case page, section 2 closing paragraph).** "Gives a lowest energy at every particle number". F04's argument gives a **lower bound** $-Nm_bc^2$, not a lowest (attained) energy. Write "bounded below at every particle number". The bound also uses the positive energy theorem, so it needs regular, asymptotically flat data and an energy condition. Name these.
3. **ERROR (case page, first paragraph).** "No other long-range force" is narrower than the premise used. The proof needs $p\le K\rho_0^{4/3}$, so no force of **any** range may raise the pressure. A contact repulsion $p=K_1\rho^2$ has mass $4\pi^2\rho_c(K_1/2\pi G)^{3/2}$, without bound in $K_1$. So stars above $M_*$ exist with a short-range force. Write "no other force".
4. **GAP (F04, F02).** FR34's mass is $M=N\mu_em_u$, the rest mass (R254 F01). FR58's $M$ is the gravitational mass. F04 says that FR34's "every static star has $M<M_*$" is "true, and stronger". That is proved only for the gravitational mass. For FR34's mass it is not proved. The rest mass is larger: in the quadrature at the maximum it is $0.9730\,M_*$, still below $M_*$, but this is one computed family and not a proof. The page should say that the meaning of $M$ changed.
5. **GAP (F04, case page).** The list of FR34 sentences that fail is incomplete. FR34 also says "each smaller mass occurs". With the gravity equation no static star has a mass between $\sup M$ and $M_*$, so this becomes false too. The restated claim is weaker and different. It drops the energy statement, the value "$M_*$ is the supremum", every mass below $M_*$, and DIM goes from NEEDED to UNRESOLVED. FLX was marked NEEDED only for the energy and value senses and UNRESOLVED for the static sense. So the new claim keeps the sense in which FLX was never shown to be needed. Also, F02 A is R254 F04 with a number added, and FR34 already lists general relativity as "lower". The page should say both plainly.
6. **GAP (F04.py).** The loop check walks four hand-written case edges and cannot fail. "Already in the ledger" is checked, but not "still kept after substitution". DIV, SRE, MET and TOR are removed by accepted derivations. I redid this at entry level: FR34's real gains are the roots ACT, BLK, LNK, LOC, MIN, MTO, NBG, ORD, STA, ZLA (DIM was there). All are kept entries. With FLX derived from the FR09 set, FLT, STA and ZLA the graph has no loop (SRC, derived from FLX, stays consistent). The count 103 to 102 is right if all three cases are restated. F04 should list these roots.
7. **WORDING (F01).** The boxed combined equation is a leading-order statement only. At the next order it lacks the factor $(1-2Gm/rc^2)^{-1}$ and uses a linear source, while the exact equation has $m+4\pi r^3p/c^2$. Do not present it as a post-Newtonian equation. "Weak fields (FLT)": the ledger's FLT says "space is flat".
8. **WORDING (F03, item 3 after item 2).** "Good to a fraction of about $10\,\mathsf C$" was derived only for $x_c\gg1$, $\epsilon x_c\ll1$ and at fixed central density. Say so in that sentence.
9. **WORDING (F05, ZLA).** At fixed $\Lambda$, $\lambda\propto x_c^{-3}$ and the gain $6.1\lambda$ loses to $a/x_c^2$. The model must choose $\Lambda$ with $\lambda$ held fixed, $x_c^2\gg a/6.1\lambda$, then $\epsilon x_c\ll\lambda$. The countermodel is valid in that order.
10. **WORDING (F05).** The frozen-field model also breaks NOF read literally (a magnetic force is another force). This overlap is inherited from FR34. The QKE and ATT models break only the "static stars exist" half of the claim. Say so.
11. **WORDING (case page).** For an outside reader: "flux law" is not explained, "the old limit" has no value in the first paragraph, and "spherical, non-rotating, static" is missing there. No claim of novelty or confirmation was found.
12. Note, not a defect. $0.99431$ is correct but not sharp. The true supremum of $p/K\rho^{4/3}$ is $0.9924$, which gives $M<0.989\,M_*$ by the same theorem.

## Premise rows

| row | verdict of this review |
|---|---|
| FLX REDUNDANT | Accept for claim C with the FR09 set. It is replaced by those premises, not dropped from FR34 as stated. |
| SRM REDUNDANT | Accept. |
| KRE NEEDED | Accept for "$M<M_*$". It does not show that there is no bound for slow electrons; F05 says so. |
| QKE NEEDED | Accept, through existence of static stars only. |
| XCL NEEDED (value) | Accept. |
| ATT NEEDED | Accept, through existence only. |
| NOF NEEDED | Accept (vector model; also finding 3). The first paragraph misnames it. |
| ZLA NEEDED | Accept, with finding 9. |
| NMG NEEDED (idealised) | Accept as in R254, with finding 10. |
| CLD NEEDED | Accept, conditional on the imported continuity argument. I checked that isentropic pressure depends on $n$ alone and that $K(s)>K$. Photons and pairs are outside the model. |
| FXC NEEDED (value) | Accept. |
| DIM, FR09 keys, LFG, STA, NOR UNRESOLVED | Accept. |

**F02 A.** Reproduced: $h=p/K\rho_0^{4/3}$ and $q=u/\epsilon\rho_0c^2$ increase, $h(16)$ and $(1+\epsilon q(16))^{-4/3}$ are below $0.99620$, and R254's balance theorem applies with total $\rho$ (with $f\le1$, $m\ge0$, $m(0)=0$). The equation of state is the ideal cold gas with $\mu_e=2$. Premises include the gravity equation, ZLA and a regular static sphere. Buchdahl is used only for the radius (part C), not for the bound.
**F02 B.** Accept. At fixed $x_c$, $M\to M_N$ as $\epsilon\to0$; then $x_c\to\infty$; with A this gives the limit. It rests on continuous dependence and a simple surface zero (standard).

## Not checked

Lovelock's theorem and the FR09 premises; the positive energy theorem, Buchdahl and the turning-point theorem (sources not opened); Althaus et al. (not opened, so the "25 %" and $1.369\,M_\odot$ are unverified); the coefficient $\kappa$ against the textbook; interval validation of any quadrature; the radius beyond first order; STO.

## Weakest step

The replacement of the claim itself. It is a decision about what FR34 asserts, not a derivation, and the count falls only through it. Among the calculations, the first-order estimate (finding 1) is the weakest.

## Second round

2026-12-24. Same reviewer, after the corrections and paper [P170](../../papers/P170/paper.pdf). The first round above is unchanged. [review_independent.py](review_independent.py) now also checks the corrected estimate and the three points marked below. Its label for the old value was renamed. So `verification.txt` shows the earlier label. `check.py` passes.

### The five points asked

1. **Expansion.** $+2\epsilon$ for the gravitational mass and $+3\epsilon$ for the rest mass are correct. "About $1.42\,M_\odot$, about $2.5\times10^{10}$ g/cm³" is correct and is labelled as an estimate, with the quadrature kept apart. The error of $0.003\,M_\odot$ covers the quadrature value $1.4166$. The radius is not right (new finding 14).
2. **Two masses.** Defined. The bound is stated for the gravitational mass only, and "not proved for the rest mass" is said on the case page, in F02, F04 and the paper. One added claim is false (new finding 13).
3. **Lost statements.** The list is now complete enough. The page, F04 and the paper say clearly that this is a revision and not a derivation, that FR34 keeps its claim and that FLX stays. The condition is overstated (new finding 15).
4. **Loop check.** It now runs on the frozen ledger and R272's graph. The control (MET from FLX) closes a real cycle and is detected. Gained entries are checked to survive. $103\to102$ reproduces.
5. **Page and paper.** The first paragraph is readable and names all nine NEEDED premises. No claim of novelty, confirmation or peer review was found. The abstract of Althaus et al. (opened in this round, through a summarising reader) supports $1.369\,M_\odot$ and "up to 25 % smaller ... for the more massive ones". It does not give the central density.

### First-round findings

| finding | state |
|---|---|
| 1 missing $2\epsilon$ | resolved |
| 2 "lowest energy" | resolved |
| 3 "no other force" | resolved on the case page and in F05; see finding 17 for the paper |
| 4 two masses | resolved, apart from finding 13 |
| 5 lost statements | resolved |
| 6 loop check | resolved |
| 7 F01 combined equation | resolved |
| 8 F03 range | resolved |
| 9 order of limits for $\Lambda$ | resolved |
| 10 overlaps | resolved |
| 11 readability | resolved |
| 12 bound not sharp | resolved (noted) |

### Remaining items

13. **ERROR (paper, F02 A).** "The rest mass $M_0$, which is larger than $M$." This is not true for all static stars. In the quadrature at $x_c=100$, $M_0=0.92389\,M_*$ and $M=0.92393\,M_*$; at larger $x_c$ the excess of $M$ reaches several per cent. It holds near the maximum only. All these values are still below $M_*$. Delete the clause, or say "near the maximum".
14. **ERROR (paper F02 D, F02 table, RUN-001).** "About 1100 km" is the leading $n=3$ radius $\xi_1\alpha$, not a first-order value. The first correction to the radius is of relative order $1/x_c$, about 12 % here. The quadrature at the maximum gives about $1020$ km. Write "about 1000 km", or "1100 km at leading order, about 1000 km by quadrature".
15. **ERROR (case page section 2, paper F04, final equations, F04 count table, registry A04).** The count is made conditional on "weak-field readings of FR08 and FR27". FR27 uses no weak field: F04's own coverage table and the paper say that it gets its law from the field equation directly. Only FR08 needs weak static fields, a range already accepted for ALG and SRC. The one owner decision is the revision of FR34. Write "the weak-field reading of FR08 and the field-equation derivation for FR27".
16. **WORDING (case page section 4).** "$\Lambda>0$, any repulsive force, a frozen field or heat: stars above $M_*$" is false at the physical $\epsilon$ for a weak one. A repulsion with $k/G=0.01$ leaves the maximum near $0.987\,M_*$. The countermodels take $\epsilon\to0$ at fixed strength. Write "strong enough, or any strength when $\epsilon$ is small enough".
17. **WORDING (paper F05).** The contact repulsion "alone" removes the electron pressure and so breaks other premises. F05 has the right sentence ("a large $K_1$ added to the electron pressure", continuity imported). Use it in the paper.
18. **WORDING (F05, one experiment).** "The bound itself is 3 % from $M_*$." The bound $0.99431$ is 0.6 % from $M_*$. The estimated maximum is 3 % from it.
19. **WORDING (F02, paper).** The retained term $2\epsilon\approx0.0005$ is smaller than the neglected $x_c^{-4}\ln x_c$ term (about $0.0008$). Say so. The paper's F03 box needs "$+\dots$", as the final equations have. "$\sup M$ lies below $M_*$ by a quantity of order $\epsilon^{2/3}$" is an estimate, not a proved rate.

### Not checked in this round

The layout of the seven PDF pages and the figure files. The Althaus density figure. Items listed as not checked in the first round stay so, apart from the abstract above.

**Verdict.** Unchanged: FLX stays in this run. It could leave only through the owner's revision of FR34. The premise-row verdicts of the first round stand. Weakest step: the replacement of the claim; among the printed numbers, the radius.
