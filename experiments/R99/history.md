# R99 T05 · Endpoint mass records and conditional phase intervals

Frozen dba1437. In the conditional STO E3/P033 angular phase convention, Phi=(c²/hbar) integral M(tau) d tau; complete cycles N=Phi/(2pi)=c²/h integral M d tau. This is a declared instantaneous Compton phase integral. It is not by itself a relative transition phase of an operational clock. Consider an apparatus at rest in one inertial frame, duration T>0, target mass M_i>M_f>0, loss Delta=M_i−M_f. Ideal symmetric opposite emission at each change yields no net target recoil. The target is an open subsystem; the full apparatus plus escaped radiation conserves total four-momentum. Two schedules with emitters arranged to release the same total symmetric energy Delta c², one near the start and one near the end, give identical final target rest mass and total emitted energy/momentum, and same duration. Their mass-time integrals differ by almost Delta T. For a schedule of a single instantaneous loss at time t0∈[0,T], integral M d tau=M_f T+Delta t0 exactly. Thus with only monotonic mass and endpoints the sharp range is [M_f T, M_i T]. If interior-only jumps or continuous profiles with strict endpoint conditions are required, the extrema become limits, approached by arbitrarily rapid early/late smooth emission. For a fixed finite rate cap further bounds follow below.

## Finite transfer rate

Suppose 0<=−dM/dtau<=a with a>0 in kg/s, absolutely continuous mass, and aT>=Delta. This is an added constitutive control of admissible schedules, not derived from STO. Pointwise bounds follow from the endpoints and rate cap:

max(M_f,M_i−a tau) <= M(tau) <= min(M_i,M_f+a(T−tau)).

Integrating their piecewise linear profiles gives sharp attained endpoints

M_f T+Delta²/(2a) <= integral M d tau <= M_i T−Delta²/(2a).

Equality schedules sweep at the rate cap immediately or as late as possible, with stationary mass elsewhere. If aT=Delta, both profiles coincide and the integral is unique. If aT<Delta the data are infeasible. If a=0, only Delta=0 is admissible and M is constant. The width is Delta(T−Delta/a), approaching Delta T as a→infinity. Multiply by c²/h for complete cycles or c²/hbar for angular phase, giving dimensionless counts. The integrals are kg s. This extends P033's mass-history distinction and P017 sharp speed-history bounds to a bounded mass-loss history.

An additional measurement of time-averaged target mass in the same proper-time measure suffices for exact model phase. Time-integrated emitted energy alone gives the endpoint mass drop under symmetric recoil-free conditions and loses timing. A time-resolved emission flux, or its first temporal moment, supplies another exact reconstruction: with a nonnegative integrable loss density w(t)=−M'(t), integration by parts gives integral M dt=M_f T+integral t w(t)dt. For discrete losses replace the latter by the sum of loss masses times release times. This follows from mass conservation of the target under the specified recoil-free emission model and is independent of the detailed spectral partition. A recoiling object requires integration over proper time; a lab-time average alone misses speed history and an open target needs boundary energy/momentum accounting. A full-system total mass phase constructed from conserved total invariant mass would be constant-rate and addresses a different system boundary.

The next graph should compare reconstructed emission timing moments, endpoint velocity histories and operating transition phase with the calibrated proper-time clock from R90; in particular, no model-independent biological aging statement is inferred.
