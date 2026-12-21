# R69/T04 · Integrated clock shares

## Sources and scope

This target combines time-matters D1-068 (pinned `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1`) with EUREKA P019 revision 1 (`papers/P019/registry.json`, F03–F04; publication parent commit `f9e43c3`). D1-068 derives the first-order local process rate on the common-share line as `R_i=b_i+(1-b_i)D`, and says a common rate factor requires equal shares across processes under its walk assumptions. Here the plan separately assumes an adiabatic local integration rule along a forward ideal-clock trajectory; D1-068 itself does not prove that continuum rule. P019/F03–F04 supply conditional sharp proper-time bounds under rest endpoints, duration, distance, acceleration and speed-cap premises. This is a mathematical transformation, not an empirical clock calibration. D1-068 is a first-order process-rate result; extending it across a variable-speed history and identifying the integrated reading with a physical clock require the additional assumptions stated here.

Let lab duration be `T>0`, proper time be `tau`, and normalized proper-time share `r=tau/T`. For each process, assume constant share `b_i in [0,1]` and local normalized rate

`dC_i/dt = b_i + (1-b_i) dτ/dt`.

Integrating over the same trajectory gives the exact conditional rule `C_i=b_i T+(1-b_i)tau`, or `c_i:=C_i/T=r+(1-r)b_i`. No claim that this integration law is established by the discrete walk follows. Under P019's stated trajectory constraints, `r` ranges over the entire interval `[r_-,r_+] := [tau_min/T,tau_max/T]`; use the separate `D=0` result `r=1`.

## Exact readouts and known/unknown individual shares

For an exact normalized readout `c_i` and known `b_i<1`, inversion is

`r_i=(c_i-b_i)/(1-b_i)`.

The readout is compatible iff `r_i in [r_-,r_+]` and `0<=r_i<=1`. Every known-share readout with `b_i<1` must give the same r; disagreement or a value outside the P019 interval is an inconsistency. A known `b_i=1` predicts `c_i=1` for every trajectory and gives no information about r. A known `b_i=0` directly reads `r=c_i`.

For an unknown individual share `b_i in [0,1]`, a fixed `r<1` can produce exactly every `c_i in [r,1]`, since `b_i=(c_i-r)/(1-r)`. Thus an exact unknown-share readout only imposes `r<=c_i<=1`. For any set K of known-share processes and U of unknown-share processes, the sharp feasible r set is the singleton from known-share inversions (if all agree), intersected with `[r_-,r_+]` and all unknown-share conditions; if there is no informative known share, it is

`[r_-, min(r_+, min_{i in U} c_i)]`,

provided each `c_i<=1` and the interval is nonempty. This interval is sharp: choose each unknown b_i by the formula above at any selected r. At `r=1` all readouts must equal 1 and shares are unidentifiable. If all b_i are unknown and readouts are 1, every P019-admissible r remains possible by setting b_i=1.

If all processes instead share one common unknown b (the common-factor specialization of D1-068), exact readouts must all agree on a common c. For `r<1`, every feasible r in `[r_-,r_+]` with `r<=c<=1` is realized by `b=(c-r)/(1-r)`; unequal exact c_i values refute that common-share model under the integration assumption. At `r=1`, all c_i=1 and b cannot be recovered. The individual-unknown-share model does not require equal readouts.

## Interval readouts and calibration

If readout i is `c_i in [a_i,d_i] subset [0,1]`, then for known `b_i<1` it restricts r to `[(a_i-b_i)/(1-b_i),(d_i-b_i)/(1-b_i)]`, intersected with `[0,1]`. Known `b_i=1` requires `1 in [a_i,d_i]` and contributes no r restriction. For unknown individual `b_i in [0,1]`, feasibility is exactly `r<=d_i` (and valid sensor interval); the lower endpoint imposes none because b_i may be chosen to raise the reading. Intersect all these constraints with the P019 interval. Empty intersection is incompatible data; nonempty interval endpoints are sharp and attained by P019's attainable continuum of proper times and the displayed share choices.

A calibration with known `b<1` converts an exact readout to r and hence tau; multiple such calibrated processes are a consistency check. If `b` is known only in `[β_-,β_+]`, transform the compatible curve `c=r+(1-r)b` by solving `r=(c-b)/(1-b)` for b<1 and optimize over the declared compact share interval; include b=1 separately as the condition c=1 with no r information. Without a calibrated non-unit share, readouts generally do not identify tau: all-unknown shares leave an interval, often the full P019 interval. The rate normalization T and the common lab time must be known. An unknown T introduces an additional scale ambiguity.

Degenerate controls: rest or zero distance gives `tau=T`, so every viable readout is `C_i=T` regardless of b_i. At constant speed `v`, `r=sqrt(1-v²/c²)`; low speed gives `r=1-v²/(2c²)+O(v^4/c^4)`. For b=0 the process tracks proper time; for b=1 it tracks lab time. Invalid shares outside [0,1], readouts outside [0,1] after normalization, or incompatible P019 ranges are rejected. Dimensions: C,T,tau in seconds, r,b dimensionless.

## Verification

Run `.venv/bin/python experiments/R69/clock_check.py`. Exact SymPy identities test integration, inversion, interval transforms, common-vs-independent share conditions, rest, zero share and limiting behavior. The tests verify algebra conditional on the integration rule and P019 interval; they do not establish that the rule applies to physical clocks. The pinned source equations and evidence status above remain unchanged.
