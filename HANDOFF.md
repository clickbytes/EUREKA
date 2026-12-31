# Current checkpoint · 2026-12-26

[Session 80 · A ceiling from the first minutes](FINDINGS/session-80.md) · [P190](papers/P190/paper.pdf) · [decision 31](docs/roadmaps/DECISIONS.md) · last section below

[Session 79 · View from the top](FINDINGS/session-79.md) · [decision 30](docs/roadmaps/DECISIONS.md)

[Session 78 · Finite composition tests](FINDINGS/session-78.md) · [P189](papers/P189/paper.pdf) · last section below

[Session 77 · A unique range and the terrestrial sensitivity limit](FINDINGS/session-77.md)

[Session 76 · STO-Atlas, twenty measurement paths and the matched scalar rival](FINDINGS/session-76.md)

[Session 75 · Four readings fit, the fifth excludes one field](FINDINGS/session-75.md) · [P188](papers/P188/paper.pdf) · [Two finite N12 laws](experiments/R586/NOTES.md) · [Measured margin](experiments/R577/NOTES.md)

[Fundamental reconstruction program](docs/FUNDAMENTAL-RECONSTRUCTION.md) · main direction · [Results](reconstruction/README.md) · [Session 28](FINDINGS/session-28.md) · [Session 27](FINDINGS/session-27.md) · [Session 26](FINDINGS/session-26.md) · [Session 25](FINDINGS/session-25.md) · [Session 24](FINDINGS/session-24.md)

[Next 30 minutes · R216](docs/STO-R216-30-MIN.md) · [Queued findings audit](docs/FINDINGS-AUDIT-NEXT.md) · [Atlas by subject](docs/STO-FORMULA-TREE.md#subject-areas)

[Session 23 · Sharing patterns and finite-window clocks](FINDINGS/session-23.md) · [P105](papers/P105/paper.pdf) · [S4 note](docs/STO-S4-TRANSFER.md) · [R216 plan](experiments/R216/PLAN.md)

[Session 22 · Overlapping windows](FINDINGS/session-22.md) · [P103](papers/P103/paper.pdf) · [P104](papers/P104/paper.pdf) · [R214 plan](experiments/R214/PLAN.md)

[Session 21 · Two windows and their union](FINDINGS/session-21.md) · [P102](papers/P102/paper.pdf) · [R212 plan](experiments/R212/PLAN.md)

[Session 20 · Findings review](FINDINGS/session-20.md) · [Review index](FINDINGS/REVIEW.md) · [R211 plan](experiments/R211/PLAN.md)

[Session 19 · One calibration](FINDINGS/session-19.md) · [P101](papers/P101/paper.pdf) · [R200 · Next plan](experiments/R200/PLAN.md) · [Replay and next action](#2026-12-23--session-19--r199)

[Session 18 · Clock histories](FINDINGS/session-18.md) · [P100](papers/P100/paper.pdf)

[Session 17 · Thermal clocks](FINDINGS/session-17.md)

[Session 16 · STO formula atlas](FINDINGS/session-16.md)

## Previous checkpoint · 2026-12-22

[Session 15 · Duration, aperture and phase anchors](FINDINGS/session-15.md)

[Session 14 · Compensated inertia](FINDINGS/session-14.md)

[Session 13 · Inertia and finite transfer](FINDINGS/session-13.md)

[Session 12 · Fundamental energy response](FINDINGS/session-12.md) · [Ranked follow-up](docs/NEXT-FIVE.md)

[Session 11 first batch](FINDINGS/session-11.md) · [Current queue](docs/NEXT-FIVE.md)

Start with [Session 10](FINDINGS/session-10.md), [P096](papers/P096/paper.pdf) and the [next five](docs/NEXT-FIVE.md). See the last section for replay and the first action.

Previous checkpoint [Session 09](FINDINGS/session-09.md), [P094](papers/P094/paper.pdf), [P095](papers/P095/paper.pdf) and the [next five](docs/NEXT-FIVE.md). R145 passed the full baseline. See the last section.

Previous start: [Session 07](FINDINGS/session-07.md), [P093](papers/P093/paper.pdf) and the last section below. The earlier checkpoints are historical.

Historical work through R121 and P074 follows. Start with [the fourth session](FINDINGS/session-04.md), [its validation record](experiments/R120/audit/RUN-001.md) and [the next five questions](docs/NEXT-FIVE.md). Earlier session notes below are retained as history. The last section gives the current handoff.

## Historical start · R00 to R01

**Next task:** independently reproduce the P001 pilot, then freeze [R01](experiments/R01/PLAN.md) before deriving the two-pulse result. No past chat is required.

## Session start

Read [AGENTS.md](AGENTS.md), check git status, record HEAD and follow the [setup](README.md#reproduce-the-integrated-checks). Run the following in the configured environment.

~~~sh
git rev-parse HEAD
python -V
python -c "import sympy; print(sympy.__version__)"
python tools/check.py --pins
~~~

For the pilot expect six PASS lines for newton, root, norm, offset, log and series, plus the gitlink check. At z=2 expect R about 2.236068, L about 2.325003 and the logarithmic norm about 1.086917. Recompute the coefficients independently, for example by expanding velocity and integrating. Record the commands and any disagreement. Inspect the PDF and compare each formula to the registry.

## State of the work

- P001 revision 1 is an exploratory working paper. The root and logarithmic example come from SEED. The variable-curvature exercise highlights energy-zero ambiguity. No empirical model comparison has been executed.
- Atlas generation and six symbolic checks work for P001 only. The graph checks parent ordering. It cannot certify the physics, read LaTeX or independently parse the registry expressions.
- The [run record](experiments/R00/RESULTS.md) gives the tested environment. External repositories are pinned inputs, never required for the local symbolic checks.
- No R01 run has been executed. Keep historical reconstruction and independent modern consistency checks separate. Do not silently use U=mc² in a proof of that relation.

## First deliverable for the next agent

On research/R01-premises write an independent reproduction log, a per-arm premise table and a plan commit with the stopping rule and tolerance. Record that SHA in the subsequent run log. Then execute A–D and prepare P001 revision 2 with explicit derivations and a final comparison sheet. If B lacks a transfer law, say so. Preserve negative results and update this handoff. Leave unrelated labs untouched.

## Session note · 2026-12-21 · repository orientation

Inspected the repository at `1e3822096204fd69810eeb9e099c53e5a6904ec5` on `main` for an overview. The working tree was clean at session start. Commands for the environment and pilot check:

~~~sh
python -V
python -c 'import sympy; print(sympy.__version__)'
python tools/check.py --pins
~~~

Full output:

~~~text
Python 3.13.5
1.13.3
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
z=2: R, L, L norm 2.23606797749979 2.3250027473578645 1.0869165621356836
PASS gitlinks
~~~

Exit code 0. No check failures. The available environment differs from the documented Python 3.11/3.12 and pinned SymPy 1.14.0. All 12 optional submodule checkouts are uninitialized, with their gitlinks matching `docs/pins.json`. No scientific IDs changed. R01 remains a draft and no independent reproduction or experiment was executed in this orientation session. Next action: independently reproduce P001 in the documented environment before freezing R01.

## 2026-12-21 · P001 source review

At EUREKA 1e3822096204fd69810eeb9e099c53e5a6904ec5, ran:

~~~sh
git submodule status
git -c submodule.recurse=false submodule update --init -- related/SEED related/SEED-G
git submodule status
rg -n 'norm|negative control|Negative control|postulate' related/SEED/docs/dispersion-control.md
rg -n 'SEED|graph' related/SEED-G/README.md | head -5
python tools/check.py --pins
~~~

Initially 0/12 checkouts. Now SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322 and SEED-G 82e26171e497316cfe1476108a5b18db5456cf46 match their pins. Ten remain uninitialized. Python 3.13.5 and SymPy 1.13.3, exit 0, no failures.

~~~text
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
z=2: R, L, L norm 2.23606797749979 2.3250027473578645 1.0869165621356836
PASS gitlinks
~~~

SEED already supplies the norm argument and the logarithmic counterexample. SEED-G provides methodological context. No IDs changed. The independent physical motivation for A06 remains open. Next action: reproduce P001 from the velocity expansions in the documented environment before freezing R01.
## Current run · 2026-12-21

Starting main 1e3822096204fd69810eeb9e099c53e5a6904ec5. Preserved the two prior local session notes. Publication checkpoint 0b62cae114fac8aea5e7f0e09a8c8654f92d3628. Working papers P001@2 (D02, F06–09, A08–11), P016@1 (F01–03), P017@1 (F01–05), P018@1 (D01, F01–04). The author requested standard speed, so P017 uses ds/dt and retains the path integral as a check. See [FINDINGS](FINDINGS/EVIDENCE.md) for E-001–005, failures, open questions and evidence paths. See [source log](docs/SOURCES.md) for all six pinned input SHAs. No remote publication. No nested initialization.

~~~sh
git status --short --branch
git rev-parse HEAD
git submodule status
python -V
python tools/check.py --pins
git switch -c research/R01-premises
~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3.12 -m venv .venv
. .venv/bin/activate
export PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override:$PATH"
python -m pip install -q -r requirements.txt matplotlib
git submodule update --init -- related/SPECIAL-THEORY-OF-OBJECTIVITY related/time-matters related/MATTER related/SIRA
python experiments/R00/reproduction/check.py
python experiments/R01/check.py
python experiments/R60/check.py
python experiments/R61/check.py
python experiments/R61/extension/check.py
python experiments/R61/plot.py
python experiments/R62/check.py
python experiments/R63/check.py
sh tools/render.sh
python tools/check.py --write
git diff -- atlas/README.md
python experiments/R64/check.py
python tools/check.py --pins
~~~

Initial system Python 3.13.5 / SymPy 1.13.3 passed the original suite as recorded above. Research environment Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.11.2, Tectonic 0.17.0, Poppler 25.03.0. Full final check output:

~~~text
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
z=2: R, L, L norm 2.23606797749979 2.3250027473578645 1.0869165621356836
PASS reproduction
PASS R01
PASS R60
PASS R61
PASS R61E
PASS R62
PASS R63
PASS gitlinks
~~~

R64 rejected all four negative fixtures. Visually inspected 4+3+5+5 pages via pdftoppm and contact sheets plus changed pages. Final render had no TeX warnings. Verified SVG parsing, PNG signatures, final page labels and eight run-log plan hashes. Scientific acceptance and literature priority remain open. Next action: freeze an independent protocol for sharp proper-time bounds with both endpoint speeds zero and bounded proper acceleration. R65 is a separate proposed method benchmark, unexecuted.

## Next-turn graph · 2026-12-21

[R66 five-target plan](experiments/R66/PLAN.md) is prepared at the
6272712ba954c89f4e0382c1f8d0868c37df7fd3 research checkpoint.
It links proper acceleration, reachable distance, extremal proper times,
and a transfer to gradient-constrained peak pressure. Next action:
freeze detailed protocols and execute R66/T01–T05 in dependency order.
The recurring five-target workflow is recorded in METHODOLOGY.md.
No scientific equation IDs changed in this planning session.

Commands: git status --short --branch, git log -3 --oneline,
git submodule status, .venv/bin/python -V,
.venv/bin/python -c 'import sympy;print(sympy.__version__)',
.venv/bin/python tools/check.py --pins. Python 3.12.16 and SymPy 1.14.0.
All 14 check groups passed, including gitlinks. Six source submodules
remain checked out at their recorded pins. No test failures.

## Coordinated session · R66 checkpoint

Plan d168db3. Three high-reasoning gpt-6-luna agents completed five targets.
P019/F01–F05, E-006, new R66 tests and cross-paper links. Commands:
`.venv/bin/python experiments/R66/check.py`,
`.venv/bin/python experiments/R66/plot.py`,
`.venv/bin/python tools/check.py --write`,
`.venv/bin/python tools/check.py --pins`,
`.venv/bin/python experiments/R64/check.py`,
`tectonic paper.tex` in papers/P019 and Poppler last-page renders.
All checks passed. Four pages inspected. See R66/RUN-001.md and
COORDINATION.md for evidence and pinned source references. Next graph:
[R67](experiments/R67/PLAN.md), frozen at 7c6c09a.

## Coordinated session · R67–R70 checkpoint

R67–R70 each completed five formula targets, P020–P023/F01–F05,
E-007 through E-010. Three Luna high agents coordinated per batch.
See each RUN-001.md and results.txt, and atlas/UPSTREAM.md for direct
pinned source comparisons. Commands for each Rnn: .venv/bin/python
experiments/Rnn/check.py; .venv/bin/python tools/check.py --write;
.venv/bin/python tools/check.py --pins; tectonic paper.tex in its paper
directory and Poppler PNG/SVG last-page renders. R69 internal residual
coefficient corrected after review, nonunit-radius check added.
R70 thermal countermodel strengthened to locally EOS-consistent gas.
No remote publication. Next graphs R71 (3fe9aff) and R72 (1ecf525).

## One-hour coordinated session · final handoff

Research branch research/R01-premises, start 56ca217. R66–R84,
P019–P037 and E-006–E-024 complete, 19 five-target iterations.
See RESEARCH-SESSION-2026-12-21.md for cross-repository comparisons,
source pins, graph and paper links. Three Luna high agents coordinated.
Source repositories checked read-only at pins; mass-confusion and
objectivity initialized nonrecursively at pinned revisions. No push.
Commands: git status --short --branch; git submodule status;
.venv/bin/python -V; .venv/bin/python tools/check.py --pins;
.venv/bin/python experiments/Rnn/check.py (R66 through R84);
.venv/bin/python tools/check.py --write;
.venv/bin/python experiments/R64/check.py; tectonic paper.tex in each
P019–P037; pdfinfo, pdftocairo final PNG/SVG, and page renders inspected.
Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0, Tectonic 0.17.0.
Unresolved: physical/novelty acceptance, certified independent empirical
validation, coupled cosmology, source review of the SIRA pressure guard,
and operational clock calibration. Next independent graph R85 proposed,
unexecuted, with five source-linked targets. Freeze its detailed plan
before testing. See individual runs for corrected draft errors.

Final full suite passed 33 groups including gitlinks. R64 rejected all four
invalid fixtures. Full output saved in RESEARCH-SESSION-2026-12-21.md.

## Findings publication

At 5676430, Python 3.12.16 and SymPy 1.14.0, ran
`.venv/bin/python tools/check.py --pins`. All 33 groups passed with the
same output as the final check in RESEARCH-SESSION-2026-12-21.md.
Created [FINDINGS](FINDINGS/README.md) with notes for E-012/E-014,
E-018, E-020 and E-024. Existing evidence IDs and pinned sources apply.
The owner requested ongoing documentation and research-branch pushes.
Publish with `git push --set-upstream origin research/R01-premises`
and verify with `git ls-remote --heads origin research/R01-premises`.
Next action is to freeze the R85 protocol, including the open question of
how transition sensitivity could depend on an integrated stress trace.

## R85 · Planning and integration

Merged research/R01-premises through ab59254 into main by fast-forward.
Frozen [R85 protocol](experiments/R85/PLAN.md) at bcda374938f823e67443dd786b55143734a3c209.
The five targets continue P037 and compare STO, Objectivity and time-matters.
No experiment executed for R85. P038 is a candidate. The open question is
whether any trace contrast reaches a calibrated transition after confinement.

Commands included `git fetch origin`, `git switch main`,
`git merge --ff-only --quiet origin/research/R01-premises`, `git push origin main`,
`git switch -c research/R85-trace-clocks` and `.venv/bin/python tools/check.py --pins`.
At ab59254 with Python 3.12.16 and SymPy 1.14.0, all 33 groups passed with
the same output recorded in RESEARCH-SESSION-2026-12-21.md. Documentation
checks include local plan links and `git diff --check`. Publish via
`git push -u origin research/R85-trace-clocks` and fast-forward main.
Next action for the execution turn is to record the protocol SHA and input
hashes, then launch T01–T04 under the assignments in the plan.

## Second coordinated hour · R85–R100

Started 10:44:33 UTC, baseline ba401df, research branch research/R85-trace-clocks. Sixteen completed five-target turns, P038–P053 and E-025–E-040, eighty formula targets. Three Luna High agents carried out disjoint tasks and coordinated review. [Second session report](RESEARCH-SESSION-2026-12-21-02.md), [findings](FINDINGS/README.md), [registry atlas](atlas/README.md). Eight source labs remained initialized at their original pins, four optional modules uninitialized; all upstream hypotheses conditional, no upstream edits. Commands per turn: .venv/bin/python experiments/Rnn/check.py; .venv/bin/python tools/check.py --write --pins (or equivalent distinct invocations); .venv/bin/python experiments/R64/check.py; tectonic paper.tex in each new paper directory, pdfinfo, pdftocairo final PNG/SVG, pdftoppm all page review. Python 3.12.16, SymPy 1.14, mpmath 1.3, Tectonic 0.17, Poppler 25.03. Explicit failures and corrections retained in evidence. No empirical or novelty acceptance. Next independent graph [R101](experiments/R101/PLAN.md): emission reachability, order and phase/clock calibration. It is proposed and unexecuted; freeze detailed protocol before tests.
Final integrated suite passed 49 groups and all four R64 negative fixtures before revision-only display/domain corrections P047/P048/P049. A subsequent full rerun hit process timeout; final direct atlas/pin validation and R94–R96/R64 reruns passed. See R100/RUN-001.md and final logs. 67 findings links and 16 complete manuscript packages verified. Read second session report for the source-specific findings and correction history.

## Findings directory and research priorities

Base 301828a, Python 3.12.16. Moved all notes and the E-001–040 register to [FINDINGS](FINDINGS/README.md). Historical R85 plan retains its original path spellings. No new evidence IDs. Checked 210 local Markdown links across the directory, README, handoff and session report with Python pathlib. All resolved. The full rerun of `.venv/bin/python tools/check.py --pins` completed with exit 0 (49 groups), resolving the earlier timeout. Output matches the following record.

<details><summary>Integrated run</summary>

~~~text
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
z=2: R, L, L norm 2.23606797749979 2.3250027473578645 1.0869165621356836
PASS reproduction
PASS R01
PASS R60
PASS R61
PASS R61E
PASS R62
PASS R63
PASS R66
PASS R67
PASS R68
PASS R69
PASS R70
PASS R71
PASS R72
PASS R73
PASS R74
PASS R75
PASS R76
PASS R77
PASS R78
PASS R79
PASS R80
PASS R81
PASS R82
PASS R83
PASS R84
PASS R85
PASS R86
PASS R87
PASS R88
PASS R89
PASS R90
PASS R91
PASS R92
PASS R93
PASS R94
PASS R95
PASS R96
PASS R97
PASS R98
PASS R99
PASS R100
PASS gitlinks
~~~
</details>

Next action — freeze a separate finite-scan protocol for E-036–038. Can equal-flux, equal-stress beams defeat angular band estimation under bounded noise? R101 remains proposed.

## B01 · Persistent formula workflow

Engineering only. No scientific IDs changed. Use [the batch guide](docs/BATCHES.md), [five-start board](docs/FORMULA-BOARD.md) and [B01 log with commands, versions and disputed review](experiments/B01/RUN-001.md). Plan 50f79ee, amendment c6dffe1. The source pins are embedded in the pilot export. Local queue data lives in .eureka, and committed exports carry review history. Registry search, dependency impact, manual agents and executable dispatch cover the atlas. Automatic symbolic execution currently covers P001/F02 only. All 49 existing groups and the focused queue checks passed.

Next action — freeze a mixed five-operation protocol for small workers with independent review and a serial baseline. Measure time through adjudication. Keep the finite-scan question and R101 open. The 10× research-throughput target is unverified.

## B02 · Formula analysis

Engineering protocol cf08daf, implementation 650766a. [Run record with exact commands, source pins, controls and corrections](experiments/B02/RUN-001.md). All 49 existing groups and B01/B02 checks passed. No evidence IDs changed. [The next five](docs/NEXT-FIVE.md) rank ten curated questions. The graph covers all 199 equations. Symbolic comparisons cover four translations. Source comparison covers four anchors.

Next action — freeze a dedicated experiment on P050/F05. Can a calibrated smooth angular acceptance have a stable interval under finite noisy scans when flux and stress are fixed? Preserve R101 as a separate proposal. Reassess scheduling scores after review.

## Third session · R101–R110

[Summary](FINDINGS/session-03.md). Base 4f765ad, results 1689fb8, 18f08a3, fb028c4. P054–P063, E-041–050. Eight initialized labs at docs/pins.json. Python 3.12.16. Ran .venv/bin/python tools/check.py --pins on baseline and through R106 (55 passes on eac7ad2 after linking pinned source inputs into the temporary checkout, first attempt lacked R76 scales.csv). Ran .venv/bin/python experiments/R107/check.py through R110 individually and R64, B01, B02 checks. B02 required committing registries first and passed on retry. Updated atlas via tools/atlas.py render. All FINDINGS file links resolve. The subsequent [combined run](experiments/R110/integrated.txt) passed all 59 groups. Next action is the R111 subset-order graph. R112 also proposed. See run records for source pins, corrections and limits.

## Third session audit

Scientific baseline b8bec14, documentation 3295391. The [study index and verification record](FINDINGS/session-03.md) cover E-041–E-050, P054–P063 and R101–R110. Ran `.venv/bin/python -u tools/check.py --pins`, `.venv/bin/python experiments/R64/check.py`, `.venv/bin/python experiments/B01/check.py` and `.venv/bin/python experiments/B02/check.py`. All passed. Updated the setup requirements and refreshed [the board](docs/NEXT-FIVE.md) using `.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md`. The ranking reflects coordinator judgment. Next action is to execute [R111](experiments/R111/PLAN.md) under a detailed frozen protocol. R112 remains proposed.

## Fourth session · R111–R121

21 December 2026 on research/R111-observables, base a5e826b. [Working papers, experiments, results, caveats and commit index](FINDINGS/session-04.md). P064–P074 at revision 1, E-051–E-061. The P057 banner now agrees with its existing revision 1. Eleven five-formula packages extend the atlas to 304 formulas in 60 working papers. R111 and R112 reuse the pre-existing plans with separate execution freezes. R116 gained an independently frozen sharpness supplement. R120 includes the bounded closure search and correction. R121 was selected after the R116 comparison.

Scientific and scheduling snapshot 9bdd8aa, report 1833262, [audit archive](experiments/R120/audit/RUN-001.md) ecfb1a4. Commands from the repository root included

~~~bash
git status --short --branch
git rev-parse HEAD
git submodule status
.venv/bin/python -V
.venv/bin/python -u tools/check.py --pins
for n in {111..121}; do .venv/bin/python "experiments/R$n/check.py"; done
.venv/bin/python experiments/R116/direct/check.py
.venv/bin/python experiments/R120/closure/check.py
.venv/bin/python experiments/R120/audit/check.py
.venv/bin/python -u tools/check.py --write --pins
.venv/bin/python -u tools/check.py --pins
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R64/check.py
.venv/bin/python experiments/B01/check.py
.venv/bin/python experiments/B02/check.py
git diff --check a5e826b..HEAD
~~~

Baseline 59 PASS groups. Both combined runs returned 70 PASS groups with identical output. All new PDFs were rendered with Tectonic and inspected via Poppler. Both final-sheet formats were byte-checked against fresh exports. Checkers validate selected controls and provenance. No scientific acceptance, empirical result, literature priority or throughput speedup is asserted.

The eight initialized labs stayed pinned. SEED 04680c8c, SEED-G 82e26171, SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868, time-matters 4ba43553, SIRA c3aba9c3, MATTER bd4b4f2e, mass-confusion 81f9c6d0 and objectivity fa10bc3c. [Full SHA list](docs/pins.json). Only relevant sources were used. The four optional uninitialized labs remained untouched.

**Next action.** Check free IDs and freeze one test of P074/F05 with a common exact value of the mean Lorentz factor above the feasibility threshold. Can a modified four-atom pair preserve that value, the two speed moments and a two-fifths lower bound simultaneously? The equal-budget construction alone does not settle it. Other open questions include a realizable coherent reference, finite sensor gains and a complete source plus receiver transfer. Keep the angular-to-speed mapping conditional.

Post-merge verification at 7c30741 used [a separate local clone](experiments/R120/audit/RUN-001.md#replication-from-the-merged-revision). All 70 integrated groups and the independent publication checks reproduced the archived outputs byte for byte with the same environment and eight verified pinned inputs. The follow-up commit changes documentation only. The exact mean gamma question remains the next action.

## B03 · Transformation throughput analysis

[Analysis, example and next graph](FINDINGS/formula-throughput.md) and [full run record](experiments/B03/RUN-001.md). Source 1f878a0, plan 413fb6a, supplement d92a589, domain correction 6cf92bf, measured results 965f355. STO 27f8d868 and time-matters 4ba43553 are pinned context. No source labs, scientific registry, rankings, production adapter or checker changed. The 70-group baseline passed in 167.366 s. Paired medians showed 2.87× for five P001 controls, 3.77× for six normalized comparisons, 2.49× for the eleven recent scripts and 3.31× for the five-step energy family. These are known computation workloads. New reviewed results per hour remain unmeasured.

~~~sh
.venv/bin/python -u tools/check.py --pins
.venv/bin/python experiments/B03/history.py
.venv/bin/python -u experiments/B03/benchmark.py
.venv/bin/python -u experiments/B03/chain.py
.venv/bin/python experiments/B01/check.py
.venv/bin/python experiments/B02/check.py
~~~

Next engineering action is to freeze a paired review-throughput experiment with equivalent task difficulty, explicit second operands and adjudication time. The separate scientific question about P074/F05 and exact gamma remains open. The B03 test harness is a local example and does not expand the production runner.

## Current handoff · analytical research · 21 December 2026

Branch research/B04-transforms, base 524b1b8. Preserve the signed clock scope separately from the positive registry. The owner's mode change paused the former 45-minute program. R122/P075 (d606a1f, E-062) completed under abb1354, independently checked and visually inspected on all three pages. R123–R126 have no trials. Their plans are 0f2edf7 and the pre-execution R126 correction df3bd91. B04 controls and review are at 821b062. The paired median replay ratios span 3.735–3.773. No discovery-throughput estimate. [Full baseline and review](experiments/B04/RUN-001.md).

B05 plans 18ff9c6, 1ce8fc3 and b66f7bf. Registry and c atlas 1ce8fc3, inference 106f4fb, pinned sources and campaigns cb8864b, CLI and review 634df67, clock a0cfbc1 and final calibration review 8a14868. See [all upstream commit IDs](experiments/B05/sources.md), including SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 and SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868ed16cc121bd908dd641cb5859611d6a4. Earlier handoff instructions remain historical. The [analytical check](experiments/B05/checks.txt) is the default research path.

~~~sh
.venv/bin/python -u tools/check.py --analytical --pins
.venv/bin/python tools/analytical.py show P001/F09
.venv/bin/python tools/analytical.py clock
.venv/bin/python tools/analytical.py connect
.venv/bin/python tools/analytical.py atlas c
.venv/bin/python tools/analytical.py show DER.MASS.002
~~~

Earlier commands included `.venv/bin/python experiments/R122/check.py`, `.venv/bin/python experiments/B04/benchmark.py`, `.venv/bin/python experiments/B04/check.py`, `.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md` and `.venv/bin/python experiments/B02/check.py`. The unfiltered baseline ran before the mode switch. The analytical suite checks source metadata, symbolic assertions and the atlas. It omits legacy numerical studies.

~~~mermaid
flowchart LR
 A[A01 Rest energy genealogy] --> B[A02 Origins of c squared]
 B --> C[A03 Shared relativistic factors]
 C --> D[A04 Eliminate time]
 D --> E[A05 Eliminate mass]
~~~

Next action is to freeze A01 on P001/F08 and F09. Separate energy differences from the absolute normalization and classify which derivations share premises. Leave scientific acceptance to the author. Manual source mapping, calibration, novelty review and formal verification remain open. No upstream writes or live SEED-G synchronization.

## Session 06 · 2026-12-21 · research/A01-analytical

Baseline b74aa41. Python 3.12.16 and SymPy 1.14.0. [E-063–075](FINDINGS/EVIDENCE.md) list plan and result commits for R127–139 and P080–092. B06 plan 38b7ce0 and export dd03646. Campaign links c30cd57 and board 4acb25a. The [session report](FINDINGS/session-06.md) links individual logs, corrections and source boundaries. See [pins](docs/pins.json) for full SHAs. Initialized ASAP fb888a5, AVED d0c3abf and DFID 77cd3e7 at gitlinks. Eleven physics checkouts available. Optional research-boilerplate absent.

~~~sh
git status --short --branch
git submodule status
.venv/bin/python -u tools/check.py --analytical --pins
PYTHONPATH=/tmp/a01-jsonschema .venv/bin/python experiments/B06/check.py
.venv/bin/python tools/research.py board
.venv/bin/python experiments/B02/check.py
~~~

All passed. [B06](experiments/B06/RUN-001.md) gives the temporary dependency install. The analytical switch excludes legacy simulation paths. Reviewed 36 rendered pages across 13 working papers with 65 equation records. For each paper run Tectonic on paper.tex from its directory, then use Poppler to render the last page as PNG and SVG. Registry and TeX correspondence still requires review. Earlier proposed statuses are historical. The five displaced questions remain in docs/deferred-priorities.json.

Next freeze a new protocol for P092/F04. Keep one shared uncertain rest reading across all losses and derive the feasible inertia interval with bounded energy and detector errors. Whether a finite upper bound survives near the lower ratio endpoint is open here.

## Session 07 · 2026-12-21 · research/session-07

Local branch from 639f62d1fdd44cf8b1db9395e2ee8a09959996c7. No push, merge, PR or upstream writes. [Session report](FINDINGS/session-07.md), [sources](FINDINGS/session-07-sources.md), [plan/result hashes for E-076–080](FINDINGS/EVIDENCE.md) and [full input SHAs](experiments/R140/baseline.txt). Python 3.12.16 and SymPy 1.14.0. All physics checkouts already present. research-boilerplate remains optional. P093 combines R140–141, with graph and extra tests at 1cfac07. R142–144 are notes with proofs and exact checks. Constant atlas b0a7ca0, priorities 67cc35e, analytical inclusion and ranking correction 9aca579. Incoming questions preserved in docs/session-06-priorities.json.

Run from repository root in analytical mode. The first analytical check and board comparison also ran before edits. For the fresh graph dependency use the configured environment.

~~~sh
git status --short --branch
git rev-parse HEAD
git branch -a
git submodule status
.venv/bin/python -V
.venv/bin/python -m pip list
.venv/bin/python -u tools/check.py --analytical --pins
.venv/bin/python tools/research.py board | diff - docs/NEXT-FIVE.md
for id in 127 135 139 140 141 142 143 144; do .venv/bin/python "experiments/R$id/check.py"; done
.venv/bin/python -m pip install 'jsonschema==4.25.1'
.venv/bin/python experiments/B06/check.py
.venv/bin/python experiments/R141/graph.py
.venv/bin/python experiments/B02/check.py
git diff --check 639f62d HEAD
~~~

[Audit outputs](experiments/R141/audit) cover the integrated replay, two graph checks and B02. For regeneration run `.venv/bin/python experiments/R141/graph.py --write`, the [constant commands](docs/ANALYTICAL.md#session-07--parameter-views), `.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md` and `.venv/bin/python tools/check.py --analytical --write --pins`. P093 used the following single-directory equivalent of tools/render.sh with Tectonic from the local runtime and Poppler.

~~~sh
(
  cd papers/P093
  tectonic paper.tex
  n=$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')
  pdftocairo -f "$n" -l "$n" -singlefile -png -r 180 paper.pdf final-equations
  pdftocairo -f "$n" -l "$n" -svg paper.pdf final-equations.svg
)
pdftoppm -scale-to 860 -png papers/P093/paper.pdf /tmp/review
~~~

Open issues include calibration of Q, a transfer dynamics for nonunit slopes, regularity beyond finite observations and a consistent gravitational boundary. No priority claim or external scientific review. Next freeze a protocol for [the first question](docs/NEXT-FIVE.md). Allow an unknown common additive offset in native U and derive which momentum calibrations remain distinguishable across two states. Do not infer the gaps from the mass being tested.

## Session 08 · R145 analytical notes · 2026-12-21

Base 1ed58ae, plan d4bed60. E-081 to E-085 recorded in [the evidence ledger](FINDINGS/EVIDENCE.md). Five manual packets, two AI review passes by subject group, no new paper ID. [Run record](experiments/R145/RUN-001.md) contains exact commands, controls, measured replay time, limitations and the missing checkout gate. Preserve P093 and its stated hypotheses. [Original board data](docs/session-07-priorities.json) are archived. No changes in sibling repositories.

**First action in a full checkout.** Check HEAD and active work, initialize only the required pinned dependencies, run the three commands below and B02. The partial connector replay passed R127–R145 individually but could not pass integrated B05. Preserve failures and resolve them before treating the work as integrated.

~~~sh
python tools/check.py --analytical --pins
python experiments/B06/check.py
python experiments/R141/graph.py
python experiments/B02/check.py
~~~

Then freeze the first [new question](docs/NEXT-FIVE.md) on paired measurements at P093/F03. Keep the shape ratio in R145 as a known control. Test whether a shared raw gain and nonlinear distortion can be recovered **directly from paired rows** without independent fitted shapes. Include sign and rank failures. Follow with the two-frame network, exchange reservoirs, physical wall realization and the phase test. Use free experiment IDs. Keep this branch's research notes distinct from a reviewed manuscript.

## Session 09 · 2026-12-21 · research/session-09

Source 0fcf5b308bc77e0996fe9dfa679e129dd9ec1fd3 on origin/research/session-08. Main 1ed58ae did not contain Session 08. Preserve both when reviewing. No merge requested. The [R145 replay](experiments/R146/audit/R145.md) resolved the missing-checkout question with no pin changes. [Exact inputs and versions](experiments/R146/audit/baseline.txt) include eleven clean lab checkouts. The optional boilerplate was absent.

[Session report](FINDINGS/session-09.md) · [Reading log](FINDINGS/session-09-sources.md) · [Incoming queue](docs/session-08-priorities.json) · [Evidence IDs](FINDINGS/EVIDENCE.md) · [Local feedback](integrations/feedback/session-09.md)

Manual packets and independent AI cross-review. Coordinator derived R146 and R150. Three Luna High workers covered R147, R148 and R149. Network and reservoir reviewers challenged the paired and phase proofs. The reservoir reviewer challenged network and field assumptions, the field reviewer checked the signed exchange work. The coordinator reviewed all five, extended the balance examples and tested the corrections. This is separate from author acceptance and independent physical replication.

| Record | Frozen plan | Decision |
|---|---|---|
| R146 E-086 | 58732d8 | Paired triple inverse and discrete alias |
| R147 E-087 | f213389 | Offset kernel under complementary covariance |
| R148 E-088 | 8ce58b4 | Reservoir reference ambiguity |
| R149 E-089 | 2d2d7a2 | Early transient Maxwell pair |
| R150 E-090 | cca9a7e | Independent finite phase and plateau |

Proofs 21926ab. P094 and P095 at 078fb21, updated graph and notation at 1a73f05, final radial derivative control and index 50c7e8d. Five decisions and ten registry rows in about 16 minutes from fetch at 16:16 UTC to first complete clean replay at 16:32 UTC. This includes failed checkout attempts and parallel reviews. No speedup estimate. Review overlapped execution, separate agent CPU times were not measured.

### Reproduce

~~~sh
git status --short --branch
git remote -v
git fetch origin
git branch -a --contains 0fcf5b308bc77e0996fe9dfa679e129dd9ec1fd3
git submodule status
git submodule foreach --quiet 'test -z "$(git status --porcelain)"'
bash experiments/R146/audit/replay.sh /tmp/eureka-session09-board.md
.venv/bin/python experiments/R146/graph.py
for i in 146 147 148 149 150; do .venv/bin/python "experiments/R$i/check.py" || exit 1; done
git diff --check 0fcf5b3 HEAD
~~~

The replay script runs the full analytical check with pins, R145, B02, B06, R141 graph and a regenerated board diff. Generate views using `.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md`, `.venv/bin/python tools/check.py --analytical --write --pins` and `.venv/bin/python experiments/R146/graph.py --write`. [P094](papers/P094/README.md) and [P095](papers/P095/README.md) give rendering commands. Both four-page papers were visually inspected with Poppler. Compared final pages with all ten registry records and the scope of symbolic tests. Finite propagation, graph rank generality and inference completeness rely on the proofs.

### Clean checkout audit

The first temporary filesystem filled during the large calorimeter checkout. Retried under HOME. Linking only the bin directory did not expose SymPy metadata, so a fresh venv was created in the clean copy. [Successful run](experiments/R146/audit/clean.txt) at 50c7e8d took 19.655 s including the local fast-forward check, new graph and standalone checks. Eight initialized labs cover all B05 anchors. Other pins are checked as gitlinks. No upstream scripts ran.

From a complete local source checkout the following reproduces the clean setup on a volume with sufficient space. Use only a newly created destination.

~~~sh
set -eu
source_dir="$PWD"
target=$(mktemp -d "$HOME/eureka-clean.XXXXXXXX")
git clone --quiet --local --no-hardlinks --single-branch --branch research/session-09 "$source_dir" "$target"
cd "$target"
for lab in SEED time-matters SPECIAL-THEORY-OF-OBJECTIVITY SEED-G MATTER SIRA mass-confusion objectivity; do
  git config "submodule.related/$lab.url" "$source_dir/related/$lab"
  git -c protocol.file.allow=always submodule update -q --init -- "related/$lab"
done
git submodule foreach --quiet 'test "$(git rev-parse HEAD)" = "$sha1" && test -z "$(git status --porcelain)"'
"$source_dir/.venv/bin/python" -m venv .venv
.venv/bin/python -m pip install -q -r requirements.txt jsonschema==4.25.1
bash experiments/R146/audit/replay.sh "$target/.venv/board.md"
.venv/bin/python experiments/R146/graph.py
for i in 146 147 148 149 150; do .venv/bin/python "experiments/R$i/check.py"; done
git diff --check 0fcf5b3 HEAD
test -z "$(git status --porcelain)"
~~~

Next freeze a new protocol on P094/F02. Bound the common rest-reading error and paired work errors jointly. Determine exactly when the two predicted rest values 2 and 535/372 remain separable after allowing the other rows to vary. Keep the four-row counterexample as a development control. No global branch or empirical calibration is established.

## Session 10 · 2026-12-21 · Four works and one reference

[Results](FINDINGS/session-10.md) · [P096](papers/P096/paper.pdf) · [evidence](FINDINGS/EVIDENCE.md) · [sources](FINDINGS/session-10-sources.md) · [feedback](integrations/feedback/session-10.md). Start from fccf67e75ef1f22e33cdfd82556df426aad96df9 (PR 3). The former queue is [archived](docs/session-09-priorities.json), including the five reserves retained on the board. No pins changed.

Five frozen protocols R151–155 (9ecdf2f, 2560db9, 99d67b1, e984a69, 3aabfa9), five conditional outcomes E-091–095 and one four-page working paper. The first four tracks ran in parallel. Internal reviewers challenged all five. Proofs b4c9754, P096 and atlas 8892c59, queue d8776c8, added universal check and explicit curvature restriction 06cd5aa. Roughly 16 minutes from baseline through the checked research and handoff, including review and rendering. This is a single workflow observation with no speedup estimate. The author retains scientific acceptance.

Baseline and post-change commands from the repository root with assertions on

~~~sh
git status --short --branch
git fetch origin
git submodule status
bash experiments/R151/audit/replay.sh
.venv/bin/python experiments/R151/graph.py --write
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
# Commit a changed queue before running B02.
.venv/bin/python experiments/B02/check.py
git diff --check fccf67e HEAD
~~~

[Baseline](experiments/R151/audit/baseline.txt) used the same replay wrapper from /tmp before R151 existed (16.571 s). [Clean replay](experiments/R151/audit/clean.txt) on 06cd5aa took 29.172 s. The wrapper calls [the previous script](experiments/R146/audit/replay.sh) and adds R146–155, graph checks and base diff. Python 3.12.16, SymPy 1.14.0, jsonschema 4.25.1. In a separate local single-branch clone, point submodule URLs to the original clean checkouts or use the pinned public sources. No recursive initialization. For the eight required labs do

~~~sh
git submodule update --init -- related/SEED related/time-matters related/SPECIAL-THEORY-OF-OBJECTIVITY related/SEED-G related/MATTER related/SIRA related/mass-confusion related/objectivity
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt jsonschema==4.25.1
time bash experiments/R151/audit/replay.sh
~~~

Baseline contains all source SHAs. Clean replay checked their gitlinks and every initialized checkout. No upstream scripts. B02 initially rejected an uncommitted queue and passed after commit. Removed trailing space and reduced an overfull display on P096 page 1. Built with Tectonic and Poppler per [instructions](papers/P096/README.md), inspected pages 1–4, compared final equations and registry with the proof and sign checks. The sign certificate covers the specified small work box. General projection is procedural. No physical calibration, laboratory measurement, simulation or novelty claim. Earlier draft failures and dispositions live in each RUN-001.md and REVIEW.md.

### Session 11 · next graph

~~~mermaid
graph LR
 P096_F04 --> A[Moving response errors] --> B[Near plateau with a momentum bracket]
 P094_F05 --> B
 P095_F01 --> C[Cell anchors for several gaps] --> E[Joint wedge defect]
 P095_F04 --> D[Weighted stress impulses] --> E
 P095_F05 --> E
~~~

First action after checking free IDs and freezing a protocol. At fixed shell ratio u, derive the two coefficients multiplying the near and far moving responses in the interpolated rest value. Apply independent bounded errors before optimizing over works. Test whether D still controls both inner endpoints. Keep any shared reference error single. Follow the [ranked queue](docs/NEXT-FIVE.md) for phase, allocation, time-weighted stress and finite boundary records.

## Session 11 · First batch · 2026-12-21

R156, E-096–100, plan b66da17, results c09f8d2. Five analytical arms and two internal reviews in approximately three minutes including replay. [Graph and next targets](FINDINGS/session-11.md). Input pins in [baseline](experiments/R156/baseline.txt). Previous queue in docs/session-10-priorities.json. Run bash experiments/R151/audit/replay.sh and .venv/bin/python experiments/R156/check.py. Regenerate with .venv/bin/python tools/research.py board > docs/NEXT-FIVE.md and run .venv/bin/python experiments/B02/check.py after committing. First next action is to freeze a shared drift vector for the three readings and compare its projection with independent errors. The published atlas remains at P096. R156 is a research note.

## Session 12 · Fundamental response batch

R157, E-101–105. Base 3894bb4, plan c474377, follow-up af68fbd, proof b762598. Three internal reviews with adjudications. [Proof and graph](FINDINGS/session-12.md). Prior queue archived in docs/session-11-priorities.json. Pin capture and commands in experiments/R157/RUN-001.md. Five next questions ranked on the board. First concrete action: freeze the joint reciprocal and center-of-energy observations in the general Legendre family, classify their shared solutions and distinguish a fixed reference from a velocity-dependent integration function. The formal countermodel J has no established apparatus. Keep the notes conditional until the comparison is complete.

Second follow-up 5315553 (plan), 1c0326f (proof), E-106. The reference curve plus incremental momentum and heat data now reconstruct the full Legendre family. The revised first action is to test finite reference readings against a smooth velocity bump and derive a certified interval bound under an independently stated regularity constraint. Then compare finite transfer averages for state-dependent A(U). The full earlier queue is preserved in the archive.

## Session 13 · 2026-12-22

R158, E-107–111. [Results and graph](FINDINGS/session-13.md), [review and pins](experiments/R158/RUN-001.md). Five arms plus three amendments in one analytical batch. Previous priorities in docs/session-12-priorities.json. Run bash experiments/R151/audit/replay.sh and .venv/bin/python experiments/R158/check.py. Regenerate with .venv/bin/python tools/research.py board > docs/NEXT-FIVE.md and run .venv/bin/python experiments/B02/check.py after commit. First action is to bound the effect of correlated timing errors on both coordinates of the three-work estimator. Then bound the two-speed chord gap for a regularity-limited transition. Physical realization of the additive stress ledger and empirical limits on J remain open.

## Session 14 · 2026-12-22

R159, E-112–116, five analytical arms, three follow-ups and two internal reviewers. [Graph and proofs](FINDINGS/session-14.md). [Commands, source revisions and limitations](experiments/R159/RUN-001.md). Prior queue archived in docs/session-13-priorities.json. Run bash experiments/R151/audit/replay.sh and .venv/bin/python experiments/R159/check.py. Regenerate with .venv/bin/python tools/research.py board > docs/NEXT-FIVE.md then run .venv/bin/python experiments/B02/check.py after committing. First next action is to freeze paired opposite velocities and derive the conditions under which reversing the apparatus removes a momentum zero. Preserve unknown timing and transverse boundary terms. Test fourth-speed residuals before interpreting a fitted curvature.

## Session 15 · 2026-12-22 UTC

Start with [the synthesis](FINDINGS/session-15.md), [P097](papers/P097/README.md) and [P098](papers/P098/README.md). Work started 07:31:51 UTC on research/session-15 at 2c476d3433fe888184279cbb9afbaa1fa399c2cd. Ten protocols R160–R169, E-117–E-126 and two working papers reached the clean replay by 08:25:51 (54 minutes including reviews and rendering). These are not ten independent discoveries or evidence of a speedup. Remote verification and final checks follow the measured research interval. The [incoming queue](docs/session-14-priorities.json) and five deferred rows are preserved.

### What changes the inference

One history and a bound on local exchange matter as much as speed. P098 excludes a nonzero exact apparent B,J when b+cT/(2R)≥1 in the smooth static-total class. Critical finite separation fails for sufficiently small B=J/2 along one axis with freely varying total profile. [R168](experiments/R168/speed.md) adds an independent exchange budget. Its 300 midpoint times include nominal speed normalization and the expanded slab. [R169](experiments/R169/anchor.md) finds a two-beat fold. A calibrated transfer plus one beat can instead be strictly monotone. This last result assumes a canonical Hamiltonian and a phase generator, neither implied by tensor data. No experiment or priority claim.

### Verification

From the repository root with Python assertions enabled use

~~~sh
git status --short --branch
git submodule status
bash experiments/R160/audit/replay.sh
.venv/bin/python tools/research.py board | diff -u docs/NEXT-FIVE.md -
git diff --check 2c476d3433fe888184279cbb9afbaa1fa399c2cd HEAD
~~~

The replay wraps the R151 and R146 audit commands including tools/check.py --analytical --pins, B02, B06, all three older graph checks and the R162 graph. The analytical runner executes R160–R169. No recursive initialization or upstream code. Python 3.12.16, SymPy 1.14.0, jsonschema 4.25.1. See [baseline](experiments/R160/audit/baseline.txt) and [clean run](experiments/R160/audit/clean.txt). The initial B02 board update failed its committed-priorities guard. Commit 462131f fixed the prerequisite. The initial local clone hit a cross-device hardlink failure. A second attempt was stopped before the 16 GB source checkout exhausted tmpfs. The successful clone used the home filesystem, the current environment via an untracked .venv symlink, and eight local pinned clones. The only untracked path after replay was that symlink. The full run at 81bed8f took 50.631 s. Source pins are in both logs. All changes to other labs are excluded.

Core commits include ab1f479 (channels), c539b99 (shells), 2f3ff80 (support), 0083c4a (P097), e1ecec3 (source), b44f9e3 (moment hierarchy), d5bc7d9 (threshold), cd737af (finite weights), 7471afa (critical closure), a0a13a1 (P098), 81bed8f (calibrated midpoint test) and f7a01b3 (phase). The [graph](integrations/feedback/session-15.seed-g.json) compares SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322 with SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868ed16cc121bd908dd641cb5859611d6a4. R160 and R169 use time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1.

### First action for session 16

Read the [ranked graph](docs/NEXT-FIVE.md). Verify identifiers before freezing a new protocol. Start with the R169 pair at U₁=81/70 J, U₂=151/70 J. Use one raw momentum zero, one speed calibration and an independent unwrapped beat. Derive a joint admissible interval for the absolute anchor at two transfer speeds. Do not import a zero stress correction or a phase coupling by default. Keep the three-beat global question, slow spatial tails, material dynamics and simultaneous angular coverage open.

### 2026-12-23 · Planning only

[Draft STO formula tree](docs/STO-FORMULA-TREE.md) at EUREKA base 5da082d203f21982810a5dfd20c126dfd6e72bc3, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. No research IDs changed, no execution or throughput measurement. Session 16 remains queued. Open question — when can a mass ratio predict a transition ratio? Proposed next action — freeze X → (M, C) → B → N separately if selected.

Commands for source and link verification from the repository root

```sh
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY rev-parse HEAD
git diff --check
python3 -c 'import pathlib,re; p=pathlib.Path("docs/STO-FORMULA-TREE.md"); assert all((p.parent/s).is_file() for s in re.findall(r"\]\(([^)]+)\)",p.read_text()))'
```

### 2026-12-23 · STO atlas 01

[R170 / E-127](experiments/R170/RUN-001.md) completed X → (M,C) → B → N under plan c0b58b4. Five conditional targets in about three minutes from plan to checked run, one batch only, no speedup estimate. [Atlas](atlas/sto.html) is the reader product. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. The ranked transfer question remains open. Next action for the atlas is to freeze the third-transition question. Proposed graph: two parameters → three gaps → two independent ratios → rank criterion → singular counterexample. Which physical gap functions justify independent sensitivity remains open.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R170/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
```

### 2026-12-23 · Atlas 02 ready for execution

[Workflow](docs/STO-WORKFLOW.md) · [R171 plan](experiments/R171/PLAN.md) ff6c51e · [full baseline](experiments/R171/baseline.txt) at 7d852a6. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Planning only, zero of five targets executed, no evidence or ranking change. Independent design review flagged redundant pairwise ratios. Open question — can two independent ratios separate two parameter changes locally and over finite intervals?

Replay with `.venv/bin/python experiments/B02/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. Both passed before execution. Next action — begin R171/F01 from R170/N on a new branch, record the plan commit, form A/C and B/C and change the reference. Graph F01 → F02 → (F03, F04) → F05.

### 2026-12-23 · Chapter 02 complete

[R171 / E-128](experiments/R171/RUN-001.md), plan ff6c51e, checked ad95d3a, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in about 2.5 minutes from 10:39 UTC to verification, including three parallel assignments. No serial benchmark. Playwright checked 11 links at 390 and 1280 px without overflow. The next question is whether a calibrated fourth ratio distinguishes reciprocal states. Freeze the graph pair → extra ratio → bounded calibration → common gain → failure witness.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R171/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 03 complete

[R172 / E-129](experiments/R172/RUN-001.md), plan b4c669d, checked 2f236f4. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in about two minutes from plan to verification. Playwright checked all 16 links at widths 390 and 1280. Next freeze a raw-error question for shared references. Graph raw errors → ratios → joint compatibility → common direction → false classification.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R172/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 04 complete

[R173 / E-130](experiments/R173/RUN-001.md), plan ed4ca22, checked 9842d1e. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in about 105 seconds. A premature link check flagged the pending verification log, then passed. Next freeze a question on unknown magnitudes. Graph fixed-pair test → interval families → lower envelope → endpoint witness → open limit.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R173/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 05 complete

[R174 / E-131](experiments/R174/RUN-001.md), plan b56b736, checked 56c8abd. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in about 2.5 minutes. All 26 links passed at widths 390 and 1280. Next freeze S3 in a declared rest frame. Graph mass law → action → differential acceleration → clock comparison → missing gradient. Test the assumption connecting the rate and the mass.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R174/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 06 complete

[R175 / E-132](experiments/R175/RUN-001.md), plan c1b566f, checked 01fc05e. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 130 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the moving-probe graph. Action → momentum → acceleration → low-speed limit → disagreement witness.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R175/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 07 complete

[R176 / E-133](experiments/R176/RUN-001.md), plan 4b901a1, checked b0f2055. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 98 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze E2. Timelike action → conformal metric → two-body condition → history restriction → phase.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R176/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Atlas navigation and scope review

R170–R176 navigation, no new evidence. Reviewed the seven chapters against the linked proofs. Clarified K>0 in the R174 chord counterexample, changed the R175 acceleration symbol and separated mass derivatives from clock derivatives. Search works offline by ID and text. Initial browser tests used a wrong URL pattern and uncovered an Escape key conflict, both corrected. Replayed all 36 map targets, search and Escape at 390 and 1280 px in system Chromium with Playwright, serving locally via `python3 -m http.server 8792 --bind 127.0.0.1 --directory atlas`. Ran `git diff --check`. The open question remains the next E2 metric substitution under a separate plan.

### 2026-12-23 · Chapter 08 complete

[R177 / E-134](experiments/R177/RUN-001.md), plan 84766f5, checked 3cd33a2. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 128 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze P1–P3 in SI. Point trace → phase → clock reading → null limit → duration bounds.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R177/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 09 complete

[R178 / E-135](experiments/R178/RUN-001.md), plan 1c4d0af, checked b3fb95a. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 106 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze fixed laboratory energy. Mass fraction → second moment → duration → displacement bound → attaining paths. Extended systems remain open.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R178/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

R178 replay amendment — a late exact control triggered the clean-tree guard. Full verification at 2ad4a88 passed using the same commands and is recorded in [final.txt](experiments/R178/final.txt).

### 2026-12-23 · Chapter 10 complete

[R179 / E-136](experiments/R179/RUN-001.md), plan 14953b2, checked 2304c1f. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 130 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the stress boundary graph. Local tensor → moving surface → virial → closed system → cavity.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R179/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 11 complete

[R180 / E-137](experiments/R180/RUN-001.md), plan 0b6de72, checked 9a3c70d. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 118 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the surface energy question. Stress balance → wall energy → slack → saturation → local counterexample.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R180/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 12 complete

[R181 / E-138](experiments/R181/RUN-001.md), plan 49c6de6, checked 84e128a. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 134 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the star-shaped saturation test. Surface moments → curvature defect → rigidity → cap obstruction.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R181/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 13 complete

[R182 / E-139](experiments/R182/RUN-001.md), plan 0a46c89, checked 872b660. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 127 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze spheroidal walls. Curvature → equilibrium → energy minimum → smoothness → shape penalty.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R182/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 14 complete

[R183 / E-140](experiments/R183/RUN-001.md), plan b64a9d2, checked f19b5a2. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 200 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze radial thermodynamics. Adiabatic work → equilibrium → stiffness → saturation → zero stiffness. First integrated run interrupted, unchanged replay passed.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R183/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 15 complete

[R184 / E-141](experiments/R184/RUN-001.md), plan 0253884, checked d6db0d8. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 130 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze thermal boundary conditions. Entropy → pressure response → stiffness → capacity threshold → marginal case.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R184/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 16 complete

[R185 / E-142](experiments/R185/RUN-001.md), plan 16cb3f9, checked c5867d5. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 115 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze photon transfer. Invariant gain → angular cap → recoil → inversion → boundary.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R185/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 17 complete

[R186 / E-143](experiments/R186/RUN-001.md), plan d706671, checked c42d4a6. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 128 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze misaligned caps. Mean disk → projected recoil → extrema → inverse bounds → oblique control.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R186/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 18 complete

[R187 / E-144](experiments/R187/RUN-001.md), plan cefbfc9, checked 4378d4e. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 128 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the donor. Two mass shells → packet cost → recoil loss → inverse → small transfer.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R187/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 19 complete

[R188 / E-145](experiments/R188/RUN-001.md), plan 5823371, checked 041ee19. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 143 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze the endpoint comparison. Force balance → energy fractions → heat capacity → donor range → thermal response.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R188/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Chapter 20 complete

[R189 / E-146](experiments/R189/RUN-001.md), plan 13b9ba4, checked 361f957. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Five targets in 147 seconds from plan to handoff. No serial speedup claim. Browser navigation checked at 390 and 1280 px. Next freeze a gap law. Endpoint temperatures → transition ratios → cumulative phase → missing history → independent clock test.

```sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/R189/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff main --check
```

### 2026-12-23 · Session 16 · Reader pass

[Session 16](FINDINGS/session-16.md), [index](docs/STO-FORMULA-TREE.md#chapter-index), [offline HTML](atlas/sto.html). Starting at dd9904b we added 19 chapters (95 linked targets, R171–189, E-128–146) to R170. There are now 20 chapters and 100 steps. Source STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Three workers covered derivations and independent hand controls. No serial benchmark. Combined review clarified the R186 disk-center mean, the battery increment and the R189 receiver temperature question. No formula changed in this reader pass.

At d757a42, checked all section IDs, evidence links, 101 navigation destinations, search, Escape, and the R183 display at axis ratios 1/2, 1 and 2 using system Chromium at 390 and 1280 px. Serve locally with `python3 -m http.server 8792 --bind 127.0.0.1 --directory atlas`. Ran `git diff dd9904b --check`. The R189 log carries the full analytical and B02 results. The remaining question is which clock phases a given thermal history would predict. Freeze a plan before extending the physical model.

### 2026-12-23 · Chapter 21 ready

Continue with [R190](experiments/R190/PLAN.md), design 0ec5882 with observation clarification cc6fe3f. Baseline EUREKA f20c01c. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. The design review specified a known positive window, endpoint constraints and continuous versus wrapped phase. No R190 evidence or result. Open question — which phase comparisons can distinguish a varying thermal history from a constant temperature? Start R190/F01 on a new branch. Graph gap law → (integrated counts, alternate histories) → interval → third transition.

The hour coordinated three workers and 19 completed five-target batches from R171 to R189, 95 targets per scheduled hour, with R170 already available. No matched serial run. [Full baseline](experiments/R190/baseline.txt) at 0ec5882 passed. The first public download at f20c01c matched the local bytes. A final navigation review identified case-insensitive single-letter search, collapsed matching details and a stale mobile location indicator.

```sh
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff dd9904b --check
```

The first two navigation retests timed out on the index label because the sticky desktop index could remain at the old chapter. Explicitly returning to the start of the map resolved the focused two-width test, including case-sensitive letters, reopening a hidden match and the index label.

## 2026-12-23 · R190 scheduling only

[45-minute graph](docs/STO-45-MIN.md) links R189 and R178 to R190/F01 → (F02, F03) → F04 → F05. No changes to the frozen plan, evidence or atlas. Zero targets executed in this planning update. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Open question — can count ratios alone rule out constant temperature? Start the graph at minute zero on a new R190 branch.

~~~sh
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff --cached --check
~~~

## 2026-12-23 · Session 17 · R190 complete

[Finding E-147](FINDINGS/session-17.md) · [Run and proof](experiments/R190/RUN-001.md) · [P099@1](papers/P099/paper.pdf) · [Chapter 21](atlas/sto.html#R190-F01) · [Independent review](experiments/R190/review.md)

Started 12:06:34 UTC from 50081f0 on research/R190-thermal-phase. Frozen plan 0ec5882 with observation clarification cc6fe3f and [45-minute schedule](docs/STO-45-MIN.md) 9928f7d. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 was read only. The coordinator and three workers reviewed R190/F01–F05 and P099/F01–F05, the same five targets. P099 was integrated at df201e4 and the offline chapter at ee203fe. The atlas now has 21 chapters and 105 steps.

With exact unwrapped phase increments on one continuous positive thermal path and three distinct calibrated power exponents, take a = k_A−k_B, b = k_C−k_B and p = b/a. For compatible readings the two calibrated ratios satisfy p(p−1)(Y−X^p) ≥ 0. Equality holds exactly for constant x = θ/θ₀. Restore both prescribed endpoints before accepting a candidate. For normalized rates 1,x,x² the relation XY−1 = Var(x)/mean(x)² uses uniform proper time. Switching the third rate to (1+x)/2 can hide variation even in all three counts. Missing inputs include actual response laws, unwrapping accuracy and physical calibration.

Throughput — five reviewed targets in the scheduled 45-minute session. The first integrated review closed at minute 34 with publication checks reserved for the last ten minutes. Analytical replay at ee203fe ran from 12:40:16 to 12:41:11 UTC. No matched serial baseline or speedup estimate.

### Replay and corrections

~~~sh
.venv/bin/python experiments/R190/check.py
.venv/bin/python tools/research.py graph P099/F05
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/check.py --analytical --pins
git diff 50081f0 --check
~~~

[Verification](experiments/R190/verification.txt) · [Repeat regeneration](experiments/R190/rewrite-check.txt) · [Browser replay](experiments/R190/browser.md) · [Paper commands](papers/P099/README.md#reproduction). R190 was moved to the paper check map when P099 entered the registry. Explicit regeneration now updates the catalog before B05 verifies it. The review retains the missing registry, coverage mismatch, stale graph and rejected temperature band example. A branch download at eee2f8a matched all four published artifacts. A separate build from archived sources matched all seven PDF pages when rendered at 120 dpi.

[Clean checkout replay](experiments/R190/checkout.txt) at bf342b8 used a fresh shallow clone, the configured Python environment and local Git objects from the three required pinned inputs. The first attempt filled temporary storage during the full STO checkout. The isolated temporary checkout was removed. A sparse STO checkout at the same pin passed R190, B02 and the complete analytical replay. No source worktree changed.

### Next graph

[Design only · R191](experiments/R191/PLAN.md) 7ef5f8a. Which minimum temperature span in kelvin could yield the quadratic readings? Compare the affine alternative without borrowing the quadratic second moment. Graph calibrated moments → (necessary bounds, independent construction) → infimum and attainment → alternate law. No R191 result was collected.

Next action — start R191/F01 on a fresh research branch and invert X,Y for the available moments under each law.

## 2026-12-23 · STO release v0.1.0

[Release guide and PDF](FINDINGS/sto-v0.1.0/README.md) · [GitHub assets](https://github.com/clickbytes/EUREKA/releases/tag/v0.1.0). Distribution of the R170–R190 results through f1c8c8f, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. No new research IDs. The first digest layout overflowed on the source pin. Moving the pin to its own line resolved the warning. All three pages were rendered and inspected. Keep the report distinct from P099, distributed as paper.pdf.

~~~sh
(cd FINDINGS/sto-v0.1.0 && tectonic --only-cached findings.tex && pdftoppm -scale-to 700 -png findings.pdf /tmp/sto-release/page)
.venv/bin/python experiments/R190/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff f1c8c8f --check
~~~

Next action — execute R191/F01 under plan 7ef5f8a. The minimum admissible temperature span remains open.

## 2026-12-23 · Session 18 · R191–R198

[Results](FINDINGS/session-18.md) · [P100 revision 1](papers/P100/README.md) · [Release guide](FINDINGS/sto-v0.2.0/README.md) · [PR 37](https://github.com/clickbytes/EUREKA/pull/37). Research branch `research/R191-R198-atlas`. EUREKA release baseline 1b7d8999a86cd5a2ed80749880470a30a9e3ecb6. The read-only STO input was 27f8d868ed16cc121bd908dd641cb5859611d6a4. The comparison replay also used SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322 and time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1.

The coordinator worked with three workers on eight successive five-target batches. Source and substitution checks, construction and exact controls, and independent challenge ran in parallel within the batches. Each RUN links the proof, corrections, scope, source audit and review. All forty targets are conditional analytical arguments. No simulations, measured clock couplings, adjudication of physical truth or claims of novelty. Author review remains open.

| Evidence | Study | Plan | Research | Replay |
|---|---|---|---|---|
| E-148 | [R191](experiments/R191/RUN-001.md) | 7ef5f8a | a472e51 | [6609807](experiments/R191/verification.txt) |
| E-149 | [R192](experiments/R192/RUN-001.md) | 2507dc0 | c37b83b | [f16677a](experiments/R192/verification.txt) |
| E-150 | [R193](experiments/R193/RUN-001.md) | 2d3d041 | 8cbf3bc | [7dff74b](experiments/R193/verification.txt) |
| E-151 | [R194](experiments/R194/RUN-001.md) | 80afc4a | 21d8bbe | [ecf4bc9](experiments/R194/verification.txt) |
| E-152 | [R195](experiments/R195/RUN-001.md) | bb87343 | 9577f4f | [25eaa42](experiments/R195/verification.txt) |
| E-153 | [R196](experiments/R196/RUN-001.md) | 5c50c88 | a1b81b0 | [ed50fc7](experiments/R196/verification.txt) |
| E-154 | [R197](experiments/R197/RUN-001.md) | 5dbc0f3 | a7c9d13 | [8c0269f](experiments/R197/verification.txt) |
| E-155 | [R198](experiments/R198/RUN-001.md) | c7adb01 | 872b3a5 | [7afc069](experiments/R198/verification.txt) |

The planned hour began at 13:55:48 UTC. From the first baseline command at 13:56:03 to the last chapter replay commit at 14:26:59, the team completed 40 reviewed targets in 30 min 56 s. The remaining allocation covers publication, comparison, independent replay and distribution. That gives 40 reviewed targets per scheduled hour including publication, without a matched serial benchmark. No 10× inference.

### Replay and corrections

~~~sh
for study in R191 R192 R193 R194 R195 R196 R197 R198
do
  .venv/bin/python "experiments/$study/check.py"
done
.venv/bin/python tools/check.py --analytical --write
git diff -- atlas/README.md
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff 1b7d899 HEAD --check
(cd papers/P100 && tectonic --only-cached paper.tex && pdftocairo -f 10 -l 10 -singlefile -png -r 180 paper.pdf final-equations && pdftocairo -f 10 -l 10 -svg paper.pdf final-equations.svg)
(cd FINDINGS/sto-v0.2.0 && tectonic --only-cached findings.tex)
~~~

[P100](papers/P100/paper.pdf) 1faf717 has eight registry results, nine assumptions and a final equation sheet. Inspected the P100-only graph diff. Priorities 98bdb10 preceded board be47786. [Registry replay](papers/P100/registry-replay.txt) · [Pinned replay](papers/P100/verification.txt) · [Release checks](FINDINGS/sto-v0.2.0/verification.md).

The original R194 graph overlooked equal first means at eight bins. Its revised control checks bin two. R195 replaced a stalled expansion with separate exact identities. R196 retained the interrupted run and repeated the full command on the same research commit. The first report build lacked a cached bold math font. Regular math with colour and explicit signs rendered successfully. All ten paper pages and all three report pages were inspected. Search now distinguishes complete formula IDs from citations to them. A separate clone used the three required inputs. A full checkout of the large STO lab was stopped to avoid exhausting temporary space. The retry used the pinned proofs and documentation in a sparse checkout. Source labs were unchanged.

### Next graph

[Design only · R199](experiments/R199/PLAN.md) ac57612. R197/F03–04 and R198/F02–04 → F01 elimination → independent F02 interval reconstruction and F03 feasibility → F04 threshold and open boundaries → F05 calibration changes. Stable positive factors and independent windows are essential. Joint constraints for overlapping windows and external clock calibration remain open.

Next action — create a research branch from updated main and start R199/F01 by eliminating the two integrated actions for the pure and mixed rows. Preserve the plan commit. No R199 evidence yet.

## 2026-12-23 · Atlas navigation and R199 scheduling

[Six subject areas](docs/STO-FORMULA-TREE.md#subject-areas) now organize the header, chapter index, reading order and search of the [offline HTML](atlas/sto.html). All 29 chapter numbers, 145 step IDs and the contents of the derivation sections are preserved relative to 5a1fb28. The v0.2.0 archive remains a historical snapshot. No scientific targets executed, evidence added or source inputs changed.

[45-minute schedule](docs/STO-R199-45-MIN.md) for [plan ac57612](experiments/R199/PLAN.md). F01 → parallel F02 and F03 → reconcile → F04 → F05 → review and handoff. The outstanding question is whether a limiting fit with one coefficient approaching zero is attained by strictly positive factors.

Checks from the repository root used `git diff 5a1fb28 HEAD --check`, `.venv/bin/python experiments/B02/check.py` and `.venv/bin/python tools/check.py --analytical --pins`. Browser checks used the Playwright CLI with Chromium at 390 and 1280 pixels. Check each part link, the nested chapter index and search by subject and ID. The first navigation harness lost quotes around a CSS class inside XPath. The corrected selector targets the outer details element by its class attribute.

Next action — start R199/F01 under the existing frozen protocol. Eliminate the two window actions and identify the remaining stable positive factors.

## 2026-12-23 · Session 19 · R199

[Reader guide](FINDINGS/session-19.md) · [Chapter 30](atlas/sto.html#R199-F01) · [P101 revision 2](papers/P101/README.md) · [Release guide](FINDINGS/sto-v0.3.0/README.md)

**E-156 · R199/F01–F05 and P101/F01–F05.** Branch research/R199-mixed-clocks, [plan](experiments/R199/PLAN.md) ac57612, EUREKA baseline 64332c6897b6a259f5c44f9e35a42936bd876edd, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Three workers independently checked input meanings, construction and objections. The coordinator reconciled the proofs. No upstream scripts, simulations or new observations. Final scientific acceptance remains with the author.

For a finite table of independent windows with product count intervals, every failure of the prescribed positive mixture has a witness of at most three windows. With a common log half-width, ε > ln(5/4)/4 in the two-window control, while ε ≥ ln(12/11)/4 in the three-window control. [Supplement cf8393f](experiments/R199/PLAN-F03.md) after the first proof led to [a direct expression](experiments/R199/direct-review.md) at 25ea16f. Compute the maximum strict pair bound U and the maximum weak pair and chord bound W. Then ε_inf = ln(max(U,W))/4, attained exactly when W > U. The same count intervals apply. Normalized ratios do not get independent errors.

**History and checks.** Execution 02a1fa6 and correction 37b9ea4, first manuscript 7c7951b, priorities 390dec9 before board f3559ca, offline chapter cd8639d, release guide 65bde50. Revision 2 at 78d48e3 adds page 6. The inspected registry diff at c137df1 changes only the P101 revision and F04 entry. All eight manuscript pages and three report pages were inspected. Both rebuilt from Git with identical extracted text and page images at 120 dpi. The report also matched byte for byte.

[Full pinned replay](experiments/R199/verification.txt) · [Registry run](papers/P101/registry-replay.txt) · [Build log](papers/P101/render.txt) · [Rebuild](papers/P101/rebuild.txt) · [Browser checks](experiments/R199/atlas-check.md). From the root with the documented environments, Tectonic cache and separate report Python:

~~~sh
git rev-parse HEAD
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY rev-parse HEAD
.venv/bin/python -VV
.venv/bin/python experiments/R199/check.py
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --write
git diff -- atlas/README.md
.venv/bin/python tools/check.py --analytical --pins
git diff 64332c6 HEAD --check
(cd papers/P101 && tectonic --only-cached paper.tex && pdftocairo -f 8 -l 8 -singlefile -png -r 180 paper.pdf final-equations && pdftocairo -f 8 -l 8 -svg paper.pdf final-equations.svg)
(cd FINDINGS/sto-v0.3.0 && python findings.py)
~~~

The [run](experiments/R199/RUN-001.md) records the floating division error and why the wider corner example was insufficient. An earlier [interrupted replay](experiments/R199/interrupted.txt) returned 143 and was [repeated successfully](experiments/R199/first-verification.txt). Browser automation initially checked a nested link before the hash event. A narrow table wrapped a count mid-row. The report draft used an unavailable glyph. Corrections and review precede publication.

**Throughput.** Five reviewed targets in this 45-minute slot. From 15:55:50 UTC to the additional proof commit at 16:18:39 UTC, 22 min 49 s including the first publication draft. The supplement is part of F03, not a sixth target. The scheduled rate is 6.67 targets per hour including release work. No 10× claim.

**Next graph.** P101/F05 → [R200 plan 1f25e00](experiments/R200/PLAN.md) → F01 common actions → independent F02 exact construction and F03 interval challenge → F04 unknown weights → F05 gain comparison. [45-minute schedule](docs/STO-R200-45-MIN.md). Linked exposures remain open. No R200 evidence.

Next action — on a branch from updated main, start R200/F01 by writing the two constituent actions and the union before applying the three readout gains.

## 2026-12-23 · Session 20 · Findings review

[Session summary](FINDINGS/session-20.md) · [Review index](FINDINGS/REVIEW.md) · [Release guide](FINDINGS/sto-v0.3.1/README.md).

Base v0.3.0 0803cdae1ceb2643e1b80d245ab905a0c01433eb; STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Other lab pins are unchanged in docs/pins.json. Audit campaign under the owner's 45-minute coordination request, three workers and coordinator. Earlier [baseline review](experiments/R201/audit/baseline-review.md) retained the complete traceability matrix of 156 evidence entries.

| Batch | Plan | Evidence | Execution |
|---|---|---|---|
| R201 | 7927be2 | E-157 | e26baf5 |
| R202 | c6efa58 | E-158 | 8da3a8f |
| R203 | 7e0eeb7 | E-159 | e857403 |
| R204 | c8f06ae | E-160 | e5ba8ef |
| R205 | 838088e | E-161 | 75c27d1 |
| R206 | f852b4d | E-162 | d13ed80 |
| R207 | a0d7f0b | E-163 | 3d782ef |
| R208 | a736536 | E-164 | 8739790 |
| R209 | 6a93ddb | E-165 | e3e96a2 |
| R210 | 0a02fbf | E-166 | ead813d |

50 scoped analytical audit targets. Scheduled throughput 66.67 targets per hour over the 45-minute slot, including publication. This metric counts review targets, not new physical discoveries or complete rederivations of each evidence entry. The 10× benchmark is unevaluated. All 166 evidence IDs have linked plan/result/check. The review index records 62 conditional reviewed entries and 104 awaiting review. Some conditional entries contain additional unreviewed claims. All evidence statements remain subject to stated model assumptions.

New or corrected mathematical results include the integral TOV mass multiplier 1/sqrt(1+16W+3W²) in the regular no-horizon domain, the continuity-dependent duration interval and supremum for clocks, the singular-ramp obstruction to a derivative-only acceleration bound, and the five-point noisy angular CDF width incorporating measured-center errors. The review notes record exact counterexamples for invalid scope shortcuts. Revised papers and final equation sheets retain their previous revisions in Git. Build logs preserve compiler issues and corrected replays. Historical ODE/numerical runs remained read-only; exact controls ran separately. The [R207 board attempt](experiments/R207/board-attempt.txt) records stale atlas and guarded translation mismatch caused by the reviewed P022/F03 domain revision; the expected snapshot was updated only for the unchanged formula with its corrected premise, and B02 passed.

Commands from the documented root environment:

~~~sh
.venv/bin/python -VV
git rev-parse HEAD
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY rev-parse HEAD
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff 0803cdae HEAD --check
~~~

The batch folders contain F01–F05 controls, independent review records and affected paper build command logs. The full pinned release replay is distributed as verification.txt and the [verification notes](FINDINGS/sto-v0.3.1/verification.md) describe the HTML and reports. The audit report is reproduced from its checked-in Python source. R210 has no registry edits. No source lab revision or worktree altered by this campaign.

**Next graph.** R210 → [R211 frozen plan](experiments/R211/PLAN.md) → F01 dual certificate, F02 emission prefix → F03 regularity and F04 scan stability → F05 calibration → independent challenge. [45-minute schedule](docs/FINDINGS-AUDIT-NEXT.md). R200 remains queued as a separate atlas question. Next action — begin R211/F01 by reviewing P056 and R104's exact finite-dual assumptions before deriving the certificate.

## 2026-12-23 · Session 21 · R200

[Reader summary](FINDINGS/session-21.md) · [Chapter 31](atlas/sto.html#R200-F01) · [P102](papers/P102/README.md) · [Release guide](FINDINGS/sto-v0.4.0/README.md).

**E-167 · R200/F01–F05 and P102/F01–F05.** Branch research/R200-union. Frozen plan 1f25e00b6dd7684a2951f1257099e9d35b2d6aa7; EUREKA baseline 5b0cd9712051de03a7d83067d850e2f39c451477, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. R200 was queued after R199, and executed after the intervening findings audit at the owner's instruction. Three workers independently reviewed the construction, sources and threshold. The source laws remain assumptions.

Two nonempty disjoint windows and their union must obey a common positive mixture and positive gain-corrected action addition. Normalized ratio boxes intersect one calibration line. The order and common-point tests are finite affine constraints. With common error q=exp(2ε) and incompatible nominal order, the exact limiting threshold is a minimum over eight log-difference graph branches, each computed as a maximum over simple cycle products. Equality fits only if the fully coincident graph attains the global minimum. Compatible nominal order instead transfers P101's independent threshold. Examples include K=q²>3/2, K≥12/11, K≥4 and q³>12. The last condition is a new joint obstruction where independent mixtures and pure-ratio order can both pass. Equal known column gains yield a separate linear count-sum test.

Reviewed execution 22f17e2. [Source audit](experiments/R200/sources.md), [construction](experiments/R200/construction.md), [F01/F05 proof](experiments/R200/F01-F05.md), [independent threshold derivation](experiments/R200/review.md), [threshold review](experiments/R200/threshold-review.md) and [joint implementation review](experiments/R200/joint-review.md). The first exact interval clipping code used structural root equality; independent review found a strictly excluded algebraic singleton could be accepted. Replaced the equality test with exact ordered comparison and added a regression. The first PDF render had a script/directory naming conflict after producing the exports, fixed before repeating the render. Eight P102 pages and three report pages inspected. Browser checked at 320, 390 and 1280 pixels, including 36 new preset cases, 155 search IDs and 156 navigation links. Labels increased after the first narrow rendering and all tests repeated. [Atlas checks](experiments/R200/atlas-check.md).

Exact replay from root with configured analytical environment and the cached TeX resources:

~~~sh
git rev-parse HEAD
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY rev-parse HEAD
.venv/bin/python -VV
.venv/bin/python experiments/R200/check.py
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff 5b0cd97 HEAD --check
(cd papers/P102 && tectonic --only-cached paper.tex && pdftocairo -f 8 -l 8 -singlefile -png -r 180 paper.pdf final-equations && pdftocairo -f 8 -l 8 -svg paper.pdf final-equations.svg)
(cd FINDINGS/sto-v0.4.0 && python findings.py)
~~~

[Baseline](experiments/R200/execution-baseline.txt) · [Branch replay](experiments/R200/verification.txt) · [Registry replay](papers/P102/registry-replay.txt) · [Render log](papers/P102/render.txt). The full release-commit replay is distributed as verification.txt. No numerical simulation, data fit, new source scripts, experiments or novelty claim. Scientific acceptance belongs to the author.

Throughput is five reviewed formula targets in one scheduled 30-minute slot, ten targets per scheduled hour including publication work. The graph threshold and cubic obstruction are within F04. No 10× benchmark claim.

**Next graph.** P102/F01–F05 → [R212 plan 5a7cd98](experiments/R212/PLAN.md) → F01 action inclusion-exclusion and positivity → independent F02 exact and F03 interval test → F04 threshold or explicit obstruction → F05 gain/intersection comparison. [Next 30-minute schedule](docs/STO-R212-30-MIN.md). R211 remains a separate queued evidence audit. Next action — start R212/F01 by writing the three disjoint action pairs for two exclusive pieces and their shared intersection before applying the gains.

## Atlas documentation release v0.4.1

Baseline 2072189, editorial plan eb8ab67. [Coverage and five proposed directions](docs/STO-COVERAGE.md). Initial classification of 84 papers into ten primary subjects, 431 registry entries, 23 matching chapter run IDs, 155 steps and 5/31 chapters with scoped reviews. Playwright checked the expandable inventory at 320, 390 and 1280 pixels, 84 registry links and the R200 jump. Run `python tools/atlas_coverage.py --write`, `python tools/atlas_coverage.py`, `python experiments/B02/check.py` and `python tools/check.py --analytical --pins`. The release verification file records the replay. Editorial work only, zero new evidence IDs. The P102 paper and findings report describe the previous scientific batch. Formula-level crosswalks remain open. Next action follows the R212/F01 graph above.

## Session 22 · Overlapping observations and LaTeX · v0.5.0

2026-12-23. [Results and controls](FINDINGS/session-22.md) · [Reader guide](FINDINGS/sto-v0.5.0/README.md) · [Coverage](docs/STO-COVERAGE.md). Baseline 18bbf7c, STO comparison 27f8d868ed16cc121bd908dd641cb5859611d6a4 and EUREKA P102 at 22f17e2. Five Luna High workers coordinated in waves of at most three. Ten linked analytical targets reviewed within one scheduled hour including the atlas conversion and release work. This is a count per scheduled hour, with no established 10× benchmark.

- R212/F01–F05, P103, E-168, chapter 32. Plan 5a7cd98 amended b781418, execution 4efbc8a. Strict overlap hull, common calibration and corrected first-channel action share for two windows. [Run](experiments/R212/RUN-001.md) · [Final checks](experiments/R212/verification.txt). The precommit B02 rejection of an uncommitted registry is retained in [the failed log](experiments/R212/precommit-failure.txt).
- R213/F01–F05, P104, E-169, chapter 33. Plan 3913831, execution 6498ee3, board 4f502d5. [Run and corrections](experiments/R213/RUN-001.md) · [Checks](experiments/R213/verification.txt). The check started at 4f502d5 and the separate next-plan commit d9307c3 landed during that run. Replay the exact final release revision using verification.txt. The first coverage write stopped on the missing run, and the first registry replay was terminated during R206. [Rerun](papers/P104/registry-replay.txt) passed. [Paper history](papers/P104/render.txt) includes discarded builds. Full-interval amendments 4b04d9b and fde0d01, audit 555e454. The first endpoint grid lacked closed examples. The expanded set gave 24200 systems and 127370 exact feasibility queries with no discrepancies. The initial arithmetic error for (17/5,4,4) and the actual counterexample are in [the hull review](experiments/R213/hull-review.md).
- HTML 9f27868, updated chapters 4efbc8a and 6498ee3, identifier search ea5dfff. 249 display blocks, 598 display lines, 77 inline expressions. Cached TeX font failures and narrow-screen overflows prompted revisions. Print adjustments preserve the selected case and bars. [Atlas checks](FINDINGS/sto-v0.5.0/atlas-checks.txt) · [Rebuild](docs/STO-WORKFLOW.md#equation-typography). Registry entries 431→441, chapter run links 23→33, steps 155→165 and scoped chapter reviews 5/31→7/33. Review index now has 169 numbered entries, 65 conditional and 104 awaiting review. R211 remains a separate audit.

Reproduction from the configured repository root. Regenerate the board only after committing priorities. The Z3 audit is optional. For paper builds use the commands in [P103](papers/P103/README.md) and [P104](papers/P104/README.md).

~~~sh
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python tools/atlas_coverage.py
.venv/bin/python experiments/R212/check.py
.venv/bin/python experiments/R213/check.py
.venv/bin/python experiments/R213/extra-review.py
.venv/bin/python experiments/R213/box-audit.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
NODE_PATH=/tmp/r212/node_modules node tools/atlas_math.cjs
NODE_PATH=/tmp/r212/node_modules node tools/atlas_math.cjs --tex > /tmp/r212/atlas-source.tex
tectonic --only-cached /tmp/r212/atlas-source.tex
git diff 18bbf7c HEAD --check
~~~

**Next graph.** P104 → [R214 protocol d9307c3](experiments/R214/PLAN.md) → F01 incidence → F02 exact elimination and F03 independent witness → F04 tolerance and F05 connected intervals → review. [Schedule](docs/STO-R214-30-MIN.md). Start by writing the six positive disjoint pairs of actions in the pair-only arm and normalizing union A and B separately. Arbitrary incidence, general off-line thresholds and recovery of duration without a signal law remain open. No new empirical status.

### Narrow-screen follow-up plan · 2026-12-23

Release review on 12df600 discovered a browser-specific defect in the 320 CSS pixel layout. Firefox 153.5 ESR reported internal horizontal overflow of 4, 5 and 3 pixels in zero-based blocks 165, 187 and 192 (R190/F04, R194/F03, R195/F03). Chromium had passed. Keep the content and font size fixed. Adjust the conflicting earlier mobile padding, rerun the browser checks, verify the MathML identities and preserve the analytical results. No new research target.

Follow-up 8cd808e applied a 6px inline padding override through 350px. No formula changed. [Final layout log](FINDINGS/sto-v0.5.0/atlas-checks.txt). Replayed `playwright-cli run-code "$(cat FINDINGS/sto-v0.5.0/browser.js)"` and `NODE_PATH=/tmp/r212/node_modules node tools/atlas_math.cjs`. For Firefox use `firefox --headless --no-remote --profile <temporary-profile> --window-size 320,190 --screenshot check.png file:///path/to/probe.html` at each width with the same layout measurements as browser.js appended to a disposable local copy. The initial post-merge check on 12df600 overlapped this CSS follow-up. Use the complete release verification on the final merge instead. R214/F01 remains next.

## 2026-12-24 · R214 scheduling and STO source comparison

Planning only at EUREKA 16ad37cd3901e1c6efec8110d65e04d5dcbcd121. [30-minute graph](docs/STO-R214-30-MIN.md) and [S4 transfer assessment](docs/STO-S4-TRANSFER.md). The published STO main and pinned tree agreed at 27f8d868ed16cc121bd908dd641cb5859611d6a4. The sibling worktree was on a different research branch at 81922aeb1a4fe403b5dc95cd1d76a871e7dfd3dd. The compared S4 and calibration files matched. STO was read-only. R197 has an independent hand review but E-154 still needs scoped adjudication. Prefer a conditional measurement note. No upstream change, new evidence, allocation of P105 or change to the R214 protocol.

Replayed at the baseline with Python 3.12.16 and SymPy 1.14.0. All checks passed. Commands from the repository root:

~~~sh
git rev-parse HEAD
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY rev-parse HEAD
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY ls-remote --symref origin HEAD
git -C ../SPECIAL-THEORY-OF-OBJECTIVITY diff --name-only 27f8d86 HEAD -- docs/theory.md proofs/scale.py docs/material-time/mg-next/MG2-08/READOUT.md docs/material-time/clock-volume-tomography-readout.md
.venv/bin/python -VV
.venv/bin/python -c 'import sympy;print(sympy.__version__)'
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
.venv/bin/python experiments/R197/check.py
git diff --check
~~~

Next graph under d9307c3. Start with the incidence rows for the six pair-arm pieces. F01 and independent F03 run alongside the F05 interval check. Compare F02 and F03 before attempting F04. Resolve the first disagreement before publication. Throughput this planning session was zero new research targets.

## 2026-12-24 · Session 23 · R214 and R215

[Reader summary](FINDINGS/session-23.md) · [Release guide](FINDINGS/sto-v0.6.0/README.md) · [Full verification](experiments/R214/verification.txt) · [Next graph](docs/STO-R216-30-MIN.md)

Base 2aa4dcc05eb86702732e5453d5c31498927f5589. R214 plan d9307c3 with audit detail 9f4ebc2, R215 protocol 02e1c15. Examples visible. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 read only. Execution 8e1e664, priorities board ef4e8ac, separate R216 plan 2579454. This 30-minute slot produced five new linked steps R214/F01–F05 (P105, chapter 34, E-170) and five scoped reviews R215/F01–F05 (E-171 reviewing E-154). Five worker assignments ran in waves with up to three concurrent workers. No speedup estimate. Both conclusions remain conditional. Acceptance of the proposed S4 note stays with the STO author.

Free column gains give nested ratio ranges, while known gains permit incomparable share vectors. The exact u=5/2 witness excludes pairs. The separate review distinguishes a weighted mean from a constant local history. See the [retained corrections](FINDINGS/session-23.md#corrections-and-reproduction), [piece audit](experiments/R214/box-audit.txt), [registry replay](papers/P105/registry-replay.txt) and [browser checks](FINDINGS/sto-v0.6.0/atlas-checks.txt). The reader guide gives exact rendering and browser commands. The legacy numerical regression remains separate.

~~~sh
.venv/bin/python experiments/R214/check.py
.venv/bin/python experiments/R214/box-audit.py
.venv/bin/python experiments/R215/check.py
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python tools/atlas_coverage.py
NODE_PATH=/tmp/r212/node_modules node tools/atlas_math.cjs
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
git diff 2aa4dcc HEAD --check
~~~

Next action — execute [R216/F01](experiments/R216/PLAN.md) under 2579454. Normalize both channels using the same reciprocal gain per window. How much gain uncertainty removes separation, and does a shared reference change the threshold? No R216 result is asserted.

## 2026-12-24 · Session 24 · R217–R219

[Summary](FINDINGS/session-24.md). Plans cf68641, fd49406 and b2d325e. Evidence E-172–174, papers P106–P108, atlas chapter 35 for R217 only. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 read only. Separate workers wrote and reviewed R218 and R219. Two scope corrections are recorded. `tools/render.sh` now accepts paper IDs. R216 needs a new paper number.

~~~sh
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
sh tools/render.sh P107 P108
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: the owner adopted the [reconstruction program](docs/FUNDAMENTAL-RECONSTRUCTION.md). Execute R220 to R230 under the protocols frozen in 176964b, then the joint premise matrix.

## 2026-12-24 · Session 25 · R220–R224

[Summary](FINDINGS/session-25.md). Plans 176964b. Cases FR01, FR02, FR03, FR04 and FR07, evidence E-175–179, papers P109–P113. The premise ledger is `reconstruction/premises.json`. `tools/premises.py --write` renders the matrix, and the analytical check now verifies it. One worker wrote each case and another reviewed it. R221 had two review rounds.

Unresolved: continuity in FR02, unit counting in FR04, self-gravitating bodies in FR07, and a premise that sets B=0 in FR01.

~~~sh
.venv/bin/python tools/premises.py --write
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R225 to R230, then R231 on the joint number of premises.

## 2026-12-24 · Session 26 · R225–R230

[Summary](FINDINGS/session-26.md). Plans 176964b. Cases FR05, FR06, FR08, FR09, FR10 and FR11, evidence E-180–185, papers P114–P119. R231 is frozen in 96689c0, and R232–R235 in 3e6f570. The program page has a dated correction about C1.

Unresolved: locality and three dimensions in FR06, locality and fixed backgrounds in FR09, fast expansion in FR10, the low-entropy end in FR11.

~~~sh
.venv/bin/python tools/premises.py --write
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish and review R231, then FR12 to FR15.

## 2026-12-24 · Session 27 · R231–R234

[Summary](FINDINGS/session-27.md). Plans 96689c0 and 3e6f570. Evidence E-186–189, papers P120–P123, P117 revision 2. `reconstruction/premises.json` now has a class for every premise. R231 counts against `experiments/R231/ledger-snapshot.json`, not the live ledger.

Unresolved: one model of all premises, independence of the shared symmetries, strictness for general interactions in FR12, a weaker replacement for the action in FR13, minimal coupling in FR14.

~~~sh
.venv/bin/python tools/premises.py --write
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish and review FR15 to FR18 (R235–R238).

## 2026-12-24 · Session 28 · R235–R238

[Summary](FINDINGS/session-28.md). Plans 3e6f570 and edccd8d. Evidence E-190–193, papers P124–P127. R239–R243 are frozen.

Unresolved: single outcomes and infinite dimension in FR15, gauge and derivative interactions in FR17, equal weight of states in FR18.

Commands as in session 27. Next action: finish R239–R243.

## 2026-12-24 · Session 29 · R239–R242

[Summary](FINDINGS/session-29.md). Plan 67e21a5. Evidence E-194–197, papers P128–P131. R243–R248 are frozen.

Unresolved: whether regular, well-posed theories need gauge identities (FR24), a form of the Bell bounds without single results (FR25), neutral spin 1/2 and interacting fields (FR21), why baths start uncorrelated (FR19).

~~~sh
for n in 239 240 241 242; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R243–R248.

## 2026-12-24 · Session 30 · R243–R246

[Summary](FINDINGS/session-30.md). Plans 67e21a5 and 684615b. Evidence E-198–201, papers P132–P135. Plans R247–R253 are frozen.

Unresolved: a principle that forces equal steps of action (FR20), what selects the Galilean equation with g=2 (FR22), the source law of gravity under the wider reading (FR27, FR09), the constant and the states of horizon entropy (FR26).

~~~sh
for n in 243 244 245 246; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R247–R250, then R251–R253.

## 2026-12-24 · Session 31 · R247–R251

[Summary](FINDINGS/session-31.md). Plans 684615b and 9048a3f. Evidence E-202–206, papers P136–P140. Plans R254–R257 are frozen in e7d0116.

Unresolved: why baths start thermal and uncorrelated (FR29, FR30, FR31), a local second law from reversible motion (FR28), the origin of the field list (FR23), a premise on Hamiltonians that gives the third law (FR31).

~~~sh
for n in 247 248 249 250 251; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R252–R254, then R255 and R256, then the synthesis R257.

## 2026-12-24 · Session 32 · R252–R256

[Summary](FINDINGS/session-32.md). Plans 9048a3f and e7d0116. Evidence E-207–211, papers P141–P145. Plans R258–R267 are frozen in 723bd36.

Unresolved: what makes electrons condense in pairs (FR33), plateaus through a mobility gap (FR32), rotation and a Fermi gas that is not local (FR34), a proof of shared exponents for real lattice models (FR36), thin sheets at large size (FR35).

~~~sh
for n in 252 253 254 255 256; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: the second synthesis R257, then R258–R267.

## 2026-12-24 · Session 33 · R258–R261

[Summary](FINDINGS/session-33.md). Plan 723bd36. Evidence E-213–216, papers P147–P150. P146 and E-212 stay reserved for the synthesis R257.

Unresolved: a front theorem for general nonlocal kernels (FR37), a relaxation law for a realistic system (FR38), gapless modes with slowly decaying quantum interactions (FR39), locality of charged fields in gauge theories (FR40).

~~~sh
for n in 258 259 260 261; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish the synthesis R257, then R262–R267.

## 2026-12-24 · Session 34 · R257, R262–R264

[Summary](FINDINGS/session-34.md). Plans e7d0116 and 723bd36. Evidence E-212 and E-217–219, papers P146 and P151–P153. The synthesis reads the ledger at a83195a, so FR37 and later are not in its counts.

Unresolved: joint consistency and independence of the 182 entries, an ergodic three-dimensional counterexample to the 5/3 spectrum (FR41), an experiment that separates the counted from the concentration form of mass action (FR42), the position–momentum disturbance bound (FR43, cited only).

~~~sh
for n in 257 262 263 264; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R265–R267.

## 2026-12-24 · Session 35 · R265–R267

[Summary](FINDINGS/session-35.md). Plan 723bd36. Evidence E-220–222, papers P154–P156.

Unresolved: the quadrupole law for bodies bound by gravity from the listed premises (FR44), the two-law theorem for relativistic motion and for less smooth pulls (FR45), the lifetime of a superfluid current and the premise on the undragged ground state (FR46).

~~~sh
for n in 265 266 267; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: R268–R271, then the third synthesis R272.

## 2026-12-24 · Session 36 · R268–R271

[Summary](FINDINGS/session-36.md). Plan 04960a0. Evidence E-223–226, papers P157–P160.

Unresolved: whether interaction forces the gauge identity in a causal theory (FR48), the origin of energy as generator with one constant (FR47), the classical theorem for a connected phase space (FR49), which premise fixes the local back-force on a charge (FR50).

~~~sh
for n in 268 269 270 271; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: R273, then the third synthesis R272.

## 2026-12-24 · Session 37 · R272, R274–R277

[Summary](FINDINGS/session-37.md). Plans 04960a0 and dd8d213. Evidence E-227, E-229–232, papers P161, P163–P166.

Unresolved: homogeneity of the frame changes without assuming boosts (FR51), a classical limit for interacting fields (FR52), the unknown energy of bodies of different kinds (FR53), the boost entry missing in the ledger row of FR24, a machine check of the independence claims (R272).

~~~sh
for n in 272 274 275 276 277; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: R273, then the fifth wave R278–R281.

## 2026-12-24 · Session 38 · R273

[Summary](FINDINGS/session-38.md). Plan d390c75. Evidence E-228, paper P162. Changed verdicts: FR02 CTX and CTV, FR08 STA, FR09 TOR, FR14 PRJ and GAL, FR16 ISO, FR18 CLS, FR21 FLB and FNC.

Unresolved: 34 entries of the premise list among those tried, each with its obstacle in [open verdicts](reconstruction/OPEN-VERDICTS.md).

~~~sh
.venv/bin/python experiments/R273/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: the fifth wave R278–R281.

## 2026-12-24 · Session 39 · R278–R281

[Summary](FINDINGS/session-39.md). Plan 061a054. Evidence E-233–236, papers P167–P170.

Decision for the owner: whether FR34 may be restated with the gravity equation ([R281 F04](experiments/R281/F04.md)). Until then the flux law stays.

Unresolved: why absorption is proportional to energy in every state (FR57), one constant for both polarisations (FR55), the premises of the scattering matrix (FR56), the exact largest mass (FR58).

~~~sh
for n in 278 279 280 281; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: R282, then the sixth wave R283–R286.

## 2026-12-24 · Session 40 · R282–R286

[Summary](FINDINGS/session-40.md). Plans d0c24b7 and d1b2082. Evidence E-237–241, papers P171–P175. The plans of R283 and R284 cite some wrong case numbers; the run records carry the errata.

Unresolved: independence of the entries outside the small quantum system, the phase rate of coupled superconductors (FR60), smoothness (FR62), local labels in FR33 that clash with ledger keys.

~~~sh
for n in 282 283 284 285 286; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: R287, R288, then the fourth synthesis R289.

## 2026-12-24 · Session 41 · R287–R289

[Summary](FINDINGS/session-41.md). Plan 603cc89. Evidence E-242–244, papers P176–P178. The premise list used by R289 is the one of commit a276b31.

For the author to decide (none made): restate FR34 with Einstein gravity; merge CWT into CSB; merge ADC into ADE; file MVL as a definition; restate FR41 with MVL and Newton's law. All five: 127 to 124.

Unresolved: whether the ray premise EIK follows from registered entries (FR63), a model without the outgoing form of the wave (FR64), how many of the 127 can hold together.

~~~sh
for n in 287 288 289; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: finish R290–R293.

## 2026-12-24 · Session 42 · R290–R293

[Summary](FINDINGS/session-42.md). Plan 37a317e. Evidence E-245–248, papers P179–P182.

Changed older entry: FR10 has the additional premise FRE and a dated note. The count of R289 was made before this change.

Unresolved: whether the operations in the no-signalling premise of FR15 can be carried out (this decides its verdict on ENT); the value per step in a medium without the rule KMR (FR67); whether FRE and EIK follow from registered free-field entries; how many of the counted premises can hold together.

For the author to decide: the five choices in SYNTHESIS-4.

~~~sh
for n in 290 291 292 293; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: decide the five choices, or freeze a protocol for "why closed systems become thermal" (level 3).

## 2026-12-24 · Session 43 · R294, R295

[Summary](FINDINGS/session-43.md). Plan 97fb252. Evidence E-249, E-250, papers P183, P184.

Unresolved: the near zone in the force on a body in slow light (order argument only, FR69); the direction of the change for charged carriers (imported, FR70). The domain statement missing in FR20 was added on the same day; FR06 and FR24 already had one.

~~~sh
for n in 294 295; do .venv/bin/python experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: the author decides the five choices in SYNTHESIS-4; then freeze a protocol for "why closed systems become thermal" (level 3) with a full session of its own.

## 2026-12-24 · Session 44 · Five answers and two frozen plans

[Five answers for FR01 to FR11](reconstruction/FIVE-ANSWERS.md), a condensation of the case pages with no new result. Protocols frozen: [R296](experiments/R296/PLAN.md) (why closed systems reach thermal states, FR71), of which targets F01 to F03 were executed ([first part](experiments/R296/RUN-001.md), [second part](experiments/R296/RUN-002.md)), and, not executed, [R297](experiments/R297/PLAN.md) (local equations from cause and relativity, FR72). No evidence ID was assigned.

~~~sh
.venv/bin/python experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

R296/F01: equal weight is not removed; it returns in the choice of the measure over states. F02: a part settles if energy gaps do not repeat and the start is spread over many levels; the bound gives no time scale. F03: a system can settle without becoming thermal. Excluding conserved quantities on a part is necessary for one strong reading and not enough.

Next action: execute R296 F04 and F05 with case page and paper, and repeat F03 for starts in a narrow energy window.

## 2026-12-24 · Session 45 · R298 to R314

[Summary](FINDINGS/session-45.md). [Roadmap](docs/STO-TRANSLATION-ROADMAP.md). [Note to the author of STO](docs/STO-T00-TRANSFER.md). Evidence E-253 to E-269. E-251 and E-252 stay reserved for FR71 and FR72. Plans: 1197261, 45bea53, 8eaf1ff, 74830f7.

Unresolved: the strong-interaction responses named on the cards (deuteron, nuclear g-factors, dense matter); the strange-quark term in the Oklo and helium bounds; the lunar ranging fit with drifting masses, which was not redone; pass 4 for every field.

~~~sh
for n in $(seq 298 314); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B tools/translation.py --write
.venv/bin/python tools/check.py --analytical --pins
~~~

Next action: the author picks one field for pass 4. Recommended: heat, with the question which rule for states STO can accept (open targets F04 and F05 of R296 belong to it).

**Next work, 24 December 2026.** The order is now in the [work graph](docs/WORK-GRAPH.md). It puts the second helium review, the recomputed numbers of STO and the rest of R296 first, in parallel. This replaces the single next action above.

## 2026-12-24 · Session 46 · R315 to R326, R296 and R297 completed

[Summary](FINDINGS/session-46.md). [Work graph](docs/WORK-GRAPH.md). Evidence E-251, E-252 and E-270 to E-281. Plans: 578694d, ef82ffb, eb30940, 2778e4d, 9dfd12c, 0cdddae, de652e7.

~~~sh
for n in $(seq 315 326) 297; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R296/check_f45.py
.venv/bin/python -B tools/premises.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: the deuteron response, which decides the helium limit; how a 4-volume average of curvature relates to the curvature measured today; the two assumptions of R326 on the expansion, and whether any potential fits the closure at small curvature; papers for FR71 and FR72.

Next action: the author of STO answers the four questions in the work graph. Without an answer, do the papers for FR71 and FR72.

**Current plan, 24 December 2026.** [Roadmap 1 · Order and duration](docs/roadmaps/ROADMAP-01.md) replaces the next action above. First boxes: A1, A2, then A3.

## 2026-12-24 · Session 47 · R327 to R332, roadmap 1 finished

[Summary](FINDINGS/session-47.md). [Roadmap 1](docs/roadmaps/ROADMAP-01.md). [T01](docs/STO-T01-DURATION.md). Evidence E-282 to E-287. Plans: 3f0d423, 3bb2538, 4853b4d.

~~~sh
for n in $(seq 327 332); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: whether an exact vacuum solution approximates the binary of two black holes; how far atoms, holes and orbits may drift apart by published limits.

Next action: [roadmap 2](docs/roadmaps/ROADMAP-02.md), boxes A1 and A2, then A3. Chosen in the [decision log](docs/roadmaps/DECISIONS.md). This replaces "Current plan" above.

## 2026-12-24 · Session 48 · R333 to R340, roadmap 2 finished

[Summary](FINDINGS/session-48.md). [Roadmap 2](docs/roadmaps/ROADMAP-02.md). [T02](docs/STO-T02-CLOSURE.md). Paper [P185](papers/P185/README.md). Evidence E-288 to E-295. Plans: 7c3db73, 8d17d49, 18145d7, eb04d5b.

~~~sh
for n in $(seq 333 340); do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: whether matter in a black hole keeps counting in the average; homogeneity through the collapse; whether the two limits of R339 are known; the sharper H8 in [review-sto.md](experiments/R340/review-sto.md), unchecked; the second potential in R336, unreviewed.

Waiting for the author: global or local form of O5; whether to send the [letter](experiments/R340/letter.md).

Next action: [roadmap 3](docs/roadmaps/ROADMAP-03.md), boxes A1 and A2, then A3 with its review.

## 2026-12-24 · Session 49 · R341, R342, roadmap 3 finished early

[Summary](FINDINGS/session-49.md). [Roadmap 3](docs/roadmaps/ROADMAP-03.md). [T03](docs/STO-T03-CLOCKS.md). Evidence E-296, E-297. Plans: 3b46e4f, b097755.

~~~sh
.venv/bin/python -B experiments/R341/check.py
.venv/bin/python -B experiments/R342/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: how the lunar fit treats the mass lost by the Sun. Still waiting for the author: global or local form of O5; the [letter](experiments/R340/letter.md); the wording proposals in T01, T02 and T03.

Next action: [roadmap 4](docs/roadmaps/ROADMAP-04.md), box A1.

## 2026-12-24 · Session 50 · R343, R344, P186, roadmap 4 finished inside the project

[Summary](FINDINGS/session-50.md). [P186](papers/P186/README.md). [Decisions](experiments/R344/decisions.md). Evidence E-298, E-299. Plans: 30a55ef, 9086ac7.

~~~sh
.venv/bin/python -B experiments/R343/check.py
.venv/bin/python -B experiments/R344/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: STO fixes no number of its own that data could contradict; the clock bound N5 (8.4e-17 or 1.04e-16 per year).

Next action: the author of STO answers decisions 1 and 2. Then roadmap 5 can be planned.

## 2026-12-24 · Session 51 · R345, roadmap 5 finished

[Summary](FINDINGS/session-51.md). [T04](docs/STO-T04-NUMBERS.md). Evidence E-300. Plan: fa28fdf.

~~~sh
.venv/bin/python -B experiments/R345/check.py
.venv/bin/python -B experiments/R345/control_rg.py
~~~

Unresolved: triples of postulates; the reading of O4 that the author wants.

Next action: [R346](experiments/R346/PLAN.md), the disputed clock bound.

## 2026-12-24 · Session 51, second part · R346, roadmap 6 finished

[Summary](FINDINGS/session-51.md). Evidence E-301. Plan: 6da4444. P186 footnote [a] and decision 8 corrected.

~~~sh
.venv/bin/python -B experiments/R346/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: JHEP11(2025)086 on the strong scale from clocks was not opened; correlations between clock pairs.

Next action: the author of STO answers decisions 1 and 2 in [the list](experiments/R344/decisions.md).

## 2026-12-24 · Session 52 · R347, roadmap 7 finished

[Summary](FINDINGS/session-52.md). [List for the author](experiments/R347/LIST.md). Evidence E-302. Plan: 66828cd.

~~~sh
.venv/bin/python -B experiments/R347/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Warning: a full extract of STO takes about 15 GB. Leave out docs/material-time.

Next action: the author of STO answers the list. Then apply the accepted items in the STO repository.

## 2026-12-24 · Session 53 · R348, roadmap 8 finished

[Summary](FINDINGS/session-53.md). [New letter](experiments/R348/letter-2.md), not sent. Evidence E-303. Plan: a81c459. P186 and LIST.md (C11) updated.

~~~sh
.venv/bin/python -B experiments/R348/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: the light-quark part of the alpha shift; tuning in the gluon case.

Next action: the author of STO answers [the list](experiments/R347/LIST.md).

**Added later the same day.** A short Polish version of the list, [LIST-PL.md](experiments/R347/LIST-PL.md), was checked by one worker against the full list and by one worker as a lay reader. The corrected text was not read again.

## 2026-12-25 · Session 54 · R349 to R352, roadmap 9 finished

[Summary](FINDINGS/session-54.md). Evidence E-304 to E-307. Plans: 93432cd. LIST.md and LIST-PL.md updated. Patches are not applied to STO.

~~~sh
for n in 347 349 350 351 352; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: a covariant action for the bounce, a finite history with a bounce, the sign of the thorium sensitivity, which N4 reading was meant. The last corrections were not read again.

Warning: never extract the full STO tree. A worker did so again and filled /tmp.

Next action: the author of STO answers [the list](experiments/R347/LIST-PL.md).

**Added:** R353 (roadmap 10), E-308, plan 242b473. The global closure needs a history with a beginning and an end in the uniform models checked. Unresolved: a closed-space bounce equation from a source, inhomogeneous histories.

2026-12-25 R354 E-309. One comparison, five linked identities in one pass. Commands and full outputs in experiments/R354/RUN-001.md. Next derive gas moments → pressure → wall energy → mass → speed for a specified confinement law. Is the wall response identifiable?

## 2026-12-25 · ET · Extreme relativistic thermodynamics

[R354–364 overview](experiments/ET/README.md) · [PDF](experiments/ET/report.pdf) · [Registry](experiments/ET/registry.md) · [Reproduction and failures](experiments/ET/RUN-001.md). E-309 review row repaired and rounding corrected. E-310–319 conditional. Frozen f7a3c3e after R354 (5f2ba69, 3350df9), priorities 84520e2, execution 5f2626b. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. No upstream change.

R355–364 covered 50 linked targets in ten batches. Plan to execution commit took 674 s by Git timestamps, about 4.45 targets/minute before final regression and publication. Targets differ in difficulty and reuse earlier evidence. No matched baseline for a 10× claim. Three workers exchanged reviews. The surviving law ΓR=⟨1/g⟩₀ uses a simultaneous census. A detector crossing sample can invalidate it. Proper-time projection loses correlations. No E3–E5 claim.

~~~sh
.venv/bin/python tools/research.py board > docs/NEXT-FIVE.md
.venv/bin/python -B experiments/B02/check.py
.venv/bin/python -B experiments/R201/check.py
for study in R354 R355 R356 R357 R358 R359 R360 R361 R362 R363 R364 ET
do
    .venv/bin/python -B experiments/$study/check.py
done
.venv/bin/python -B experiments/ET/figures.py
.venv/bin/python -u tools/check.py --analytical --pins
~~~

Open questions include independently known acceptance, correlations with bath calibration, and the absence of a temperature response for the O6 scale ratio. No actual hot-cohort data were fitted. Next graph, if a joint measurement is pursued, is detector support → cohort losses → number current → independent stress → residual covariance. Next action is to freeze a protocol testing whether a finite gate with measured inflow and outflow bounds identifies the initial decay rate. Prior author decisions in R347 remain open.

Both full analytical runs passed, including gitlinks. [Baseline](experiments/ET/baseline.txt) · [Expanded run](experiments/ET/full.txt) · [Targeted replay at 5f2626b](experiments/ET/verification.txt). PR #84 combines the two research branches with the original opening commit preserved.

## 2026-12-25 · ORR · Objective records and physical symmetry

[Reading guide](experiments/ORR/README.md) · [Paper](experiments/ORR/report.pdf) · [Formula registry](experiments/ORR/registry.md) · [Live journal](experiments/ORR/JOURNAL.md) · [Verification and interruptions](experiments/ORR/RUN-001.md) · [PR 85](https://github.com/clickbytes/EUREKA/pull/85).

The author requested an hour of recursive, analytical reasoning. The bounded question was whether invariance of descriptions suffices to infer the relativity principle. R365–R420, E-320–375. EUREKA cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4, time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1. Source labs remained read-only. No change of P001 or the original postulates. The five assignments rotated among three concurrent workers and a coordinator. The source ledger, review index, research priorities, ranked board and analytical driver were updated.

**Read first.** R384 and R393 separate law symmetry from report symmetry. The fixed-ray control R369 fails the stronger STO selection rule. R402 replaces that ray by state data in a test-limit example. R412 demonstrates a stress-silent linear wave within a known two-component framework. R415 requires a pure relative mode and a calibrated signed amplitude ratio. R416–420 distinguish periodic motion, stored count and trace in a derivative-coupled homogeneous medium. The source mass identity and the E6 isolation caveat survive. No operational universal clock or new empirical signal was established. Adjudicate the meaning of duration and the permitted matter class separately.

**Throughput.** Twelve protocol commits from 822a372 through 7af5e35 cover 56 groups of five targets. First protocol to 5a73916 with the last reviews took 2,131 s by Git timestamps. The complete evidence ledger at 88310aa took 2,235 s from first protocol, 7.52 target slots per minute before full regression and publication. Over the requested hour, 280 slots give 4.67 per minute including review and checks. Slots include assumptions, rejected implications and controls. There were 70 internal review files. No matched serial baseline, separate CPU-time measurement or external scientific acceptance exists, so no 10× claim is supported.

~~~bash
.venv/bin/python tools/research.py board > /tmp/orr-board.md
diff -u docs/NEXT-FIVE.md /tmp/orr-board.md
for study in B02 R201 R{365..420}
do
    .venv/bin/python -B experiments/$study/check.py || exit 1
done
.venv/bin/python -u tools/check.py --analytical --pins
git diff --check cdbc600..HEAD
~~~

**Checks.** B02 and R201 passed, the latter with 375 unique ledger IDs. [Targeted study output](experiments/ORR/verification.txt) at 88310aa. [Complete analytical replay](experiments/ORR/full.txt) launched at c77d207 passed through R420 and gitlinks in about 742 s. An earlier intermediate run exited 143 after R330. Its [log](experiments/ORR/interrupted.txt) and the successful [R331–420 recovery](experiments/ORR/recovery.txt) are retained. The final replay had no analytical code changes during execution. Check the execution record for review scope and the corrected incomplete index.

**Next graph, untested.** Start from R417 and R420 together with the pinned E6 and E6c proofs. The five connected questions below are candidates, without evidence numbers.

1. Can an isolated, finite-energy apparatus have the same integrated trace as the periodic control? Write the surface term for a bounded spatial region and keep the walls in the stress.
2. Which endpoint term survives for finite observation or periodic motion? Separate stationarity from time averaging and state the falloff assumptions.
3. At fixed shift charge and energy, can the local field profile be prepared and retained without an external supply? Check the X=0 interface before assigning a mass.
4. Would a complete supported device still distinguish the tagged amplitudes in R420? Include the mark reader, its energy, finite range and storage channel.
5. Which invariant record distinguishes competing models after common calibration, reset and the reading interaction? If a boundary identity prohibits the premise, stop and record that obstruction.

**One next action.** Freeze a protocol for the first surface-term identity against the E6c periodic control. Do not assign the periodic result to an isolated instrument.

## 2026-12-25 · Session 55 · R421 and R422

[Summary](FINDINGS/session-55.md). [Steps in Polish](experiments/R422/PLAN-PL.md). Evidence E-376 and E-377. Plan 96bec74. STO `27f8d868` was read only and nothing was applied to it.

~~~sh
for n in 421 422; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: the wording of O2 where T = 0; a principle that fixes the number of swings per trace; moving disturbances of the membrane device; the fixes made after review were not read again.

Next action: the author answers [the list](experiments/R347/LIST-PL.md). Then apply the matching `experiments/R422/all-*.patch` on a new STO branch and follow the to-do list in [R422](experiments/R422/NOTES.md). Revise P186 before sending [letter 3](experiments/R422/letter-3.md).

## 2026-12-25 · Session 56 · R423 to R427

[Summary](FINDINGS/session-56.md). Evidence E-378 to E-382. Plan fe7d18c. STO corrections are on `research/eureka-corrections-2026-12-25`, commit `0d916c3ca3f66aac8c720b1e1f987b78e4ff3c77`, base `27f8d868`; STO `main` is unchanged. Choices were delegated by the owner, see [decision 12](docs/roadmaps/DECISIONS.md).

~~~sh
for n in 423 424 425 426 427; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R344/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: GitHub Actions are blocked by billing. The device of R421 with a line pressure and a wall is unsolved. R426 needs a reason why only our copy is hot.

Next action: the owner decides on merging the STO branch. [Letter 3](experiments/R422/letter-3.md) is not to be sent.

## 2026-12-25 · Session 57 · R428 to R432

[Summary](FINDINGS/session-57.md). Evidence E-383 to E-387. Plan f93465f. STO pull request 121 merged as `1e99ddb4889c7d97223ec4f6ae617697d73b9d93`. P186 updated.

~~~sh
.venv/bin/python -B experiments/R432/check.py
.venv/bin/python -B experiments/R344/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: GitHub billing lock; STO pull requests 11 and 15 need changes listed in [R430](experiments/R430/NOTES.md); no reason known for the 2 × 10⁻⁵⁰ equality of the copies in R432.

Next action: the owner decides whether to send [the page](experiments/R431/package.md). Do not send it without that decision.

## 2026-12-25 · Session 58 · R433 to R437

[Summary](FINDINGS/session-58.md). Evidence E-388 to E-392. Plan 797b7ad. STO read only. The page for a physicist is held in [correspondence](correspondence/README.md) by the owner's decision.

~~~sh
for n in 433 434 435 437; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R433/review_check.py; .venv/bin/python -B experiments/R434/review_check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Local CI on the workstation checks `main` of this repository and of STO every 15 minutes: `~/git/labs/physics/RESEARCH-INFRA/workstation/eureka-ci.sh status`.

Unresolved: whether gravity allows the small coupling of the copy model (R435); the strange quark in the Oklo limit; GitHub billing lock; STO pull requests 11 and 15.

## 2026-12-25 · Session 59 · R438 to R442

[Summary](FINDINGS/session-59.md). Evidence E-393 to E-397. Plan cab6d85. STO read only.

~~~sh
for n in 438 440 441 442; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: the strange quark's part in the Oklo limit; the sensitivity K_q of the thorium clock; a reason for the small coupling that gravity respects; R439 and R441 are not reviewed.

Next action: the owner decides on [the proposed addition to STO](experiments/R439/proposal.md). Without that decision, read the primary papers on K_q in full and state what is established.

## 2026-12-25 · Session 60 · R443 to R447

[Summary](FINDINGS/session-60.md). Evidence E-398 to E-402. Plan fec1927. P186 revision 3. STO pull request 122 (`867415b818779cd888e232e5220be46123feafc9`) is open and not merged.

~~~sh
for n in 443 444 445; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R344/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: K_q of the thorium clock; R443 and R444 are not reviewed; two unconfirmed remarks on printed formulas (R443).

Next action: the owner answers [the list](experiments/R447/LIST-PL.md). Do not merge STO pull request 122 without that answer.

## 2026-12-25 · Session 61 · R448 to R452

[Summary](FINDINGS/session-61.md). Evidence E-403 to E-407. Plan 98afa16. STO pull request 122 is now at `302334223a22f8c9f9096bb441add2af68c0b226`, open and not merged.

~~~sh
for n in 448 449 451 452; do .venv/bin/python -B experiments/R$n/check.py; done
.venv/bin/python -B experiments/R448/review_check.py; .venv/bin/python -B experiments/R449/review_check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Unresolved: the Earth-charge correction (0.081) is not propagated into R449; R450 and R452 are not reviewed; no published limit on 1 + w₀ for a thawing field from the newest data was found.

Next action: the owner answers [the list](experiments/R447/LIST-PL.md). Do not merge STO pull request 122 without that answer.

## 2026-12-25 · Session 62 · R453 to R457

[Summary](FINDINGS/session-62.md). Evidence E-408 to E-412. Plan b043b9a. STO pull request 122 is now at `7769ac93337df7f760710567a1872e1894dc2073`, open and not merged.

~~~sh
for n in 453 454 456; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

Unresolved: R454 is not reviewed; the strange-quark share decides how strong Oklo is.

Next action: the owner answers [the list](experiments/R447/LIST-PL.md); then topic 2 of [R457](experiments/R457/NOTES-PL.md). Do not merge STO pull request 122 without that answer.

## 2026-12-25 · Session 63 · R458 to R462

[Summary](FINDINGS/session-63.md). Evidence E-413 to E-417. Plan 3d81581. STO pull request 122 is now at `da621a65e7d13cc874a9441a5937da988349d592`, open and not merged.

~~~sh
for n in 458 459 460 462; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

Unresolved: the strange term of the Oklo resonance; the baryon-induced mass in STO's N12; R458 is not reviewed.

Next action: the owner answers [the list](experiments/R447/LIST-PL.md). Then: N12 with the induced mass for c = 0 and c = 2/7. Do not merge STO pull request 122 without the owner's answer.

## 2026-12-25 · Session 64 · R463 to R467

[Summary](FINDINGS/session-64.md). Evidence E-418 to E-422. Plan cf9ae09. STO pull request 122 at `da621a65e7d13cc874a9441a5937da988349d592`, open and not merged.

~~~sh
for n in 463 464 466 467; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

Unresolved: STO does not fix c; N4 against free fall with the Sun as source (limits not opened); the electron-positron shift (estimate only); the strange term of the Oklo resonance.

Next action: the owner reads [the summary](experiments/R467/SUMMARY-PL.md) and answers [the list](experiments/R447/LIST-PL.md). Do not merge STO pull request 122 without that answer.

## 2026-12-25 · Session 65 · R468 to R472

[Summary](FINDINGS/session-65.md). Evidence E-423 to E-427. Plan 5ff0984. STO pull request 122 unchanged at `da621a65e7d13cc874a9441a5937da988349d592`, open and not merged.

~~~sh
for n in 468 469 470 471 472; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

Unresolved: whether an environment-dependent mass rescues the linear scenario; the vacuum-energy premise for any light field coupled to the Higgs; a nucleosynthesis code with a time-dependent v.

Next action: the owner reads [the summary](experiments/R467/SUMMARY-PL.md) and answers [the list](experiments/R447/LIST-PL.md), items 1 and 9 first. Do not change STO without that answer.

## 2026-12-25 · Session 66 · R473 to R477 · close of the day

[Summary](FINDINGS/session-66.md). Evidence E-428 to E-432. Plan 1aed732. STO pull request 122 unchanged at `da621a65e7d13cc874a9441a5937da988349d592`, open and not merged. Nothing was sent to anyone; the held page stays in `correspondence/`.

~~~sh
for n in 473 474 476; do .venv/bin/python -B experiments/R$n/check.py; done
python tools/check.py --analytical --pins
~~~

Unresolved: R473 and R474 not reviewed; STO does not fix c; the strange term of the Oklo resonance; a nucleosynthesis code with a time-dependent v; the vacuum-energy premise.

Next action: the owner reads [the summary](experiments/R467/SUMMARY-PL.md) and answers [the list](experiments/R447/LIST-PL.md), items 1 and 9 first. Do not change STO without that answer.

## 2026-12-25 · Session 67 · R478, R479 · final state of the day

[Summary](FINDINGS/session-67.md). Evidence E-433, E-434 (E-434 corrects E-429). Plan 4b917c3. STO pull request 122 unchanged, open, not merged. Nothing sent to anyone.

~~~sh
for n in 476 478 479; do .venv/bin/python -B experiments/R$n/check.py; done
~~~

Next action: the owner reads [the summary](experiments/R467/SUMMARY-PL.md) and answers [the list](experiments/R447/LIST-PL.md), items 1 and 9 first. Do not change STO without that answer.

Later the same day: a second ledger over sessions 62 to 67 ([LEDGER-2](experiments/R453/LEDGER-2.md)) found 15 stale sentences and 15 inaccuracies in the two Polish files for the owner. The [summary](experiments/R467/SUMMARY-PL.md) was rewritten and the [list](experiments/R447/LIST-PL.md) corrected; the stale sentences carry dated notes. No new evidence IDs.

Last change of the day: [R475's proposal](experiments/R475/proposal.md) was reviewed ([review](experiments/R475/review.md)). Scope in force for the linear scenario: excluded for a field excursion up to about one reduced Planck mass, and for N10's decaying field at any excursion. Use the corrected texts in the review.

## 2026-12-25 · Session 68 · R480 to R484

[Summary](FINDINGS/session-68.md). Evidence E-435 to E-439. Plan 012c0d0. STO pull request 122 merged (2fd8b9e). STO pull request 123 open at afe2c769, not merged. Nothing sent to anyone.

Replay: `.venv/bin/python -B experiments/R481/check.py`, the same for R482, R483, R484, and `experiments/R482/review_check.py`. STO: `workstation/sto-ci.sh research/n4-solar-free-fall` in RESEARCH-INFRA.

Open: the owner's choice of c ([variants](experiments/R482/WARIANTY-PL.md)); the N12 numbers are not computed in STO; the `o6-bounds` figure is not redrawn. **Next action:** the owner decides on pull request 123.

## 2026-12-25 · Session 69 · R485 to R489

[Summary](FINDINGS/session-69.md). Evidence E-440 to E-444 (E-441 corrects E-414, E-418, E-421). Plan 6dbd646. STO pull request 123 at f8a654a3e8e320b1c282dcf8aaa01ef213d12dce, open, not merged; it cites EUREKA 53c00a3488bc6f4d72c4b3551ab1b99b9364fd9d. Nothing sent to anyone.

Replay: `.venv/bin/python -B experiments/R486/check.py`, the same for R487, R488, R489 (R489 takes about a minute). STO: `workstation/sto-ci.sh research/n4-solar-free-fall` in RESEARCH-INFRA.

Open: the owner's choice of c; the `o6-bounds` figure in STO is not redrawn; the program of R486 is not in STO; journal texts of the two thorium papers. **Next action:** the owner decides on pull request 123.

**Repair the same day.** The checks of R483 and R489 read STO from a temporary clone, so the local CI failed on a4c5619 (session 68). They now take the clone from `STO_REPO` and, without one, say SKIP and run only their own recomputation. With the clone both pass in full.

## 2026-12-25 · Session 70 · R490 to R497

[Summary](FINDINGS/session-70.md). Evidence E-445 to E-452. Plans 3b9454a, 71eea86. STO pull request 123 merged (aecfff17). STO pull request 124 open at 658232de323b31863e512aa739ba9b58a200ac74, not merged. STO proposals 11 (f5b88a3b) and 15 (a090ad91) revised, not merged. Nothing sent to anyone.

Replay: `.venv/bin/python -B experiments/R492/joint.py` (about 105 s) and the `check.py` files of R490, R491, R492, R495, R496, R497. STO: `workstation/sto-ci.sh research/n12-computed` in RESEARCH-INFRA.

Open: the owner's choice of c; the public STO document is still of 16 December. **Next action:** a nucleosynthesis calculation with the quadratic field.

**Later the same day.** The owner approved merging STO pull requests 124, 15 and 11; all are in STO `main` d318f4bd. Flow graph for the owner: [STO-FLOW-PL](docs/STO-FLOW-PL.md). Next: R498 to R500, helium and deuterium.

## 2026-12-25 · Session 71 · R498 to R501

[Summary](FINDINGS/session-71.md). Evidence E-453 to E-456. Plans b770716, dcaa2c2. STO pull request 125 open at 0634f40fc376ae4085393530855c2b46540c8c14, not merged. Nothing sent to anyone.

Replay: `check.py` of R498, R499, R500. The network itself needs PRyMordial at the commit named in R498 and `R498_WORK`; about 15 minutes on 12 cores for the 1 % cases.

Open: the owner's choice of c; the public STO document is of 16 December; the deuteron response. **Next action:** the owner's decision on pull request 125 and on c.

**After session 71.** With the owner's approval: STO pull requests 125 (STO-CORR-06) and 126 (STO-DEC-01, c stays open) merged; STO `main` 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b, local CI 234 passed. Release `document-latest` replaced with that build (old files kept in `~/.local/share/research-ci/sto/published-backup/0606205`). The site is served from branch `gh-pages` (5763b544); the Pages source was changed from the workflow to that branch. To undo when Actions works again: `gh api -X PUT repos/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pages -f build_type=workflow`. Plans R502 to R508 are committed, nothing run. **Next action:** [the next hour](docs/NEXT-HOUR-PL.md), R506 first.

## 2026-12-26 · Session 72 · R502 to R508

[Summary](FINDINGS/session-72.md). Evidence E-457 to E-463 (E-459 not performed). Nothing merged to STO, nothing sent. Replay: `check.py` of R503, R505, R506, R507, R508.

Open: erratum of arXiv:2403.09325 not opened; code of arXiv:2402.08626 not seen. **Next action:** the owner's decision on the STO note and on writing to the authors.

Added after session 72: E-464 (R509, not reviewed). A draft question to the authors of arXiv:2402.08626 is in correspondence/, not sent.

STO pull request 127 (STO-CORR-07, head eddc4b41) is open and not merged.

## 2026-12-26 · Session 73 · R510 to R513

[Summary](FINDINGS/session-73.md) · [plans, revisions, checks and failures](experiments/R510/RUN-001.md). E-465–467 invert R509 and compare coverage and covariance. E-468–470 derive the quadratic clock norm, a four-reading consistency test and worst-phase precision thresholds. Inputs are archived in EUREKA 3951ac19d2d22c899bab311dbb90b50f525e0a7d. No sibling lab changes, publication to STO or external correspondence. No claim of novelty or experimental confirmation. The R509 review supersedes the earlier "not reviewed" note.

Reproduce from the root with Python 3.12.16 and SymPy 1.14.0.

~~~sh
. .venv/bin/activate
python tools/check.py --analytical --pins
python tools/research.py board > docs/NEXT-FIVE.md
python experiments/B02/check.py
python -B experiments/R509/check.py
python -B experiments/R510/check.py
python -B experiments/R510/coverage.py
python -B experiments/R510/bounds.py
python -B experiments/R511/check.py
python -B experiments/R512/check.py
python -B experiments/R513/check.py
git diff --check 3951ac1
~~~

Throughput was six reviewed analytical groups of five linked targets each in about 12 minutes through targeted verification and corrections, excluding the remaining integrated replay and Git publication. These are small dependent derivations. No 10× benchmark was measured. Two independent AI workers contributed reviews. No human physics review.

Open questions include the physical helium error floor, the relation between the density endpoint and a specific field history, and whether a shared clock drift can be removed without also removing the signal. The STO decision and correspondence from session 72 remain with the owner.

**Next action.** Freeze an analytical two-channel test before looking at clock data. The next graph is (1) specify two clock sensitivities and the shared drift direction → (2) eliminate that direction → (3) handle parallel and uncertain response vectors → (4) propagate bounded errors through the projection → (5) compare the projected three-reading threshold with R513's four-reading result, including finite exposures.

## Session 74 · 26 December 2026 · five-hour STO campaign, block 1

[Report](FINDINGS/session-74.md) · [P187](papers/P187/paper.pdf) · [N12 transfer](experiments/R546/NOTES.md) · [Verification and plan commits](experiments/R534/VERIFICATION.md) · [Evidence](FINDINGS/EVIDENCE.md) · [Reviews](FINDINGS/REVIEW.md).

Owner request began at 01:26 UTC and ends at 06:26 UTC (07:26 Warsaw). Four hourly continuations were scheduled in this thread for 02:26, 03:26, 04:26 and 05:26 UTC. No additional scheduling is needed. A scheduled run is not proof of execution. If another block is still publishing, inspect its state and avoid writing to its branch. Do not edit source labs or contact anyone. The last block should summarize the whole series. Preserve the separate plan, checks, review, branch push and merge workflow.

Branch research/R514-clock-channels from 1e060948b66f07f6e305c41966ecb193a7a7cb31. STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4, particularly docs/theory.md lines 68, 152, 154 and 159. P001 unchanged. New R514–548 and E-471–505. P187 revision 1 A01–A06, F01–F05 and atlas. No simulation, no empirical identification, no claim of novelty or scientific acceptance. Five small AI workers rotated under a three-worker concurrency limit. In approximately 54 minutes through the post-review replay at d616cd1, the team produced 35 linked records with five planned targets apiece, including a literature comparison and a manuscript synthesis. These are dependent results. No 10× benchmark was measured.

- R514–520 separate unrestricted shared drift from a fitted slope and revisit the E3 clock calibration. R521–528 identify the common-source, geometry and stability conditions for inferring a coupling. R529–534 cover the three-ratio residual, gate mismatch, profile and potential inversions, and P187.
- R535–538 give weighted oscillator tests and the rank condition. R539–542 include the corrected palindromic branch, exact shared-error tests, five-reading precision and timing aliases. R543–545 classify universal concealment by a free clock zero and bound its noisy alternatives. R546–548 separate fractional and log quadratic shifts in N12, including the three-level inverse and the noncommuting exposure transform.
- R534's registry check invokes R517, R525–527 and R533. The project runner now covers the other executable R510–532 records directly. R528 is literature only. Later records were run separately. The complete validation passed after a preliminary atlas-writing process terminated with exit 143. The first R544 control failed while its frequency substitution was missing. The run log preserves the correction. See the verification record for all exceptions and replay scope.

Commands from the repository root. The write command is recorded for provenance and is unnecessary for normal replay.

~~~sh
. .venv/bin/activate
git status -sb
git submodule status
git -C related/SPECIAL-THEORY-OF-OBJECTIVITY show 27f8d868ed16cc121bd908dd641cb5859611d6a4:docs/theory.md | sed -n '68p;152p;154p;159p'
python tools/check.py --analytical --pins
python tools/research.py board > docs/NEXT-FIVE.md
python experiments/B02/check.py
export PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override:$PATH"
sh tools/render.sh P187 >papers/P187/render.txt 2>&1
pdfinfo papers/P187/paper.pdf
pdftoppm -scale-to 720 -png papers/P187/paper.pdf /tmp/eureka-p187/revised
python tools/atlas_coverage.py --write
python tools/check.py --analytical --write --pins
python tools/check.py --analytical --pins
for n in $(seq 514 548); do
    [ "$n" = 528 ] && continue
    python -B experiments/R$n/check.py || exit 1
done
python tools/atlas_coverage.py
python tools/research.py board > /tmp/r534-board
cmp /tmp/r534-board docs/NEXT-FIVE.md
python experiments/B02/check.py
git diff --check 1e06094
~~~

Open issues include the actual calibration and averaging convention for N12, the absence of matched signed source detections, the physical meaning of a quadratic shift outside first order, the role of changing nuclear sensitivities and the conditioning of rank tests with unknown frequency. The owner retains all prior decisions on STO text and correspondence.

**Next action.** Freeze an interval-wide version of R545 before executing it. Next graph, with R540 and R546 as controls, is (1) specify known expansion and a bounded frequency interval with a free clock zero → (2) bound the variation of the four normalized gate rows over that interval → (3) propagate coefficient and reading errors into the rank determinant, including loss of invertibility → (4) exhibit a nonzero interval with uniform exclusion or an exact obstruction → (5) compare the log and fractional conventions, keeping exposure ordering explicit. Avoid a point-frequency scan. If the branch is complete, read the newest handoff before selecting another batch.

## Session 75 · 26 December 2026 · ordered clock exposures and finite S2

[Report](FINDINGS/session-75.md) · [P188](papers/P188/paper.pdf) · [Finite two-law comparison](experiments/R586/NOTES.md) · [Replay](experiments/R579/VERIFICATION.md) · [Source and study commits](experiments/R579/history.txt)

The owner assigned a two-hour STO block at 09:05:29 UTC on research/R549-four-gates from 93cf91af597d1b0db880c2ef7c65a7caaad2b828. The frozen STO input is 27f8d868ed16cc121bd908dd641cb5859611d6a4, docs/theory.md 68 and 159. E-506–543 cover R549–586. The first six groups tested the previous interval proposal, a conditional regular origin, a full frequency range, short late timing, affine drift and the amplitude prior. R579 supplies P188. R580–586 challenge the finite composition and acquisition assumptions with the two finite N12 laws. The 38 studies contain five linked analytical targets each. Throughput over the allocated two hours is 95 planned targets per assigned hour including synthesis, challenges and controls. The 10× benchmark requires comparable target costs. An AI challenge is internal. The source and owner acceptance remain separate.

Four finite readings exclude the specified freely phased pair's rival on a declared narrow band. The regular-origin all-positive-frequency certificate requires the R559 shaped acquisition, common epoch and fitted constant. The adjacent local affine question instead admits four-row exact interpolation with a declared response reserve. Five signed windows can rule out every single mode under both finite material choices with proper-time and readout assumptions. The example is far below demonstrated resolution and uses a designed ratio and phase. A four-gate hard-cap example is separate. The first regular all-frequency witness requires its precise common square-weighted profile and a free constant alone. The narrow-band free-phase pair has a divergent branch at zero proper time. Unknown line images in unequal apertures can mimic a fifth-level signature. The integrated check initially failed R201 due to a missing E-536 evidence entry. The ledger was corrected and the check preserved. [Run details, corrections and verbatim outputs](experiments/R579/VERIFICATION.md).

~~~sh
. .venv/bin/activate
python tools/check.py --analytical --pins
python tools/atlas_coverage.py
python tools/research.py board > /tmp/board75
cmp /tmp/board75 docs/NEXT-FIVE.md
python experiments/B02/check.py
python experiments/R201/check.py
git diff --check 93cf91a
~~~

[Exact report evaluation](experiments/R577/LEVELS.md) at e2906d2 consumes five text triples with deterministic closed budgets. Optional arithmetic controls are in experiments/R577/levels-test.py. The independent lines matched exactly.

**Next action.** Freeze R587 before testing a time-varying expansion on the actual R586 acquisition hull. Next graph, with R564 and R586 as controls, is (1) specify a proper-time bound on H and its derivative → (2) derive the modified signed curvature rate and a uniform event count → (3) bound the common phase and pair-weight cost at the true origin → (4) propagate calibrated timing and correlated drift through five signed comparisons → (5) exhibit a nonzero tolerated expansion interval or an exact alias for both response orders. The shared acquisition profile, clock composition, extrapolated matter origin, transfer to transitions and free strength reserve still require author review. No upstream text change or laboratory measurement was authorized or performed.

The full write and read-only replays passed R586, all 413 distinct selected R-series check IDs and gitlinks. Both first attempts, the uncommitted-prior gate in B02, the missing temporary link targets and the revised replays are preserved. The first six study groups and finite-law branch remain conditional. R579 contains the linked proof snapshot, archived direct stdout, build and test commands. The arithmetic replay in R577 remains independent of the model fit.

## Session 76 · parallel Atlas track

E-544 through E-547, R588–591, source and protocol pins, review limits and exact rerun commands in [verification](experiments/R588/VERIFICATION.md) and [session report](FINDINGS/session-76.md). Twenty targets in four batches, five per batch. No timed speedup established. Historical measurement gaps remain 17. See [next graph](experiments/R588/TRANSFER.md). Next Atlas action: obtain an independently calibrated rotating maximum at the pulsar spin before testing an upper envelope. R587 stays reserved for N12.

## Session 77 · Reader and source viability

[Session report](FINDINGS/session-77.md) · [Verification, commands and full transcripts](experiments/R598/VERIFICATION.md) · [Next five decisions](experiments/R598/TRANSFER.md). Source STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. EUREKA 9667142 through 6f16220, Atlas 41c166a through 542fd30, parent pin 41dd0c6. E-548 through E-554, R592–598. Seven completed analytical groups of five, 35 questions in about 140 minutes from the 12:30 UTC start through pin verification including the extended audit and overlap with regression. About 15 scoped questions per elapsed hour. No controlled speedup comparison. The historical 17 open fields remain.

Next graph for Atlas only. Independent nuclear and electronic response vectors → separately held molecular gain and reference → shared signed acquisition and covariance → falsifiable null with a nonzero excitation budget → independent prediction outside the matched scalar direction or report the obstruction. **One next action** is to freeze the matrix of the KRb/Cs gain, Yb optical control and two actual material contrasts with independent charge uncertainties before fitting any gradient. A signed response alone gives no radial excitation. R587/N12 keeps its separate owner priority. No STO edits or new manuscripts.

## Session 78 · Composition tests and P189 · closed 27 December 2026

[Report](FINDINGS/session-78.md) · [P189](papers/P189/paper.pdf) · [R607 notes and corrections](experiments/R607/NOTES.md). E-555 to E-563, R599 to R607. STO input 27f8d868ed16cc121bd908dd641cb5859611d6a4. R599 to R606 were committed on 26 December (8660679). The session then stopped before R607 had a replay, register or report. It was completed on 27 December: draft preserved at e8339ba, then corrections. Five AI workers and one further AI reviewer. No human physics review.

~~~sh
for n in 599 600 601 602 603 604 605 606 607; do .venv/bin/python -B experiments/R$n/check.py; done
export PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override:$PATH"
sh tools/render.sh P189
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python tools/check.py --analytical --pins
~~~

Open: whether STO assigns constant coefficients to excited whole atoms (author's decision); no terrestrial drive or measurement for the test; unit and parent annotations missing in P189; full text of Parthey 2010 not opened. The local STO-Atlas submodule holds two unpushed commits on research/shared-composition and eight untracked files. They were left untouched and the parent pin is unchanged. STO pull request 127 is still open.

**Next action.** Write a one-page account of the state of STO (excluded, open, what would make it predict something) before opening another measurement design.

## Session 79 · View from the top · 27 December 2026

[Report](FINDINGS/session-79.md) · [decision 30](docs/roadmaps/DECISIONS.md) · [R608](experiments/R608/NOTES.md). E-564, R608. STO read at `main` 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b through the GitHub API; the local STO clone still has `origin/main` at 27f8d868. One coordinator and four AI workers. No calculation, no new check script. No human physics review.

~~~sh
git diff --check
.venv/bin/python -B experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Changed: E-564 (attribution of the free-fall exclusion of a linear field), decision 30. Unchanged: every number of earlier sessions.

Open: how much of the Hubble tension a frozen half per cent can carry; whether the tuned free-fall case is printed anywhere; the owner's decisions on STO pull request 127, on any letter and on an outside reader. The local STO-Atlas submodule still holds two unpushed commits on research/shared-composition and eight untracked files.

**Next action.** After the owner's go: a plan commit for the blind re-derivation of the nucleosynthesis ceiling (R491 to R510), with its fail conditions written before any number is read.

## Session 80 · A ceiling from the first minutes · 27 December 2026

[Report](FINDINGS/session-80.md) · [P190](papers/P190/paper.pdf) · [decision 31](docs/roadmaps/DECISIONS.md) · [state of STO in Polish](docs/STAN-STO-PL.md). E-565 to E-571, R609 to R615, P190, roadmap 24. STO read at `main` 7933ea2d3689ed4ea2311544d3cbfa8a55bedb9b. Branch research/R609-ceiling from a4a5b98. Plans f71b2b4; worker results and first referee reports as returned e68dea3; corrections ce545d6; paper and registers in the commit that follows. One coordinator, six AI workers and five AI referees. No fit, no new network run, nothing sent to anyone, STO not edited.

~~~sh
for n in 609 610 611 612 614 615; do .venv/bin/python -B experiments/R$n/check.py; done
export PATH="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override:$PATH"
sh tools/render.sh P190
.venv/bin/python tools/atlas_coverage.py --write
.venv/bin/python tools/check.py --analytical --write
.venv/bin/python -B experiments/B02/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Changed: E-565 (lattice conversion derived a second time), E-566 (helium slope without a network), E-567 and P190 (ceiling of 1.70 km/s/Mpc under three stated conditions; none otherwise), E-568 (dated tests of the global closure), E-569 (attribution of the free-fall step), E-570 (score sheet of sibling numbers), E-571 (method benchmark retired, not performed). A dated note was appended to R608 (E-564). `tools/check.py` now runs R609 to R612, R614 and R615; P190 is on the shelf "Fields and sources". HYPOTHESIS.md carries a dated status note under H1. Unchanged: every number of earlier sessions.

Withdrawn in this session, with reasons in the notes: "every case has a ceiling" and "5 to 34 % of the gap" (R611); slope 1.0 for a fixed distance scale, now 1.50 (R611); converted curvature 3.4 +1.8/−1.6, now 3.3 +1.35/−1.5 (R612); "a class containing the closure's field" (R612); floor 1.5e-5, now 1e-4 (R612); figure limit 4e-11, now 1.4e-11 (R613); SEED E8 as −4.15 standard errors (R614); "2.65 to 3.94 %" for the whole gap, now 2.90 to 4.83 % (P190 review).

Throughput: seven studies and one paper in one session of about five hours of wall time, with eleven worker and referee runs. Every first version that carried a headline number needed a correction after review. No 10× benchmark was measured; H1 is retired as not performed (R615).

STO-Atlas submodule: the two local commits on research/shared-composition were pushed, and the eight untracked files (campaigns and reviews L to O) were saved unchanged on the remote branch preserve/unregistered-L-O-2026-12-27 (edca1b10). They remain untracked in the working tree, so the parent still shows the submodule as modified. The pin 542fd30 is unchanged.

Old worktrees beside the labs, listed and not removed (owner's decision; two hold one uncommitted file each): STO-MGREL05-history, STO-MGREL05-worktree (dirty), STO-NEXT96-analysis (dirty), STO-next-decision-G, STO-next-decision-G-modes, STO-NEXT-E3, STO-next-geometry-E4E5, STO-NEXT-M, STO-NEXT-MP, STO-NEXT-N-full, STO-NEXT-N-supplement, STO-r3-tranche-routing, clickbytes-NEXT96-plan. About 54 GB together. Every HEAD is contained in a remote branch.

Open: whether any case allows a shift of 2.9 % or more (not scanned); a neutron-proton input below 1.71 MeV (not run); the EMPRESS helium value (not evaluated); a fit of a frozen shift to the microwave background (no Boltzmann code here); no published fit of the closure's own universe. For the author of STO: the four notes at the top of the session report, and pull request 127. An outside reader is still the owner's decision.

**Next action.** A plan commit for roadmap 25: replay the network of R507 and R509 up to +5 % for the cases that reach the edge at 1.20 %, with one neutron-proton input below 1.71 MeV, fail conditions written first and a second worker to review the run.

## Session 80, the owner's decisions · 27 December 2026, evening

[Decision 32](docs/roadmaps/DECISIONS.md) · [addendum to the report](FINDINGS/session-80.md) · [review of the STO notes](FINDINGS/session-80-sto-notes-review.md). Branch docs/session-80-decisions from b79467b. No evidence ID changes. No new physics.

~~~sh
gh pr merge 127 --repo clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY --merge --match-head-commit eddc4b41c4e7fb2d145ba3dc5c8072c469170201
gh pr merge 128 --repo clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY --merge --match-head-commit 5f47d01f88ca05d4babbedf424e285ce28c26334
../RESEARCH-INFRA/workstation/sto-ci.sh main      # PASS at 2bc1e7a2 and at 5220b139, 234 passed, 2 skipped
git -C ../SPECIAL-THEORY-OF-OBJECTIVITY worktree remove <path>      # twelve top-level copies and one nested
git -C ../clickbytes worktree remove ../clickbytes-NEXT96-plan
~~~

STO `main` is now 5220b139b6959369a3b0ad56db21306278891631. It contains STO-CORR-07 (pull request 127) and STO-CORR-08 to 10 (pull request 128). The STO work was done in a fresh clone outside the labs; the local STO clone was not touched and its `origin/main` is still stale. This lab's pins and every "STO read at" line of session 80 still name 7933ea2d, the revision that was read.

Corrections to the section above: the old working copies held about 40 GB, not 54 (39 GB were freed). Neither of the two marked "dirty" held unsaved work: one had an empty lock file of 21 December (`campaign.scheduler.lock`, not held by any process), the other a nested working copy that was itself clean. Before removal each HEAD was checked against the live branch list of GitHub, not only the local copy of it. Git refused nothing; no force was used. Removed: STO-MGREL05-history, STO-MGREL05-worktree, STO-NEXT96-analysis (with the nested STO-NEXT-N), STO-next-decision-G, STO-next-decision-G-modes, STO-NEXT-E3, STO-next-geometry-E4E5, STO-NEXT-M, STO-NEXT-MP, STO-NEXT-N-full, STO-NEXT-N-supplement, STO-r3-tranche-routing, clickbytes-NEXT96-plan. Local and remote branches remain.

The README opens with "If you are a physicist". It is a standing invitation and the only one: nothing was sent. Keep it current when the headline of P190 changes.

Open, unchanged: the scan to 5 %; an outside reader, which goes back to the owner after that scan.

**Next action.** The plan commit for roadmap 25, as written at the end of the section above.

## 31 December 2026 · MIDDLEGROUND III side study · R616 / E-572

[First plan](experiments/R616/PLAN.md) · [follow-up plan](experiments/R616/EXTENSION.md) · [clock timing](experiments/R616/NOTES.md) · [bracketing](experiments/R616/BRACKETING.md) · [replay and pins](experiments/R616/RUN-001.md) · [internal challenge](experiments/R616/REVIEW.md).

A common force delay costs a term linear at small offsets. Known times on either side of each clock gate admit affine interpolation and a quadratic bound. A single mistimed gate can defeat curvature control. Two linked five-question analytical checks were completed. No benchmark or throughput claim. The matching scalar remains an exact rival. No change to P188, P190, the external law atlas, source pins or queue decisions.

Run from repository root with Python 3.12:

~~~sh
python3 -B experiments/R616/check.py
python3 -B experiments/R616/bracket.py
python3 -B experiments/B02/check.py
python3 -B tools/check.py --analytical --pins
~~~

The first two are independent of the legacy registry runner. Next in this comparison, obtain actual time tags → test the mismatch moments → price any missing drift bound → compute the exposure kernel → test the signed residual with joint errors. The separately agreed roadmap 25 scan remains the programme's main next action.
