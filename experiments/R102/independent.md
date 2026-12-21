# R102 independent review

Review target: frozen plan `51750eaeec310f2e2f13b294fc0737ac05930f63`;
baseline branch `research/R102-finite-scans`. Parent equation: P050@1/F05
(finite probe null), with P050@1/F02 (continuous scan inverse) and F03
(second difference error) as development controls. The input pins are those
in `docs/pins.json` at the frozen plan. No upstream source was edited.

## Strongest result: fixed-moment band instability

Let `d>0` and put four atoms at `(-3d/2,-d/2,d/2,3d/2)`. Define

`nu+ = (1/4) delta[-3d/2] + (3/4) delta[d/2]`,
`nu- = (3/4) delta[-d/2] + (1/4) delta[3d/2]`.

Both are probability measures on `[-1,1]` for `d<=2/3`. Their zeroth,
first, and second moments agree: the signed difference has weights
`(1,-3,3,-1)/4`, which annihilate every polynomial of degree at most two.
To keep the actual second moment fixed as `d` varies, mix each local law
with weight `lambda=(2/3)/(1-3d^2/4)` and the same endpoint law
`(delta[-1]+delta[1])/2` with weight `1-lambda`. For sufficiently small
`d`, `0<lambda<1`; both resulting measures then have exactly `m0=1`,
`m1=0`, `m2=1/3`. Their `[0,1]` masses differ by `lambda/2`, tending to
`1/3`, not zero.

For `k_beta(mu)=(mu-beta)|mu-beta|`, if `beta` lies outside the four-atom
interval, `k_beta` is one fixed-sign quadratic there, so the scan difference
is exactly zero. Inside the interval, rescaling `mu=d x`, `beta=d t`
shows `integral k_beta d(nu+-nu-) = d^2 G(t)`, where `G` is a fixed bounded
piecewise-quadratic function. Hence the supremum over all beta in `(-1,1)`
is at most `C d^2`, while the band contrast stays bounded away from zero.
The common endpoint mixture contributes no scan difference.
This is a sharp
obstruction to uniform recovery of a discontinuous band indicator from
uniformly small scan discrepancy, even with exact fixed first two moments
and nonnegative normalized measures. It is not a failure of exact
continuous-scan injectivity: for every fixed `d>0`, a scan resolving the
interval still distinguishes the measures.

The standalone script confirms exact moments and band contrast, and samples
the scaled scan supremum. The expected quadratic scaling is an illustration;
the compact-support rescaling argument above supplies the bound. Run:

```sh
python experiments/R102/independent_check.py
```

Observed for `d=.01,.005,.0025,.00125`: scan suprema
`5.000375e-5,1.250094e-5,3.125234e-6,7.813086e-7`; their ratio to
`d^2` tends to `1/2`, while band contrast tends to `1/3`.
Script exit 0.

## Consequences for T01–T05

- **T01:** construction above settles the requested instability, with a
  stronger supremum-over-continuous-beta estimate than merely finite samples.
  The band endpoint convention is explicit; moving the threshold inside the
  shrinking cluster gives the same nonzero contrast.
- **T02:** for any test acceptance `g`, if `q` is a quadratic spline in the
  linear span of `1,mu,mu^2` and sampled kernels, then
  `|int g d(nu-rho)| <= 2||g-q||_infinity + sum_j |a_j| |K_nu(beta_j)-K_rho(beta_j)|`,
  where `q=a0+a1 mu+a2 mu^2+sum a_j k_beta_j`; the polynomial terms cancel
  under fixed moments. This gives a valid approximation-plus-noise bound.
  A rate requires an explicit knot placement and coefficient norm control;
  plan wording alone does not establish one. Endpoint atoms do not invalidate
  this sup-norm inequality.
- **T03:** for `g` in `C^3[-1,1]`, Taylor's integral formula writes
  `g(mu)=q_2(mu)+(1/2) int_{-1}^1 (mu-t)_+^2 g'''(t)dt`, with quadratic
  `q_2`. If `sigma=nu-rho` has zero moments through degree two, the
  complementary negative-part square differs by a quadratic, so
  `int (mu-t)_+^2 d sigma=K_sigma(t)/2`. Therefore
  `int g d sigma=(1/4)int_{-1}^1 K_sigma(t)g'''(t)dt`, including endpoint
  atoms without boundary terms. If `|K_sigma(t_j)|<=eta` on a partition of
  mesh `h`, `|K_sigma|<=M` throughout, and `g'''` is Lipschitz with constant
  `L`, midpoint quadrature gives
  `|int g d sigma| <= eta ||g'''||_1/4 + (M L/8) sum_j h_j^2`.
  Finite pointwise scan data alone do not supply the between-probe bound `M`.
- **T04:** exact representability is precisely membership in the span of
  the known moment polynomials and the finite probe kernels (for a fixed
  finite measure class, equality may instead be only modulo its annihilator).
  On every open interval between probe speeds, every such function is a
  quadratic polynomial. Therefore a continuous acceptance with nonzero
  third derivative on such an interval is not exactly representable. The
  constant, linear, and quadratic controls are represented by moments;
  a hinge-like acceptance at a sampled speed is a kernel combination. The
  script checks the local quadratic premise; this characterization is
  algebraic and does not depend on sampling density.
- **T05:** adaptive placement can target a known band edge or a suspected
  atom, but cannot uniformly stabilize all discontinuous band targets over
  unrestricted measures with a finite number of probes. Any finite probe
  set leaves an open interval; the T01 construction can be placed there.
  Uniform convergence for continuous test functions remains possible under
  dense probes plus a stated noise/regularization schedule. No universal
  finite-probe guarantee for arbitrary measures follows.

## Limits and corrections to the protocol

The proof uses the ideal P050 absorber kernel, one angular coordinate,
normalized nonnegative measures, and exact fixed moments. It says nothing
about empirical detector calibration, transverse anisotropy, finite-band
energy response, or measure regularity. P050/F05 already gives exact
finite-probe collisions; the new part is the quantitative shrinking-cluster
construction and its fixed nonzero band contrast. T02 and T03 need a frozen
acceptance class and a boundary/noise norm to yield numerical rates. T05's
adaptive comparison should distinguish worst-case guarantees from a
prior-informed heuristic. No scientific acceptance or novelty claim is made.
