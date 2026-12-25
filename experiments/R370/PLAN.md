# R370 · Can exchanged tick records determine the dilation left by a causal cone?

2026-12-25 UTC. ORR coordinator, E-325. Parent R369 (in development) and [FR02 cone route](../R221/F03.md) at cdbc600, STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Record design example: two receding clocks in 1+1 dimensions compare adjacent pulses, with one constant rate left free. A ratio of arrival slopes may fix the missing scale. Distinguish frame coordinates from physical clocks. The suggestion is known before testing.

1. F01 · Calculate both slopes from intersections using a single affine chart, SI, constant speeds and rates, common origin.
2. F02 · Invert for speed and clock rate with and without a known relative calibration.
3. F03 · Test which reciprocal condition selects metric clock rates. Withhold the relativity principle, time dilation, invariant metric and observer-independent one-way speed as conclusions. Declare every signal and synchronization input.
4. F04 · Reconstruct a radar chart. Identify what a resynchronization changes and which statements survive it.
5. F05 · Drop reciprocity or the single-chart assumptions. Supply an exact countermodel and distinguish a measured rate equality from a universal principle.

Controls: stationary and separated tracks, positive intervals, one speed below the signal speed, signal limit, one failed admissibility branch. End at exact algebra or explicit obstruction, no simulations or new data. Independent review, symbolic check with .venv/bin/python -B experiments/R370/check.py and shared ORR replay. Log failures, review, timing and commit. Conditional E1 only.
