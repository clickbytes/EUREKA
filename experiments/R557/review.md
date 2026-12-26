# Independent review · R557

Reviewed the plan and execution at `68d39c5` against the stated BB1–BB5 scope. This is a bounded mathematical audit, not a physical or empirical validation.

## Findings

- **BB1 integer alias:** Correct. For integer `j`, `sin(j(π−p))=(-1)^(j+1)sin(jp)`, so the entire record is invariant with the same amplitude and zero. The node at `p=π` and the positive example `p=π/6` are distinct and correctly handled.
- **Weighted finite-gate witness:** Correct pointwise: at `r=3/4`, the weighted difference is `([sin²(5π/8)−sin²(π/8)]/(3/4)²)=8√2/9>0`. Continuity gives a sufficiently narrow positive-width uniform gate with unequal integrals. This is an existence result, not a width or detectability bound. The appended four-level control at `h=1/4` is stronger and passes: its positive density and unknown offset/gain are included, and rows 1 and 3 pin those nuisance parameters before row 2 separates the aliases.
- **Three irrational cadences and nodes:** The stated four-sample argument is sound under a *single shared positive strength*, exact timing, and three pairwise irrational spacing ratios. Each constant group forces `sin²(p_i)=0`; equality then gives `p'T_i ≡ ±pT_i (mod π)`. Among three signs, two agree. A nonzero sum or difference would make that pair’s spacing ratio rational; the positive-frequency condition rules out the zero-sum exception. The proof also covers one dark group because it supplies the node constraint. If the shared strength may be zero, uniqueness fails; the notes correctly preserve this exception. **Mandatory fix:** this proof is prose only and is absent from `check.py`; the checker’s final dark control tests only the zero-strength branch. Add an exact symbolic control for the node/sign congruences and the three-cadence rational-ratio contradiction before treating BB5 as verified. Also distinguish this shared-strength theorem from R557’s earlier independent per-group coefficients.
- **R513 conversion:** The formulas are dimensionally consistent: `T=πℏ/(6m_lo)` and `T_alt=πℏ/(2m_hi)` have units of seconds; division by 31,557,600 converts to Julian years. The displayed values reproduce from the stated inputs, and `m_hi/m_lo=254/37` gives `p_hi=127π/111` at `T_lo`. These are conditional scale illustrations, not inferred masses or measured epochs. The finite gate duration `2hT` is constant in absolute time across the stated epochs, as planned.
- **Regular branch and moments:** Differentiation verifies `x=K sin(ωt)/t` solves the stated matter-era equation and is finite at `t→0+`. The checker verifies the moment definitions and the separate node/positive cases. It does not derive the physical response coefficient; that remains an explicit model premise.

## Optional objections

- The plan’s “weighted relative finite gate” is evidenced first by a point witness plus continuity; report it as such. The later exact `h=1/4` example removes the need to leave the alias separation purely existential for that chosen pair.
- The check labels the two-frequency mass coefficient control as part of BB2 but does not check the full R511 two-component record against a proposed single-mode record. The notes explicitly disclaim such a match, so this is a scope limitation rather than a contradiction.
- “Three pairwise irrational” is an exact mathematical premise, not something established by finite-precision timing. Any experimental use needs a quantitative separation/error bound.

## Replay

Command: `.venv/bin/python -B experiments/R557/check.py` (Python 3.12.16, SymPy 1.14.0). Exit 0. Output: conversion values as recorded in `results.txt`, weighted witness `8*sqrt(2)/9`, then both `PASS` lines including the appended finite-alias control. No simulation or other command was run for this review. The branch already had unrelated R563 working-tree modifications; they were left untouched.
