# STO atlas 0.5.0 · Overlapping clocks and offline mathematics

[Release](https://github.com/clickbytes/EUREKA/releases/tag/v0.5.0) · [Three-page findings report](findings.pdf) · [Session 22](../session-22.md) · [Full atlas](../../atlas/sto.html) · [Review index](../REVIEW.md)

## Read the two new chapters

Download **sto.html** and open the file in a browser with native MathML. Use **LaTeX** in the sticky bar to switch between typeset mathematics and selectable source. The fragments use math mode, plus amsmath and amssymb. Multiline displays use gathered. Short symbols in ordinary sentences and graph labels remain text. Rendering, search and interactive examples work offline. Evidence links point to GitHub.

1. Press Ctrl/⌘ K and enter **R212/F05**. Keep the two window ratios and the union fixed. Switch between a missing common reading, h=1/4 and h=1. The possible action share narrows and then disappears. See [P103](../../papers/P103/paper.pdf) for the elimination proof.
2. Enter **R213/F03**. Choose 1.30, contact and 1.40. At contact the second bar reaches six, but a strictly positive decomposition is still impossible. Continue to **R213/F05** for a case with a unique action share. See [P104](../../papers/P104/paper.pdf) for arbitrary n with a single common part.

Open **Coverage** to see 441 registered formulas across 86 working papers, 33 entries linked by study ID to a chapter, and 165 steps in six subject areas. Seven of the 33 chapters have a scoped review, leaving 26 pending. The [counting rules](../../docs/STO-COVERAGE.md) separate registry coverage from mathematical acceptance.

## Files and reproduction

The release contains the repository ZIP without external lab checkouts, standalone HTML, this report, P103.pdf and paper.pdf (P104), PNG and SVG copies of P104's final page, the verification log and SHA256SUMS. Check downloaded files together with `sha256sum -c SHA256SUMS`. For the complete pinned check use a Git checkout with the recorded lab versions. See [commands and limits](../session-22.md).

Build the report in this folder with `tectonic --only-cached findings.tex` after populating its TeX cache. See [source](findings.tex) and [build log](render.txt). The [math build instructions](../../docs/STO-WORKFLOW.md#equation-typography) regenerate and verify the LaTeX annotations and MathML. The build tool checks typesetting consistency. It cannot certify a physical claim.

[Browser replay](browser.js) and [recorded results](atlas-checks.txt) cover this version. With Playwright CLI and Chromium configured, run from the repository root in a fresh browser session.

~~~sh
playwright-cli open "file://$PWD/atlas/sto.html"
playwright-cli run-code "$(cat FINDINGS/sto-v0.5.0/browser.js)"
playwright-cli close
~~~

The offline replay checks 165 step IDs, 1355 symbol-to-step matches, both new controls and the source switch at four widths. Separate checks followed all navigation links on mobile and desktop. Print previews were spot-checked for the two new diagrams. Firefox 153.5 ESR also passed layout checks at all four widths after the narrow-screen padding adjustment. Other browser engines and font configurations remain unverified.
