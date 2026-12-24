# R321 review (independent, adversarial)

Derived from the field equations first, then compared with NOTES.md, check.py and sources.md. `check.py` passes. Opened again from arXiv: 1406.0711, 1309.6562, 1409.7073, 2503.14738, 1807.06209 (the four hashes in sources.md match; 1309.6562 is be61a4bfbf2d9cffc99e96c49b4f4524f9aa6281bdda96a6e0417fad9c7572b9 and is not listed there).

**Verdict: accept with the fixes below.** F01 accept, narrowed wording. F02 accept. F03 numbers correct, reading incomplete. F04 theorem correct, two statements after it wrong or unsupported. F05 accept, reworded.

## Own derivation

G + Lambda g = kappa T traces to R = 4 Lambda - kappa T, so Lambda = kappa<T>/4 gives <R> = 0 (same sign as KP and STO). With R = 6(Hdot + 2H^2 + k/a^2): k int a dt = int a^3 H^2 dt - [a^3 H]. Correct.

End terms. Radiation: a^3 H ~ t^(1/2) -> 0. Stiff (a ~ t^(1/3)): a^3 H -> +1/3 at the bang and -1/3 at the crunch (in these units), **not zero**. -[a^3 H] is then positive, so k > 0 survives. But int a^3 H^2, int a^3 R and <T> each diverge logarithmically: an uncut history with stiff ends has no finite Lambda. It exists only cut, with the averages in P1 taken over the same cut region, and Lambda depends on the cut. A bounce: a^3 H is smooth, the identity passes through; an endlessly bouncing history has infinite volume (P2).

## Findings

1. **"For any matter" is too strong as a headline.** It holds for any matter whose history satisfies P4, and P4 is a condition on matter. Counterexample outside it: a history that ends at a sudden singularity (finite a, H > 0, p diverging) has finite 4-volume and an end term of the wrong sign, so k <= 0 is not excluded by the identity.
   Fix, F01 title and first sentence after the bold formula: "Closed space: exact for every homogeneous history of finite 4-volume whose two ends have a^3 H -> 0, or are cut while expanding at the start and contracting at the end, with <R> = 0 holding on the same region. No equation of state is used beyond what that end condition needs." Add: "Stiff or kinetic ends do not give a^3 H -> 0; they are in the cut case, where the term has the helpful sign."
   Fix, Observations: "far more general than H5/H6" -> "more general than H5/H6 (mixtures and fields), under P4".

2. **Prior work is under-reported.** After calling the argument hasty, KP (same page) conclude that for large old universes the right-hand side dominates and "a large old approximately FRW universe does require k = 1"; only small inhomogeneous ones may evade. So closedness is KP's conclusion. What is left here is only that, if nothing beyond the cut enters <R> = 0, the end term has a definite sign, so "large and old" is not needed. KP's "any value of k" for small universes rests on unknown contributions from beyond the cut.
   Fix: add that sentence with the quotation. Note for the author: STO theory.md (open points, "H5 against Kaloper and Padilla") and bridges.md section 8 should cite KP eq. (47) and this conclusion; "no prior statement of H5 was found" is not safe.

3. **F01 recollapse "directly from P2"** needs regularity: finite volume alone also allows ends at finite time with a not zero. Add "for regular fluids with w >= -1".

4. **F04, "So the field reaches negative potential" does not follow.** The theorem gives only H < 0 at some time. A closed universe can turn around with V > 0. For k <= 0, H = 0 does force V <= 0. Fix: "So the expansion stops. (For k <= 0 this happens at V <= 0.)"

5. **F04, bounce exclusion misses a sign.** u^2 a^2 > 2k is not enough: if u < 0, (a^3 u)' = c a^3 > 0 drives |a^3 u| down and the bound u >= u1 (a1/a)^3 fails. Fix: "if u > 0 and u^2 a^2 > 2k at one contracting moment".

6. **F03, the w-free rows are not fits of the model.** All three have w0 + wa < -1 (-1.39, -1.71, -1.57), so w < -1 in the past. F04's canonical field (and STO H13) cannot do that. So "the pull goes away with w free" lifts it with histories the minimal global form does not have. The comparison also changes the data (adds SNe) as well as the model. STO decision-o5.md reports, through Dinda and Maartens (thawing quintessence with curvature; not opened here), Omega_K0 about +3.4e-3 (+1.8/-1.6), open, about 2 sigma, with STO's own conversion. NOTES omits it.
   Fix, replace "The 2.1 sigma open pull exists only with w = -1, which the global form does not require." with: "The 2.1 sigma open pull (DESI+CMB, w = -1) is not seen in the CPL fits with SNe, but those cross w = -1, which a canonical field cannot. STO quotes a thawing-field fit that again leans open at about 2 sigma (not opened here). No curved fit of the closure model exists." Also "Closed space is neither supported nor excluded" may stay.
   On "not a refutation": the sound reasons are the level (2.1 sigma, DESI reports no significant preference) and the model dependence. "w = -1 for good is not the model" alone is **not** sound: a field that looks constant over the observed past and decays later is allowed (F02 says so), and the LambdaCDM+Omega_K fit applies to it.

7. **F03 numbers: verified.** Planck eqs. 46a, 46b, 47a, 47b and all Table V rows used match, 68 %, closed = Omega_K < 0. DESI's CMB is not the Planck 2018 likelihood set of 46-47 (it has ACT lensing too); no change needed to values.

8. **F05.** "6.5 times" is correct arithmetic (1.3e-3 / 2e-4) but the target 1e-3 is chosen by hand, and 1.3e-3 is a CPL error; a non-parametric one would be larger. Fix: "For an illustrative open value of 1e-3 ...". Replace "cannot fail in finite time from confirming w = -1 data" with "cannot be refuted by any data over a finite past, including data that keep finding w = -1". "Risk: real but small" is acceptable. "Allowed" should read "allowed: no opened data exclude it at more than about 2 sigma, and only with w = -1 or (as quoted by STO) a thawing field".

9. **The two remarks on H8 and decision-o5.md.** Both stand. For the linear model the plainer reason H8 does not apply is that its assumption (a transient that decays to zero) is false there. "Neither can be observed" is right: decision-o5.md lists both as refuters; neither is decidable at a finite time.

10. **check.py is thin.** The flat-dust "negative control" integrates a positive function and cannot fail meaningfully; the sigma asserts restate typed numbers. Nothing checks the stiff end value, the closure identity of F04 or the theorem. Add at least: a = t^(1/3) gives a^3 H = 1/3; the trace R = -(u^2 - 4V + 3p - rho).

## Sentence I would accept

"In STO's unadopted global closure, a homogeneous history of finite 4-volume with regular or suitably cut ends must have k > 0 (a sharpening, by the sign of the end term, of Kaloper and Padilla's eq. 47 and of their own k = 1 conclusion); for ordinary fluids Lambda < 0 and it recollapses; the only claim a measurement can contradict is the sign of Omega_K, which present data do not decide."

## Weakest step

The end condition. k > 0 needs <R> = 0 to hold on a region ending where the universe expands (start) and contracts (end), with nothing from the Planckian region added. That is a premise about unknown physics, the one KP decline to assume. Second weakest: no curved fit of the actual closure model exists, so "not refuted" rests on proxy parametrisations.
