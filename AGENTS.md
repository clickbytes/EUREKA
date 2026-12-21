# Agent instructions

1. Read README.md, HANDOFF.md, HYPOTHESIS.md and METHODOLOGY.md in that order. Inspect git status and the current experiment plan. Preserve unrelated work.
2. Run python tools/check.py --pins in the configured environment. Capture versions, commit, command, full result and failures. Missing optional submodules do not block P001.
3. Pick one bounded question from HANDOFF.md. Use a branch such as research/R01-premises. Separate a plan commit from execution. Never retroactively describe P001 as blind or preregistered.
4. Work in English. Use stable IDs and append evidence. Preserve failed attempts and withdrawn results with reasons. Keep proposed models conditional. Check dimensions, signs, limits, forbidden inputs, units, frames and system boundaries.
5. Read related/ as pinned input. Do not initialize nested modules recursively, run upstream scripts by default, change sibling repositories or promote their hypotheses into evidence. Never run fork initialization over this repository.
6. Use templates/PAPER.md and templates/PLAN.md. Every manuscript ends in model-specific equations or an explicit obstruction. Place references before this last section. Supply source, PDF, PNG/SVG, registry, graph and verification. Retain the previous revision in Git.
7. For P001 registry changes run python tools/check.py --write, inspect the atlas diff and rerun checks. Regenerate affected figures and inspect all PDF pages. Checks cover hand-coded identities, not arbitrary TeX or physical truth.
8. End each session by updating HANDOFF.md with exact commands, changed IDs, unresolved questions and one next action. Cite commit IDs for upstream inputs. Report work honestly and leave scientific acceptance to the author.

Do not turn every question into a software project. A short proof that eliminates a model is sufficient progress.

## Findings and publication

For each research turn, append the evidence IDs to FINDINGS/EVIDENCE.md and maintain the reader-facing index in FINDINGS/README.md. Document each substantive finding in English with its assumptions, derivation or counterexample, scope, source pins, evidence links and reproduction command. Preserve corrections and open questions. Verify links and checks, commit the reviewed work and push the current research branch to origin under the owner's standing instruction. Confirm the remote commit and report any failure. Keep source labs read-only.

## Formula batch workflow

For research turns use [the batch guide](docs/BATCHES.md) and [formula board](docs/FORMULA-BOARD.md). Coordinate five linked targets per turn, with small workers (prefer Luna High), parallel batches and independent review. Preserve rejected attempts and corrections. Record the next graph and measured throughput in the handoff. Treat 10× as a benchmark goal. A queue candidate requires scientific review before it becomes evidence.

Use [the comparison guide](docs/RESEARCH.md) and [ranked questions](docs/NEXT-FIVE.md) before freezing the next plan. Review the premise differences, source units and any substitutions. Update docs/research-priorities.json after adjudication, regenerate the board and run python experiments/B02/check.py. Use a separate research protocol for new physical claims.
