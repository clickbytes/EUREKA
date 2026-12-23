# STO formula atlas · v0.2.0

[Findings report](findings.pdf) · [P100 working paper](../../papers/P100/paper.pdf) · [Equation sheet](../../papers/P100/final-equations.png) · [Release assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.2.0)

## Start with a question

Download [sto.html](https://github.com/clickbytes/EUREKA/releases/download/v0.2.0/sto.html) and open it locally. The derivations, search and interactive graphs work offline. Evidence links open GitHub. Use Ctrl/⌘ K and enter a step ID.

| Question | Step | Try this |
|---|---|---|
| Can two ratios force a minimum excursion? | [R191/F04](../../atlas/sto.html#R191-F04) | Compare V = 0, 1/8, 1/4 and 1/2. The last point is excluded. |
| Can a different rhythm leave identical readings? | [R194/F01](../../atlas/sto.html#R194-F01) | Choose two bins, then eight. Compare the first two readings. |
| How can a scale that all clocks share bias an average? | [R196/F04](../../atlas/sto.html#R196-F04) | Compare 12 and 20 seconds at the high state. |
| Can every rectangle fit while the table fails? | [R198/F04](../../atlas/sto.html#R198-F04) | Switch the cell selection at 0.75. Raise the log error budget to 1. |

Read [session 18](../session-18.md) for all eight studies and the [chapter index](../../docs/STO-FORMULA-TREE.md#chapter-index) for earlier work. The report introduces no additional evidence. The conditional results concern assumed ideal response laws. R199 is a plan.

## Contents and verification

The ZIP includes the tracked EUREKA files, all 82 working-paper PDFs, the atlas, proofs, checks and recorded corrections. It excludes external lab checkouts, Git history and the Python environment. The standalone paper.pdf is P100. The three-page findings.pdf is the short report. Both use the same examples and assumptions.

Download the seven release payloads and SHA256SUMS to one directory. Run `sha256sum -c SHA256SUMS`. To replay the latest example with the project environment, run `.venv/bin/python experiments/R198/check.py` from the extracted root. For full verification, use a checkout at tag `v0.2.0` with the [analytical setup](../../docs/ANALYTICAL.md#first-run) and run `.venv/bin/python tools/check.py --analytical --pins`.

Rebuild the report here with `tectonic findings.tex`. The paper has [separate build instructions](../../papers/P100/README.md#reproduction). The previous [v0.1.0 report](../sto-v0.1.0/findings.pdf) and [P099](../../papers/P099/paper.pdf) remain available.

See the [verification record](verification.md) for the separate checkout, PDF rebuild and interactive controls.
