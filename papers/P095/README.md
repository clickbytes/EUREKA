# P095 · verification

From the repository root with the pinned inputs and .venv environment, run

~~~sh
.venv/bin/python experiments/R147/check.py
.venv/bin/python experiments/R148/check.py
.venv/bin/python experiments/R149/check.py
.venv/bin/python tools/check.py --analytical --pins
~~~

Each experiment folder contains PLAN.md, proof.md and RUN-001.md. See the [combined graph](../../atlas/README.md) for registry ancestry. Read the proof for domain and physical assumptions outside the exact checks. Build from this directory with Tectonic and Poppler.

~~~sh
tectonic paper.tex
n=$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')
pdftocairo -f "$n" -l "$n" -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f "$n" -l "$n" -svg paper.pdf final-equations.svg
pdftoppm -scale-to 710 -png paper.pdf /tmp/review
~~~
