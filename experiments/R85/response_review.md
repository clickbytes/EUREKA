# R85/T05 independent review · spatial trace and nuisance controls

Reviewed `response.md`, `response_check.py`, and `response_design.py` against
the frozen T03 conventions and the R84 witness. Reproduction command:
`.venv/bin/python experiments/R85/response_check.py` (exit 0).

## Spatial calculation

For (m=3,k=4,\omega=5), the coherent pair is
(\phi=2\cos(t-X)+2\cos(t+X)=4\cos t\cos X). Under the pinned
conformal massive-mode trace (T=-m^2\phi^2), averaging over time gives
(\bar T(X)=-72\cos^2X=-36(1+\cos2X)). Its uniform spatial mean is
(-36). The static R84 rest mode has uniform trace (-100). With
(W=1+\cos2X\), ⟨W⟩=1 and ⟨W\bar T⟩=(-54), so normalized
contrasts against the rest mode at (E_{ref}=100) are (16/25) for the
uniform interior record and (23/50) for the weighted record. A uniform
relative phase average removes the interference harmonic and restores
(-36) for the weighted pair record, hence contrast (16/25). The
calculation is correct for the declared coherent field and ideal weight.

The weighted value is a model-defined spatial probe, not evidence that an
actual clock has this local coupling or weight. Its operational calibration,
spatial support, coherence stability, and boundary response remain
unspecified. T04's complete-system contrast zero is conditional on matched
support energy and boundary terms; it is not established by this spatial
calculation.

## Nuisance and rank review

For (y=\beta u+\lambda z+b) and fixed (b), a zero setting plus any
preparation setting with nonzero (z=d) identifies λ from a difference,
even while β is unknown. A reversed pair at the same lapse identifies
λ as ((y_+-y_-)/(2d)). Three rows with rank three are necessary and
sufficient to identify all of ((\beta,\lambda,b)); e.g. zero, lapse-only,
and preparation-only. If (z\propto u), β and λ have a null direction.
If the gain is allowed to drift freely with settings, it can absorb any
coupling shift. The deterministic error bounds (2\epsilon/|d|) for a
zero/preparation difference and (\epsilon/|d|) for a reversed pair are
sharp. These conclusions are algebraically supported by the exact SymPy
checks.

Two qualifications: (1) the stated fixed-block gain assumption is doing
essential identification work and needs a separately documented gain
calibration if the model is used experimentally; reversal only cancels an
offset that is common to the pair. (2) The “full-system (z=0)” row carries
no information about λ, so any preparation subset consisting only of that
arm cannot estimate the coupling. The source records do not imply the
proposed λ coupling; it remains a new conditional response law. No
frequency shift or empirical coefficient follows from T03's trace result.

No corrections to the algebraic claims were required. The review does not
validate a physical detector model or the conditional matched apparatus
construction.
