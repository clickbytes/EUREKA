# Session 42 · Questions left open by finished cases

2026-12-24 · [Premise matrix](../reconstruction/README.md) · [Candidates](../reconstruction/CANDIDATES.md) · [Program](../docs/FUNDAMENTAL-RECONSTRUCTION.md) · [Evidence](EVIDENCE.md) · [Session 41](session-41.md)

| Case | Short answer | Evidence |
|---|---|---|
| [FR65 · Exponential decay](../reconstruction/FR65.md) | Exact only without a lowest energy and without a finite mean energy. In between it holds with a stated error. | E-245 · [P179](../papers/P179/paper.pdf) |
| [FR66 · No copying of quantum states](../reconstruction/FR66.md) | Linear devices forbid it. So does the ban on signals, by another list of premises. | E-246 · [P180](../papers/P180/paper.pdf) |
| [FR67 · Momentum of light in a medium](../reconstruction/FR67.md) | Two conserved quantities, so no contradiction. The value per step is not derived. | E-247 · [P181](../papers/P181/paper.pdf) |
| [FR68 · Spectrum of old heat radiation](../reconstruction/FR68.md) | Rays on one cone and undisturbed light keep it. Gravity is not used. | E-248 · [P182](../papers/P182/paper.pdf) |

## What this changes

- **A gap in an older case.** The premise list of [FR10](../reconstruction/FR10.md) allowed light to be scattered out of the beam. Its derivation did not. The register has a new entry for this and FR10 has a dated note. FR63 had the same gap and was corrected before release.
- FR15 leaves open whether its joint operations on distant parts can be carried out. If they can, one of its premises follows from the others.
- No entry leaves the list. These four cases are not in the [count of 62 cases](../reconstruction/SYNTHESIS-4.md).

## What failed on the way

- FR65: one countermodel broke a second premise and was replaced.
- FR66: "both reasons contain the same premise", "a fidelity above 5/6 breaks linearity" and "no premise is needed by both" were false.
- FR67: the total per step was stated without its condition, that the light came in from vacuum.
- FR68: two entries for energy and frequency were one. The first corrections were reported as done but had reached only the paper. The second review found this; the notes were then corrected and read again in a third round.

Reviews were done by separate workers inside this project. They are not peer review. [Review index](REVIEW.md).

~~~sh
for n in 290 291 292 293; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

**Next.** The five choices listed in [SYNTHESIS-4](../reconstruction/SYNTHESIS-4.md), then why closed systems become thermal, local laws from cause and relativity, and how charge couples to soft light.
