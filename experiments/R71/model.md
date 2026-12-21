# R71 · D1-065 Dirac carrier versus SEED dispersion (T01–T02)

Frozen plan `experiments/R71/PLAN.md` at `3fe9aff28d65136e2e5b7aa61876518a01b40caa`. Execution checkout matches. Pinned sources verified locally: time-matters `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` (`proofs/D1-065.md`, `D1-068.md`) and SEED `04680c8c23ed664c83dd51f4ec4219f6e90e0322` (`docs/dispersion-control.md`). This branch changes only `model.md` and `model_check.py`; no commit.

## T01 · Exact fixed-baseline homogeneity condition

### Transform the source Hamiltonians

D1-065's Dirac control has

`H=b x + sqrt((pc)^2 + m²)`, `m=U0+(1−b)x`, `U=U0+x`.

Here `x` is an internal energy increment, `U0>0` is the carrier's baseline rest energy, and `p` is momentum. Its rest value is `H(0,x)=bx+U0+(1−b)x=U`, so `U` is the full rest energy. The model requires `0≤b≤1`, `U>0`, and `m>0`; `p≥0` is used in this branch. Dimensions: `x,U0,m,H,pc` are joules, `p` is kg·m/s, and `c` is m/s. The parameter `b` is the share of the internal increment that advances directly with the step; `1−b` changes the Dirac gap/inertial energy.

Compare with SEED's homogeneous form `H=U f(z)`, `z=pc/U`. Set `q=U0/U` and `z=pc/U`. Then the source Hamiltonian becomes

`H/U = b(1−q) + sqrt(z² + [1−b(1−q)]²)`.

Scaling **all** energy inputs by a common positive `λ`, including `U0`, `x`, and `pc`, keeps `q,z` fixed and gives `H→λH` for every `b`. This is joint dimensional homogeneity in all inputs. It does not establish a single function `f(z)` when the physical baseline `U0` is held fixed and `U,p` vary.

At fixed `U0>0`, `q=U0/U` varies independently of `z` as `U` is changed. For any `z>0`,
`∂(H/U)/∂q = b(−1 + a/sqrt(z²+a²))`, where `a=1−b+bq`.
Because `a>0` and `z>0`, the parenthesis is strictly negative. Thus this ratio depends on `q` whenever `b>0`; exact `H=U f(pc/U)` homogeneity at fixed `U0` holds **iff `b=0`**. For `b=0`, `m=U` and `H/U=sqrt(1+z²)` exactly. The zero-momentum line `z=0` is not a counterexample to this condition because every model has `H/U=1` there. The `b=1` step-only case is nonhomogeneous at fixed baseline: `H=x+sqrt((pc)²+U0²)`.

This explicitly separates (i) scaling every energy, under which all members are homogeneous as a multi-input expression, and (ii) keeping `U0` fixed while comparing `H/U` at fixed `pc/U`, the one-variable SEED homogeneity requirement. Neither statement by itself says which scaling operation is realized by nature.

### Source status

D1-065's reciprocity and Dirac formulas are exact within its stated translation/internal-generator and branch assumptions; the source itself says whether all internal energy has inertia is not decided by D1-065. SEED explicitly **postulates** `β²+g²=1` to derive the relativistic dispersion; it calls that norm the crucial physical input and calls its alternatives exploratory logical controls, not empirical models. Its `1+ln cosh z` example cannot be promoted into an observed competitor. R71 compares mathematical formula families, not physical evidence.

## T02 · Calibrated norm, transformed response and share inversion

From D1-065 at fixed `p`, define `E=sqrt((pc)²+m²)`. Direct derivatives give the actual dimensionless velocity and internal phase rate

`β=v/c=(1/c)∂H/∂p=pc/E`,
`g0=∂E/∂m=m/E=sqrt(1−β²)`,
`R=∂H/∂x=b+(1−b)g0`.

The **SEED-calibrated** norm uses the gap response, not the full measured rate:
`β²+[(R−b)/(1−b)]²=β²+g0²=1` for `b<1`.
This is the actual Dirac identity. The R69/T03 development proposal instead puts the full observed rate in the norm, `β²+R²=1`. For the D1-065 family its residual is exactly

`β²+R²−1=R²−g0²=(R−g0)(R+g0)=b(1−g0)[b+(2−b)g0]`.

For `0<b≤1` and `p>0`, `0<g0<1`, so this residual is strictly positive. The transformed-rate norm agrees with the calibrated SEED norm only at `b=0` (or at rest, `β=0,g0=R=1`). It is not a restatement of the source postulate. In particular at `b=1`, `R=1` for all `p` and the proposed norm residual equals `β²`; the calibration quotient `(R−b)/(1−b)` is undefined and this case must be handled directly.

For `p>0`, hence `β>0` and `g0<1`, a measured pair `(β,R)` in this model identifies the share:
`b=(R−g0)/(1−g0)`, `g0=√(1−β²)`.
This includes `b=1` algebraically, though the calibrated quotient above remains singular there. The inferred `b` must lie in `[0,1]`, and the observation must satisfy the exact residual identity; otherwise this model family is refuted for that measurement. At `p=0`, `β=0`, `R=1` for every `b`, so share inference is singular and impossible. As `p→0`, `1−g0≈β²/2`; inversion becomes ill-conditioned even before the exact rest point. No fitted or measured data are supplied here.

### Numerical controls, units and failed route

Controls use SI `c=299792458 m/s`, `U0=5 J`, `x=2 J`, and `p=4×10⁻⁹ kg·m/s`, so `pc=1.199169832 J`; mpmath 1.3.0 at 50 decimal digits. The script checks the SEED norm, calibrated response norm, exact uncalibrated residual, recovery of `b`, the rest degeneracy, the `b=1` case, scaling all energies, and fixed-`U0` nonhomogeneity. A zero-share control confirms fixed-`U0` homogeneity.

Command: `.venv/bin/python experiments/R71/model_check.py`

Actual output:

```text
PASS SEED norm, calibrated response norm and residual identity
PASS share inversion and b=1 / beta=0 degeneracies
PASS all-energy scaling and fixed-U0 homogeneity distinction
SI inputs U0,x,p,pc = 5.0 2.0 0.000000004 1.199169832
b,beta,g0,R,residual = 0.4 0.189895190140514601 0.981804367866377852 0.989082620719826711 0.0143446138485027728
recovered b = 0.4
fixed-U0 normalized mismatch b=.4 = 0.00384095906475087661
b=1: beta,R,norm residual = 0.233220287869255185 1.0 0.0543917026738182573
```

All symbolic residual assertions use `1e-45`, stronger than the plan's normalized `1e-8` tolerance. Failed route preserved: the first proposed expansion of `β²+R²−1` omitted terms and gave `2b(1−b)g0+b²(1−g0²)`, which does not equal direct substitution. Factoring `R²−g0²=(R−g0)(R+g0)` corrected it to `b(1−g0)[b+(2−b)g0]`; the executable check now verifies the corrected identity. No empirical universality or novelty claim follows.
