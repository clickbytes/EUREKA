# R552 · Singular four-gate designs

E-509 · Session 75 · Execution of frozen plan at `fe588473b2f971c7ce58a85d24097c40fbf66efc` (26 Dec 2026). Conditional algebra only; no data, simulations, or empirical inference.

## Setup and source pins

The inherited comparison is R545 AP1–AP5 at EUREKA commit `93cf91af597d1b0db880c2ef7c65a7caaad2b828`. In that setup a calibrated dimensionless log reading is `y=y0+x^2`, and `x=uf+vg` yields coefficient tuple `(y0,X,Z,W)=(y0,u²,uv,v²)`. The single-field cone is exactly `X≥0`, `W≥0`, `XW−Z²=0`. R545 AP5 already cautions that singular response matrices require joint-set feasibility and that per-reading boxes do not represent shared systematics.

STO input is the read-only pin `27f8d868ed16cc121bd908dd641cb5859611d6a4`, `docs/theory.md` lines 68, 152, 154, 159 (S2, N5, N7, N12). These lines motivate the clock context; they do not supply the oscillator basis, gate matrix, or a measurement model for R552. No STO numerical claim is imported as evidence.

Use dimensionless calibrated log ratios, co-located proper time, a prescribed expanding homogeneous model, positive square response, constant zero and fixed other sensitivities. These are conditional premises. For a finite gate the response row is `(1,F_i,2G_i,J_i)`, where `F_i=∫w_i f²dt`, `G_i=∫w_i fgdt`, `J_i=∫w_i g²dt` and `w_i≥0`, `∫w_i dt=1`. Units: `w_i` is time⁻¹; all row entries and coefficients are dimensionless. The common zero column is one only under gate normalization. The candidate field must use one pair `(u,v)` and one shared frequency across every reading.

## Five targets and outcomes

**AW1 — eliminate the zero.** For four readings `Y=Cθ+e`, let `D` be any full-row-rank contrast matrix with `D1=0`. Then `DY=D C_+ (X,Z,W)^T + De`; the constant zero cancels exactly. In the exact witness used by the control, the three-by-three contrast response determinant is 2. Thus zero elimination is algebraically valid when the zero is constant, while recovery of all three square coefficients additionally requires contrast rank three.

**AW2 — correlated deterministic bounds.** The necessary-and-sufficient statement is set membership, not three independent interval tests: a single field is compatible iff there exist `c`, residual vector `q`, and real `u,v` in their declared closed allowed sets such that `Y=C(y0,u²,uv,v²)^T+c1+Bq` (or the corresponding declared joint error map). Contrasting removes a shared additive error `c1`, but leaves `DBq`; correlations among residual readings must remain in the joint set. The exact feasibility condition is `DY−DBq = DC_+(u²,uv,v²)^T` for one allowed `q,u,v`. Marginal bounds alone are not necessary-and-sufficient when they discard correlation.

**AW3 — amplitude without singular division.** The division-free criterion is `X≥0`, `W≥0`, `XW=Z²`. For `X>0`, choose `u=√X`, `v=Z/u`; the determinant equation gives `v²=W`. For `X=0`, the equation forces `Z=0` and any `W≥0` is represented by `u=0`, `v=√W`. This retains the pure second-basis axis and the origin. No inference divides by amplitude at a zero branch. Likewise an amplitude elimination from a projective chart is valid only on that chart; the `u=0` chart must be carried separately.

**AW4 — singular obstruction and alias.** The exact matrix control uses rows `(1,t,0,t)` for `t=0,1,2,3`. It has rank two and null direction `(0,1,0,−1)`. Coefficients `(y0,X,Z,W)=(0,1,0,1)` (rank two, determinant 1) and `(0,2,0,0)` (single-field, determinant 0) produce the identical exact reading vector `(0,2,4,6)`. This defeats a universal assertion that four readings always exclude a single field when the response is singular. It is an abstract normalized response-matrix witness: R552 has not proved these rows arise from the prescribed oscillator and nonnegative gates. Until such realizability is shown, it is not a physical gate counterexample.

**AW5 — fewer readings and static limit.** Three readings supply at most two independent contrasts, so cannot generally recover three square coefficients after removing an unknown constant. A static response with all field-response columns zero has rank one and all contrasts vanish. A continuum of gate times could change the conclusion only with a specified admissible gate family, response map, error norm/covariance and uniform separation bound; a pointwise nonsingular argument does not imply a uniform band certificate near rank loss.

## Singular branches, reading composition, and scope

At determinant zero, inversion and inverse-row error radii are undefined. The correct object is the full feasible set `{θ : Y−Cθ ∈ E}` for the declared joint deterministic error set `E`; exclusion requires its intersection with the single-field cone to be empty. Equality belongs to closed budgets. A shared calibration shift lies in the constant column and is removed by contrasts only if it is exactly common to all four readings. Gate-specific or correlated errors generally survive as `De`; assigning four independent error bars would change the premise. The AW4 vector was composed from all four rows exactly, not inferred from rank alone.

The checks do not establish that the stipulated oscillator/gate rows can attain the abstract AW4 matrix, that any physical record is rank two, or that a successful symbolic identity validates the physical model. Frequency, gate, calibration and response uncertainties beyond the explicitly declared deterministic joint set remain open. No continuum uniform bound was derived. R545's invertible point-gate certificate applies only when its `C` is invertible and its stated per-reading box is the actual error set; it is inapplicable at R552's singular matrix.

## Reproduction

From repository root, at frozen commit `fe588473b2f971c7ce58a85d24097c40fbf66efc` plus the four R552 worker files:

```sh
.venv/bin/python -B -c 'import sys,sympy; print(sys.version); print(sympy.__version__)'
.venv/bin/python -B experiments/R552/check.py
```

Expected environment: Python 3.12.16, SymPy 1.14.0. Full output and failed initial controls are in [RUN-001](RUN-001.md). Exact controls cover algebraic identities and witnesses only, not arbitrary TeX or physical realizability.

## Coordinator revision · completing AW3–AW5 after independent challenge

The preceding abstract example and its limitations are preserved above. This argument supplies physical gate examples and an exact decision for a specified response with a free zero. Its development record is ab55abe. Use arbitrary signed basis coefficients and arbitrary common real offset. Dependence on a fixed common frequency and profile family is understood at every step.

### Eliminate the amplitude, including the projective endpoint

Write $K_i=\left(\begin{smallmatrix}F_i&G_i\\G_i&J_i\end{smallmatrix}\right)$. For a unit real direction n modulo sign, put $d_i=n^TK_i n$. A candidate response is $b+r d_i$ for $r\ge0$. For fixed n the offsets allowed by independent closed error boxes are the four intervals $[Y_i-\epsilon_i-rd_i,Y_i+\epsilon_i-rd_i]$. Pairwise intersection of real closed intervals is equivalent to common intersection, using the largest lower and smallest upper endpoints. Thus the exact test at fixed direction is

$$Y_i-Y_j-\epsilon_i-\epsilon_j\le r(d_i-d_j)\le Y_i-Y_j+\epsilon_i+\epsilon_j,\qquad i<j.$$

Each zero coefficient needs an interval containing zero. For positive coefficients divide the two endpoints by that coefficient and for negative coefficients reverse them. Include $r\ge0$. A tie between largest lower and smallest upper bound is feasible. A common shift of all inputs changes only b. For a joint error set E in AW2, the exact version is $DY-rDd\in DE$ for the **same** error vector. With a convex joint polytope one can project the linear inequalities in the error variables at fixed direction. Replacing the projected set by independent contrasts can lose information.

Take projective coordinates $(1,t)$ plus $(0,1)$, absorbing the squared norm into r. The six direction differences are then real quadratics in t. Between their zeros the signs are fixed. Every lower-upper comparison after sign-aware multiplication reduces to a polynomial inequality of degree at most two, since the observed difference margins are constants. Include finite roots, identically zero differences, unbounded intervals and the omitted $(0,1)$ branch explicitly. This gives a finite exact procedure for algebraic rows at fixed frequency. The zero field enters at $r=0$ without a phase choice.

### A universal alias at a singular design

Suppose a positive mixture, with lift $M\succeq0$, produces the four predicted readings for a given response. If $\operatorname{rank}C<4$, there is a nonzero pair $(d,N)$ with $d+\operatorname{tr}(K_iN)=0$ for every i. Here N is real symmetric and nonzero because the first column is one. If M has rank at most one, the record already has a single square. Otherwise $M\succ0$. Choose the sign of the kernel pair so that $M^{-1/2}NM^{-1/2}$ has maximum eigenvalue $\mu>0$. Then

$$M'=M-N/\mu=M^{1/2}\left(I-M^{-1/2}NM^{-1/2}/\mu\right)M^{1/2}$$

is positive semidefinite with rank at most one. Replacing the zero by $b-d/\mu$ preserves each reading. All four predictions agree with the original ones, so the same joint error vector works. This proves that a singular design cannot distinguish any positive mixture from one square plus a free zero at the same dynamics. It can still reject readings outside the entire positive mixture model. The same proof applies with at most three readings after a free zero. The result uses one coefficient plane shared by all modes. An independently fixed clock zero or a bound on the field amplitudes changes the feasible set.

### Finite positive examples

For $H=0$, $Q=\omega^2>0$, take the basis $(\cos\omega t,\sin\omega t)$. Any four normalized gates give $F_i+J_i=1$. The sum $4\cos^2(\omega t)+\sin^2(\omega t)=1+3\cos^2(\omega t)$ hides one independent quadrature by a zero shift for every gate. For a distinct rejection control take four equal rectangular exposures of duration $\pi/\omega$ at distinct positive centers separated by $2\pi/\omega$. The double-angle harmonic integrates to zero. All four means coincide in every admissible state. The vector $(0,0,0,1)$ with error radius strictly below $1/2$ violates that constraint. Equality allows the constant $1/2$. Multiply the readings and radius by a common small positive number if needed.

A concrete expanding example uses the [R545](../R545/NOTES.md) basis. Any four normalized finite gates including a duplicated one have a nontrivial kernel, so the construction above applies. To see the effect of frequency uncertainty, if even one frequency in a band permits a positive mixture at a singular design within the budgets, a single field is feasible there. To exclude every frequency one needs a valid rejection argument at each admissible frequency, including singular points. This explains the value of the uniform margin in [R551](../R551/NOTES.md).

### A worked expanding alias after the second challenge

The [post-draft audit](review-3.md) requested an explicit expanding example with finite support. Set $s=\omega t$, $H=2/(3t)$, $Q=\omega^2>0$. Use the two independent matter solutions $\cos s/s,\sin s/s$ on positive time. At $s_i=\pi,\pi/2,\pi/4,\pi$ use equal dimensionless half-width $h=\pi/16$ and density $s^2/(2h V_i)$, $V_i=s_i^2+h^2/3$, over the symmetric interval. The fourth row repeats the **same exposure** as the first, so it is a redundant channel. This is deliberately singular. These branch choices are available on a positive local interval. Regularity at the matter origin would remove the cosine branch.

Set $g=\sin(2h)/(2h)>0$, and parameterize a symmetric matrix by $M=(\begin{smallmatrix}k+c&e\\e&k-c\end{smallmatrix})$. Multiplication by the gate density cancels the radial factor. The signal in row i is
$$b+[k+g(c\cos(2s_i)+e\sin(2s_i))]/V_i.$$
The matrix N with
$$k_N=5\pi^2/8+h^2/3,\quad c_N=3\pi^2/(8g),\quad e_N=-9\pi^2/(16g)$$
has every gated signal exactly one before adding b. The first three reduced rows determine $(k,c,e)$ uniquely for each b, giving rank three. With $\mu=k_N+\sqrt{c_N^2+e_N^2}>0$, a true mixture M equal to the identity and any b has the alias $M'=I-N/\mu,\ b'=b+1/\mu$. The eigenvalues of the revised lift are 0 and $2\sqrt{c_N^2+e_N^2}/\mu>0$. Multiply the signal and shift by a common small positive factor if needed. The offset sign and the physical common gate normalization can be inspected directly without choosing a kernel basis.
