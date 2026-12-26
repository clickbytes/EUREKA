# Cross-study independent review · R551, R554 and R560

**Scope and pins.** Reviewed the connected transfer at EUREKA `cc4ced7d45f2ad618069f33087bc6617c34747a1`, including the R551, R554 and R560 notes, plans, run records and exact controls. The read-only STO input is gitlink commit `27f8d868ed16cc121bd908dd641cb5859611d6a4`; the requested `docs/theory.md` passages are lines 68, 152, 154 and 159. This is a conditional mathematical review of their transfer, not an assessment of STO's physical truth. No simulations or network research were used.

## Origin and what the witnesses establish

For the assumed matter-era equation

\[\ddot\phi+\frac{2}{t}\dot\phi+\omega^2\phi=0,\qquad t>0,\]

the two independent solutions are proportional to \(\sin(\omega t)/(\omega t)\) and \(\cos(\omega t)/t\). R551 uses a two-component basis equivalent to these solutions and expressly retains the cosine-over-time branch. Its bounded cosine origin allows two independent phase coordinates for each frequency. That is the freedom R551 uses to construct a rank-two positive square matrix, then exclude a rank-one single-field fit from four readings. It is not a harmless phase convention: the cosine solution diverges as \(t\to0^+\).

R554 imposes boundedness at that common origin. This removes the cosine coefficient and leaves the regular sinc solution, up to amplitude. That fixes the **allowed solution branch**, not the field amplitude, frequency, epoch origin, clock calibration or response law. R554's entirely regular two-mass witness does establish positive moment variance at four point epochs and therefore rejects the stipulated positive single-frequency square there. R560 carries a distinct regular witness into specified finite exposures and signed contrasts; its conditional certificate covers the stated exposure kernels, uncertainty budgets and both its stated response conventions. Thus the regular witness repairs R551's specific singular-branch dependence, but does not make R551's original two-independent-phase witness regular or transfer R551's arbitrary-gate theorem unchanged. Nor does regularity itself imply multiple fields or a detectable clock signal.

The degree of freedom rejected is precise: R551 rejects a **rank-one coefficient matrix** \(M=ll^T\), equivalently one real field amplitude vector squared, against its allowed positive rank-two sum. It does not reject the regular single solution family. R554/R560 instead reject one active phase value (one regular mass/frequency square) against a positive sum with two distinguishable phase values. In R554, equal-frequency or phase-alias terms combine into one amplitude and are not separated. In R560 the sign test is joint: the two contrasts cannot each be used alone as a universal rejection criterion. These are conditional model-class exclusions, not evidence that nature selected the two-mode record.

## Transfer caveats

- **Mass conversion:** \(\omega=m/\hbar\), and hence \(T=\hbar/m\) at the nominal dimensionless phase, is an additional free-mode premise. It is not derived by the clock contrasts or by STO's differential relation. The illustrative mass values and the large epoch spans are dimensionally consistent conditional conversions; they do not establish that the putative field is a free mode with those masses.
- **Lab time and origin:** the derivations use a shared proper-time coordinate on the prescribed matter background, with an extrapolated common origin at \(t=0\). R554 explicitly shows that shifting the temporal origin changes phase and envelope and can reverse its apparent sign test. A local lab record, decades-long baseline, finite matter-era onset, matching data at onset, or independently uncertain gate placement is not automatically equivalent to these cosmological epochs. The multi-million-year spans in R551/R560 are design scales, not a practical local-clock proposal. Those limits are stated adequately where the numerical conversion is made and should remain attached to any summary.
- **Law and system boundary:** STO S2 at line 68 is a differential mass-ratio relation; lines 152 and 154 give the context/assumptions for the field analysis; line 159 gives the quadratic-coupling N12 proposal. None by itself supplies the exact local clock transfer \(Y=Y_0+kS\) or \(Y=Y_0+k\ln(1+S)\), a common calibrated response, an incoherent positive sum over fields, or the prescribed background and initial condition. R554 and R560 identify these as additional hypotheses. Their exclusions remain conditional on no cross terms, fixed response sensitivity and calibration over the compared epochs, and no extra drift/profile. They do not infer a local sensor law from the cosmological field equation.
- **Signed gain:** R554 correctly requires a known positive calibrated response for its positive-moment cone test and calls out sign reversal/unknown gain. R560's contrasts annihilate a common additive zero; its use of \(Y/k\) requires a known, nonzero signed gain shared across epochs and hypotheses. Dividing by a negative known gain reverses the raw signs and must be applied consistently before the square-model test; an unknown, zero, changing or model-dependent gain invalidates that transfer. The signed-gain caveat is adequate when retained with the theorem. Zero cancellation is not gain or timing calibration independence.
- **Exposure scope:** R554's moment criterion is point-sample exact and cannot by itself be carried to finite gates. R560 supplies a separate finite-width argument for its specified density and widths, and for its stated arithmetic/log averaging cases. R551's arbitrary nonnegative gate profiles and frequency box are a different certificate tied to the singular branch. Do not mix these scopes or claim general finite-exposure robustness.

## Exact controls and run record

Environment: local `.venv` Python 3.12.16; R554 and R560 use SymPy 1.14.0, while R551's checker uses rational arithmetic. Commands and full outputs:

```text
$ .venv/bin/python -B experiments/R551/check.py
PASS AV1-AV2 all four rational row ceilings, both frequency roles
PASS AV3 contrast rows and amplitude control 9808/5277
PASS AV4 strict determinant lower margin 1383/10000
PASS AV5 one-field and offset controls
AV5 m [eV], center span [yr] lower/upper, full support width [yr] upper 7.4e-30 15495929 15495979 35420
AV5 m [eV], center span [yr] lower/upper, full support width [yr] upper 5.08e-29 2257281 2257289 5160
exit 0

$ .venv/bin/python -B experiments/R554/check.py
PASS AY1 dynamics and finite origin
PASS AY2 four raw square responses and three offset-free moments
PASS AY3 positive mixture, nodes, endpoints and reconstruction
PASS AY4 regular expanding pair, coefficient ratio and determinant 1/1024
PASS AY5 positive phase alias, identical mass and wrong time origin
exit 0

$ .venv/bin/python -B experiments/R560/check.py
PASS BE1 algebraic pair, original-reading signs and absolute budgets [33/512, 15/256, 27/512, 735/16384]
PASS BE2 shaped average and square-root range at fixed nonzero duration
PASS BE3 strict signs across all phase lobes with the two error boxes
PASS BE4 log exposure and bound-free envelope V<8A, final discrepancy <A/10000
PASS BE5 complete-period mass, disjoint supports, illustrative mass ratio
exit 0
```

The current exact controls all pass. Earlier failed controls/corrections are retained in the respective `RUN-001.md` records, including R551's prior incorrect 9809 numerator and the R554/R560 historical run details; this review leaves those logs untouched. Symbolic controls verify selected identities and rational bounds, not arbitrary prose, experimental feasibility or the physical premises.

## Mandatory issues and disposition

No mandatory algebraic correction found in this bounded cross-study review. Mandatory scope condition for any carried-forward claim: state that R551's rank-two witness uses the singular cosine-over-time branch, and that regularity removes that particular witness; cite R554/R560 only for their separate regular, conditional tests and their own point/exposure domains. Keep the mass map, cosmological-to-lab timing, exact clock law, calibration and signed-gain premises explicit. With those limits attached, the transfer is internally coherent as a sequence of conditional model-class tests. Scientific acceptance and empirical applicability remain unresolved.
