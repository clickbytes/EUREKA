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
