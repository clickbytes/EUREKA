# R283 · Internal review of case FR59

Separate worker, not peer review. 2026-12-24. Checks: [review_independent.py](review_independent.py) (own code, no author import, no ledger read). The author's [check.py](check.py) also passes.

## What was derived before the notes were opened

Read first: the brief and [PLAN.md](PLAN.md). The premise texts and the FR28, FR25, FR29, FR42 and FR46 pages were also opened, at or before commit 1394edc where the ledger is concerned.

Derived beforehand: a law for one extra vector variable, τq̇+q = −κ∇T; the telegraph equation, front √(D/τ) and wave condition 4τDk² > 1; τ ≥ D/c² from causality; growth of the **uniform** mode in a moving frame when τ < DV²/c⁴; the entropy s(e) − τq²/2κT², with its coefficient forced by the current q/T; the falling entropy of an insulated box; second sound as an import (momentum-keeping collisions, two fluids); a price of one more premise for INS. The weakness of using large wavenumbers against a turning term was noted beforehand, prompted by the brief. **Not** derived beforehand: the delayed-friction countermodel, the fading-memory bound, and findings 1–3.

The formulas of F01–F03 agree with this derivation. The problems are in F04 and in the premise bookkeeping.

## Findings

1. **ERROR · F04, "FR28's later steps apply to f".** The bound |F[Y] − f(Y now)| ≤ L m₁ sup|Ẏ| is right. It does not make the error small against the terms FR28 keeps. Y contains ρ and T, and Dρ/Dt = −ρ∇·u is of **first** order in gradients, like the viscous stress. Countermodel: p = p₀(ρ) + β[ρ(t) − ∫₀^∞ e^{−s/τ}ρ(t−s) ds/τ] obeys FAD. For ρ = ρ₀ + rt the excess over f is exactly βτr = −βτρ∇·u. That is a bulk viscosity ζ = βτρ, while f gives ζ = 0 (check 7). So applying AGR, TRN and ISO to f gives the wrong ζ. A likely repair: keep the first-order memory term, replace Ṫ and ρ̇ by ∇·u with the balance laws (as R248/F02 does for time derivatives), and show that the **form** with two viscosities survives. That step is not in the note. Until it is, the FR28 replacement is UNRESOLVED for the stress. For q no vector can be built from state rates alone, but the note does not argue this either.
2. **ERROR · F04, FAD as written.** With w an integrable function, two histories that differ only in a short bump at the present instant have a right-hand side that tends to zero (check 8). So F must ignore the present value. Newton, Fourier and every f(Y now) then **violate** FAD, and so does the viscosity of R248/F02, which multiplies the present strain rate. Repair: w is a nonnegative measure that may have an atom at s = 0. The bound and m₁ are unchanged.
3. **ERROR · F01, countermodel for LRS.** −κ(1+n|∇T|²)∇T is cubic in the gradient, so it also breaks TRN. FR28 uses a cubic stress against truncation. Repair: τq̇ + (1+n|q|²)q = −κ∇T, which has no extra gradient and decays near rest.
4. **GAP · INS changed meaning.** The ledger sentence is "The fluxes depend on the present local state". R248/F02 reads it as: q and the stress are functions of the fields and their derivatives now. The relaxation law **breaks** that sentence. F01 instead asks that the *rates* of (e, q) depend on present values. That is another premise. It needs its own key, or an explicit statement that q has moved from "flux" to "state". As written, F04 and the page say that INS is used by the new law and stays for that reason. The honest statement is: the law replaces INS (for q) by HSL and a rate premise.
5. **GAP · HSL and INS are not shown independent.** The two-carrier model keeps INS only if INS speaks of all slow quantities (q₁, q₂). For the list (e, q) it breaks INS too, since q̇ then depends on the past. The delay model keeps HSL only if a slow memory of length θ is not a "slow quantity". The note admits this ("two halves of one requirement") but the table gives two clean NEEDED rows. Either merge them into one premise, "the present e and q fix their rates", or state both readings and mark the pair accordingly.
6. **GAP · MIR redundant in three dimensions.** The proof is valid for a first-order law that is exact at every wavenumber. It is not valid for the law as a long-wave truncation. The turning term grows only for |c|k > a, that is, at lengths where the dropped second-order terms are as large as the kept ones. With ℓ²∇²q added and ℓ > |c|τ/2 the chiral medium decays at **every** k, and keeps the curl term at long waves (check 5). State the premise "the law holds exactly at all wavenumbers", and give the verdict as REDUNDANT under it, NEEDED or UNRESOLVED without it. The same reading is used by the front speed and by v ≤ c, which are statements about arbitrarily fast changes. It should be stated once for the whole case. F04 puts the Fourier front outside its domain for exactly this kind of reason. (SLL with EXE also removes the curl term, again only if imposed for arbitrary ∇×q.)
7. **GAP · CAU and REL counted as one premise.** The brief and plan ask that each premise be listed and countermodelled. CAU (ledger: the material responds after the field acts) and REL are two entries. Give two rows. CAU: the v = 2c body whose boosted form is seen by others (present). REL: a preferred frame in which v > c and every response is later in that frame only (missing). Also, with K = 0 the bound is empty rather than false, so the FIN row is a statement that there is nothing to bound.
8. **GAP · crystal rows.** (a) The QMO countermodel, "2vkτ_R < 1 at every wavenumber looked at", does not work from the equation: for any τ_R > 0 some k has 2vkτ_R > 1 (check 9). What fails is the window τ_N ≪ 1/(vk) ≲ 2τ_R. Say so, or use a body with no slow P at all. (b) QEQ says "(e, P) fix the local state". That is HSL and the rate premise for this body. So "HSL REDUNDANT" is a relabelling, not a removal. (c) QEQ is needed for the *damped wave equation*. It is not needed for a sign change, as F05 itself says. The page says "a wave of temperature appears under two further conditions".
9. **GAP · plane, speed column.** "MIR d=2: U for speed" can be settled. With the turning term, [(∂t+a)² + Ω²]∂t e = b(∂t+a)∇²e. The second-order temperature equation fails (so mirroring is NEEDED for it), and the front speed is still √b (check 4).
10. **GAP · ISO in one dimension.** ISO includes reflection for d = 1, and no countermodel is given there. One is τq̇ + q = −κ∂ₓT + g e. It decays at every k exactly when g² < D/τ (check 6).
11. **WORDING · price.** "One premise net" is true inside FR28's list only, and only after finding 1 is repaired. In the ledger INS stays, so FAD and SVC are two added entries. The run also adds HSL, EXE, QMO, QEQ and TWF. HSL stands where FR28 has the key FLD ("density, temperature and velocity are the only slow quantities", NEEDED); say how they relate. "Removes FR28's claim" should be "uses a different premise from FR28's FLD": FLD is a premise, and at slow times it is not contradicted.
12. **WORDING · moving bodies and Fourier.** Both re-derivations hold: growth is at wavenumber zero in the moving frame, at rate c²/γ(DV²/c² − τc²) in SI form (the note sets c = 1). For small τ this is a very fast rate, so it too uses the law as exact (finding 6). That exact diffusion conflicts with relativity is long known (for example Hiscock and Lindblom; Kostädt and Liu; from memory, not opened). The page could say so. "Settles the pair INS and FIN" should name the helpers: EAF, c_v > 0, the law exact, CAU for every observer.
13. **WORDING · page.** The answer is not the two sentences the brief asks for. Section 4 spends a sentence on FR25 and FR42, which the plan cited by mistake; drop it and name FR28 and FR46 instead (F05 gives no relation to FR46). The bound is v ≤ c, not "below". Decay for every moving observer is a second route to the bound and is absent from the page. Give the depth of the Huberman source on the page.
14. **WORDING · checks.** F03.py solves the standing wave but never computes the entropy fall (check 3 does). Some assertions cannot fail in a useful way (−1 + 2·3 > 0; 1 − 6/5 < 0). F05.py has no real negative control.

## Points that hold

- Temperature equation, energy estimate, one-dimensional Green function, wave condition 2vkτ > 1.
- v ≤ c from causality for every observer, and the uniform mode λ = 1/γ(DV² − τ).
- MIR needed in the plane; delayed friction decays; the two-carrier and Guyer–Krumhansl models keep the other premises (for two carriers under the reading of finding 5).
- s*, its production |q|²/κT², and the forced coefficient. The insulated box: S starts at its maximum and falls for every τ > 0 (S″ < 0). It needs energy balance, c_v > 0 and an initial q chosen independently of T.
- The extended entropy is a premise and not a definition: that such a state function exists, with current q/T, is assumed. Only its coefficient is derived.
- Helium: only the elimination is derived. All of the two-fluid dynamics is imported, as stated. Crystal: v = c_s/√3 follows from the Debye model and QEQ, both assumed.
- Ledger at 1394edc: 50 cases, INS listed by FR28 only.
- Huberman et al. (arXiv PDF, main text passages): 11 cm²/s at 37.5 µm and 300 K, signal below zero at 85 K, about 3200 m/s from the slope, no uncertainty found. These match. Gavassino and the two NaF abstracts match what is said.
- No claim of novelty or confirmation found.

## Verdict per premise row of FR59

| row | review |
|---|---|
| law · HSL | NEEDED only jointly with INS (finding 5) |
| law · INS | NEEDED as a rate premise; wrong key (findings 4, 5) |
| law · TRN | NEEDED, agreed |
| law · LRS | NEEDED expected; countermodel wrong (finding 3) |
| law · ISO | NEEDED for d ≥ 2; d = 1 missing (finding 10) |
| law · DEC | NEEDED, agreed |
| law, plane · MIR | NEEDED, agreed |
| law, space · MIR | REDUNDANT only for an exact law at all k (finding 6) |
| law · SLL | REDUNDANT, agreed |
| temperature equation · EAF | NEEDED, agreed |
| v ≤ c · CAU with REL | NEEDED with decay at rest only; split (finding 7) |
| v ≤ c · FIN | accepted; vacuous rather than false without it |
| v ≤ c · BOO | UNRESOLVED, agreed |
| second law · EXE | NEEDED against s(e), agreed |
| crystal · QMO | likely NEEDED; countermodel incomplete (finding 8a) |
| crystal · QEQ | NEEDED for the damped wave equation only (finding 8c) |
| crystal · HSL, q ∝ P | relabelled, not removed (finding 8b) |
| helium · TWF | UNRESOLVED, agreed |
| F04 · FAD, SVC | countermodels accepted after finding 2; the replacement itself is UNRESOLVED (finding 1) |

## Not checked

The published version and figures of Huberman et al. The two-fluid equations, Debye model, Guyer–Krumhansl source and fading-memory literature. The Green–Kubo consistency beyond its algebra, and FR38. R248/F04, R258/F03 and R267/F05 beyond what is quoted. Three-dimensional positivity of the pulse response. STO text. Nonlinear terms.

## Weakest step

F04: passing from "close to f(present state)" to "FR28's laws follow" (finding 1). It is the only support for weakening INS and for the price count.

## Second round (2026-12-24)

Read: the revised F01–F05 notes, check scripts of F02, F04 and F05, RUN-001, sources.md, FR59, and the text of P172 (`paper.tex`, `final-equations.tex`, registry, README). New checks 10–12 are in [review_independent.py](review_independent.py); it and `check.py` pass. The first round above is unchanged.

### First-round findings

| finding | status |
|---|---|
| 1 F04 step to FR28 | resolved by the new proof; new items E1, G1 |
| 2 FAD weights | resolved |
| 3 LRS model | resolved |
| 4 INS | resolved |
| 5 HSL with RTL | resolved as a joint premise; the wording of RTL raises E2 |
| 6 all scales | resolved; the verdict added for the bound is wrong (E3) |
| 7 CAU, REL | resolved in the table; see G2 |
| 8 crystal | resolved |
| 9 plane | resolved |
| 10 one dimension | resolved |
| 11 price | resolved |
| 12 moving bodies, Fourier | resolved |
| 13 page | resolved |
| 14 checks | resolved |

### The new proof in F04

The four steps hold. The balance laws give Dρ/Dt = −ρ∇·u exactly, and Dw/Dt and Du/Dt to the order needed. Dominated convergence with ∫s|μ| < ∞ gives the present rates. A point weight at s = 0 contributes nothing to the state and velocity terms and is kept in the gradient term. The pressure counterexample now comes out as ζ = βτρ with the right sign. The momentum-density argument goes through, because relative velocities and gradients are unchanged by a boost; I checked the logic against R248/F01, not every term.

What is assumed close to the result: FAD already assumes a linear expansion of the flux about a constant past, and that the higher gradients enter at their own order. That is the smoothness and truncation content. SVC assumes that the flux itself has small slopes. So the theorem shows one thing: fading memory collapses to present first gradients once the balance laws are used. The note's "no gain in number" is the right summary.

### Remaining items

**E1 · ERROR · F04, FR59, P172: a premise is missing.** "P = p1 − 2ησ − ζθ1" does not follow from the premises listed. The antisymmetric stress η_r ω ε is linear in the present gradients, isotropic, mirror symmetric and has a point weight (check 11). R248/F02 excludes it with AMB ("no internal spin and no couple stress"), which FR28 marks NEEDED. F04's list "FLD, balance laws, one law in all frames, ISO, MIR" omits it, and so does the paper. Add AMB. The page should say that FR28's other premises stay.

**E2 · ERROR · RTL contains TRN.** RTL reads "fixed by the present values of the slow quantities and their **first** slopes nearby". The Guyer–Krumhansl model has second slopes, so it breaks RTL as well as TRN. By the plan's rule the TRN row is then not NEEDED, and TRN is redundant given RTL. Fix the sentence of RTL to "present values nearby (the quantities and finitely many slopes)". TRN then does the truncation alone, and the countermodel works.

**E3 · ERROR · EXA is NEEDED for τ ≥ D/c², not UNRESOLVED.** The Cauchy–Schwarz argument needs every Dᵢ > 0. Nothing listed gives that. Take, with c_v = 1, two channels q = q₁ + q₂, q₁ slow with τ₁ = 1, D₁ = 1, and q₂ ten times faster with a **negative** weight: q₁' + q₁ = −∂ₓT, q₂'/10 + q₂ = +∂ₓT/200. Then (check 10):

- the characteristic speeds are 0 and ±√(19/20): a causal body, and take c equal to that front speed;
- every mode decays at every k (Routh), and the kernel is even passive, Re K(iω) ≥ 0;
- the long-wave law is τq' + q = −D∂ₓT with D = 199/200 and τ = 1999/1990;
- D/c² = 199/190 > τ. Also τ₁ < D₁/c².

It keeps energy balance, isotropy, linearity, decay, CAU, REL and FIN, and q₂ is fast, so the slow list and the long-wave law are unchanged. Only EXA fails. This is the body that "Open" asks for. The excess is small here, of order τ₂/τ₁; I did not look for the largest possible one. Change the EXA row, the F05 matrix, the sentence "such channels still obey the bound" (true for positive weights only), the RUN remark "one point beyond the review", the paper's F02 and F05, and drop the open item.

**G1 · GAP · the first-moment countermodel breaks SVC.** SVC asks that F − F₀ have slopes of order ε². In the (1+s)⁻² model the term is of order ε ln(1/ε), so its slopes are ε² ln(1/ε) (check 12). The model then does not keep every other premise. The proof only needs slopes o(ε): state SVC that way. The theorem is unchanged and the countermodel works.

**G2 · GAP · how CAU is read.** If CAU means "for every observer", the body with v = 2c already violates it for a moving observer by the change of time alone, and REL is not needed. Both rows are right only if CAU is read in the time of one given frame, for materials in any state of motion, and REL supplies the moving copy of the body. Say this where CAU is defined (F02, paper). The page says both "effects follow causes for every steadily moving observer" and "the same laws for all steadily moving observers", which counts one thing twice. The REL model is consistent only under the one-frame reading.

**W1 · WORDING.** F05 matrix, temperature equation, MIR d=3: "R† (N without EXA)" is wrong. The divergence removes the curl term, so MIR is redundant for that equation without EXA.

**W2 · WORDING.** P172: references [2] and [3] are not cited in the text. "Exact diffusion therefore conflicts with CAU" follows from the front speed, not from the decay paragraph before it, and needs EAF and c_v > 0. The F04 premises do not name FLD or "the same laws in all uniformly moving frames", which the case note lists.

**W3 · WORDING.** F04 writes q = −κ∇T + χ∇ρ, R248/F02 writes −χ∇ρ. The coefficient is free, but use one sign.

### The other points asked

- **HSL with RTL.** A sound joint premise. Both models break the pair under any reading.
- **EXA for the front speed.** NEEDED, agreed: the fast second carrier keeps the slow list and the long-wave law.
- **Crystal rows and d = 1.** Agreed. The body without slow momentum is a fair model for QMO. Free flight breaks QEQ and, with it, the contained HSL, which is not listed as a separate verdict. In d = 1 the model decays exactly for g² < D/τ.
- **"No gain in premise number".** The same in F04, FR59, RUN-001 and P172.
- **Page and paper.** The short answer is right apart from G2, readable, and names the NEEDED premises of the law, the bound, the second law and the crystal. For the fluid laws it omits FR28's other premises (E1). I found no claim of novelty or confirmation. The historical and Hiscock–Lindblom remarks are labelled as from memory. The Huberman numbers match the text opened in the first round, with the depth stated. "Excludes diffusion at 85 K" rests on the authors' reading of a surface-displacement signal.

### Not checked in this round

The typeset PDF and figures of P172. The scripts F01.py and F03.py were run but not reread. Existence of an actual flow with the particle history used in the first-moment countermodel. Uniformity of the remainder in FAD over the base state.

### Weakest step now

The EXA verdict (E3), then the unlisted AMB premise in F04 (E1).
