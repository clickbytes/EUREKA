# R280 · Independent review of FR57

2026-12-24. Internal review by a separate worker. Not peer review. Checks: [review_independent.py](review_independent.py). The author's `check.py` also passes.

## What was derived before reading the notes

Only [PLAN.md](PLAN.md) and the project brief were open. The review request already named the Wigner alternation and the "linear absorption forces the commutator" statement, so those two were re-derived, not found blind.

Derived beforehand:

- Balance with Planck's law and thermal atom weights forces $\Delta E=h\nu$, $g_1B_{12}=g_2B_{21}$ and $A/B$, given fixed rates, one line frequency, $\Delta E>0$ and a nonzero rate. At $\Delta E=0$ with $A=0$ any light balances.
- With Rayleigh–Jeans light and constant rates there is no exact balance.
- Wigner oscillator: emission minus absorption alternates between $2\lambda h_0$ and $2\lambda(1-h_0)$.
- Given a lowest state and a lowering step, absorption affine in the mode energy is $a^\dagger a=\kappa N$. That is the commutator in other words.
- $h_0=\tfrac12$ does not follow unless the energy is the quadratic form built from the same $a$ that couples.
- Vacuum emission equals absorption from step 1, so a cut ladder does not remove it.
- Expected premises: two levels, narrow line, isotropy, no side channel, a definition of $u$.

Not derived beforehand: the route without Planck's law in detail, balance for any step content, the price and the CWT remark.

## Findings

1. **ERROR.** UBU is not NEEDED in the route without Planck's law. That route also lists RJL, $u\to8\pi\nu^2kT/c^3$. RJL implies that $u$ is unbounded. So UBU is REDUNDANT there. The countermodel (Wien's law) has a finite limit and breaks RJL too. UBU is needed only for the thermal-form result, where RJL is not yet listed. This affects the FR57 short answer, its table and F01 "Countermodels".
2. **ERROR.** The WSC countermodel breaks two premises. $u=\nu^2/(e^{\nu/T}-1)$ tends to $\nu T$, not $\nu^2T$, so it breaks RJL. It also has $\Delta E=h\nu$, so it does not test the "for $\Delta E=h\nu$" part of the row. A repair that works: $u=\nu^4/(e^{\nu^2/T}-1)$, gap $\propto\nu^2$, $A/B=\nu^4$. It keeps RLU, CSB, RDB and RJL and breaks both conclusions. With it the WSC verdict stands.
3. **ERROR.** F03, "Can spontaneous emission be absent?", item 3, and FR57 §4 say it can be absent "from the top of a finite ladder". The top state does not emit at all, stimulated or spontaneous. The empty mode still emits, $\langle0|aa^\dagger|0\rangle=\alpha$. The ratio law fails at the top, but spontaneous emission is not absent. The direct answer for the dynamical route is missing: vacuum emission is $\lVert a^\dagger|0\rangle\rVert^2$, which by adjointness is the absorption from step 1. It vanishes only if step 1 is not linked to step 0 (the STP countermodel $U\sqrt N$ and the second vacuum of the LOW countermodel do this).
4. **GAP.** ABL is the result in other words, and neither F02 nor FR57 says so. Given STP, LOW and NTP, ABL $\Leftrightarrow a^\dagger a=\alpha N$ with one state per step $\Leftrightarrow[a,a^\dagger]=\alpha$ with one vacuum. The rows "$[a,a^\dagger]$ REDUNDANT" and "OSP REDUNDANT" are therefore an exchange of premises. The page must say that the linearity demand, read for every state including number states, is as strong as the commutator. The sentence in F03 ("the thermal premise on linearity already carries the $+1$") holds only for that reading. The thermal route itself uses thermal light only.
5. **GAP.** LCP's "NEEDED" rests on a non-unitary model. Absorption through $a$ and emission through $\sqrt2\,a^\dagger$ makes $V$ non-Hermitian. Under a quantum evolution (JQM read as unitary) emission is forced to be the adjoint of absorption, so this part of LCP follows from JQM. F02 uses exactly this ("because $V$ is Hermitian"). Either say that JQM means linear only, or move adjointness to JQM and keep in LCP only what is new (one lowering operator, the same one for all sublevels, linear in the atom step).
6. **GAP.** The frequency condition is not derived on the dynamical route. F02 ends with $A/B$ and never states $\Delta E=h\nu$. FR57 says "The same link follows without any temperature" above a display that includes $\Delta E=h\nu$. It needs one more line: golden-rule energy conservation, with the field step $\lambda\omega$ and $\lambda$ equal to the constant of the joint evolution. As written the identification $h=2\pi\lambda$ is assumed.
7. **GAP.** Premises used but in no table row:
   - a sharp line: one frequency in the rates, width $\ll kT/h$. With two frequencies in the line, exact balance with Planck's law fails (check 8);
   - isotropic, unpolarised light and equally filled sublevels on the thermal route (F01 "Setting" and "Limits" only);
   - equally filled sublevels in $g_1B_{12}=g_2B_{21}$ on the dynamical route;
   - $u$ counts only energy above the lowest step (the F02 step $u=\rho\lambda\omega\bar n$; F04 mentions NOO);
   - $b>0$ (inside RLU, fine, but the page does not say that light is absorbed);
   - $\Delta E>0$ fixed, independent of $T$.
8. **GAP.** The half offset (F02) needs a premise that is not named. "$r_n+d_n=2\lambda(n+h_0)$" uses $a=(\omega x+ip)/\sqrt{2\omega}$ for the coupling operator and $E+c_E=\tfrac12(p^2+\omega^2x^2)$. LCP does not say that the coupling $a$ is this combination. Without the quadratic form, $a^\dagger a=\alpha N$ and $E=\lambda\omega(N+h_0)$ satisfy STP, LOW, NTP and ABL for every $h_0$. So ABL does not force $h_0=\tfrac12$ by itself. $\alpha=\lambda$ is also a normalisation, not a result.
9. **GAP.** The FR57 short answer is incomplete on the dynamical route. It omits that taking through that quantity lowers the light by exactly one step ($[N,a]=-a$; the model $U\sqrt N$ shows it is needed), that the linearity holds for every state of the light, and that golden-rule rates and quantum evolution are assumed (UNRESOLVED premises are still used). On the thermal route it omits that the rate constants do not change with temperature, that there is one line frequency and two levels. The NEEDED countermodels for RLU depend on the first.
10. **WORDING.** F03 proves "$A>0$" using $c=0$ from F01, which needs PLK or UBU, but states it "under RLU, CSB, RDB". It is true under those three if $u\ge0$ at every $T$: with $A=0$ and small $q$ the bracket $c+u(b-qB)$ is positive unless $c=u=0$. Say "with light present at every temperature".
11. **WORDING.** FR57 §4: with classical light a thermal atom balances "only at infinite temperature". Add "or with no light". "Rayleigh–Jeans light has no exact balance" needs "with a thermal atom and constant rates"; under those words it is correct.
12. **WORDING.** F04 counts "at least six" new entries and FR57 says "at least 278". LCP, GLD, LOW, NTP, ABL, RDB, JQM and ISL are all unregistered. If JQM is background (as FR47 treats linear evolution), ISL still counts unless merged with a registered entry, giving at least 279; with JQM, 280. F04 should also list VEC: the mode count needs it and FR20 does not list it (total unchanged). The atom route also needs an atom at every frequency to give the whole spectrum.
13. **WORDING.** F01.py has assertions that cannot fail: `b*k*exp(-x) - exp(-x)*b*k`, `b*k*n - (b*k*n/A)*A`, `T - qq*(T/qq)`, `2*u - (2u/(1+u))*(1+u)`. They do not check the countermodels against the conclusions.
14. **WORDING.** FR57 says "No review yet". Update after this review. RUN-001 marks F01 PROVEN; findings 1 and 2 need repair first.

## Verdict per premise row

| FR57 row | review |
|---|---|
| thermal: RLU | agree NEEDED. The quadratic model keeps CSB, RDB, PLK |
| thermal: CSB | agree NEEDED |
| thermal: RDB | agree NEEDED (drain checked). With two levels and no other channel it follows from steady thermal populations, as F01 says |
| thermal: PLK | agree NEEDED |
| thermal: $\Delta E=h\nu$ | agree REDUNDANT, given one sharp frequency and fixed $\Delta E>0$. Re-proved by Taylor coefficients |
| thermal: no dark upward jumps | agree REDUNDANT |
| no PLK: RLU, CSB, RDB | agree each NEEDED. The notes should show that the $u$ used also meets WSC and RJL ($u=\nu^2T$ does) |
| no PLK: UBU | **disagree**: REDUNDANT given RJL (finding 1) |
| no PLK: WSC | NEEDED stands with a new countermodel (finding 2) |
| no PLK: RJL | agree NEEDED (twice Planck) |
| dynamical: LCP | adjoint part not shown NEEDED (finding 5) |
| dynamical: STP, LOW, NTP | agree NEEDED |
| dynamical: ABL | agree NEEDED; it equals the commutator given the rest (finding 4) |
| dynamical: ISL, DIM, LCA, VEC | agree NEEDED; definition of $u$ and sublevel filling are missing rows |
| dynamical: GLD, JQM | agree UNRESOLVED |
| dynamical: $[a,a^\dagger]$, OSP | the derivation is correct. "REDUNDANT" only by exchange for ABL, LOW, NTP |
| dynamical: atom weights, pair balance, PLK | agree not used for the rates |
| balance alone: OSP, commutator | agree REDUNDANT (identity checked), given a thermal mode, thermal atom and resonance |
| price: CWT under CSB | agree as bookkeeping only. CSB speaks of "the system". Read it on each mode, or on the whole cavity field with additive mode energies, which then factorises. FR20 already calls CWT the canonical weight of FR18. CSB in FR29, FR31, FR42 concerns matter and is untouched; FR38 already drops it |
| price: CSB in FR29, FR31, FR42 | agree UNRESOLVED |

Price: 275 and 278 were reproduced from the register at 1394edc. See finding 12.

## Independence

The dynamical rates plus a thermal mode give PLK. They give CSB and RDB for the atom only if the atom has no other channel and the line is sharp. F03 says this; FR57 §4 drops "no other channel". The thermal premises do not give the rates state by state unless RLU is read for every state (finding 4).

## Page and sources

The two-sentence rule is not met: "a two-sentence answer first" is two paragraphs of about ten sentences. This is **WORDING**. The page claims no novelty and no confirmation. It can be followed without knowing the project, but $k$, $T$ and "affine" are unexplained.

Hulet et al.: the APS abstract was fetched in this review through a summarising tool, which returned it in quoted pieces. It says that emission turns off abruptly at the cutoff and that the lifetime increases by a factor of at least 20. The page matches. The article was not read.

## Not checked

- Einstein 1917, Dirac 1927, Wigner 1950: not opened.
- Golden rule, mode counting, the factor 3 for a beam beyond the angular average.
- A model that drops only GLD or JQM.
- FR18, FR42, FR49 pages; the R-number reviews behind the register.
- STO was not searched.

## Weakest step

The dynamical "+1". It rests on ABL, which is new, is demanded for every state of the mode and is equivalent to the commutator given the other ladder premises. The result is correct algebra, but it moves the question to "why is absorption linear for number states". Among logical steps, the weakest is the UBU and WSC pair (findings 1 and 2), which is wrong as written and easy to repair.

## Second round (2026-12-24)

Internal review by the same separate worker. Not peer review. Read: the revised notes, scripts, RUN-001, FR57, and the P169 source, registry, README and final-equation source. The first round above is unchanged. New checks are items 10 to 12 of [review_independent.py](review_independent.py).

### New countermodels

| model | breaks one premise only? |
|---|---|
| JQM (emission through $\sqrt2a^\dagger$) | yes. It breaks $g_1B_{12}=g_2B_{21}$. $A/B_{21}$ is unchanged. See item R2-6 |
| LCP (two operators) | **no**, see R2-1 |
| gap $h\nu+kT\ln2$ | yes. RLU, CSB, RDB, PLK and the sharp line hold |
| $u=\nu^4/(e^{\nu^2/T}-1)$ | yes. RLU, CSB, RDB and RJL hold; WSC fails |

### Other points asked

- **Spontaneous emission.** The claim and its proof are correct. $\langle v|a^\dagger|0\rangle$ is the conjugate of $\langle0|a|v\rangle$, so vacuum emission is nonzero when step 1 can be absorbed into the lowest state. It needs JQM, LCP, STP and a nonzero atomic element. The thermal proof of $A>0$ is now correct too.
- **New rows.** SUB, UEX, LAM and CQF are stated, and their countermodels work. LCP is the exception above.
- **ABL in other words.** It is said in the FR57 short answer and in the abstract. The equivalence in F02 is correct. "The result" on the page is better written as "the commutator".
- **Price.** 275, 278 and 281 reproduce. See R2-4.

### Remaining items

- **R2-1 · ERROR.** The new LCP countermodel breaks ABL. With the coupling $\sigma_+\otimes(a_1+a_2)$ the absorption rate is $\langle(a_1+a_2)^\dagger(a_1+a_2)\rangle$, not $\sum\langle a_j^\dagger a_j\rangle$. The cross terms do not vanish. On one step, $|10\rangle-|01\rangle$ absorbs nothing and $|10\rangle+|01\rangle$ absorbs with weight 2. "The two final states being distinct" is false: both operators reach $|00\rangle$. F02.py checks only the sum without cross terms. A repair that works: two upper sublevels, $V=|e_1\rangle\langle g|\otimes a_1+|e_2\rangle\langle g|\otimes a_2+{\rm h.c.}$. The rates then add, absorption is $\langle N\rangle$, step $n$ holds $n+1$ states and the spontaneous ratio doubles. The verdict NEEDED then stands. Affects F02, P169 page F02 and RUN-001 correction 5.
- **R2-2 · GAP.** The FR57 short answer still does not say that taking light lowers it by exactly one step ($[N,a]=-a$, the AEQ half of STP). It is a NEEDED premise; $U\sqrt N$ shows it. "That wave's energy comes in equal steps" does not say it.
- **R2-3 · GAP.** The abstract of P169 says the dynamical premises listed there "give the same ratios". It omits the golden rule (unresolved), the mode count, random orientation, sublevel filling and the definition of $u$. Its thermal sentence omits the sharp line (unresolved), the fixed gap and nonzero absorption, and then says the gap is forced.
- **R2-4 · GAP.** The atom route in F04 needs $\Delta E=h\nu$, so it needs LAM, and F04 does not list it. It is covered only if EGN or SPC is read to include one constant for atom and light; say which. As its own row the count reaches 282. "An atom with a line at every frequency" is also used and not counted. So 281 is not an upper bound. "At least 278" is safe.
- **R2-5 · GAP.** "Isotropic light REDUNDANT" on the thermal route rests on FR20 F01, which uses premises not listed here (linear wave devices and others). By the plan's rule it is not removed. Call it part of PLK and of the setting, or list the premises.
- **R2-6 · WORDING.** LCP is still displayed as $V=\sigma_+\otimes a+\sigma_-\otimes a^\dagger$. The JQM countermodel breaks that formula too. Define LCP as "absorption and emission use one lowering operator, up to the adjoint supplied by JQM", or display only the absorption term.
- **R2-7 · WORDING.** "Balance with hot light fixes the three rates" (FR57, first sentence). It fixes their ratios, not the rates.
- **R2-8 · WORDING.** FR57 asks for a two-sentence answer first. The answer is five paragraphs. It is readable without the project, but "equal states", "operator of one wave" and "thermal shape" will stop a new reader.
- **R2-9 · WORDING.** P169 and FR57 propose or leave open a test of absorption on number states. FR47 already cites Brune et al. 1996, Rabi frequencies on photon numbers in a cavity, which bears on this. Mention it with its limits (no uncertainties stated there). P169 also uses $K$ without defining it.
- **R2-10 · WORDING.** FR57 §4, "then it equals the commutator", needs "given equal steps, one lowest state and no highest step".

No claim of novelty or confirmation was found. The Hulet statement is unchanged and matches the abstract.

### First-round findings

| finding | status |
|---|---|
| 1 UBU | resolved |
| 2 WSC model | resolved |
| 3 finite ladder | resolved |
| 4 ABL in other words | resolved |
| 5 LCP model not unitary | partly: JQM model is right; the new LCP model fails (R2-1) |
| 6 gap on the dynamical route | resolved in F02; price side open (R2-4) |
| 7 unnamed premises | resolved, except isotropy (R2-5) |
| 8 half offset | resolved |
| 9 short answer incomplete | partly (R2-2) |
| 10, 11 wording | resolved |
| 12 price range | resolved, upper end open (R2-4) |
| 13 vacuous assertions | resolved |
| 14 page form, status | status resolved; form open (R2-8) |

### Not checked in this round

The rendered PDF, PNG and SVG pages (only the sources were read). The render hash. F05.py. `tools/check.py`.
