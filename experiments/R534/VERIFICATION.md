# Session 74 · execution and verification

26 December 2026 · EUREKA research/R514-clock-channels from 1e060948b66f07f6e305c41966ecb193a7a7cb31. STO gitlink 27f8d868ed16cc121bd908dd641cb5859611d6a4. See [the report](../../FINDINGS/session-74.md), [claim index](../../FINDINGS/EVIDENCE.md) and [review scope](../../FINDINGS/REVIEW.md). Each study has its own source notes and run record. No external correspondence, new simulations or source-lab edits. The archived analytical suite includes earlier numerical controls. No legacy-only run was requested.

## Frozen work and boundaries

| Studies | Plan commit | Execution and corrections |
|---|---|---|
| R514–516 | 3795163 | fea6156, cf4d0bc · common drift, gates, reference |
| R517 | 0f21d35 | 0dba8a5 · signed sources |
| R518 | 4f8aa07 | 9b05b2d, 4db1565 · source windows |
| R519–520 | f8bbfde | ffcabc7, 158df8c · signed partials, raw trends |
| R521–525 | ab6a04e | 51762fb, 7a23386, 8e7e600, 22925c1 · transfer, spans and inverse |
| R526–528 | 272770d | a067c49, 30ce5a4, c5e8440, 4935923 · global law, stability, literature |
| R529–533 | 8819035 | 1355c4d, 43accb6, 2f7ee6a, 4935923, 1ea969d · comparison and dynamics |
| R534 | 9bcb839 | e22584e, 1ea969d · P187 and graph |
| R535–539 | 8a9276f | 0272c9b, 09e5eed, 75712fb, 94d2dcd, 1ede6f1, 4397c58 · weighted tests and rank |
| R540–542 | 975ed42 | decb1b3, 75712fb, b600e06 · precision and aliases |
| R543–545 | 54b3900 | 0b9d235, aab75cd · hidden fields and exclusion |
| R546–548 | 4abb883, AQ4 extension 5431101 | R546 at 68f7cf7 and the subsequent transfer records · log and fractional conventions |

Local execution used Python 3.12.16, SymPy 1.14.0 and mpmath 1.3.0. [Paper build](RUN-001.md). Parallel worker roles were projection, gates, reference, clock audit and gravity audit. Five small agents rotated through at most three concurrent worker slots. Review was independent of the respective derivations within the AI team. No human scientific review. These are linked developments with known inputs. The session makes no claim of blindness or a speedup benchmark.

## Project regression

Commands from the repository root with the local virtual environment active.

~~~sh
. .venv/bin/activate
python tools/check.py --analytical --pins
python tools/atlas_coverage.py --write
python tools/check.py --analytical --write --pins
python tools/check.py --analytical --pins
python tools/research.py board > /tmp/r534-board
cmp /tmp/r534-board docs/NEXT-FIVE.md
python experiments/B02/check.py
~~~

1. The baseline at 158df8c returned 0. Its [full output](../R510/integrated.txt) matched the previous log byte for byte, SHA-256 af189bafcfe1f7ba1196487c0053edbd7eb4c6785cfbf77ca1b0349a359ba3df.
2. With the new files being prepared on 9bcb839 the atlas write started at 01:55:49 UTC. The generated diff adds 10 graph edges, 6 assumptions and 5 equations. The subject index moves from 854 to 859 records and from 168 to 169 papers. P001 is unchanged. The process terminated with exit 143 after R352. Its [entire captured output](interrupted.txt) is the first 27,741 bytes of the completed run. The cause was not established.
3. The independent read-only regression began at e22584e at 01:56:06 and returned 0 at 02:12:54 UTC. Its [complete output](integrated.txt) has SHA-256 b853388a977352ade5741dab6258ffdf7bae96acc0a1e2469085ed1c3a77c8cd. It includes the workflow policy, new R534 registry check, children and R510–532 analytical scripts where applicable, the atlas equality check and gitlinks. It ran in the same working tree as ongoing research. It was not a replay of every later commit. Later studies have a separate targeted replay.
4. Comparison rationales changed at 0489dc0. The regenerated board is byte-identical to docs/NEXT-FIVE.md. [B02 output](board.txt), exit 0. The ranked proposals remain advisory.

## Corrections and negative controls

- R514 now distinguishes one three-point difference from a four-reading statistic. R515 retains the product of both nuisance responses and the difference in gate averages. R518 supplies the missing central shift. R520 withdraws the first raw-slope witness after checking the free offsets, with [second review](../R520/review-2.md).
- R523 repairs the time unit and integrates the support-gap example. R530 fixes a printed Julian-year fraction and one rounded duration. R531 explicitly requires the moments and fixes the dimensionless reporting ratio. P187 cites R522 and R523 for its transfer caveat.
- R539 at 1ede6f1 misidentified the central-zero pattern as alternating. The [corrected branch](../R539/RUN-001.md) sums the increments to a palindrome. R542 replaces an undecided integer predicate with an exact minimal-polynomial check.
- The first coordinator batch finished through R543, then hit [AO1 during R544 development](early-R544.txt). That check asserted a relation on unconstrained symbols. [R544](../R544/RUN-001.md) now substitutes the relation into the equation. At aab75cd all 31 scripts through R545 passed in a fresh loop. The R545 checker was subsequently extended to both signs of the cross-term interval. The local link check first ran before the R544 record existed and was repeated after assembly.
- R528 is a scoped reading of prior literature with [source versions and commands](../R528/RUN-001.md). No symbolic proof or claim of originality comes from that comparison. Other drafts and unsuccessful control constructions are recorded in the individual run logs.

## Final targeted replay

Run at 804023ad670fcc226eb10e654d63e39baf9b51ce. [Full output](targeted.txt) with SHA-256 5fbf5a636500cddbd42c308c0eb72cfcfcaaab608e630e5c8b6c9394d0d8d788. All 34 executable studies returned 0, including the amended interval control, followed by atlas coverage, an unchanged board and B02. R528 remains a source comparison. The script below gives the control sequence. The saved log additionally prints the commit, versions and a label for each command.

~~~sh
set -eu
. .venv/bin/activate
for n in $(seq 514 548); do
    [ "$n" = 528 ] && continue
    python -B experiments/R$n/check.py
done
python tools/atlas_coverage.py
python tools/research.py board > /tmp/r534-board
cmp /tmp/r534-board docs/NEXT-FIVE.md
python experiments/B02/check.py
git diff --check 1e06094
~~~

The R546 source lookup first tried the root, then found docs/theory.md at the pinned commit. The R547 draft divided by the clock baseline twice and mis-signed a negative example. Both were corrected before this replay. R548 records the stalled symbolic simplification and the closed-form substitution. The local link check initially parsed the matrix evaluation in R538 as a relative link. The text was disambiguated. A preliminary evidence scan ran before the R547 run record was ready. The complete scan uses the final 35 records.

Final post-review repetition at d616cd17525fc4d94c883e5df000bf308e32556c on 26 December 2026, 02:20:08–02:20:33 UTC. All 34 scripts, atlas coverage, comparison board and B02 passed again after R547's unit annotations and R548's additional controls. The full log matches targeted.txt byte for byte except the first line containing the checked commit. The final index and link pass checked one plan, note, run and review per ID, unique evidence and review rows, study links from the report and 471 added local Markdown destinations. The links check covers paths, excluding remote URLs and section anchors.
