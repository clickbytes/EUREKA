# STO formula atlas · v0.4.0

[Findings report](findings.pdf) · [P102 working paper](../../papers/P102/paper.pdf) · [Equation sheet](../../papers/P102/final-equations.png) · [Release assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.4.0)

Download [sto.html](https://github.com/clickbytes/EUREKA/releases/download/v0.4.0/sto.html) and open it locally. Search by formula ID using Ctrl/⌘ K. The six subject parts contain 31 chapters and 155 steps. Part VI includes the new union calibration test in chapter 31.

| Question | Step | Try this |
|---|---|---|
| Can two ratios force a minimum excursion? | [R191/F04](../../atlas/sto.html#R191-F04) | Compare V = 0, 1/8, 1/4 and 1/2. |
| Can a different rhythm leave identical readings? | [R194/F01](../../atlas/sto.html#R194-F01) | Choose two bins, then eight. |
| How can a shared scale bias an average? | [R196/F04](../../atlas/sto.html#R196-F04) | Compare 12 and 20 seconds at the high state. |
| Can every rectangle fit while the table fails? | [R198/F04](../../atlas/sto.html#R198-F04) | Compare the six-cell cycle and a rectangle. |
| Can a calibration contact be forbidden? | [R199/F04](../../atlas/sto.html#R199-F04) | Switch the tables at their limits. |
| Can one calibration fit two windows and their union? | [R200/F04](../../atlas/sto.html#R200-F04) | Choose each example and compare the budget below, at and above contact. |

The [session 21 findings](../session-21.md) explain the graph-cycle threshold and why the separate-order and independent-mixture tests can both miss a conflict. The conditional results concern assumed response laws, not an experiment. The [review index](../REVIEW.md) retains the previous audit status for every evidence entry and includes R200. The earlier [v0.3.1 audit](../sto-v0.3.1/README.md) remains available.

## Release contents and verification

The ZIP includes tracked sources, all 84 working-paper PDFs, the atlas, proofs, checks and corrections. External lab checkouts, Git history and Python dependencies are excluded. The standalone paper.pdf is the eight-page P102 and the PNG/SVG are its last equation page. The three-page findings.pdf is the reader's guide and includes a cycle diagram of the difficult joint obstruction.

Download all eight assets into one directory and run `sha256sum -c SHA256SUMS`. Use the project environment to replay `.venv/bin/python experiments/R200/check.py` from the extracted root. For full verification, use a checkout at tag `v0.4.0` with the [analytical setup](../../docs/ANALYTICAL.md#first-run) and `.venv/bin/python tools/check.py --analytical --pins`.

The [report source](findings.py) uses Python 3.12.16 and ReportLab 4.4.9 with DejaVu Sans, Sans Bold and Serif at /usr/share/fonts/truetype/dejavu. In a separate environment with these installed run `python findings.py` here. [P102 reproduction](../../papers/P102/README.md#reproduction) · [Verification notes](verification.md) · [Next 30 minutes](../../docs/STO-R212-30-MIN.md)
