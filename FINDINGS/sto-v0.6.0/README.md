# Reading EUREKA v0.6.0

Start with [findings.pdf](findings.pdf) for a worked example, the construction and a proposed measurement note for STO. [Session 23](../session-23.md) links the corrections and independent controls.

1. Download **sto.html** from the [release](https://github.com/clickbytes/EUREKA/releases/tag/v0.6.0). Open it locally. Search for R214/F03 and compare the two open intervals. Follow R214/F04 for the tolerance threshold and R214/F05 for the actual gate schedules. Use **LaTeX** to copy the equation source. The offline display uses native MathML.
2. Read **paper.pdf** for the [seven-page P105 proof](../../papers/P105/paper.pdf). The separate PNG and SVG reproduce its final page. [Source](../../papers/P105/paper.tex) · [Formula registry](../../papers/P105/registry.json) · [Report source](findings.tex) · [Report build](render.txt).
3. Open **Coverage** to inspect 446 records across 87 papers. Of these, 38 link to a run represented by an atlas chapter. The six subject areas contain 34 chapters and 170 steps. Nine chapters have at least one scoped review. These counts describe the repository and give no measure of experimental confirmation.
4. **EUREKA-v0.6.0.zip** contains the tracked files, including earlier papers and verification records. External lab checkouts are separate. Use the Git checkout and the [project instructions](../../README.md) for a full replay with pins. Download all eight assets into one folder and run `sha256sum -c SHA256SUMS`. **verification.txt** identifies the release revision and analytical environment.

## Reproduce the offline checks

From the repository root with Playwright CLI and Chromium installed, use a temporary working directory for browser output. [Browser test](browser.js) · [Navigation](nav.js) · [Print layout](print.js) · [Results](atlas-checks.txt). The navigation check assumes the file is named sto.html.

~~~sh
root=$PWD
work=$(mktemp -d)
cd "$work"
playwright-cli open
playwright-cli run-code "async page => { await page.goto('file://$root/atlas/sto.html'); return page.url(); }"
for test in browser print nav; do
  playwright-cli run-code "$(cat "$root/FINDINGS/sto-v0.6.0/$test.js")"
done
playwright-cli close
~~~

See [the workflow](../../docs/STO-WORKFLOW.md) for the KaTeX and TeX checks. Rebuild the report in this folder with `tectonic findings.tex`. The [next research graph](../../docs/STO-R216-30-MIN.md) concerns relative calibration. The [S4 note](../../docs/STO-S4-TRANSFER.md) remains a proposal in EUREKA.
