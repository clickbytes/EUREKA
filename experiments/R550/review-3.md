# R550 independent correction audit · session 75

## Scope and replay

Reviewed the final AU3 amendment in `NOTES.md`, including the R552 finite expanding example where relevant to the requested cross-check. Replayed exactly the four authorized local controls with `.venv/bin/python -B`: `experiments/R550/check.py`, `experiments/R552/check.py`, `experiments/R555/check.py`, and `experiments/R563/check.py`. All exited 0. R550 printed its exact inverse-row values, radii, and `49/1496` combined bound; R552 printed the physical expanding alias; R555 printed the fixed-phase continuous gate and exact two-point determinant; R563 printed the fifth contrast rows and arithmetic controls. No simulation or external input was used.

## R550 operator contraction

The AU3 feedback argument is valid with the stated fixed normalized offset column. From `Y=b 1+(C0,+ + Δ)p+e` and `L` equal to the last three rows of `C0⁻¹`, `hat p=LY=p+LΔp+Le`; hence `v=|p-hat p|≤d+B|p|`, with `B=|L|U` entrywise and `d_i≥|(Le)_i|`. Substitution of `|p|≤|hat p|+v` gives the displayed inequality. If `Bw≤q w` for positive `w` and `q<1`, the weighted sup norm yields the claimed enclosure and a convergent nonnegative Neumann inverse. The same domination rules out a nonzero null vector of the uncertain full response.

For the witness, `U_ij=1/(3000π²)` gives row sums `(1/1500,13/8000,1/375)`; the maximum is `1/375`. With `d_i<3/100`, the scalar envelope is `(3/100+1/375)/(1−1/375)=49/1496<1/24`. The coefficient tuple is dimensionless, as are `C`, `U`, `B`, `d`, and the bound. The shared reading bias is annihilated because `L1=0`. One wording correction is useful: write `d_i≥|ℓ_i e|` (or define it as the supremum over the declared error set), since an upper budget is not generally an equality. Also state that `Δ` and `U` are dimensionless response perturbations; this is implicit in this normalized model.

No mandatory sign or contraction correction found. The upper enclosure is conservative and componentwise; the displayed strict `d_i<3/100` is the appropriate input to the strict final bound. It must not be read as a joint-attainability claim.

## R552 expanding rows and redundancy

In dimensionless phase `s=ωt`, each normalized gate has `V_i=s_i²+h²/3` and the response row `(V_i,1,g cos(2s_i),g sin(2s_i))`. The first three centers `π,π/2,π/4` give three independent rows (the checker verifies rank three); the fourth repeats the first exposure exactly, so the four-row matrix remains rank three and the fourth channel is genuinely redundant. The checked null relation is `-V_i+k_N+g(c_N cos2s_i+e_N sin2s_i)=0`, with the sign as printed. Thus `N` contributes `V_i`; subtracting `N/μ` from the lift requires adding `1/μ` to the offset, matching `b'=b+1/μ`. The revised lift has eigenvalues `0` and `2√(c_N²+e_N²)/μ>0`, so it is positive semidefinite and rank one. This exact alias is internally consistent.

Unit clarification: the gate density `s²/(2hV_i)` is a density with respect to dimensionless `ds`. In proper time its density is `ω³t²/(2hV_i)`, with units `time⁻¹`; `V_i,g,k,c,e,b` are dimensionless. The notes should include this conversion to avoid mistaking a dimensionless-phase density for a physical-time density. Keep the cosine branch conditional on the stated positive local interval; regularity at the origin would remove it. No mandatory sign/rank correction found.

## Remaining corrections

1. In R550 AU3, change the informal `d_i=...` budget phrasing to an explicit upper-bound definition, and name the dimensionless operator-error units.
2. In R552's expanding example, state the proper-time density conversion above. The sign of the offset compensation is correct as written.
3. Keep the R552 finite example described as a singular-design alias, not a claim about a regular-origin admissible field; that scope caveat is already present.

Reproduction commands (all status 0): the four commands listed above. Scope is exact symbolic arithmetic and the stated premises only.
