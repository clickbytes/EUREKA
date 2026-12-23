# STO formula atlas · v0.1.0

[Findings report](findings.pdf) · [Full P099 paper](../../papers/P099/paper.pdf) · [Equation sheet](../../papers/P099/final-equations.png) · [Release assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.1.0)

## Read offline

Open [the atlas](../../atlas/sto.html) in a browser. Press Ctrl/⌘ K and enter R190/F05. Change the third response and watch how the two ratios change. The display evaluates explicit expressions. Source links in the HTML open GitHub.

The report summarizes R170–R190. [Session 16](../session-16.md) covers the earlier paths and [Session 17](../session-17.md) explains the thermal test. The complete [evidence ledger](../EVIDENCE.md) and [derivation tree](../../docs/STO-FORMULA-TREE.md) distinguish the controls from model assumptions. The conclusions are conditional. R191 is a plan.

## Contents and verification

The release ZIP contains the tracked EUREKA files, including all 81 working-paper PDFs, the atlas, proofs, checks, and recorded corrections. It excludes external lab checkouts and the Python environment. The standalone release asset named `paper.pdf` is P099. The report named `findings.pdf` is a reader's guide to existing results, with no additional evidence IDs.

Use `sha256sum -c SHA256SUMS` in the folder containing all the downloaded release assets. To replay the latest identities from the extracted root with the project environment, run `.venv/bin/python experiments/R190/check.py`. For the complete pinned check use a Git checkout at tag `v0.1.0` and the [analytical setup](../../docs/ANALYTICAL.md#first-run). The ZIP does not contain Git metadata.

To rebuild the report from this directory run `tectonic findings.tex`. For the full paper use the [P099 build instructions](../../papers/P099/README.md#reproduction).
