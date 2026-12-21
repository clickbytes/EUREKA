# R107 proof notes · P060

Let `sigma=P-Q`, `a=int x d sigma`, `b=int x^2 d sigma`, and
`K(t)=int (x-t)|x-t| d sigma`, with equal total mass. On `t>=1`,
`K(t)=-b+2ta`; on `t<=-1`, `K(t)=b-2ta`. Thus endpoint limits are
`K(1)=-b+2a`, `K(-1)=b+2a`, and outside slopes are `2a,-2a` respectively.
These are exact polynomial continuations, including endpoint atoms.

## T01–T02 · Moment mismatch and W1 upper bound

Assume `|a|<=eta1`, `|b|<=eta2`, and `|K(t)|<=delta` on `[-1,1]`.
For `0<h<=1`, the triangular stencil reads K on `[-1-h,1+h]`. On its
exterior pieces the exact formula gives
`|K(t)|<=eta2+2eta1(1+h)<=eta2+4eta1`. Therefore use the h-independent
`D0=delta+eta2+4eta1` as a safe global bound for the stencil.
Independently, `K''=-4F_sigma` on the interior, and zero outside under the
polynomial continuation; `TV(K'')=4 TV(sigma)<=8`. The same triangular
smoothing estimate as R106 yields
`W1<=4D0/h^2+2h`. Choose `h=D0^(1/3)` when `D0<=1`, giving
`W1<=6D0^(1/3)`. If D0=0 then K=0 on the stencil and K'''=-4sigma gives
sigma=0; if D0>1 use the trivial W1<=2.

## T03 · Finite grid

Let `H` be the largest finite-grid gap. On any interval between grid nodes, `|K''|<=4` a.e. because
`|F_P-F_Q|<=1`. Linear interpolation from exact node values has error at
most `h^2/2` for gap width h. With pair-scan node error epsilon, add epsilon.
If the nearest endpoint node is at `b<1` (and symmetrically `-b`), then
`|K'|<=4` on `[-1,1]`, so endpoint gaps add at most `4(1-b)` to the scan
supremum estimate. Beyond ±1 use the exact moment polynomials from T01.
Thus in the T02 formula a conservative substitution is
`D0=epsilon+H^2/2+4g+eta2+4eta1`, where `g=1-b`; including the
moment terms even when the endpoint gap is small is conservative.

## T04 · Endpoint moments from interior probes

For any `b0 in (0,1)`, `|K'|<=4` gives
`|K(±1)-K(±b0)|<=4(1-b0)`. From endpoint values,
`a=(K(1)+K(-1))/4` and `b=(K(-1)-K(1))/2`. If each pair scan at ±b0
has error at most epsilon, then endpoint estimates have error
`r=epsilon+4(1-b0)`, implying `|a_est-a|<=r/2` and
`|b_est-b|<=r`. The cap applies without density assumptions and is not
claimed sharp. Exact endpoint measurements remove the gap term.

## T05 · Combined calibration

Use the smaller available bounds for moments: externally calibrated
`eta1,eta2`, or endpoint-derived `eta1'=r/2, eta2'=r`. Set
`eta1*=min(eta1,eta1')`, `eta2*=min(eta2,eta2')` when both sources exist.
With grid pair-scan error epsilon and maximum grid gap H (endpoint distance g),
the conservative full stencil cap is
`D0=epsilon+H^2/2+4g+eta2*+4eta1*`, then
`W1<=min(2, 6 D0^(1/3))` (with bound 2 used when D0>1). If moments are only
known from endpoint probes, their uncertainty depends on scan noise and
endpoint distance; the two sources are not independent if they use the
same scan observations. Impossible records must respect moment ranges
`|a|<=2`, `0<=m2(P),m2(Q)<=1`; tests check these necessary controls.

All statements are conditional on the ideal calibrated absorber kernel.
No empirical claims; W1 is dimensionless one-dimensional axial transport.
