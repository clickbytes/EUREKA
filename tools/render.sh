#!/bin/sh
set -eu
cd "$(dirname "$0")/../papers/P001"
tectonic paper.tex
pages=$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')
test "$pages" = 3
pdftocairo -f 3 -l 3 -singlefile -png -r 180 paper.pdf final-equations
pdftocairo -f 3 -l 3 -svg paper.pdf final-equations.svg
