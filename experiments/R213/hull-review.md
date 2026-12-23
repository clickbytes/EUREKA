# R213 independent hull review · F01–F02

## Scope and pins

Reviewed the frozen plan `experiments/R213/PLAN.md` at EUREKA
`391383180ada744e0d996dc0c4d168468e70014f` on `research/R212-overlap`.
The local parent is P103 rev. 1 / F01–F02 at EUREKA commit
`4efbc8a3efaac9f40b573b53e7a8f629659a2430`; the preceding comparison is
P102/R200 at `22f17e2`. The stated external comparison pin is
SPECIAL-THEORY-OF-OBJECTIVITY
`27f8d868ed16cc121bd908dd641cb5859611d6a4`. No STO formula is used in this
action-additivity proof. Source worktrees are treated as read-only.

The result is conditional on the plan's stipulated positive response laws,
stable positive species factors, shared column gain per recording applied
after integration, exact common part, pairwise disjoint positive finite
proper-time pieces and positive unwrapped counts. `L,V` are actions in J s;
`A,B,C` are cycles, and `x=B/A`, `h`, `u`, `alpha`, `beta`, gains, and all
weights below are dimensionless. No durations are inferred. External
physical validity of the response laws is outside this review.

## F01 · corrected counts for n windows

Let `W_i=E_i union I` for `i=1,...,n` and `U=(union_i E_i) union I`.
For either action component, additivity gives

```text
X_i = X_Ei + X_I,       X_U = sum_i X_Ei + X_I
X_U = sum_i X_i - (n-1) X_I,       X_i > X_I > 0.
```

Thus the common-gain-corrected count vectors obey
`X_U=sum_i X_i-(n-1)X_I` componentwise; observed rows cannot be combined
this way until each positive recording gain is removed. Since each piece
has a positive finite duration and positive channel energy, each listed
segment action is strictly positive. Conversely any such positive actions
can be assigned arbitrary positive finite durations and constant positive
energies equal to action/duration. This proves an action-level construction
under the protocol, not an unrestricted dynamical history.

## F02 · exact vertex hull

Put `x_i=B_i/A_i>0`, `h=B_I/A_I>0`, `u=B_U/A_U`, and normalize corrected
`A_I=1`. For each local window write

```text
m_i=max(1,h/x_i),       p_i=A_i=m_i+t_i,       t_i>0,
D=sum_i m_i-(n-1) >= 1,
v=(sum_i m_i*x_i-(n-1)*h)/D.
```

The strict `t_i>0` is equivalent to both exclusive components being
positive: `A_i>A_I` and `x_i A_i>h`. Substitution into signed
inclusion–exclusion gives

```text
u=(D*v+sum_i t_i*x_i)/(D+sum_i t_i).
```

Every coefficient in this barycentric expression is positive. Conversely,
given any barycentric point with positive weights on `v,x_1,...,x_n`,
rescale all weights so the weight on `v` is `D`, then assign the remaining
weights to the positive `t_i`. Therefore the feasible union ratios are
exactly the relative interior of the convex hull of these vertices. In one
dimension this is the open interval
`min(v,x_1,...,x_n)<u<max(v,x_1,...,x_n)` unless all vertices coincide;
in the full-tie case the sole value is feasible. A nontrivial hull endpoint
would set at least one strictly positive barycentric weight to zero and is
excluded. For `n=2` this is exactly P103's third-vertex construction.

The `max` branches also give useful independent checks. Let `J` be the set
of indices with `x_i<h`, `k=|J|`, and `S=sum_{i in J}1/x_i`. On a branch,

```text
D = 1-k+h*S,
N = sum_{i not in J} x_i + (k-n+1)*h,
v=N/D.
```

For `x_j>=h`, differentiating yields `dv/dx_j=1/D>0`. For `x_j<h`,
`N` is independent of `x_j`, `dD/dx_j=-h/x_j^2`, and
`dv/dx_j=N*h/(x_j^2*D^2)>0`; `N,D` are positive from the defining
positive construction. Thus the vertex increases strictly with each
constituent ratio on either branch and continuously across branch contacts.
For `h`, `N'=k-n+1`, `D'=S`; the displayed branch formula gives
`dv/dh=(N'D-NS)/D^2<0` for `n>=2` (including `J` empty and all indices in
`J`). It is continuous and strictly decreasing across the contacts too.

Interchanging the two positive channels sends every ratio to its reciprocal
and swaps the roles of the pure and mixed actions. Hence the same theorem
applied to ratios `1/x_i`, intersection `1/h`, and union `1/u` gives the
reciprocal hull, with its endpoint order reversed. This is a symmetry of
the action equations, not an additional premise.

## Exact controls and rejected shortcut

The source `hull-review.py` uses rational arithmetic. For
`x=(1,4,4), h=2`, it obtains `m=(2,1,1)`, `D=2`, `v=3`; equal positive
`t_i=1/2` construct `u=3`, strictly inside the hull `(1,4)`.

**Correction.** The first review draft evaluated the naive sum as 4 for
x=(17/5,4,4), h=7/2. That was the maximum constituent. Direct addition
gives 22/5. With m=(35/34,1,1) and D=35/34 the true vertex is 153/35.
The witness t=(1/100,179/425,179/425) gives 21/5, which both tests admit.
The claim that the naive sum rejected this witness is withdrawn. The
first example x=(1,4,4), h=2 instead permits the spurious 9/2 under the
naive upper bound 5, while the actual upper endpoint is 4. The tests now
compute both naive sums directly and verify the direction of the error.

The same mixed example checks reciprocal symmetry exactly. Raising the
first ratio in the simple control from `1` to `5/4` while holding `h=2`
raises the vertex from `3` to `15/4`, checking the low-ratio branch of the
monotonicity claim.

## Reproduction

Environment: Python 3.12.16; SymPy 1.14.0 (not used by this exact check).
Run from the repository root:

```sh
.venv/bin/python -V
.venv/bin/python -c 'import sympy; print(sympy.__version__)'
.venv/bin/python experiments/R213/hull-review.py
```

Result, exit status 0:

```text
Python 3.12.16
1.14.0
PASS n=2 reduction, n=3 hull, and full-tie singleton
PASS mixed-order vertex defeats naive unweighted sum
PASS reciprocal channel exchange
PASS vertex monotonicity control
```

No failures. These are checks of exact identities and witnesses under the
stated model premises, not measurements or empirical validation.
