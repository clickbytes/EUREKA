# Start here · R00 to R01

**Next task:** independently reproduce the P001 pilot, then freeze [R01](experiments/R01/PLAN.md) before deriving the two-pulse result. No past chat is required.

## Session start

Read [AGENTS.md](AGENTS.md), check git status, record HEAD and follow the [setup](README.md#reproduce-the-pilot). Run the following in the configured environment.

~~~sh
git rev-parse HEAD
python -V
python -c "import sympy; print(sympy.__version__)"
python tools/check.py --pins
~~~

For the pilot expect six PASS lines for newton, root, norm, offset, log and series, plus the gitlink check. At z=2 expect R about 2.236068, L about 2.325003 and the logarithmic norm about 1.086917. Recompute the coefficients independently, for example by expanding velocity and integrating. Record the commands and any disagreement. Inspect the PDF and compare each formula to the registry.

## State of the work

- P001 revision 1 is an exploratory working paper. The root and logarithmic example come from SEED. The variable-curvature exercise highlights energy-zero ambiguity. No empirical model comparison has been executed.
- Atlas generation and six symbolic checks work for P001 only. The graph checks parent ordering. It cannot certify the physics, read LaTeX or independently parse the registry expressions.
- The [run record](experiments/R00/RESULTS.md) gives the tested environment. External repositories are pinned inputs, never required for the local symbolic checks.
- No R01 run has been executed. Keep historical reconstruction and independent modern consistency checks separate. Do not silently use U=mc² in a proof of that relation.

## First deliverable for the next agent

On research/R01-premises write an independent reproduction log, a per-arm premise table and a plan commit with the stopping rule and tolerance. Record that SHA in the subsequent run log. Then execute A–D and prepare P001 revision 2 with explicit derivations and a final comparison sheet. If B lacks a transfer law, say so. Preserve negative results and update this handoff. Leave unrelated labs untouched.
