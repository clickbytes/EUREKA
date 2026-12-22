#!/usr/bin/env bash
# Run from the repository root in an initialized checkout.
set -euo pipefail
date -u
bash experiments/R151/audit/replay.sh
.venv/bin/python experiments/R162/graph.py
git diff --check 2c476d3433fe888184279cbb9afbaa1fa399c2cd HEAD
git diff --check
echo "PASS session 15 range and working tree whitespace"
date -u
