# R556 independent review · Session 75

Reviewed the complete R556 plan, execution note, derivation and check at EUREKA `9f96b19c185d50b934c92be33b635557a4d76a30`, against frozen plan `d8c99aa`. Scope includes the exact point minimax threshold, feasible means and signs, exposure/Jensen bounds, error units, combined box, radial ceiling, node and large-amplitude cases, and the conditional STO N12 transfer. This review changes no scientific source files.

## Replay

Exact command:

```sh
.venv/bin/python -B experiments/R556/check.py
```

Environment recorded by R556: Python 3.12.16, SymPy 1.14.0. Exit code 0; full output:

```text
PASS BA1-BA2 zero cancellation, shared signs and exact center gap
PASS BA3 continuous profile, no competing amplitude cap, strict slack including mean >1/1000
PASS BA4 exact closest regular record, optimal phase coordinate 27/32 - sqrt(185)/32 distance -13/128 + sqrt(185)/128
PASS BA5 signed gain envelope and finite gate allowance
```

No failure occurred in this replay. Earlier failed/abandoned controls remain recorded in `RUN-001.md`; in particular, checking the residual signs only through `q=1/2` and using a supporting line without a mean bound were insufficient and were replaced. The supplementary quoting and structural-comparison failures are also retained there.

## Independent calculations

**Point threshold and signs.** With `a=A/8`, the four readings map to `m=(a,a/2,5a/16)` and `D(1,1,1,1)^T=0`. For `s=(1,-1,1,-1)`, `Ds=(2,3,4)`. The closest-box corner `Y-es` therefore has moments `(a-2e,a/2-3e,5a/16-4e)` and determinant

```text
a²/16 - 13ae/8 - e².
```

Its unique positive zero is `e*=a(√185−13)/16=A(√185−13)/128` (about `0.004695 A`). At that point `q*=m1/m0=(27−√185)/32`, strictly between `2/5` and `1/2`; it is physically realized by `p*=arcsin√q*` in the admitted `0<p≤π/2` domain. For every candidate within `e≤e*`, the necessary mean is `q'=m1'/m0'`: its numerator is positive since `a/2−3e*>0`, and
`q'≤(a/2+3e)/(a−2e) < (1/2+3/25)/(1−2/25) < 7/10`, using `e*/a=(√185−13)/16<1/25`. Thus the full feasible interval is contained in `(0,7/10)`, not merely `(0,1/2)`.

On `[0,7/10]` the four coefficients of `L_q` have signs `(+,-,+,-)`: the first is decreasing and has endpoint value `21/400>0`; the second is increasing and has endpoint value `−7/50<0`; the third is positive and the fourth is `−1/4`. The minimizing corner is consequently `Y-es` for every feasible `q`. At `e*`, its residual is `(a−2e*)(q−q*)²`; for `e<e*` the determinant is positive because `a²/16−13ae/8−e²` strictly decreases for `e≥0` and vanishes only at `e*`. Since `m0=a−2e>0`, the minimum residual over all real `q` is that determinant divided by `m0`, hence strictly positive. This establishes the exact distance, including attainability. With equal closed per-reading error budgets on each explanation the compatible sets first touch at `2ε=e*`; strict separation is exactly `2ε<e*` when the alternative band contains `p*`. A band omitting `p*` can only improve this threshold.

**Exposure/Jensen gate.** The point-to-gate bound is dimensionless and uses `h=10⁻³`, `p≤π/2<P=11/7`. The envelope change is bounded by
`(10/9)((1−h)⁻²−1)+(P/3+2P/27)h < 0.003`; the two phase terms are `p₁=π/6`, `p₂=π/3` with weights `1,1/9`. For a candidate common relative gate law, the moment representation is a positive measure with weight `r⁻²`; hence
`L_{1/2}=d₀[Var(z)+(E z−1/2)²]`. The argument correctly retains the mean term: `|E z−sin²p|≤ph` and `Var(z)≤(ph)²`. Combined with the independent middle-coordinate constraint it gives the displayed necessary inequality. At `δ=0.00405`, its left-minus-right margin exceeds `0.001`; the executed rational check gives a still larger final margin after subtracting `4δ²/(1/8−2δ)`. Thus this is a strict exclusion, not an equality claim.

For averaged log gates, the arithmetic-minus-geometric bound is valid: for `l≤V≤u`, `(V−l)(u−V)≥0` gives `E V≤l+u−lu/E V`, while Jensen gives `E V≥GM(V)`. Subtracting the geometric mean and minimizing `x+lu/x` yields `E V−GM(V)≤(√u−√l)²`. Applied to `V_j=B[1+F(sin(jpr)/(jr))²]`, the derivative estimate bounds its square-root range by `√(BF) jp²h`, so `J_j≤BFj²p⁴h²`. The radial lower bound `sin(pr)≥pr/2` is valid because `p r≤(11/7)(1+h)<√3`; it yields `d₀≥BFp⁴(1−h)²/16` and `J_j≤j²ηd₀`, `η=16h²/(1-h)²<1.7×10⁻⁵`. This controls arbitrarily large finite `F`; no amplitude ceiling is smuggled in. The node branch `p=0` or `F=0` has `d₀=0` and cannot meet the positive observed interval, while `p=π/2` is covered by the radial ceiling. The point witness has `p*>0` and positive finite amplitude.

Error quantities are consistently dimensionless after dividing the calibrated response by its fixed nonzero sensitivity `k`. For the log conversion, each side has reading error `|k|A/2400`; exponentiation and division by the true baseline bound the two-side discrepancy by `1.01 A/1200 < A/1000`. The point-to-gate allowance `0.003A`, log-conversion allowance `0.001A`, and Jensen allowance `0.00005A` combine to `δA=0.00405A`. The moment box is not incorrectly assigned independent errors per transformed coordinate: the shared four-reading box gives `|ΔL_{1/2}|≤(3/2)e`, and `|Δ(d₁−d₀/2)|≤2e`. The constant zero cancels exactly.

## Corrections and scope

**Mandatory corrections:** none found in the stated conditional model or checked arithmetic.

**Optional clarifications:**

1. State the exposure-width restriction wherever the exclusion is summarized: the proof uses the fixed `h=1/1000` and the small-`h` inequalities above. It does not establish a result for arbitrary or “large” exposure width `h`; the radial ceiling also depends on `(11/7)(1+h)<√3`.
2. Keep the two amplitude statements distinct: the Jensen comparison has no upper bound on the candidate amplitude `F`, while the explicit fractional/log conversion bound separately assumes `0<A≤1/2000`. “Arbitrarily large amplitude” applies to the former gate exclusion, not to the latter finite-log conversion premise.
3. Keep the N12 conclusion conditional. R556 distinguishes a fractional scale shift `S` mapped to `k ln(1+S)` from a log-quadratic response; the bound transfers only with the named fixed sensitivity, calibrated baseline, positive/incoherent signal, common stated gate convention, and declared errors. It does not determine which finite convention STO N12 intends, infer a physical N12 parameter, or establish observational sensitivity. The STO input is the pinned 27f8d868ed16cc121bd908dd641cb5859611d6a4 document, not evidence that these extra premises hold.

**Disposition:** the exact point threshold, all feasible-mean sign range, combined error box, finite-width gate argument and large-candidate-amplitude control are independently consistent. No mathematical blocker found. Claims should retain the explicitly narrow frequency, exposure, calibration and response scope above; symbolic controls do not establish physical truth or empirical feasibility.
