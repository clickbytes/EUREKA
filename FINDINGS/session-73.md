# Session 73 · When a clock goes quiet

2026-12-26 · [Evidence](EVIDENCE.md) · [Review](REVIEW.md) · [Session 72](session-72.md)

**A clock can have zero drift exactly when the quadratic field passes through zero. Its curvature then measures the kinetic contribution.** This gives a conditional test of the quadratic extension. Even a perfectly derived identity can be far beyond the precision suggested by existing drift comparisons.

## From the scale ratio to a measurement

Let y be the calibrated log scale ratio up to a constant. For a homogeneous source-free field with $y=y_*+C\phi^2/(2M^2)$ and positive C, set $B=\ddot y+3H\dot y$. The equation of motion in [R496](../experiments/R496/review.md) gives

$$\sqrt{B^2+4\omega^2\dot y^2}=\frac C{M^2}(\dot\phi^2+\omega^2\phi^2).$$

At zero drift the sign of B distinguishes a crossing from a turning point. Combining the two derivatives eliminates the instantaneous phase from the energy estimate. No new constant is fixed. Other quadratic oscillators obey the same algebra.

~~~mermaid
flowchart TD
    A["Quadratic coupling and specified field equation"] --> B["E-468 · Derivatives at one time"]
    B --> C["E-469 · Four exact readings with unknown offset"]
    C --> D["E-470 · How small must errors be in the harmonic limit?"]
    A --> E["E-465 · Primordial yields at a common density"]
    E --> F["E-466 · Compare regions at equal coverage"]
    F --> G["E-467 · Bound the effect of unknown covariance"]
~~~

| Question | Finding |
|---|---|
| Can an instantaneous clock test miss the field? | [E-468](../experiments/R511/NOTES.md) shows that exact drift and curvature cannot both vanish for a nontrivial solution at positive frequency. Finite samples can miss it. |
| Can a constant offset hide an incompatible record? | [E-469](../experiments/R512/NOTES.md) gives a four-reading consistency condition and explicit counterexamples. It needs a specified history. |
| How costly is a free clock trend? | [E-470](../experiments/R513/NOTES.md) derives sharp worst-phase thresholds. For the example share and 10-year spacing the threshold moves from about 10⁻²¹ with a free constant to 10⁻²⁶–10⁻²⁷ with a free slope and one extra reading. The examples presume known amplitude, constant frequency and zero damping. |

## Which primordial histories remain compatible?

[R510](../experiments/R510/NOTES.md) revisits the stored one-percent histories of [R509](../experiments/R509/NOTES.md). There are 128 combinations per helium compilation. At the high density endpoint and with independent Gaussian errors, two separate 1.96 cuts give 90.25% joint coverage. At matched 95% coverage a square accepts six PDG combinations and a disk accepts two of those six. LBT accepts none under either comparison. For a joint ellipse the two PDG combinations survive throughout both tested covariance envelopes. See [E-465 to E-467](../experiments/R510/NOTES.md) for all assumptions.

These are two tests of different aspects of the proposed extension. No fit joins their parameters. The density endpoint need not be realized by a given field history. The nuclear response, observational compilation, error model and treatment of the helium theory floor remain material. No new network runs, literature priority claim, human physics review or change to STO.

## Next decision

First test whether a **second calibrated frequency ratio** can remove a shared linear trend without removing the quadratic signal. Require independently established sensitivities and a common time base. If the response vectors are parallel, document the obstruction before proposing an experiment.

[Reproduction record](../experiments/R510/RUN-001.md) · [Targeted checks](../experiments/R510/targeted.txt)
