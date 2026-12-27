# R615: the method benchmark needs at least 31 tasks, so it is retired unrun

E-571, 2026-12-27. [Plan](PLAN.md), [check](check.py) (`.venv/bin/python -B experiments/R615/check.py`, standard library, ends `PASS R615`), [run](RUN-001.md). A sample-size calculation. No task was run and nothing is claimed about the method.

[H1](../../HYPOTHESIS.md) asks whether a derivation helped by an explicit graph of premises beats a direct derivation, under the same inputs, time and tools, on tasks scored by someone else. The lab opened with this question on 21 December and never ran it.

## Verdict

1. **A fair run needs 31 to 61 tasks.** The plan fixed the smallest improvement worth having before the computation: from 50 % to 75 % of tasks correct with complete premises, tested at 5 % (two-sided) with 80 % power.

| Design | Tasks needed |
|---|---|
| two separate groups of tasks | 58 in each group |
| each task done by both arms, arms independent within a task | 61 |
| each task done by both arms, most favourable case (the graph arm never loses a task that the direct arm wins) | 31, exact |

2. **With 20 paired tasks the most favourable case has 38 % power.** A run of that size would most likely show nothing, whichever method is better.
3. **The rule of the plan applies: above 20, retire.** The benchmark is recorded as **not performed** and retired on 2026-12-27. This is a decision about cost. It is not a result about the method, in either direction.
4. The related goal "ten times the throughput" in the batch guide was also never measured. It stays a goal and no figure in this lab supports it.

## Why retire it now

Each task needs two workers and an independent scorer, so 31 tasks are about 90 agent runs, and the tasks must be ones a pretrained model cannot recall (H1 says so itself). The lab's work has moved from testing a derivation method to auditing one theory. The answer would not change the next step of [decision 30](../../docs/roadmaps/DECISIONS.md).

## How it was computed

- Two groups: the usual normal approximation with the pooled variance under the null.
- Paired, independent arms: the formula of Connor (1987) for McNemar's test, with discordant probability 0.5 and difference 0.25.
- Most favourable pairing: discordant pairs occur with probability 1/4 and all point one way. Six such pairs are needed for a two-sided sign test at 5 %. The least number of tasks with at least 80 % chance of six is found by an exact binomial sum.
- Negative control: an improvement from 50 % to 95 % would need 16 paired tasks and would pass the rule.

## Limits

- The smallest useful improvement (25 points) is the coordinator's choice. A lab that cared about 10 points would need several hundred tasks; one content with 45 points could run it.
- The first two counts use a normal approximation. The third is exact for its stated case.
- Retiring is reversible. The plan's rubric fields (task list, scoring, stopping rule) were never registered and remain to be written if the owner reopens it.
