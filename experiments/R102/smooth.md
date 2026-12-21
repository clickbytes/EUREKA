# R102 T02–T04 · Smooth acceptance and finite probes

**Status:** conditional mathematical results under the P050 ideal calibrated absorber law. These are development results, not empirical claims. Let \(\mu,\beta\in[-1,1]\), with measured scan speeds in \((-1,1)\). Let \(\nu=P-Q\) be a signed difference of normalized angular measures, so \(\|\nu\|_{TV}\le2\), and suppose its moments through degree two match. Define \(k_t(\mu)=(\mu-t)|\mu-t|\) and \(K_\nu(t)=\int k_t\,d\nu\). P050 F02 gives \(K_\nu'''=-4\nu\) distributionally in the interior.

## T02 — Continuous acceptance from finite scans

For \(A\in C^3[-1,1]\), Taylor's integral formula at \(-1\) gives
\[
A(\mu)=q(\mu)+\frac12\int_{-1}^1(\mu-t)_+^2A'''(t)\,dt,
\]
where \(q\) is quadratic and \(x_+=\max(x,0)\). The exact kernel identity \((\mu-t)_+^2=[k_t(\mu)+(\mu-t)^2]/2\) yields
\[
\int A\,d\nu=\frac14\int_{-1}^1 A'''(t)K_\nu(t)\,dt.
\]
All endpoint atoms are included; this is a direct identity on the closed interval. For midpoint probes \(t_j\) of a uniform partition with width \(h=2/N\), define exact cell coefficients \(c_j=\frac14\int_{I_j}A'''(t)dt\) and estimate by \(S_{obs}=\sum_j c_jK_{obs}(t_j)\), with each scan discrepancy bounded by \(\epsilon\). Since \(|\partial_t k_t(\mu)|=2|\mu-t|\le4\) and \(\|\nu\|_{TV}\le2\), \(K_\nu\) is 8-Lipschitz. Replacing it by its midpoint value on each cell gives
\[
|\int A\,d\nu-S_{obs}|\le 2h\|A'''\|_1+\epsilon\sum_j|c_j|,\qquad \sum_j|c_j|\le\|A'''\|_1/4.
\]
This handles arbitrary continuous \(A'''\); coefficients are computed from the known acceptance, not inferred from scan data. No unknown-measure regularity is assumed.

## T03 — Uniform scan stability for smooth observables

If the full continuous scan discrepancy satisfies \(\|K_{P-Q}\|_{\infty,[-1,1]}\le\delta\), then for every \(A\in C^3[-1,1]\),
\[
\int A\,d(P-Q)=\tfrac14\int_{-1}^1K_{P-Q}(t)A'''(t)\,dt,
\qquad |\Delta_A|\le\tfrac\delta4\|A'''\|_1.
\]
This version includes endpoint atoms and needs no density or boundary assumptions. It assumes matching moments through degree two and the calibrated continuous P050 scan. The estimate weakens for rapidly varying acceptance (large third derivative); finite samples alone do not imply its continuous-scan premise.

## T04 — Exact finite-probe certificate

For probe speeds \(b_1,\ldots,b_n\in(-1,1)\), define \(V=\operatorname{span}\{1,\mu,\mu^2,k_{b_1},\ldots,k_{b_n}\}\). For universal identification across all finite-measure pairs matching moments through degree two, an acceptance is exactly identifiable from these probes iff it belongs to \(V\): sufficiency is linearity; necessity follows because a function outside this finite-dimensional span has a signed finite atomic annihilator of \(V\) on which its integral is nonzero (finite-dimensional separation on the compact interval). Every element of \(V\) is globally C1 and piecewise quadratic, with possible curvature changes only at the probe speeds. Thus \(A(\mu)=|\mu-a|^3\), for interior \(a\) distinct from probes, is not representable: its third derivative is nonzero on open intervals away from probe knots. Constants, linear/quadratic acceptances, and each sampled kernel are exactly representable. With bounded scan errors, representation gives propagated error bounded by coefficient l1 norm times per-probe error. Arbitrary atomic measures are allowed.

**Scope and inputs.** Source identity: P050 F02/F05, read from this checkout; source pin registry `docs/pins.json` identifies SIRA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` and MATTER `bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323`. The results use only the P050 kernel identity and finite-dimensional measure duality; no upstream code or unpinned data are used. Reproduce controls with `python experiments/R102/smooth_check.py`.
