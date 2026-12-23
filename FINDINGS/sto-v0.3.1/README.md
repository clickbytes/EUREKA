# Findings review · v0.3.1

[Review report](findings.pdf) · [Evidence and review index](../REVIEW.md) · [Session 20](../session-20.md) · [P023 revised working paper](../../papers/P023/paper.pdf) · [Release assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.3.1)

The audit records conditional mathematical implications, missing assumptions, corrected proofs and exact counterexamples. Review status applies to the claim identified by the linked review. Further statements in an evidence entry may still await adjudication. The original v0.3.0 tag preserves the earlier publications.

## Start here

Open the evidence review index to locate the source result, plan, exact control and review for each E-ID. The baseline traceability audit records 156 entries, including the original versions of the claims. The current report reads the review-state counts directly from that index.

| Question | Review |
|---|---|
| Can bounded proper acceleration alone determine a travel envelope? | [R203/F05](../../experiments/R203/F05.md) |
| When do six boost measurements recover integrated stress? | [R201/F02](../../experiments/R201/F02.md) |
| Can a global pressure-ratio cap suffice for a lower TOV mass bound? | [R202/F01](../../experiments/R202/F01.md) |
| When does a limiting clock bound need discontinuous history? | [R201/F05](../../experiments/R201/F05.md) |

## Download and verify

The full release ZIP includes tracked sources, working-paper PDFs, the formula atlas and audit notes. External lab checkouts, Git history and Python dependencies are excluded. The standalone paper.pdf and equation PNG/SVG correspond to P023 revision 2. findings.pdf is the three-page audit report. Download all eight assets and run `sha256sum -c SHA256SUMS`.

Use the [analytical setup](../../docs/ANALYTICAL.md#first-run) at the release tag for the pinned replay. Run `.venv/bin/python tools/check.py --analytical --pins`. Individual audit replay commands are in each linked run. The report source [findings.py](findings.py) uses Python 3.12.16 and ReportLab 4.4.9 with DejaVu Sans, Sans Bold and Serif at /usr/share/fonts/truetype/dejavu. Run `python findings.py` in this directory with these installed.

[Previous release](../sto-v0.3.0/README.md) · [Chapter index](../../docs/STO-FORMULA-TREE.md#chapter-index) · [Verification](verification.md)
