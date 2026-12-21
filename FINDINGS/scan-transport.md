# E-045/E-046 · Smooth sensor placement and angular transport stability

A smooth acceptance with known first two angular moments admits a finite weighted sum of ideal scan readings. Use $A'''$ as signed quadrature weights, split signs, and place the probe at the weighted centroid. Since an individual probability scan has 2-Lipschitz first derivative, the absolute contribution of a sign-constant cell of length $\ell$ and derivative bound $M$ is at most $M\ell^3/48$. Allocate sensing budget continuously in proportion to $(M_i\ell_i^3/48)^{1/3}$ under the stated partition model. The design has a second-order bias bound plus linear propagation of scan errors.

Angular reconstruction in $W_1$ has a sharp uniform stability exponent. With equal first and second moments and full scan difference at most $\delta$, triangular smoothing proves $W_1\le6\delta^{1/3}$ for $0<\delta\le1$. An explicitly repeated four-atom witness at fixed zero mean and variance $1/3$ has $W_1=\lambda d$, scan difference at most $54\lambda d^3$, with $\lambda=8/11$, $d=1/(3n)$. Thus no exponent larger than $1/3$ works uniformly. Finite matched-moment uniform scans give $W_1\le6(\epsilon+h^2/2)^{1/3}$ with pair-discrepancy error $\epsilon$ and mesh size $h$.

These mathematical estimates concern axial measures and an ideal detector. The cube-root exponent is sharp for this class. Scientific priority remains open.

[P058](../papers/P058/paper.pdf) · [R105](../experiments/R105/RUN-001.md) · [P059](../papers/P059/paper.pdf) · [R106](../experiments/R106/RUN-001.md).
