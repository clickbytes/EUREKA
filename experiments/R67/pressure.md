# R67/T04–T05 · Pressure constraints from sensors and a gradient cap

Plan provenance: R67 plan frozen at `7c6c09a` (baseline `d168db3536f5036f6099a50ca787bf683bbb1257`). This note treats SI pressure as a nonnegative scalar field and the stated integral of pressure as total normal force. No measured pressure data are used. Literature/novelty screening is not performed here; novelty remains unresolved.

## T04 · One point sensor on a strip

Let `p:[0,L]->[0,infinity)` be G-Lipschitz, with `L>0`, sensor location `s in [0,L]`, exact sensor reading `q>=0`, and exact line integral `S=F/b>=0`. End values are free. The peak is the maximum, which exists by continuity. For a proposed peak `P`, it is necessary that `P>=q` and `P-q<=G d`, where `d=max(s,L-s)`; otherwise no point can reach P from the sensor under the gradient cap.

For any possible peak location `y`, compatibility further requires `P-G|y-s|<=q`. Define

`e_y(x)=max(0, q-G|x-s|, P-G|x-y|)` and `u_P(x)=min(P, q+G|x-s|)`.

The least field with sensor value q and peak P at y is e_y; the greatest field bounded above by P and anchored at q is u_P. The latter reaches P whenever the reachability condition above holds. Therefore define `A_-(P)=min_y integral_0^L e_y dx`, with the minimum over `y in [0,L]` satisfying `P-G|y-s|<=q`, and `A_+(P)=integral_0^L u_P dx`. The exact feasibility criterion is

`P is feasible iff P>=q, P-q<=G max(s,L-s), and A_-(P)<=S<=A_+(P)`.

Necessity follows from the pointwise Lipschitz envelopes. Sufficiency follows by taking a minimizing y (compact feasible set) and linearly interpolating between e_y and u_P: both fields have sensor value q and peak P, their convex combination remains G-Lipschitz, and its integral covers every value in `[A_-(P),A_+(P)]`. This proves an exact feasible peak set, not just separate inequalities. The feasible peak set is a closed interval and both extrema are attained: all feasible fields obey `0<=p(x)<=q+G max(s,L-s)`, so the set is uniformly bounded and equicontinuous. It is closed under uniform limits because the point reading, integral and Lipschitz inequalities are closed. Arzelà–Ascoli makes it compact. It is convex, hence connected; the peak map is 1-Lipschitz in the sup norm, so its image is a compact connected subset of the real line, hence a closed interval. This avoids making any continuity assumption about `A_-(P)` where a feasible peak-location branch disappears. The envelope test gives membership in that interval; a general closed-form inversion for arbitrary sensor position is not claimed.

Example with actual endpoints: take `L=1 m`, `s=0`, `q=0 Pa`, `G=1 Pa/m`, and `S=1/8 Pa m` (per-unit-width force). Any feasible peak P satisfies `P<=1 Pa`. The largest possible integral at fixed P is that of `u_P(x)=min(P,Gx)`, namely `P-P^2/(2G)`, while the smallest possible integral with a peak P is the endpoint cone `(P-G(1-x))_+`, with area `P^2/(2G)`. Solving the equalities at S gives the attained peak interval `[G(1-sqrt(3/4)), G/2] = [1-sqrt(3)/2, 1/2] Pa`, approximately `[0.1339746,0.5] Pa`. The lower endpoint is attained by `u_P`; the upper endpoint by the endpoint cone. This example demonstrates why the sensor and aggregate load generally leave a nonzero peak range.

Degenerate cases: if `G=0`, only the constant p=q is possible and feasibility is exactly `S=qL`; the peak set is `{q}`. A sensor outside the strip, negative q/S, or an incompatible integral is rejected. Dimensions: q,P in Pa, G in Pa/m, S in N/m.

## T05 · Rectangle, no width-uniform assumption

Let `R=[0,L]x[0,b]`, `L,b>0`, with p:R→[0,infinity) globally G-Lipschitz in Euclidean distance, free boundary, and `F=integral_R p dA`. For peak M at y, the Lipschitz condition forces `p(z)>= (M-G|z-y|)_+`. Among all y in the rectangle, the integral of this radial cone is minimized at a corner. To see this, use layer cake: cone integral is `G integral_0^(M/G) area(R intersect B(y,r)) dr`. For each r, translate the center coordinate toward the nearer boundary in x: the length of the interval `[0,L] intersect [y_x-r,y_x+r]` cannot increase as y_x moves to 0 or L. Applying this slice argument for each fixed vertical offset (or integrating first in x, then shifting y_y to an edge) gives the minimum at a corner; equivalently, the convolution of the rectangle indicator with a radially symmetric decreasing disk indicator is minimized at a rectangle corner. This last convolution fact is also justified by successive one-dimensional symmetric interval rearrangements. Thus

`F >= J(M) := integral_0^L integral_0^b (M-G sqrt(x^2+y^2))_+ dy dx`.

The corner cone attains equality, so this is sharp. For G>0, J is continuous, strictly increasing for M>0 and unbounded. Hence the sharp upper bound is the unique `M_*` satisfying `J(M_*)=F`; every smaller force permits no larger peak, and the corner cone realizes the equality. For G=0, p is constant on connected R and `M=F/(Lb)` exactly.

A tractable small-support regime is `M/G <= min(L,b)`. The support is a quarter disk and polar integration gives `J(M)= (pi/2) integral_0^(M/G) (M-Gr)r dr = pi M^3/(12G^2)`. Therefore, when `F <= pi G min(L,b)^3/12`, the sharp peak is `M_*=(12G^2F/pi)^(1/3)`, attained by `p(x,y)=(M_*-G sqrt(x^2+y^2))_+` at a corner. In the small-support limit the geometry enters only through the validity condition; the pressure-force relation is the quarter-disk cone law. Dimensions: G²F has Pa³.

Without a gradient cap, no finite peak bound follows from total force: pressure can be supported on a shrinking corner patch with fixed integral and increasing height. This result is conditional on a global Euclidean Lipschitz cap; a componentwise gradient cap would define a different, generally nonradial envelope.

## Verification record

`.venv/bin/python experiments/R67/pressure_check.py` checks the T04 envelope identities and feasible interpolation on normalized rational examples, rejects invalid/degenerate inputs, and compares T05 corner cone quadrature against interior-center quadrature using high-precision mpmath. It checks the closed-form quarter-disk integral against direct polar quadrature and the small-support inverse. These checks are independent numerical controls; the global corner-minimum argument above is analytic and does not rely on center sampling.
