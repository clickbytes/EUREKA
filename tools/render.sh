#!/bin/sh
set -eu
cd "$(dirname "$0")/../papers"
for dir in P*/; do
  (
    cd "$dir"
    tectonic paper.tex
    pages=$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')
    test "$pages" -ge 2
    pdftocairo -f "$pages" -l "$pages" -singlefile -png -r 180 paper.pdf final-equations
    pdftocairo -f "$pages" -l "$pages" -svg paper.pdf final-equations.svg
  )
done
