# Five reported levels · exact arithmetic

[Decision sheet](../../papers/P188/final-equations.png) · [Derivation](NOTES.md) · [Use with changing sensitivities](../R586/NOTES.md) · [Instrument alias](../R578/NOTES.md) · [Code](levels.py) · [Replay protocol](LEVELS-PLAN.md) · [Independent check](levels-review.md)

To evaluate the P188 signed margin for a given calibration, supply five whitespace-delimited triples on standard input, one per line in increasing order. Columns are effective proper epoch in one shared unit, raw log level and closed absolute error in the same log units. Decimal strings, fractions and scientific notation are read exactly. Include all applicable nuisance costs. The five rows below are an exact arithmetic exercise with no field or time scale assigned.

~~~sh
.venv/bin/python -B experiments/R577/levels.py <<'ROWS'
1 9 1/10
2 8 1/4
4 16 1/2
7 17 1/3
11 28 1/5
ROWS
~~~

[Output](levels-example.txt). The best common margin is 127/100. The line has intercept 287/50 and slope 189/100 per supplied time unit. Subtract it to get 137/100, −152/100, 270/100, −197/100 and 147/100. Subtract the respective budgets from the oriented magnitudes. Rows 0, 1 and 4 tie at 127/100. Adding this margin to every error radius would leave a tie at zero, so the strict conclusion would lapse. With actual levels stored in a text file replace the here-document by input redirection.

Use arithmetic log centroids or common translated ratio profiles. Check the proper support hull, phase and sensitivity premises separately. In a log of an averaged positive ratio, alternating uniform half widths h and 2h under a pure affine input with slope magnitude ln(2)/h cause an offset difference of ln(5/4). A comparator based only on the centroids can therefore report a spurious positive result. The script sees only the five triples. Any unknown slope-dependent comparator costs must already be controlled or evaluated in a separate joint calculation. A positive printed value certifies strict shape under these premises. An inconclusive result leaves other exclusion procedures open.

The calibrated inputs must cover all rival errors. When comparing a designed pair directly with a rival include costs on both sides. A report already carrying noise needs the rival's error budget relative to that report. A common affine change cancels. Arbitrary independent timing shifts, changing clock zero, unknown shapes or signed exposure measures can invalidate the physical inference.

~~~sh
.venv/bin/python -B experiments/R577/levels-test.py
~~~

[Exact controls](levels-test.py) · [Test output](levels-results.txt). Reference values came from a separate calculation before running the uneven-spacing example. The replay covers orientation, line offsets, very small rational margins, ties and malformed inputs. No field data or simulations were used. Python 3.12.16, EUREKA plan 3da5a94, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4.
