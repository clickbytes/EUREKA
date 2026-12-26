# Session 77 · Verification and release

26 December 2026. Working baseline EUREKA 9667142. [Seven evidence groups](../../FINDINGS/session-77.md) with protocols 5ecddd1, 0111038, 164b434, 978222d, 433a7c7, 0935c00 and 00acb77, plus the retrospective terrestrial decision gate c3397cf. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 was read only. The EUREKA source evidence ends at 6f16220d561026ec47182a06511c7da4bd130c4c. Atlas 542fd306ce64fb00f13c92e71190e4ee8c5cacc4 was pinned by 41dd0c6. CPython 3.12.16 and SymPy 1.14.0 for the laboratory, system Python 3 for the standalone catalogue.

## Executed on the working branch

~~~sh
.venv/bin/python -u tools/check.py --analytical --pins
.venv/bin/python -B tools/research.py board > /tmp/atlas77-board
diff -U0 docs/NEXT-FIVE.md /tmp/atlas77-board
cp /tmp/atlas77-board docs/NEXT-FIVE.md
.venv/bin/python -B tools/translation.py
.venv/bin/python -B tools/atlas_coverage.py
.venv/bin/python -B experiments/B02/check.py
.venv/bin/python -B experiments/R201/check.py
for i in 592 593 594 595 596 597 598
do
  .venv/bin/python -B experiments/R$i/check.py > /tmp/atlas77-R$i
  diff -u experiments/R$i/results.txt /tmp/atlas77-R$i
done
.venv/bin/python -B experiments/R598/transfer.py | diff -u experiments/R598/transfer.txt -
git diff --check 9667142
~~~

Both analytical runs exited 0. [Before registering the new checks](baseline.txt) there were 417 distinct selected R identifiers. [Integrated replay](integrated.txt) has 424 including R592–598, with the scientific gitlinks passing. Literal failure strings inside hostile mutation exercises are expected. The integrated run started on the research tree at 127071f with the extended list pending commit. It overlapped editing and the later catalogue pin. Its R201 step saw 547 entries. It is not a single immutable final-tree transcript. [Separate checks](registry.txt) after committing the science and pin and adding E-548 through E-554 passed the regenerated board, all 554 review rows and local review destinations. All seven direct stdout comparisons matched. The transfer control is a separate calculation. Only the two rationale lines for P095/F04 and P096/F04 moved on regenerating the board. No P001 change, legacy numerical regression, simulation, upstream script, paper build or new empirical fit was required. The analytical transcript includes inherited checks. They do not constitute evidence for the new physics.

## Catalogue and recovery

~~~sh
git submodule update --init -- related/STO-Atlas
python3 -B related/STO-Atlas/checks/replay.py .
python3 -B related/STO-Atlas/tools/delta.py . 6f16220d561026ec47182a06511c7da4bd130c4c
~~~

[Catalogue verification](catalogue.txt) covers the import, dependency freshness, views, negative checks and links. The first release's intake and 20 dossiers remain separately versioned. E through K have their own scope signatures and review links. The additional delta run against the current scientific commit found no changes to historical cards or linked evidence. The 45 source aliases and 17 open stage-three entries are unchanged. The optional catalogue is outside the upstream scientific premises.

An isolated full-history local clone at 41dd0c6 used git clone --no-hardlinks --no-recurse-submodules. Only related/STO-Atlas was initialized, from GitHub. Its first replay passed, then git switch --detach 41c166a in the **temporary catalogue only** restored the earlier version. Its replay passed. The parent command git submodule update -- related/STO-Atlas restored 542fd30, replay passed again and git status --porcelain was empty. An initial shell attempt attached redirection to the here-document terminator and failed parsing before cloning. Moving redirection to the command fixed it. The separate lab and catalogue histories remain acyclic.

[Study runs](RUN-001.md) preserve corrections. See the R592–597 run files linked in the evidence log for prior rejected attempts. Review is internal and claim-specific. Neither approval by the author nor an external referee report is implied.
