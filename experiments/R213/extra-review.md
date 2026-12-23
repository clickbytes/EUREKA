# R213 independent arbitrary-n share feasibility challenge

## Method and scope

I compared `share_interval` in [`share.py`](share.py) with an independent exact linear-feasibility formulation at fixed rational share values. The test covers four selected systems with 3, 3, 4 and 5 constituents. It uses exact rational SMT in local Z3 4.13.3 (`QF_LRA`); no numerical fitting, simulation, or project dependency was added. The test driver is [`extra-review.py`](extra-review.py).

For exact constituent ratios `x_i`, union ratio interval `[u_-,u_+]`, measured intersection ratio interval `[d,e]`, and a fixed candidate `0<r<1`, the independent system uses first-channel weights `w_i` and `c=rh`. It checks

- `sum_i w_i = 1+(n-1)r`;
- strict positive exclusive first-channel actions `w_i>r`;
- `dr <= c <= er`;
- strict positive exclusive second-channel actions `x_i w_i>c`;
- `u_- <= sum_i x_i w_i-(n-1)c <= u_+`.

A common slack `t>0` is imposed on the strict inequalities. Thus satisfiable means a positive-action witness exists; unsatisfiable means no such witness exists at that fixed `r`. For each candidate I compared that exact result with `share_interval(...).contains(r)`. This is a bounded set of fixed-`r` controls, not a proof of the arbitrary-`n` interval formula or a full projection of all possible inputs.

## Exact inputs and outputs

All listed constituent and union intervals are degenerate exact rational boxes. The shared-intersection interval may be nondegenerate.

| Case | Constituent ratios | Union | Intersection | Candidate `r` values |
|---|---|---|---|---|
| n3 mixed | `(1,1),(4,4),(4,4)` | `(6,6)` | `(1,1)` | `1/2, 2/3, 4/5, 9/10` |
| n3 equal | `(2,2),(2,2),(2,2)` | `(3,3)` | `(1,1)` | `1/4, 1/2, 3/4` |
| n4 varied | `(1,1),(2,2),(3,3),(5,5)` | `(4,4)` | `(1/2,3/2)` | `1/5, 1/2, 4/5` |
| n5 ties | `(1,1),(1,1),(3,3),(3,3),(6,6)` | `(7,7)` | `(1,2)` | `1/10, 1/3, 2/3, 9/10` |

Complete output (identical on two consecutive runs):

```text
n3 mixed: returned r interval = Interval(low=Fraction(2, 3), high=Fraction(5, 6), low_closed=False, high_closed=False)
  r=1/2: exact QF_LRA=unsat; share_interval.contains=False
  r=2/3: exact QF_LRA=unsat; share_interval.contains=False
  r=4/5: exact QF_LRA=sat; share_interval.contains=True
  r=9/10: exact QF_LRA=unsat; share_interval.contains=False
n3 equal: returned r interval = Interval(low=Fraction(1, 2), high=Fraction(1, 2), low_closed=True, high_closed=True)
  r=1/4: exact QF_LRA=unsat; share_interval.contains=False
  r=1/2: exact QF_LRA=sat; share_interval.contains=True
  r=3/4: exact QF_LRA=unsat; share_interval.contains=False
n4 varied: returned r interval = Interval(low=Fraction(0, 1), high=Fraction(6, 11), low_closed=False, high_closed=False)
  r=1/5: exact QF_LRA=sat; share_interval.contains=True
  r=1/2: exact QF_LRA=sat; share_interval.contains=True
  r=4/5: exact QF_LRA=unsat; share_interval.contains=False
n5 ties: returned r interval = Interval(low=Fraction(1, 4), high=Fraction(8, 11), low_closed=False, high_closed=False)
  r=1/10: exact QF_LRA=unsat; share_interval.contains=False
  r=1/3: exact QF_LRA=sat; share_interval.contains=True
  r=2/3: exact QF_LRA=sat; share_interval.contains=True
  r=9/10: exact QF_LRA=unsat; share_interval.contains=False
PASS 14 exact rational fixed-r LP comparisons across n=3,4,5
```

No mismatch was found. All 14 candidates agreed, including open endpoints, a closed singleton, equal-ratio ties and a nondegenerate intersection interval. The review does not establish physical truth or general correctness outside the stated action model.

## Reproduction

From the repository root, with the configured environment and local `z3` executable:

```sh
python -VV
.venv/bin/python -c 'import sympy; print(sympy.__version__)'
z3 -version
PYTHONPATH=experiments/R213 .venv/bin/python experiments/R213/extra-review.py
```

Observed environment: Python 3.13.5, SymPy 1.14.0, Z3 4.13.3 (64 bit). The script uses Python's `fractions.Fraction` to emit rational SMT-LIB constants and invokes `z3 -in -smt2` once per fixed-r candidate. Exit status 0, no failures.

An initial scratch comparison through SymPy's simplex interface was discarded after its handling of equality constraints gave an invalid witness on the n=5 control. The recorded result uses Z3 directly with the equality represented as two opposite linear inequalities; its SAT/UNSAT result was deterministic on replay. No source implementation changed during this review.
