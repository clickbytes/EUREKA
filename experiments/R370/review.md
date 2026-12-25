# R370 · Independent two-slope audit

2026-12-25 02:38:46 UTC. E-325. Reviewed [protocol](PLAN.md), [derivation](NOTES.md) and [controls](check.py). Replay with `.venv/bin/python -B experiments/R370/check.py`. PASS R370 intersections, inversion, gain, two charts, resynchronization, second cone. Algebraic controls only. This reviewer developed the separate rail example in R368.

## F01–F02 · Time stamps and gain

Let B be at coordinate time t when it reflects a tagged pulse. The A time stamps are t−(L/s+bt) and t+(L/s+bt). Their average is t and their half difference is L/s+bt. Dividing changes in these two quantities gives (XY−1)/(XY+1), independently of the B gain. The B reading changes by XΔt_send. Divide by the A average change (1+XY)Δt_send/2 to recover 2X/(1+XY). This derivation uses the symmetric speed convention. The echo separates the fractional radar velocity from gain. At b=0 a nonzero separation still gives a constant echo delay 2L/s.

## F03 · Where reciprocity enters

For raw readings a fixed multiplier κ changes X/Y by κ² and leaves XY intact. The calibrated slopes are X_raw/κ and κY_raw. Their equality means X_raw=κ²Y_raw. The example at b=3/5 gives the calibrated metric pair (2,2) and the equal-coordinate-rate pair (5/2,8/5), each with product four. A calibration drift can mimic the entire rate change. Equality for one speed cannot enforce equality for all speeds. Reading intervals from opposed channels requires using interval ratios in both.

## F04 · Boundary correction

The original draft's intersection prescription fails for b=0 and L>0. Parallel separated lines never meet. Reported to the coordinator. Instead choose the B event at t=0 as the local origin, put ξ=(x−L)/s and subtract h₀. B then lies at ξ=bt and A is at ξ=−L/s. For a right-hand reflection at (t,ξ), departure and return labels are a(t−ξ)/(1−b), a(t+ξ)/(1+b). Their product gives a²(t²−ξ²)/(1−b²). This works for the parallel case and for receding tracks. If one first translates both chart origins to an actual intersection, that construction needs b≠0 or L=0. Distances from an offset origin must use differences between events. Under resynchronization the return ray's speed magnitude is s/(1−ε). A displacement of B over Δt̃ gives a return delay increment b(1−ε)Δt̃/(1+εb). Including the local elapsed coordinate interval recovers Y=(1+b)/a.

## F05 · Check the second cone

The forward test ray has coordinate increments proportional to (1,1/2) in (t,x/s). For the metric-scale map at b=3/5 this becomes (7/8,−1/8), hence speed −s/7. This observation would test a second signal family. An inference about law symmetry still requires distinguishing externally fixed structure from a prepared material state. Closure with an inverse assumes extending the receding branch to signed rapidities. A positive scale with that group property and reflection must square to one.

**Scope.** Conditional support after keeping the parallel-track branch explicit and correcting instrument gains before equating the slopes. No new measurement or evidence for a universal dilation law.
