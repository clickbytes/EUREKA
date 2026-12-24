# R297 internal review

Reviewer: separate worker. Not peer review. Targets (a) to (d) were worked out from the plan before the notes were read. `check.py` was run (`PASS R297`). The OPAL abstract page was opened. No git command was run, so the ledger was read from the working tree, not from commit 25bff31.

## Own derivation, compared

- (a) With a tempered, Lorentz-invariant response: causal in every frame if and only if `F(z)` is analytic off `[0, ∞)` with polynomial bounds. Agrees with F01.
- (b) `K = m² − z − g²/(b−a) · ln((b−z)/(a−z))`. Signs confirmed. `Im K` vanishes only on the real axis. Positivity if and only if `K(0) > 0` (with `a > 0`). `F` then has a pole in `(0, a)`, a cut on `[a, b]` and a second pole above `b`, all with positive weight. Agrees with F02.
- (c) Symmetric second variation plus past dependence, null points included, leaves support only at `x = y`. This gives a differential operator of locally finite order (finite order if linear and translation invariant), for distribution kernels. Nonlinear: finite order is local and may depend on the field. Agrees with F03, with one missing caveat (G2).
- (d) `sqrt(k² + κ²)` breaks the sharp cone. A polynomial generator follows from support at a point. Agrees. But see E1.

## Findings

### ERROR

**E1. FR22 (F04): the swap restates locality.** Take FR22's other premises: EVF, NDF, REL-ω, CLN, with homogeneity. NDF makes `G(k)` self-adjoint for `M`, and REL-ω then gives `G² = (k² + κ²)·1`.
- FPS ⇒ LOC: route A.
- LOC ⇒ FPS: a polynomial `G` with that square has degree at most one (`G†G` grows as `k²`). Then `U_t = cos ωt − i (sin ωt/ω) G` is entire in `k` of exponential type `ct`, so its support is in the ball of radius `ct`.

So FPS and LOC are **equivalent** under the other premises. F03 says exactly this about CAE under ACT ("does not shorten a list"). F04 must say the same here. In general FPS is stronger than locality (Schrödinger is local and has no cone), but not inside this list.

Exact fix, FR22 row, "what F01–F03 change": "the square-root model breaks LOC and FPS together. In the EVF routes, FPS with homogeneity gives LOC (route A), and LOC with EVF, NDF and REL-ω gives FPS. So FPS is another statement of LOC there. NEEDED stands." Price column: "none; optional rewording LOC → FPS + HOM, one more key". Do not write "REDUNDANT" as a verdict, and do not record one in `premises.json`.

Also state: in the route "ROT, EVF not assumed" LOC cannot be replaced, so after a swap the entry "EVF, given ROT: REDUNDANT" would no longer be covered.

**E2. OPAL (F05).** Two values of `Δα` at spacelike `t` cannot show nonlocality. A local `K` with higher derivatives, for example `z(1 + c z)`, also makes `α` run and can fit this difference. The data do not probe the cut (`z > 0`). The nonlocality and the continuum come from QED with its other fields, not from this measurement. The quoted number and the 5σ statement match the abstract.

Exact fix, replace the last three sentences of the OPAL paragraph with: "So the response of the field alone is not that of the free Maxwell equation with constant `α`. A local equation with higher derivatives could also give a difference between two points, so the measurement does not by itself show nonlocality. In QED the charged fields, once solved for, give a continuum and hence a nonlocal field-alone response; that is theory, and the measured running agrees with its evaluations. The experiment does not separate local from nonlocal."

**E3. Key clash.** `CAU` already exists in `premises.json`: "The material responds only after the field acts", imported. F01 uses `CAU` for a different, new premise. Rename it (for example `NBC`, "no effect precedes its cause in any frame") in F01, F03, F05.

### GAP

**G1. "Listed fields only" is not the ledger's ACT.** The ledger text of ACT is "The laws follow from an action, with energy and momentum as its conserved charges". It does not forbid solved-for fields. F02 shows that this extra clause carries the proof. F04 prices FR17 and FR48 at "+CAE" only. Fix: add a new key or clause ("the action contains the listed fields only") and price it in every route B row, unless a row names an existing premise that says it (FR06: VEC). FR12's list has no ACT: its action premise is WHL, with CLS. Say so in the FR12 row.

**G2. Route B assumptions.** The "∎" does not state: (i) `δE(x)/δφ(y)` must be a distribution, so that it has a support; (ii) for nonlinear equations support at `y = x` gives dependence on the germ at `x`, and finite order needs a Peetre–Slovák theorem, only locally, and possibly field dependent (from memory); (iii) for FR09 the cone depends on the field, so each field configuration must have no closed causal curve. F03 states (ii) for route A only. Fix: add these three lines to route B. In F04 mark the nonlinear rows (FR09, FR17, FR24, FR58) "locality of finite order only with that theorem".

**G3. FR06 sentence in F04 is not derived anywhere.** "Scale freedom gives `K = C(−z)^p`; a sharp light wave gives `p = 1`" appears in no target and no check, and "a sharp light wave" is an uncounted premise. Fix: derive it in F03 and list the premise, or delete the sentence.

**G4. A third route is missing from the answer.** F03's last paragraph proves locality from finite data for one `k`, with REL and causal response, without FPS or ACT (scalar invariant response; the equation is `Q(□)φ = P(□)J`). I find the step sound. F05 says locality follows under (A) or (B) and omits it. Add it as (C) and as a matrix column, or say why it is not counted.

**G5. FR09 and FR58.** Their lists keep ORD (at most second derivatives). If ORD means derivatives at the point, it already contains LOC, and a swap of LOC changes nothing. Add one sentence.

### WORDING

**W1. F01, Gaussian factors.** `e^{±z/M²}` grows like a Gaussian already on real momenta (spacelike for one sign, timelike for the other). So `G` is not tempered and TMP fails first; Paley–Wiener–Schwartz then does not decide causality. Replace "So Gaussian infinite-derivative form factors break CAU" with "So such a response cannot be both tempered and causal in this sense."

**W2. F02.** "Only infinitely many (a continuum) give a truly nonlocal equation" → "Only infinitely many give a nonlocal equation (a continuum, or an infinite discrete tower)."

**W3. F02, "What is lost".** `Kφ = J` with zero free part has only the two pole modes as source-free data. The whole-past statement applies to `φ` when the tower is free to be excited. Say: "Without the condition on the tower, `φ` obeys `Kφ = J + noise`, and the noise is set by independent data of the `χ_μ`."

**W4. F04.** Say that the ledger was read at the current file and not at 25bff31, as the plan asked, or read it there.

**W5. check.py.** The lattice "route B" test is true by construction (it sets the entries to zero and then tests that they are zero). Call it an illustration.

### OK

- F01 theorem and premises; tachyon excluded by TMP and not by the cone.
- F02 model, self-energy, absence of complex and negative zeros, energy condition, one-hidden-field equation, `(−z)^α` representation.
- F03 route A for linear translation-invariant systems; the finite-range witness; both NEEDED entries.
- F03 route B logic, including null separation; the tower escapes because its retarded kernel is not the variation of an action of `φ`.
- F03 entire-kernel ghost example, and "at most one pole" for positive norm with `K` entire. A possible strengthening, not required: a real action kernel `K`, continuous with isolated zeros, already makes `σ` discrete.
- F04: no premise count falls. FR64 does not list LOC. The eight verdicts quoted match `premises.json`.

## Verdict per target

| target | verdict |
|---|---|
| F01 | PROVEN stands (standard theorems from memory); fix E3, W1 |
| F02 | COUNTEREXAMPLE stands; fix W2, W3 |
| F03 | CONDITIONAL stands; fix G2, G4 |
| F04 | CONDITIONAL stands after E1, G1, G3, G5; the FR22 change is not justified as a change of verdict or price |
| F05 | CONDITIONAL stands after E2 and G4; "No" to the question is correct |

**Weakest step:** the FR22 row of F04. It is presented as the one gain of the run, and it is a rewording of locality within FR22's own premises.
