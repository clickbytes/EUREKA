# Verification · STO atlas v0.2.0

2026-12-23 · [Release guide](README.md) · [P100 record](../../papers/P100/README.md) · [Session 18](../session-18.md)

## Analytical replay

Each of the eight [study records](../../papers/P100/README.md#evidence-and-controls) links the hand proof, controls, independent review and full output. The [registry replay](../../papers/P100/registry-replay.txt) regenerated the combined graph. The subsequent [pinned replay](../../papers/P100/verification.txt) checked all eight new studies at ac57612. The distribution includes a further full verification log as a separate asset.

The [separate branch checkout](checkout.txt) used 5b0051742b1f7c4c5c971cd917a9a85997fe8f99 from GitHub with local Git objects and the configured Python environment. Only three read-only inputs were checked out. Their Git object IDs are recorded in [the handoff](../../HANDOFF.md#2026-12-23--session-18--r191r198). The untracked .venv in that log is a symlink to the configured environment. B05 reported three available and five unavailable lab records, as expected in this reduced checkout. All required checks passed. The main workspace has all eight records.

The first temporary copy of the large STO checkout was stopped to avoid exhausting available temporary storage. The retry limited that copy to the pinned source proofs and documents. The following commands show how to limit the checkout after cloning the input without checking out its files. Use them only in a new disposable clone, keeping existing lab worktrees intact.

~~~sh
git sparse-checkout set --no-cone '/proofs/*.py' '/docs/*.md' '/README.md'
git checkout --detach 27f8d868ed16cc121bd908dd641cb5859611d6a4
~~~

The ordinary setup is in [the analytical guide](../../docs/ANALYTICAL.md#first-run). The older numerical regression is separate.

## A rebuild without lab worktrees

An [archive replay](rebuild.txt) at 2f67e62 used Tectonic 0.17.0 with cached packages and Poppler 25.03.0. The first development report tried a bold math font missing from the cache. The release uses regular math with explicit signs and colour. After rebuilding both documents, the extracted layout text and the rasterized pages at 120 dpi matched the tracked copies. The check compares visible pages and text, allowing PDF metadata to differ. All 13 pages were also inspected visually. All eight standalone checks ran from the extracted sources.

To repeat after extracting the archive, use the configured Python interpreter and the following commands at the project root. Supply a fresh temporary directory.

~~~sh
temp=$(mktemp -d)
cp -R papers FINDINGS "$temp/"
(cd "$temp/papers/P100" && tectonic --only-cached paper.tex)
(cd "$temp/FINDINGS/sto-v0.2.0" && tectonic --only-cached findings.tex)
for file in papers/P100/paper FINDINGS/sto-v0.2.0/findings
do
  name=${file##*/}
  pdftotext -layout "$file.pdf" "$temp/$name-src.txt"
  pdftotext -layout "$temp/$file.pdf" "$temp/$name-dst.txt"
  cmp "$temp/$name-src.txt" "$temp/$name-dst.txt"
  pdftoppm -r 120 -png "$file.pdf" "$temp/$name-src"
  pdftoppm -r 120 -png "$temp/$file.pdf" "$temp/$name-dst"
  for page in "$temp/$name"-src-*.png
  do
    cmp "$page" "$temp/$name-dst-${page##*-}"
  done
done
for study in R191 R192 R193 R194 R195 R196 R197 R198
do
  .venv/bin/python "experiments/$study/check.py"
done
~~~

## Reader checks

The standalone HTML at 5b00517 was fetched by commit from the public branch and compared byte for byte with the local copy. Chromium 155.0.8059.79 was used for browser checks. All old anchors remained in the document. The index follows the same order as the 145 sections and the final sources target.

- At 320, 375, 390, 768, 1280 and 1920 pixels, select all 146 navigation entries. Confirm the URL fragment and destination, keyboard search, the index return and document width. Each width passed.
- A draft search returned extra reference matches for 18 complete step IDs and 11 chapter IDs. The corrected version returned exactly one result per step and five per chapter. Single-letter symbols retain case sensitivity.
- With network access disabled, open the HTML as a local file, switch the R198 comparison, search R194/F01 and check that all four new figures are available. No network request or page error occurred. Under print styling the four graphs remained visible while their range inputs were hidden.
- At phone widths long expressions originally split numerator and denominator awkwardly. The revised equations group selected terms. No section overflow was detected at 320, 390 and 1280 pixels.

| Step | Display check | Expected behavior |
|---|---|---|
| R191/F04 | 111 variance settings | Zero, a strict symmetric limit through 1/4, one-sided limit above 1/4, no continuous witness from 1/2 onward. |
| R194/F01 | 10 bin counts | All bins agree for 1 and 2. At 8 the second bin separates the paths. Otherwise the first does. |
| R196/F04 | 61 high-state durations | With p the time fraction, the displayed shift is 4p/(1+3p) − p. It peaks at 20 seconds. |
| R198/F04 | Two selections at 26 error settings | A rectangle first fits at 0.75. The whole table fits at 1, including equality. |

The browser displays round graph values. The proofs use exact formulas. Neither UI checks nor hand-coded symbolic tests validate arbitrary typeset mathematics or experimental premises.
