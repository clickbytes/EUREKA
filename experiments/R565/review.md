# R565 independent challenge · positive_mixture

**Scope.** I reviewed the positive regular witness in `NOTES.md` against the frozen BJ1–BJ5 plan, including the competing single-mode phase argument. The claimed result is conditional on the specified homogeneous square readout, common fixed-sign sensitivity, normalized nonnegative gate measures, bounded frequency, and deterministic error budgets. It is not a classification of local clock records or evidence that the physical transfer premises hold.

## Independent checks

- **BJ1, regularity and phase.** With \(q_m(t)=\sin(m\omega t)/t\), direct differentiation gives \(q_m''+2q_m'/t+(m\omega)^2q_m=0\), matching \(3H=2/t\) for \(H=2/(3t)\). Its origin limit is \(m\omega\), so both proposed fields are regular there. For \(\alpha=N\pi+\pi/4\), angle addition gives \(2\sin^2(\alpha+x/2)-1=\sin x\) and \(2\sin^2(3\alpha+3x/2)-1=-\sin(3x)\). The common phase and signs are correct. Positive \(A,b\) make the mixture a positive sum of squares; no interference term is present under the declared readout.
- **BJ2, tuning and expansion.** The denominator \(3+2\beta-27d^2/2\) is positive throughout the stated box. The rational bounds in the check imply \(3/10<b<7/20\), hence \(c=(27b-1)/6>1\). Substitution gives \(1-3b-2\beta(1+b)=-3cd^2\), which cancels the linear term against the cubic's \(-3d^2x\) contribution. The quadratic term is \(-(1+b)\beta^2x^2\). Taylor's odd-sine remainder bound \((1+243b)|x|^5/120\) has the correct sign-independent magnitude. The zero subtraction is constant and does not affect the later ordered contrasts.
- **BJ3, gate signs and timing.** On each full interval \(|v-v_i|\le1/20\), the cubic \(v^3-3v\) has the stated alternating sign and magnitude above \(3/2\); the endpoint checks use the correct side of the local minimum. With \(x=2\omega(t-t_c)\), a radius \(d/20\) in \(v\) is a radius \(d/40\) in \(x\), hence proper-time radius \(L/40\). Adjacent centers are separated by \(L/2\), so the supports do not overlap. For \(N=1200\), \(\beta=1/[2(N\pi+\pi/4)]<1/7200\); \(d=1/1000\) satisfies \(16\beta^2\le d\le1/100\).
- **BJ4, signs, error and Jensen gate.** The two losses in the check are bounded by \((1+7/20)(41/20)^2d^3/16\) and \((1+243(7/20))(41/20)^5d^3/(120\cdot10000)\). Their subtraction from \(3d^3/2\), followed by division by the largest allowed positive denominator, leaves more than \(11d^3/10\). Thus every point in each gate support lies strictly on its assigned side of \(AG/2\); every normalized nonnegative average does too, regardless of differing gate kernels. For the fractional law, monotonicity of \(\ln(1+s)\) preserves each side pointwise. Also \(0\le S<2A\) in the stated amplitude box, so the log separation is at least the square separation divided by \(1+2A\), exceeding the claimed factor \(9/10\). Applying a positive weighted average before the log also preserves the side of the threshold by monotonicity. These are valid Jensen-gate treatments; no equality case is used as a strict exclusion.
- **BJ4, correct crossing rule for the rival.** Let \(X\) be the real rival mode and \(\theta\) the continuously lifted phase defined by \(X=r\cos\theta,\ X'/\Omega=-r\sin\theta\). The phase derivative bound is \(0<\theta'\le\Omega+3|H|/2\). Here \(H=2/(3t)\), so the phase advance over the entire support hull is at most
  \[
  \Delta=3(41/20)d+\log\!\frac{1+(41/20)\beta d}{1-(41/20)\beta d}
  \le 3(41/20)d+\frac{2(41/20)\beta d}{1-(41/20)\beta d}<1<\pi/2.
  \]
  A square's stationary points occur at zeros of \(X\) or turns \(X'=0\), alternating every \(\pi/2\) in this phase. But the stronger applicable argument is about a fixed level: on a phase interval shorter than \(\pi/2\), \(X^2\) has at most one stationary point, hence is monotone on at most two pieces and can cross any fixed level at most twice. The four separated gate averages, forced to alternate about a common threshold by the pointwise target bands and strict error margins, would require at least three ordered threshold crossings by continuity. A rival whose fixed response is monotone in \(X^2\) cannot do this. This argument allows arbitrary phase, either sign of fixed gain, and an additive constant. It does not infer a gate-average order from phase alone: the R565 pointwise boxes are essential.
- **BJ5, amplitude and error limits.** The log branch requires \(A\le1/1000\); at \(A=0\) or zero gain there is no strict margin. The two stated per-reading budgets give a worst-case adjacent-difference uncertainty of \(4\epsilon\) when both hypotheses are allowed their own errors, below the certified gap. The conclusion therefore depends on fixed calibration sign, no drift, and the declared bounded-error model.

## Mandatory fixes

1. **Correct the R564 phase wording before reusing its theorem.** R564 `NOTES.md` says \(\Delta<\pi\) excludes two distinct extrema and invokes a full half-turn for zero/turn separation. Adjacent square extrema are separated by \(\pi/2\), so that general criterion is too weak. R565's numeric \(\Delta<1<\pi/2\) is sufficient, and the fixed-level crossing argument above independently supports its exclusion. Amend R564's general bound to use the actual \(\pi/2\) spacing (or explicitly require \(\Delta<\pi/2\)); do not cite its weaker statement as the reason R565 works.
2. **State the fixed-threshold crossing step in the R565 manuscript.** The phase span alone does not exclude arbitrary four gate averages. Explain that pointwise support bands force four averages to alternate around one common level, and that this requires three crossings of that level by the rival square. Then apply the \(\Delta<\pi/2\) unimodality bound. This closes the otherwise implicit transfer from phase to gate data.

I found no sign, tuning, support-width, amplitude, remainder, or Jensen-gate defect in the positive witness under its stated premises. The check is an exact algebraic/rational control, not a proof of the physical premises or of the oscillator as a clock.

## Run log

Only the requested scoped checker was run:

```text
.venv/bin/python -B experiments/R565/check.py
PASS BJ1 both regular matter modes and the common phase
PASS BJ2 exact derivative matching, free zero and surviving cubic term
PASS BJ3 cubic signs on full intervals, both middle edges
PASS BJ4 interval margins for all supported weights and the competing rotation
PASS BJ5 fractional response, two closed budgets, nonempty timing interval
exit code 0
```

No failed controls were produced in this review run. The review did not use simulations, network access, global checks, other study checkers, or mutate any other study.
