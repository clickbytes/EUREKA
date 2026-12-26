# R522 · Source-dependent propagation and a shared charge vector

E-479 execution of the frozen plan at `ab6a04e` (plan SHA abbreviated; full source revision recorded in `RUN-001.md`). This is a conditional algebraic analysis, not a new measurement or a claim that the propagation model applies to a particular experiment.

## Definitions and dimensions

Use a finite-dimensional canonical field-coordinate space with its Euclidean norm. Let `g` be a shared dimensionless coupling vector, `h` a shared dimensionless universal-charge mismatch vector, `f_i` a known dimensionless source composition coefficient, and `P_i` a known symmetric positive-definite dimensionless transfer operator for source `i`. The signed normalized source reading is

`R_i = gᵀ P_i (h + f_i g)`.

All terms in `R_i` are dimensionless. `h` is the same vector in every source reading; allowing independent `h_i` would be a different model. The `P_i` are fixed physical inputs. The expression is an effective leading weak-field model only on a domain where its linear force law and transfer operators apply.

## T1–T2 · Exact nuisance removal

For two sources and real weights `c_1,c_2`, the nuisance part of `c_1 R_1+c_2 R_2` is

`gᵀ(c_1 P_1+c_2 P_2)h = ((c_1P_1+c_2P_2)g)ᵀ h`.

At fixed `g`, this removes every possible common `h` iff `(c_1P_1+c_2P_2)g=0`. A combination that uses both sources with nonzero weights exists iff `P_1g` and `P_2g` are nonzero and collinear (or both are zero). If exactly one vector is zero, the only nonzero cancelling combination discards the other source and is not a two-source comparison. The ordinary difference `R_1-R_2` removes arbitrary `h` iff `P_1g=P_2g`; it does not do so merely because `h` is common. For a general `g`, two nonproportional operators need not give collinear `P_i g`, so no scalar combination can remove an arbitrary vector `h`.

If the stronger operator condition `P_i=λ_iP` holds with `λ_i>0`, then `λ_2R_1-λ_1R_2` cancels `h` for every `g` and every common `h`:

`λ_2R_1-λ_1R_2 = λ_1λ_2(f_1-f_2) gᵀP g`.

This is exact. It is zero when `f_1=f_2` or `g=0`; with `P` positive definite and `f_1≠f_2`, its sign is fixed by `f_1-f_2`. A sign-inconsistent exact record rejects this model. Rescaling one source's `P_i` without also changing its declared transfer normalization is not a harmless normalization change.

## T3 · Positive finite counterexample to an unconditional bound

Take two canonical coordinates and

`P_1=diag(1,1)`, `P_2=diag(1,2)`, `f_1=0`, `f_2=1`, `g_t=t(1,1)`, `h_t=3t(1,-1)`.

Both transfer matrices are finite and positive definite, and `h_t` is one common vector for both sources. Direct substitution gives `R_1=0` and `R_2=0` for every real `t`, while `||g_t||=√2|t|` is algebraically unbounded. Thus no universal finite bound on `||g||` follows from these two zero readings when `h` is unrestricted and the operators are nonproportional. This witness is not source-by-source retuning of `h`.

The scaling is an algebraic statement about the stipulated leading model. As `|t|` grows, `g_t` and `h_t` may leave whatever weak-field or perturbative domain justified that model. Since the plan supplies no numerical validity domain or bound on `h`, this does not assert an arbitrarily large physically admissible coupling. Conversely, an unspecified weak-field cutoff cannot be used to manufacture a numerical bound from the readings; a quantitative domain prior must be stated independently.

## T4 · A sufficient bound under proportional coercive transfer

Suppose `P_i=λ_iP` with `λ_i>0`, and `P` is coercive: `P ⪰ p I` for `p>0`. For the nuisance-free contrast `C=λ_2R_1-λ_1R_2`,

`C=λ_1λ_2(f_1-f_2)gᵀPg`.

If an exact signed value `C` is given and `f_1≠f_2`, the contrast can be inverted for the positive quadratic form; the model requires `sign(C)=sign(f_1-f_2)` when `g≠0`. If only `|C|≤E` is known, then

`||g||² ≤ E/[λ_1λ_2 |f_1-f_2| p]`.

The bound fails on explicit zero/singular branches: `f_1=f_2` gives no contrast; `p=0` leaves the null space of `P` unconstrained; a zero `λ_i` removes that source; and `g=0` is the trivial solution. If `P` is merely positive semidefinite, only the component of `g` in its positive-eigenvalue range is constrained. For a symmetric but indefinite contrast operator in a more general source pair, positive and negative eigendirections can cancel, so positive individual `P_i` alone is not coercivity of their signed combination.

## T5 · Bounded mismatch, operator norm, and a kinetic ceiling

For a general pair define `ΔP=P_1-P_2` and `Q=f_1P_1-f_2P_2`. Then

`R_1-R_2 = gᵀQg + gᵀΔP h`.

Assume a separately justified bound `||h||≤H` and a coercive signed signal form: either `Q⪰qI` or `Q⪯-qI`, with `q>0`. The induced Euclidean operator norm gives

`|gᵀΔP h| ≤ ||g|| ||ΔP||_op H`.

If `|R_1-R_2|≤E`, writing `r=||g||` yields `q r² ≤ E + H||ΔP||_op r`. Therefore

`r ≤ [H||ΔP||_op + sqrt((H||ΔP||_op)²+4qE)]/(2q)`.

At `E=0`, this still allows `r≤H||ΔP||_op/q`; exact cancellation does not imply zero coupling when mismatch is allowed. If `H=0`, the usual square-root bound is recovered. If `Q` has a null direction, is indefinite, or `q=0`, this argument gives no universal norm bound; the source difference can vanish along a nonzero direction even with `h=0`. These assumptions must be checked, not inferred from `P_i≻0` alone.

For a canonical scalar sector with `u`-gradient `g=M∇u`, the local drift obeys `|u̇|=|g·φ̇|/M ≤ ||g|| ||φ̇||/M`. Under the additional homogeneous, unscreened canonical-field cosmology assumptions used in R448, `||φ̇||/M ≤ H_0 sqrt(3 Ω_φ(1+w_φ))`; hence the preceding bound on `r` gives the same factor times the drift ceiling. This implication is conditional on the source constraint applying to the same coupling vector that controls the cosmological drift, and on the R448 energy and locality assumptions. It is not a bound for screened, inhomogeneous, multi-field with unmatched couplings, or noncanonical dynamics.

Rescaling caveat: the vector norm, coercivity constant, and operator norm above use the canonical Euclidean field metric. An orthogonal change of canonical basis preserves them. An arbitrary nonorthogonal coordinate rescaling changes the kinetic metric and cannot be made while keeping the same norms or kinetic ceiling. Likewise, `P_i` are fixed transfers: they cannot be rescaled independently to absorb `h` or `g`. Algebraically scaling both `g` and the compensating shared `h` in the T3 witness preserves the zero records, but this is precisely where a stated weak-field validity bound would become necessary.

## Scope

The exact elimination criterion, counterexample, and conditional inequalities are mathematical statements within the displayed finite-dimensional effective model. They do not establish that actual source propagation is represented by known positive matrices, that a source-independent `h` is physically bounded, or that a canonical homogeneous scalar explains any clock or free-fall data. No measurements, simulations, or numerical parameter searches were used.
