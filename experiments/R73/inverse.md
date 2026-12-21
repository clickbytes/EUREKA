# R73 · Lattice inverse and continuum-rate calibration (T01–T02)

Frozen plan `experiments/R73/PLAN.md` at `b91bacafa3ca96c5865e790cdf16c87249370f90`; execution checkout matches. Pinned native input: time-matters commit `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`, `proofs/D1-043.md`, D1-065 and D1-068. SEED input: `04680c8c23ed664c83dd51f4ec4219f6e90e0322`, `docs/dispersion-control.md`. Only R73 `inverse.md` and `inverse_check.py` changed; no commits.

## T01 · Exact inverse of the positive-branch lattice rates

For `|k|<π/2`, `0<θ<π/2`, the positive phase obeys
`cosω=cos k cosθ`, `0<ω<π/2`. Differentiating gives D1-043's actual measured rates

`v=∂ω/∂k=sin k cosθ/sinω`,
`D=∂ω/∂θ=cos k sinθ/sinω`.

`v` is a lattice group speed in sites per step; `D` is a dimensionless gap-phase rate. They are not yet SI velocity and clock rate. Source identity:
`D²=1−v²/cos²θ`.

For nonzero `v`, recover the gap and momentum from observed `(v,D)` by

`cosθ=|v|/sqrt(1−D²)`,
`θ=acos(|v|/sqrt(1−D²))`,
`k=atan(v sinθ/(D cosθ))`.

The exact nondegenerate image is
`0<D<1`, `v≠0`, `v²+D²<1`.
Necessity follows because `θ>0`, `cos k>0`, and `D²=1−v²/cos²θ`, which implies `v²+D²<1`; `k≠0` iff `v≠0`. Sufficiency follows because the conditions make `0<cosθ<1` and the inverse gives a finite real `k` in the central zone. Direct substitution recovers the original derivatives and dispersion. The one degenerate image point is `(v,D)=(0,1)`: it means `k=0` but leaves `θ` completely unidentified. All other data are outside the central-zone image; `D≤0`, `D≥1`, `v=0,D≠1`, or `v²+D²≥1` are rejected. The boundary `θ→0` and `|k|→π/2` is excluded by the strict domains.

D1-043 further identifies a gap-dependent limiting speed `|v|→cosθ` as `|k|→π/2`, never attained inside the central zone. Thus `cosθ` is an excitation-specific lattice speed in sites/step. It cannot be silently equated to a shared physical `c`: SI restoration needs a specified common lattice spacing and step duration, and distinct gaps retain distinct limits under that single conversion.

## T02 · Lattice versus continuum share calibration

On the D1-065/D1-068 affine line, with a first-order share `b∈[0,1]`, the native lattice rate is
`R=b+(1−b)D`.
The continuum rate associated with unit limiting speed would instead be `h=sqrt(1−v²)`. D1-043 gives the exact relation
`D=cos k sqrt(1−v²)=cos k h`.
For nonzero lattice momentum, `cos k<1`, so `D<h` whenever `v` is in the nonzero interior. If one substitutes `h` in the affine calibration, the inferred share is

`b_hat=(R−h)/(1−h)=b+(1−b)(D−h)/(1−h)`
`=b−(1−b)h(1−cos k)/(1−h)`.

Therefore `b_hat≤b`, strictly if `b<1` and `k≠0`. A true `b=0` can be inferred as negative under the wrong unit-speed continuum calibration. The inferred share is negative exactly when
`b<(h−D)/(1−D)`.
Using the lattice rate `D` directly instead gives `b=(R−D)/(1−D)` exactly for `D<1`. Or if `θ` is independently known, using the excitation's limiting speed `cosθ` gives `sqrt(1−v²/cos²θ)=D` and removes the bias. At rest `k=v=0`, `D=h=1`, `R=1` for every `b`; both inverse formulas divide by zero and share is unidentifiable. For `b=1`, `R=1` at all speeds and either non-rest formula returns `b_hat=1`; there is no bias, although no dilation information is present.

This is a units/calibration distinction, not a derivation that clocks use one law. D1-043 proves its identity from the walk dispersion under its lattice assumptions; D1-065 calls `R` a first-order phase rate and D1-068 derives the affine share relation within its coupling family. These are native mathematical statements, not measured physical clock laws. SEED's `β²+g²=1` is an explicit postulate on its homogeneous Hamiltonian and calibrated response; it does not identify this walk's raw `D` with the continuum `sqrt(1−v²)` absent a common limiting-speed calibration. Its source explicitly warns that speed limits and Newtonian behavior alone do not supply that norm.

## Numerical controls and run record

The independent check uses mpmath 1.3.0 at 50 decimal digits with `k=.5`, `θ=.7`, away from rest and boundaries. It verifies the inverse and native norm, compares true and continuum-inferred shares, checks exact lattice correction, confirms the rest degeneracy and rejects invalid examples.

Command: `.venv/bin/python experiments/R73/inverse_check.py`

Complete output:

```text
PASS exact lattice inverse and D1-043 norm
PASS continuum calibration bias and lattice correction
PASS rest degeneracy and invalid-data rejection
k,theta,v,D,h = 0.5 0.7 0.494674286322424321 0.762688091724391646 0.869078448962692989
b,R,bhat,bias = 0.2 0.810150473379513317 -0.450101416583338016 -0.650101416583338016
true b=0 inferred share = -0.81262677072917252
```

All inverse, norm and corrected-share residuals are below `1e-45`, stronger than the plan's `1e-8` normalized tolerance. Failed route retained: the initial negative-data fixture used `(v,D)=(.2,.9)`, which actually lies inside the valid region because `.2²+.9²<1`; the validator correctly accepted it. The negative control was replaced with `(.5,.9)`, which violates the necessary image condition. No empirical clock assignment is made.
