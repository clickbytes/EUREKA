# R00 · Pilot run

Exploratory reconstruction, 2026-12-21. Source revision is the Git commit introducing this log. Use git log --diff-filter=A -- experiments/R00/RESULTS.md to locate it.

Python 3.12.16, SymPy 1.14.0, Tectonic 0.17.0, Poppler. No sampled data or random seed.

~~~sh
python tools/check.py --write
python tools/check.py
sh tools/render.sh
~~~

All six groups passed. The normalized momentum z=2 gives 2.23606797749979 for R, 2.3250027473578645 for L and 1.0869165621356836 for the L norm. The series difference begins at fourth order. The offset test differentiates the energy with respect to a after substituting U=a m c² at fixed m and p. It returns mc² while velocity remains independent of a.

The initial typesetting run misread bracketed reference labels after line breaks. Grouping the labels fixed compilation. Three rendered pages were inspected. Formulae are checked by explicit symbolic expressions in code. The run did not test a new physical theory or establish novelty.
