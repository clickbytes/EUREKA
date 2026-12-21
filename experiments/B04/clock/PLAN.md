# B04 supplement · Cover the missing operations on proper time

Coordinator, 21 Dec 2026. Starting tree d606a1f. Use the same B04 interface, independent cross-review, mutation controls, tolerance and reporting requirements. The three original families and timing set remain fixed. This is a separate, untimed development extension using hand translations of known controls, including R122. No new evidence, physical protocol or unpaired speedup comparison.

~~~mermaid
flowchart TD
 A[1 Check time dimensions and integrate] --> B[2 Break the mean-speed substitution]
 B --> C[3 Contrast the endpoint limit with a cap series]
 C --> D[4 Propagate a budget and eliminate a knot]
 D --> E[5 Remove a nuisance moment and map the rate]
~~~

Dimensionless lab speed, SI time and path lengths in P017/F01 only. Require ten distinct primary inputs. P017/F01 dimensions, F04 time integral, F02 equal-mean pair. P062/F02 endpoint limit and P074/F01 local cap series. P074/F03 smoothing error propagation, P075/F01 two-point elimination, F02 exact nuisance removal, F04 endpoint scan bound, F05 rate map. Check independently against time-domain sums, domain failures, endpoint asymptotics, a two-point witness, and the R122 finite laws. Forbid using a local series near the singular endpoint, mistaking the upper budget for a fixed moment, or inferring the witness proof from a zero residual. Positive and negative controls, exact or absolute tolerance 1e-10. Run .venv/bin/python experiments/B04/clock_check.py. Budget ten minutes plus review. Stop with verified coverage or record gaps, log plan SHA and commands.
