# R68/T04–T05 · Finite pressure sensors and sharp peak ranges

## Scope and pinned context

Plan: R68, frozen at `f7f4fc967bc93a6306e83fcb2ec17d47515d24ee`; parent R67 plan `7c6c09aefa3c835ba597cefeda4ade623bf6b026`. Inputs are a stationary 1D plate strip of length `L>0`, width `b>0`, nonnegative pressure `p(x)` uniform over width, and global Lipschitz constant at most `G>=0`. A sensor at exact location `x_i` reports a closed bounded interval `[l_i,u_i]` with `0<=l_i<=u_i`; at least one sensor is present. For T05 the total force `F` is exact, with `S=F/b=integral_0^L p dx`. Endpoints are free. Peak means the continuous maximum.

Read pinned `related/SIRA/models.py` (`SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f`) and `related/SIRA/README.md`: SIRA's `profile_bounds` propagates pressure intervals by monotone outward ordering into integral bounds for a distinct hydrostatic mass relation. It assumes monotonicity and a radial model; it does not use a Lipschitz envelope and its equation is not imported here. Read pinned `related/MATTER/docs/SEMANTICS.md` (`MATTER bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323`), especially the distinction between exact values and measured intervals and the requirement to retain units, context and uncertainty. This study treats interval sensors as admissible set constraints, not probability distributions. No observations or physical calibration are supplied. Novelty remains unassessed.

## T04 · Exact field and integral range

Define the sensor envelopes

`ell(x)=max(0, max_i[l_i-G|x-x_i|])`,

`u(x)=min_i[u_i+G|x-x_i|]`.

Every compatible field obeys `ell<=p<=u`. Conversely these envelopes are themselves G-Lipschitz and satisfy all sensor intervals exactly when `ell(x_i)<=u_i` for every i. Equivalently, sensor consistency is the pairwise set of inequalities `l_i<=u_j+G|x_i-x_j|` for all i,j (with nonnegative valid intervals). These conditions also imply `ell<=u` everywhere: each lower cone is dominated by every upper cone through the pairwise inequalities and the triangle inequality. If they fail, the sensor record is infeasible.

The exact attainable integral range is `[I_-,I_+]`, where `I_-=integral ell dx` and `I_+=integral u dx`. Necessity follows from pointwise ordering. Sufficiency follows because `(1-t)ell+t u` is nonnegative, G-Lipschitz and sensor-compatible for every `t in [0,1]`, and its integral interpolates across the whole interval. Thus total force is feasible exactly when `F/b in [I_-,I_+]`. Both endpoints are attained. For `G=0`, ell is the maximum lower reading and u the minimum upper reading (constant fields); sensor compatibility is `max_i l_i<=min_i u_i`, and the integral interval is `L[max l_i,min u_i]`.

## T05 · Add exact total force and characterize peaks

For proposed peak `P`, it is necessary that `P>=max_i l_i`. Define the compact set of possible peak locations

`Y_P={y in [0,L]: ell(y)<=P<=u(y)}`.

If `Y_P` is empty, P is infeasible. For `y in Y_P`, define

`ell_(P,y)(x)=max(ell(x), P-G|x-y|)`,

`u_P(x)=min(u(x),P)`.

The former is the least field compatible with all sensor lower limits and with attaining peak P at y. It is below u everywhere because ell≤u and P≤u(y) imply `P-G|x-y|<=u(x)` by the Lipschitz property of u. The latter is the greatest field with sensor constraints and peak at most P; it attains P at any y in Y_P. Therefore let `A_-(P)=min_{y in Y_P} integral ell_(P,y) dx` and `A_+(P)=integral u_P dx`. The sharp criterion is

`P is attainable iff P>=max_i l_i, Y_P is nonempty, and A_-(P)<=S<=A_+(P)`.

For sufficiency choose a minimizing y. The convex interpolation between ell_(P,y) and u_P preserves every sensor interval and has value P at y, so it attains every integral between the bounds. Necessity follows from the pointwise envelopes. This criterion determines the full feasible peak set. It is a closed interval with attained endpoints: at fixed exact S, the compatible-field set is nonempty, convex, closed, uniformly bounded (sensor upper interval plus G and finite L) and equicontinuous, hence compact by Arzelà–Ascoli. The maximum functional is continuous in sup norm and maps this connected compact set to a compact interval. The extrema are thus attained. This argument does not assume that `A_-(P)` is continuous when a location branch in `Y_P` appears or disappears.

For `G=0`, every field is a constant c. Feasible c is the intersection `[max l_i,min u_i]` with the exact total-force constraint `c=S/L`; the peak set is `{S/L}` if that value lies in the sensor intersection, otherwise empty.

### Concrete case and useful additional sensor

Take `L=b=G=1` in consistent normalized units, exact endpoint sensors `p(0)=p(1)=0`, and `S=1/8`. For peak P in `[0,1/2]`, the least field with that peak has area `P^2` (a triangular cone centered where it fits), while the greatest is `min(P,x,1-x)` with area `P-P^2`. Hence the exact peak interval is `[(1-sqrt(1/2))/2, sqrt(1/8)]`, approximately `[0.1464466,0.3535534]`. The lower endpoint field is the clipped tent `min(P,x,1-x)`; the upper endpoint is a cone of radius P centered at x=1/2. Each has area 1/8 and sensor values zero. Without the second endpoint sensor, the force-only R66 bound permits peak up to 0.5; the added x=1 sensor cuts the upper bound to 0.3535534, so one additional endpoint sensor is useful in this declared comparison. All quantities here are normalized; dimensional restoration uses Pa, Pa/m, m, and N/m for S.

## Verification

Run `.venv/bin/python experiments/R68/pressure_check.py`. It checks exact sensor-consistency inequalities and the G=0 case, then uses 50-digit quadrature on piecewise cone envelopes to verify T04 integral bounds and T05 candidate-peak area feasibility and the concrete endpoint example. The analytic proofs above establish global sharpness; numerical controls are not used to infer it. No empirical model or novelty claim follows.
