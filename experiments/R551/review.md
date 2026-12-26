# Independent review · R551

**Reviewed input:** R551 `f4b263e731ce41b654f988854048de77036d3f3d`; review worktree `research/R549-four-gates` at that same commit. The input is conditional analytical work, not an empirical exclusion. Scope here is the four row ceilings, the inverse/determinant certificate, error convention, mass conversion, and the named physical/inferential limits. I did not edit any other path.

## Independent algebra check

Use (q_v(u,lambda)=(v/u)^2p_\lambda(u)p_\lambda(u)^T). On the support (u\in[v-h,v+h]), the radial factor obeys

\[
\left|(v/u)^2-1\right|\le (v/(v-h))^2-1=r_v,
\]

since the maximum is at the inner endpoint. The rank-one projectors have operator-norm distance \(|\sin(\pi(\lambda u-v))|\le\pi|\lambda u-v|\), with \(|\lambda u-v|\le .01v+1.01h\). For PSD (N), the projector term is bounded by the eigenvalue gap of (N) times this distance. Thus \(|\operatorname{tr}N(q_v-P_0)|\le r_v\|N\|_{op}+d_v(\lambda_{max}-\lambda_{min})\). This holds pointwise and so survives every allowed probability gate average, with either frequency independently in the stated interval.

For arbitrary competing PSD (M\), \(\|M\|_{op}\le S=\operatorname{tr}M\) and its gap is at most (S\); for true \(M_*\), norm is 1 and gap is 1/2. With the two closed reading errors, the true/fit discrepancy is at most \(A/50\). Multiplication by \(v_i^2/A\) therefore gives exactly the stated (a_i S+c_i) form. In particular the (v_i^2/50) contribution belongs in (c_i), and it is not an additional frequency or gate error.

As a separate exact matrix calculation, the nominal matrix has determinant \(-3\), hence is invertible. Direct elimination gives rows of (D^{-1}) for \((X,Z,W)\):

\[
(1/12,-1/12,1,0),\quad(-11/16,3/16,-1/2,1),\quad(4/3,-1/3,0,0).
\]

Each annihilates the offset column \((1,4,1/4,1/16)^T\). Applying their entrywise absolute values to the ceiling vectors independently reproduces, in order,

\[
(81/2000,711/8000,2/25),\qquad
(23/600,89/1000,289/3000).
\]

Adding the (X) and (W) inequalities gives
\(S\le(3/2+23/600+289/3000)/(1-81/2000-2/25)=9808/5277<2\).
Then the strict loose bounds are (X>22/25, W>6/25, |Z|<27/100), so
\(XW-Z^2>1383/10000>0\). A real single square has determinant zero. This establishes the stated uniform sufficient exclusion under the row premises; it is not a necessary-and-sufficient data classifier.

The reported error convention is internally consistent: if each side can independently differ from the same reported reading by at most (A/100), triangle inequality gives the closed pairwise bound (A/50), including equality. Correlated errors within the boxes do not invalidate this outer bound. If a single error budget was intended for the *difference* itself, (A/50) is conservative but looser than needed; the text correctly calls it the implied pairwise bound.

## Reproduction and conversion

Environment recorded by the frozen run: Python 3.12.16; exact controls use only `fractions.Fraction` (no SymPy import in this checker). Command rerun from repository root:

```sh
.venv/bin/python -B experiments/R551/check.py
```

Full output (exit 0):

```text
PASS AV1-AV2 all four rational row ceilings, both frequency roles
PASS AV3 contrast rows and amplitude control 9808/5277
PASS AV4 strict determinant lower margin 1383/10000
PASS AV5 one-field and offset controls
AV5 m [eV], center span [yr] lower/upper, full support width [yr] upper 7.4e-30 15495929 15495979 35420
AV5 m [eV], center span [yr] lower/upper, full support width [yr] upper 5.08e-29 2257281 2257289 5160
```

The documented prior failed control (9809 numerator) is preserved in `RUN-001.md`; the frozen checker contains the corrected 9808 equality. Conversion uses (T=\hbar/m\) with (\hbar=6.582119569\times10^{-16}\,\mathrm{eV\,s}), one year (31557600\,\mathrm{s}), and center span (7\pi T/4). Recomputing gives 15,495,929 and 2,257,281 years at the lower rational \(\pi\) bracket; upper brackets are 15,495,979 and 2,257,289 years. The full support width (2h\pi T\) is bounded by 35,420 and 5,160 years. These agree with the rounded prose (15.50 million and 2.26 million years). The quoted ranges are separate designs at two masses, not one design covering their full mass range.

## Physical and inferential pressure test

- **Regular initial data:** the cosine-over-(t) solution is singular at (t=0). Requiring a regular field there removes this branch, leaving only one independent solution for this oscillator. Then this particular rank-two two-mode witness and its determinant separation do not apply. The notes disclose this, but it is a premise that must stay prominent anywhere the exclusion is summarized; it cannot be presented as a generic consequence for regular cosmological initial conditions.
- **Calibration:** the free additive zero is handled correctly: the inverse contrasts remove it, even if the two hypotheses have different constants. This does not make the result calibration-free. Known (T), the proper-time placement/support of all gates, the normalized gate weights, response shape and a calibrated positive gain (or an explicitly equivalent amplitude reparameterization) are needed. An unknown common time-scale or gate-location error changes the four kernel rows and is not included in the certified error budget. Clarify “common calibration” as common additive zero versus shared time/gain calibration; only the former is eliminated by (L). A common positive gain can be absorbed into amplitudes if truly common and constant, but varying or model-dependent gain is outside the proof.
- **Model boundary:** the result assumes the prescribed (H=2/(3t)), positive-square response, fixed (Q=(\lambda/T)^2), common proper-time frame and constant coefficients over the observations. It tests a rank-one single-field fit against the specified two-mode square record with independent allowed frequency/gate choices. It is not evidence that the actual field has two components, and a failure of this sufficient certificate would not establish a one-field fit.
- **Observability:** multi-million-year separation and long supports make the numerical witness a mathematical design, not a practical clock proposal. No matching observed vector, stability, phase connection across epochs, or measurement capability is established. The bounded reading errors scale with (A), so arbitrarily small signals receive proportionally small absolute errors; no detection threshold is inferred.
- **Limits:** the proof requires distinct nominal gates and its fixed inverse. Coincident gates invalidate this certificate. The static/zero-frequency case is excluded by the positive band and is separately known to admit offset concealment. Do not extrapolate the uniform result to those limits or to wider error/frequency boxes without a new bound.

## Mandatory fixes and disposition

1. In any summary or claim carrying the R551 result forward, state alongside the exclusion that it relies on the singular-at-origin cosine mode; regular initial conditions remove the demonstrated two-mode construction. The notes already disclose this caveat, so no algebra rewrite is required, but omission from a reader-facing summary is a blocking scope error.
2. Replace any unqualified “calibrated” or “common calibration” shorthand with the specific distinction above: additive zero is eliminated; time/gate calibration and response normalization remain premises. This prevents the zero-cancellation result from being mistaken for robustness to common timing or kernel errors.
3. Keep the claim explicitly conditional on the specified record, backgrounds and closed box budgets. Do not call it empirical exclusion or a general physical exclusion. The current notes largely do so correctly.

**Disposition:** the rational row ceilings, determinant calculation, strict margin, closed (A/100+A/100=A/50) convention and mass conversion reproduce. No mandatory numerical correction found. Mandatory scope/calibration clarifications above apply to summaries and downstream claims; scientific acceptance remains with the author.
