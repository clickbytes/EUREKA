# A12 · How many ways can a premise fail?

## F01 · The Boolean record

Treat B06's local A01 graph as a finite acyclic hypergraph. Source leaves are available premises. A rule requires all its inputs and conditions. Alternative rules producing one node are combined by OR. No relation is reversible without a declared reverse rule. For each leaf return its singleton support. For each rule take all unions formed by selecting one support per prerequisite. Merge alternatives and drop all strict supersets. Induction in topological order proves the resulting antichain contains exactly the minimal sufficient sets of leaves. Discarding supersets is safe under further unions. This is graph sufficiency only.

## F02 · The three supports

For the absolute target use these abbreviations.
- A = {rays, balance, inertia, network, anchor}.
- B = {motion, shell}.
- C = {motion, velocity, homogeneous, norm}.

A alone goes through the mass-difference calculation. B and C both use the same inertial curvature definition. The three-way intersection is empty. The empty set derives nothing in this graph. Thus taking common ancestors fails as a sufficient foundation. Taking all ancestors as simultaneously necessary would also be incorrect.

## F03 · Minimal cuts

A set of removed leaves blocks the target iff it intersects every support. Minimal cuts are the minimal hitting sets. A is disjoint from B and C. A minimal cut takes exactly one element of A, plus either motion alone or shell and one of velocity, homogeneous, norm. This gives five two-leaf cuts and fifteen three-leaf cuts. The minimum number of deletions is two while no single leaf is indispensable. Exact enumeration of all subsets of the ten distinct leaves checks the counts and the support recursion separately. The five-leaf support A treats an entire compatible full-rank anchor specification as one node. Counts depend on that granularity.

## F04 · Logical weakness versus graph omission

Under $H=Uf(pc/U)$, $U>0$ and $m=1/H''(0)$ the absolute relation is equivalent to $f''(0)=1$. The global norm in C suffices under its stated conditions. It is not necessary in the larger function class. The log-cosh example has unit rest curvature but violates the norm at fourth order. Adding the missing local-curvature rule changes the graph and can change the cuts. No conclusion that the global postulate follows from a speed limit is licensed.

## F05 · Transfer across the other campaigns

For A03, subtracting and dividing three stable affine readings eliminates slope and intercept. It does not eliminate calibration of momentum magnitude. With unknown scale the product of shape and calibration survives. This gives two distinct operations: eliminating a nuisance value and dropping its stability assumption. Arbitrary independent offsets per reading can reproduce every proposed shape. Thus the apparent independence of the ratio from a numerical gain is weaker than independence from the instrument model.

The A01 graph cannot supply a common set of physical premises for all campaigns. A02 needs compatible speed inputs, A03 stable calibration, A04 a common time model, A05 a shared gain, A06 a boundary condition, A07 a closed stress ledger, A08 a common flux denominator, A09 a choice of thermodynamic gradients, A10 an amplitude domain, and A11 a propagation and continuation model. These are comparison scopes, not additional nodes silently added to B06. The audit supports a common method of declaring and testing assumptions. It leaves a universal physical foundation open.
