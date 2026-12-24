# R321 · What the global closure of STO risks

Plan: [PLAN.md](PLAN.md). Sources and hashes: [sources.md](sources.md). Check: [check.py](check.py). O5 in global form is not adopted by the STO author. Everything below is conditional on it. No novelty claim.

**In plain words** (wording from the [second review](review-2.md)). STO's global closure, which its author has not adopted, forces space to be positively curved in a simplified universe that is the same everywhere, has a finite space-time volume, expands at some time, and is not contracting at its start or expanding at its end. Finite volume alone would not do this: flat or negatively curved space can be wrapped up to a finite size, and the closure condition still rules it out. The argument does not yet cover the real, lumpy universe, where uneven stretching could remove the fixed sign. Among predictions that need no particular dark-energy model, the only one we found that data could contradict is this curvature sign: a secure detection of open (negatively curved) space on the largest scales would contradict it, and present data do not decide. Ordinary matter and radiation alone cannot produce today's acceleration here, so a fading dark-energy field is also needed, and once one is specified further tests may follow.

**Precisely.** <R> = 0 over a homogeneous history of finite 4-volume gives k ∫a dt = ∫a³H² dt - [a³H]_start^end, so k > 0 if [a³H]_start^end ≤ 0 and H is not identically zero; this is Kaloper and Padilla's eq. 47 with the end term's sign, and supports their own k = 1 conclusion. Inhomogeneity is open.

## Premises

- P1 (imported, Kaloper-Padilla 2014): G = κT + (κ/4)(-<T>) g, that is Λ = κ<T>/4, <Q> the 4-volume average over the whole history. STO signs: T = -ρ+3p, κ = 8πG. Averaging the trace gives <R> = 0.
- P2 (imported): the 4-volume is finite (masses scale with λ, which vanishes otherwise).
- P3: homogeneous FRW. Voids, black holes and cell averages are not covered.
- P4: the geometry is smooth between the two ends, so a³H is continuous. End condition, exactly: [a³H]_start^end ≤ 0 and H not identically zero. It holds if the history is not contracting at its start and not expanding at its end (a³H → 0 at both ends is a case of this; so is a cut with those signs), with <R> = 0 taken over the same region.
- P5 (matter, only where stated): fluids with 0 ≤ w ≤ 1/3, no other field, at least some dust.

## F01 · Claims

### Positive curvature, under an end condition

a³(Ḣ + 2H² + k/a²) = d(a³H)/dt - a³H² + k a, and R = 6(Ḣ + 2H² + k/a²). So <R> = 0 gives

  **k ∫a dt = ∫a³H² dt - [a³H]_start^end.**

Under P4, -[a³H] ≥ 0, and ∫a³H² > 0 because H is not identically zero (a static empty flat history has <R> = 0 and k = 0). Hence **k > 0**.

Scope: every homogeneous history of finite 4-volume that meets P4. "Regular" ends are not enough: a regular cut taken while the universe expands has the wrong sign at the end. No equation of state is used beyond what that end condition needs. Within that scope flat and negatively curved spaces (compact ones too) are excluded; finite volume alone would not exclude them. <R> = 0 is the trace of the global form; it does not follow in the local version, nor automatically if new physics at a cut or bounce changes the field equation.

**Inhomogeneity is open.** For a hypersurface-orthogonal geodesic flow with lapse 1, the same condition reads ∫√h ³R = ∫√h (2θ²/3 - σ²) - [2√h θ] (θ expansion, σ shear). With shear the right side has no fixed sign. Black holes and collapse are not small perturbations, and this slicing fails there. No counterexample with ordinary matter was built. A measured Ω_K also describes only the observed region.

Ends. Radiation: a³H ~ t^(1/2) → 0. Stiff or kinetic ends (a ~ t^(1/3)) do not give a³H → 0: it tends to +1/3 at the bang and -1/3 at the crunch (in units of the prefactor cubed). There ∫a³H², ∫a³R and <T> diverge logarithmically, so such a history exists only cut, with P1's averages over the cut region and a Λ that depends on the cut; the end term then has the helpful sign. A smooth bounce passes through the identity, but an endlessly bouncing history has infinite volume. **Outside the condition:** a sudden end (finite a, H > 0, p diverging) has finite 4-volume and an end term of the wrong sign, and k ≤ 0 is not excluded (check.py has an example). So P4 is a condition on matter.

This is Kaloper-Padilla 1406.0711 eq. (47) with the sign of the end term added. They write that the argument "would have ruled out" open and flat universes but call it "a little hasty" because the integrals must stop at Planckian curvature. On the same page they conclude that for large old universes the right side dominates, so "a large old approximately FRW universe does require k = 1"; only small inhomogeneous ones may evade. **Closedness is therefore their conclusion.** What is added here is only that, if nothing from beyond the cut enters <R> = 0, the end term has a definite sign, so "large and old" is not needed. Their "any value of k" for small universes rests on unknown contributions from beyond the cut. What can break it: a history that contracts at its start or expands at its end; a junction where a³H jumps; extra stress placed at the cut that changes <R> = 0; inhomogeneity. It covers STO H1, H5, H6 (H6 was numerical) for mixtures and fields. STO theory.md (open point "H5 against Kaloper and Padilla") and bridges.md section 8 should cite eq. (47) and this conclusion; "no prior statement of H5 was found" is not safe. STO is not edited here.

### Sign of Λ and recollapse: ordinary fluids

With P5, <T> = -<(1-3w)ρ> < 0, so **Λ < 0**, and such a universe never accelerates (ρ + 3p ≥ 0): taken alone it is already contradicted by today's acceleration, so a further, unspecified field is needed. With k > 0, 3H² = κρ + Λ - 3k/a². The quantity 3a²H² = κρa² + Λa² - 3k strictly decreases with a for w ≥ -1/3, from +∞ to -∞. So there is one a_max, and the history is bang, turnaround, crunch. **Recollapse** follows from Λ < 0 and, for regular fluids with w ≥ -1, also directly from P2 in a homogeneous closed model. So it is close to an input (P2) rather than a risk taken.

Existence of a solution: proved for closed dust (STO H3, Avelino; root unique, R305 F05, u* = 0.938004; the identity above holds there, check.py). For dust plus radiation it is numerical in STO (H4). For general mixtures it is not proved here.

### Fading dark energy

With P5, Λ < 0, so today's acceleration is not Λ. With P2 it must end in any case. So **dark energy is transient**. P1 to P4 do not say when, how fast, or that w differs from -1 by any given amount today.

STO H8 bounds "the constant part" below 0.42 % of the observed Λ. It needs a transient that decays to zero before the turnaround (STO states this). For a linear potential the split between constant and field is not defined: a shift of φ moves one into the other (Kaloper-Padilla 1409.7073, eqs. 6-7). H8 does not apply to the Kaloper-Padilla model: its assumption, a transient that decays to zero, is false there.

## F02 · What could refute each claim

| Claim | Contradicting result | Size needed |
|---|---|---|
| k > 0 | Measured open space: Ω_K = -k/(aH)² > 0 | Any positive value, at high significance, with w(z) free, and larger than what local inhomogeneity can mimic (not computed). No lower size of \|Ω_K\| is predicted, so flat data never refute |
| Recollapse | None at finite time | A proof of eternal expansion needs w for all future |
| Fading | None from data over a finite past | A constant w = -1 fits today can always be followed by decay |
| Λ < 0 (fluids) | Not separately observable when a field carries today's energy | - |
| w ≥ -1 (only if the fading part is one canonical field; an added premise, STO H13) | w < -1 measured without assuming CPL | High significance |

## F03 · Data (opened; no fit of ours)

Sign: closed is Ω_K < 0.

| Data | 10³ Ω_K (68 %) | w0 | wa |
|---|---|---|---|
| Planck 2018 TT+lowE (eq. 46a) | -56 (+28/-18) | -1 fixed | 0 |
| Planck 2018 TT,TE,EE+lowE (46b) | -44 (+18/-15) | -1 fixed | 0 |
| Planck 2018 TT,TE,EE+lowE+lensing (47a) | -10.6 ± 6.5 | -1 fixed | 0 |
| Planck 2018 +lensing+BAO (47b) | 0.7 ± 1.9 | -1 fixed | 0 |
| DESI DR2+CMB, ΛCDM+Ω_K (Table V) | 2.3 ± 1.1 | -1 fixed | 0 |
| DESI DR2+CMB+Pantheon+, w0waCDM+Ω_K | 1.1 ± 1.3 | -0.853 ± 0.057 | -0.54 ± 0.22 |
| DESI DR2+CMB+Union3, same | 0.6 ± 1.3 | -0.678 ± 0.092 | -1.03 (+0.33/-0.29) |
| DESI DR2+CMB+DESY5, same | 0.8 ± 1.3 | -0.762 ± 0.060 | -0.81 ± 0.24 |
| DESI DR2 alone, same | -2 ± 56 | -0.45 (+0.33/-0.17) | < -1.43 |

In flat w0waCDM, DESI reports 2.8σ, 3.8σ, 4.2σ over ΛCDM (Pantheon+, Union3, DESY5), with DESI+CMB. These sigma levels are not for the curved fits.

Reading. CMB alone leans closed; adding BAO removes this (Planck 47b). With w free, all three SN combinations sit 0.5σ to 0.9σ on the open side of flat. Closed space is neither supported nor excluded. The 2.1σ open pull (DESI+CMB, w = -1; DESI reports no significant preference) is not seen in the CPL fits with SNe. That comparison adds data (SNe) as well as freeing w, and all three CPL central values have w0 + wa < -1 (-1.39, -1.71, -1.57), so w < -1 in the past, which a canonical field (F04, STO H13) cannot do. So these rows are not fits of the model. STO decision-o5.md reports, from Dinda and Maartens' thawing quintessence with curvature (not opened here), with STO's own conversion, Ω_K0 ≈ +3.4·10⁻³ (+1.8/-1.6): open, about 2σ. No curved fit of the closure model exists. w0 > -1 fits a fading energy, but the claim does not need it. The CPL values with w0 + wa < -1 would mean w < -1 in the past; this is an extrapolation of a two-parameter form, not a measured crossing. STO's K177 (closed-fit.md) reports that closed fits sit at the Ω_K = 0 boundary; we did not rerun it.

## F04 · A field that fades: V = V0 - cφ, c > 0

Units κ = 1. Matter: ρ ≥ 0, ρ + p ≥ 0. u = φ̇, E = u²/2 + V.

**Theorem.** No solution expands for all later times. Any k, any V0, any initial φ, u.

Proof. Suppose H ≥ 0 for all t ≥ t0. Then a ≥ a0, ρ ≤ ρ0, and dE/dt = -3Hu² ≤ 0. From 3H² = ρ + E - 3k/a²: H ≤ Hmax, and E ≥ -B with B = ρ0 + 3|k|/a0². Now u' = c - 3Hu. If u < 0 then u' ≥ c. If 0 ≤ u < c/(6 Hmax) then u' ≥ c/2. So eventually u ≥ c/(6 Hmax) (if Hmax = 0, u' = c). Hence φ → ∞ and V → -∞. Since E ≥ -B, u²/2 ≥ -B - V → ∞. Then Ḣ = -(ρ+p)/2 - u²/2 + k/a² → -∞, so H becomes negative. Contradiction. ∎

So the expansion stops. (For k ≤ 0 this happens at V ≤ 0. A closed universe can turn around with V > 0.) This needs no closure condition. Kaloper-Padilla give a different argument (by asymptotics) for the same statement.

**After the stop.** For k ≤ 0 the contraction cannot turn: Ḣ ≤ 0. For k > 0 a bounce is not excluded by this argument. It is excluded if u > 0 and u²a² > 2k at one contracting moment: (a³u)' = ca³ > 0 gives u ≥ u1 (a1/a)³ for a < a1, so Ḣ < 0 from then on. That this always happens is the missing piece.

**Closure average.** <R> = 0 reads <u²> - 4<V> + <3p - ρ> = 0, V including every constant (check by the trace). It is one condition. It fixes the one combination V0 - cφ_initial that the shift symmetry leaves. Its existence for the linear model is argued by Kaloper-Padilla with O(1) estimates (eq. 17), not proved. Near a kinetic crunch u ∝ a⁻³ and a ∝ (t_c - t)^(1/3), so a³u² ∝ 1/(t_c - t): the average diverges logarithmically. So the condition needs a cutoff (Planck, imported), and the value may depend on it (STO H10, for m²φ²/2).

**Matching the present.** The closure leaves the slope c (and Ω_K, initial conditions on the attractor) to give both Ω_DE and w0 today. If c is the only free number, this is one relation between w0, Ω_DE and Ω_K: a real test. We cannot derive it without integrating the histories. Kaloper-Padilla show only that c ≲ M H0² gives acceleration before collapse. **Not proved** that the linear model fits the current expansion. A positive potential (for example exponential) never turns negative; its recollapse needs the curvature to win, and its existence is not treated here.

## F05 · Gate G5

**Allowed:** no opened data exclude it at more than about 2σ, and that only with w = -1 or (as quoted by STO) a thawing field.
**Risk: real but small.** Among predictions that need no particular dark-energy model, the sign of Ω_K is the only one we found that data could contradict (with one canonical field, w < -1 would too, and a chosen potential may give further tests). It is one-sided, has no minimum size, and assumes homogeneity. Recollapse and fading cannot be refuted by any data over a finite past, including data that keep finding w = -1.
**Deciding measurement:** Ω_K with w(z) left free (better, without a parametric w), BAO + CMB + SNe. For an illustrative open value of 1·10⁻³ (chosen by hand), 5σ would need σ(Ω_K) = 2·10⁻⁴ (arithmetic), about 6.5 times better than today's CPL error 1.3·10⁻³; a non-parametric error would likely be larger. A closed value would not confirm STO: closed space in GR predicts it too.
**What would make it risky:** a fixed potential solved with the closure, giving w0 from Ω_DE and Ω_K. That is the next step and is not done.

## Observations

- The k > 0 result is more general than STO H5/H6 (mixtures and fields), under P4.
- Weakest steps: homogeneity (open, F01) and the end condition, a premise about unknown Planckian physics that Kaloper and Padilla decline to assume. Second: "not refuted" rests on proxy parametrisations.
- decision-o5.md lists "a dark energy that stays constant (w = -1) for good" and "a universe that does not recollapse" as refuters. Neither can be observed.

**Later note, 24 December 2026.** The question about an uneven universe is taken up in [R324](../R324/NOTES.md). The sign survives for the average over all of space and time. The link to the curvature measured today is still missing.
