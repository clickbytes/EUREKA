set -eu
git rev-parse HEAD
git submodule status
git submodule foreach --quiet 'test -z "$(git status --porcelain)"'
.venv/bin/python -V
.venv/bin/python -c 'from importlib.metadata import version;print("SymPy",version("sympy"),"jsonschema",version("jsonschema"))'
.venv/bin/python -u tools/check.py --analytical --pins
.venv/bin/python experiments/R145/check.py
.venv/bin/python experiments/B02/check.py
.venv/bin/python experiments/B06/check.py
.venv/bin/python experiments/R141/graph.py
.venv/bin/python tools/research.py board > "$1"
diff -u docs/NEXT-FIVE.md "$1"
echo PASS board
