# STO formula atlas · v0.3.0

[Findings report](findings.pdf) · [P101 working paper](../../papers/P101/paper.pdf) · [Equation sheet](../../papers/P101/final-equations.png) · [Release assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.3.0)

## Start with a question

Download [sto.html](https://github.com/clickbytes/EUREKA/releases/download/v0.3.0/sto.html) and open it locally. The derivations, search and interactive graphs work offline. Evidence links open GitHub. Use Ctrl/⌘ K and enter a step ID.

| Question | Step | Try this |
|---|---|---|
| Can two ratios force a minimum excursion? | [R191/F04](../../atlas/sto.html#R191-F04) | Compare V = 0, 1/8, 1/4 and 1/2. The last point is excluded. |
| Can a different rhythm leave identical readings? | [R194/F01](../../atlas/sto.html#R194-F01) | Choose two bins, then eight. Compare the first two readings. |
| How can a scale that all clocks share bias an average? | [R196/F04](../../atlas/sto.html#R196-F04) | Compare 12 and 20 seconds at the high state. |
| Can every rectangle fit while the table fails? | [R198/F04](../../atlas/sto.html#R198-F04) | Switch the cell selection at 0.75. Raise the log error budget to 1. |
| Can a limiting calibration be forbidden? | [R199/F04](../../atlas/sto.html#R199-F04) | Compare the two tables at the limit, then press Above. |

Read [session 19](../session-19.md) for the assumptions and proof. Part VI of the [chapter index](../../docs/STO-FORMULA-TREE.md#chapter-index) links the earlier results on clocks to the new chapter. The six parts contain 30 chapters and 150 steps. The table values are mathematical controls. The assumed response laws have no experimental validation here. [R200](../../experiments/R200/PLAN.md) is a plan.

## Contents and verification

The ZIP includes tracked EUREKA files, all 83 working-paper PDFs, the atlas, proofs, checks and recorded corrections. It excludes external lab checkouts, Git history and the Python environment. The standalone paper.pdf is the seven-page P101 with the last page also available as PNG and SVG. The three-page findings.pdf is the short guide.

Download all eight release assets to one directory. Run `sha256sum -c SHA256SUMS`. To replay the latest example with the project environment, run `.venv/bin/python experiments/R199/check.py` from the extracted root. For full verification, use a checkout at tag `v0.3.0` with the [analytical setup](../../docs/ANALYTICAL.md#first-run) and run `.venv/bin/python tools/check.py --analytical --pins`.

The [guide source](findings.py) uses Python 3.12.16, ReportLab 4.4.9 and DejaVu Sans, Sans Bold and Serif in /usr/share/fonts/truetype/dejavu. In a separate environment with these installed run `python findings.py` here. ReportLab is optional for analytical checks. P101 has [separate build instructions](../../papers/P101/README.md#reproduction).

[Verification notes](verification.md) · [Previous v0.2.0 report](../sto-v0.2.0/findings.pdf) · [P100](../../papers/P100/paper.pdf) · [Next 45 minutes](../../docs/STO-R200-45-MIN.md)
