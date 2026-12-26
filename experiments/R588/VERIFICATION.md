# Session 76 · reproduction

Run from EUREKA with Python 3.12.16 and SymPy 1.14.0. The complete [baseline](baseline.txt) at 711a822 and [integrated run](integrated.txt) at 6838add used the same command with stderr captured. Both reached PASS gitlinks. The [focused transcript](replay.txt) at 251dc6d records translation, coverage, B02, evidence, versions, commands, hashes and the four byte comparisons. Subsequent packaging trims two trailing spaces in P188.md lines 5 and 7. Use the pinned revision for byte hashes.

    .venv/bin/python -u tools/check.py --analytical --pins
    .venv/bin/python -B tools/translation.py
    .venv/bin/python -B tools/atlas_coverage.py
    .venv/bin/python -B experiments/B02/check.py
    .venv/bin/python -B experiments/R201/check.py
    .venv/bin/python -B experiments/R588/check.py
    .venv/bin/python -B experiments/R589/check.py
    .venv/bin/python -B experiments/R590/check.py
    .venv/bin/python -B experiments/R591/check.py

The isolated Atlas bundle was cloned with git clone STO-Atlas.bundle into a fresh directory. From that clone python3 -B checks/replay.py /absolute/path/to/EUREKA passed, including import, graph and views. See [distribution](TRANSFER.md). An initial archive path was unwritable and a main-only trial bundle omitted HEAD. The delivered bundle includes both HEAD and main. Legacy numerical regression excluded under analytical mode. No historical review promotion. See [source limitations](PRIMARY.md) and [review](review-final.md).
