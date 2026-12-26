# Session 75 · Evidence replay

2026-12-26 · E-506–543 · [Report](../../FINDINGS/session-75.md) · [P188](../../papers/P188/paper.pdf) · [Joint response](../R586/NOTES.md)

## Controlled inputs

The initial branch was research/R549-four-gates from the first line of [the history](history.txt). It had no pending owner edits. Session 75 follows the separately merged session 74. Frozen questions include their developmental context. The first six groups span R549–553, R554–558, R559–563, R564–568, R569–573, R574–578. R579 is the five-part synthesis. R580 checks the signed acquisition before the R581–585 material batch. R586 freezes a separate five-part challenge to the union and records the algebra error in [its run](../R586/RUN-001.md). Every protocol precedes that study's execution in [the plan map](history.txt). The proof and readout extensions were developed with knowledge of earlier targets. No blind or precedence claim is made.

The source pin and runtime versions are given in [the replay](individual.txt). The proper-time matter history, fixed material coefficients, positive square response, acquisition law and frequency calibration remain scientific assumptions. STO doc lines 68 and 159 are context. Other project gitlinks are held by the pin checker. No upstream scripts or observations were used. The required project suite still replays inherited executable controls, including R489. The new proofs use no trajectory search. The two final integrated replays ran in analytical mode. Both passed all 413 unique R-series controls selected by the runner. Individual replays used the later proof checkout in [the history](history.txt). The separate legacy command was omitted.

## Reproduction

From the repository root with the documented environment activated, use the following commands. The write flag was used to generate and inspect the new P188 atlas nodes. Only the read-only run is needed on an unchanged checkout.

~~~sh
. .venv/bin/activate
python tools/atlas_coverage.py --write
python -u tools/check.py --analytical --write --pins
git diff -- atlas/README.md atlas/sto.html
python -u tools/check.py --analytical --pins
for n in $(seq 549 586)
do
    python -B experiments/R$n/check.py || exit 1
done
python tools/atlas_coverage.py
python tools/research.py board > /tmp/board75
cmp /tmp/board75 docs/NEXT-FIVE.md
python experiments/B02/check.py
python experiments/R201/check.py
git diff --check 93cf91a
~~~

[Whole analytical write](analytical-write.txt) · [Read-only analytical run](analytical.txt) · [All 38 individual outputs](individual.txt) · [Scope and links](audit.txt) · [Paper inspection](RUN-001.md)

Every one of R549–586 exited 0 separately with its entire stdout present in the corresponding results.txt. R549 and R557 include header or explanatory material outside stdout. The other 36 outputs match after trimming whitespace. Proofs of sign preservation, compactness, shape, acquisition and winding also require the linked analytical steps. This protocol checks no arbitrary prose, unknown laboratory transfer, experimental sensitivity or priority.

## Defects, challenges and resolution

- The first project write and read-only replays both exited 1 in R201 at ledger equality. The newly added P188 review had no corresponding E-536 evidence entry yet. [First write](first-write.txt) · [First verification](first-pins.txt). The missing evidence entry was supplied and the ledger checked before repeating both. No assertion was weakened. The two unsuccessful replays logged their stdout and traceback with local absolute runtime prefixes shortened. The initial B02 board comparison also stopped because two selected rationale changes were still uncommitted. Its creation guard requested “Commit the selected priorities first”. Commit 0518081 records them. The initial link sweep flagged the two unfinished integrated transcripts. The final sweep includes both complete files.
- R549–553 use a local two-phase example. R552's abstract singular matrix demonstrates lost rank. Its realizability by physical gates is open. R553's center-only obstruction cannot certify the full phase interval. R560 uses the signed response with a specific anchored profile to cross the entire regular prior.
- R555's early phase choice varied within one support. R558 omitted an endpoint restriction. R561's first scope was incomplete. R562's signed coefficient counterexample and R564's backward angle invalidated two draft bounds. R569 required the extra log curvature argument. R573 records the unsuccessful simplification. R574 lost the unrestricted gain sentence. R576 corrected the derivative of the third-coordinate bracket and checked the full prior after the challenge. R578, R581, R585 and R586 record their failed controls. Each individual run retains its own intermediate status.
- The additional R579 manuscript reading and R586 CE4–5 audit are listed separately. Work used AI derivation and AI challenge, sometimes with a previous contributor assigned to a different study in the same graph. This is an internal check. Owner review of source conventions, acquisition and scientific acceptance remains open.

## Review scope and inputs

[Second joint review](../R586/review-2.md) · [Shape review](../R586/review.md) · [Acquisition assumption check](../R583/review.md) · [Full prior review](review.md). Ten research planning commits cover six original batches, R579, R580, the R581–585 material batch and R586. Every study carries its own development assumptions.

## Verification snapshots

Both registries and all executable analytical controls were on disk at 67b04db0039bf0d87597d60be7455beee466f1c9. The second write and read-only replays both started there. All 38 checkers used the same contents as in the direct run. The later rationale and route edits are covered on e2906d27608d455ff4440b9de8ab81bc5a7a47ee by the board, B02 and local-link verification. [The direct reported-level addendum](../R577/LEVELS.md) has its own independent non-simulation replay.

~~~sh
.venv/bin/python -B experiments/R577/levels-test.py
.venv/bin/python -B experiments/R577/levels.py < /tmp/five-rows
~~~

For the second command use the five exact lines of LEVELS.md as standard input. See [the R577 record](../R577/RUN-001.md). The common reference line is affine in the supplied effective time. Any change to the observing schedule requires another support and proper-time audit.

## Disposition

Both complete analytical runs exited 0 with identical bodies after the ledger correction. Inspection of the generated atlas showed five conditional statements for P188 and no changes to older formula records. The pin check accepted the read-only lab gitlinks. Board regeneration, B02, R201, the direct level replay and whitespace checks passed. The full English decision, physical caveats and next question are in [session 75](../../FINDINGS/session-75.md).
