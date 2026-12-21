set -eu
.venv/bin/python -c 'import sys; assert sys.flags.optimize==0'
git submodule foreach --quiet 'test "$(git rev-parse HEAD)" = "$sha1"'
board=$(mktemp)
bash experiments/R146/audit/replay.sh "$board"
.venv/bin/python experiments/R146/graph.py
for i in 146 147 148 149 150;do .venv/bin/python experiments/R$i/check.py;done
if test -f experiments/R151/check.py; then
 for i in 151 152 153 154 155;do .venv/bin/python experiments/R$i/check.py;done
 .venv/bin/python experiments/R151/graph.py
fi
git diff --check
git diff --check fccf67e HEAD
echo PASS whitespace
