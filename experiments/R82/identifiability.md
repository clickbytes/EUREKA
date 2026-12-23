# R82 T05 — Joint clock and free-fall identifiability

## Model and observables

This is conditional on STO TC1–TC2's weak linear scalar model, its DD normalization `k=1`, known source/probe composition charges, and common source geometry. Define `d_q=d_h−d_g`, `α_E=d_g+d_q Q_E`, and `D_E=d_q α_E=X+YQ_E`, where `X=d_qd_g`, `Y=d_q²`. The two source-composition observables `D_1,D_2` give the rank-two affine inverse in R82 T02 when `Q_1≠Q_2`; physically `Y≥0`. This fixes `(X,Y)`, hence `d_q=±√Y`, `d_g=X/d_q` for `Y>0`, with the simultaneous sign ambiguity. At `Y=0`, only `d_q=0` is fixed and `d_g` remains free.

For two probes with known `ΔQ=Q_A−Q_B`, TC1 gives `η=(a_A−a_B)/ā=(g_N/ā)(D_E/k)ΔQ` exactly when `ā=(a_A+a_B)/2` is measured, positive, and `g_N` is calibrated. Thus free fall measures `D_E/k`; it is a consistency check against the two-source `D_E` when k is independently fixed. If k is free, the Jacobian for `(D_E,k)↦D_E/k` has rank one: no single free-fall result separates source charge from kinetic normalization. If `ΔQ=0`, the row vanishes.

Let a clock transition `i` have specified sensitivity `K_i=∂lnν_i/∂ln(v/Λ)` in this model. TC2 gives the source-induced fractional shift `δlnν_i=−K_iD_E U`. For a ratio of two clocks in the same source potential,

`δln(ν_i/ν_j)=−(K_i−K_j)D_E U`.

With known nonzero `ΔK=K_i−K_j`, calibrated U and known source Q, this determines `D_E` and can check the source/free-fall inference. If `ΔK` is unknown, the clock measures only product `ΔK D_E`; its Jacobian in `(ΔK,D_E)` has rank one away from the joint origin and rank zero there. If both sources share a common unknown geometry factor `s` so `U=s U_cal`, clocks identify `sΔK D_E`; free fall can still identify `D_E/k` if its acceleration calibration and composition contrast are available, but cannot separately determine `s` or `ΔK`. A zero `ΔK`, zero source response `D_E`, or zero U yields no clock ratio signal.

R78's optical share `f` is separately inferred from its stipulated metric/lensing split. The universal TC6 map relates f to d_g² only in the pure universal-coupling special case; no general composition-dependent mapping equates f with `d_q` or `D_E`; treating it as a scalar-charge measurement would add an unprovided model link. Therefore even perfect optical data do not lift the sign ambiguity or identify an unknown clock sensitivity in this model. Likewise a common change of all clock units cancels in a frequency ratio.

## Rank control

The source-composition map is `[[1,Q_1],[1,Q_2]](X,Y)^T=(D_1,D_2)^T`, determinant `Q_2−Q_1`. For DD normalization, the clock row in coordinates `(X,Y,ΔK)` is `−U(ΔK,ΔK Q_E,D_E)`. Its first two entries can be eliminated against two distinct calibrated composition rows, leaving `(0,0,−U D_E)`. A clock alone measures the product `ΔK D_E`. The exact product map has a one-dimensional rescaling null family `(D_E,ΔK)→(cD_E,ΔK/c)` for nonzero c. The check script verifies the rank and a finite rescaling witness, as well as consistent/degenerate exact values.

## Scope

The source formulas are from pinned STO `proofs/trace_coupling.py` TC1–TC2 and Objectivity S2/S3; optical-share context is R78/E8b. Screening, nonlinear field response, electromagnetic coupling, source geometry changes, and transition-specific sensitivities beyond an explicitly supplied K are not inferred. No current empirical fit is performed.

Coordinator review corrected the missing calibrated mean-acceleration factor in the draft T05 free-fall row and replaced its control with explicit distinct probe accelerations. TC6 universal optical special case is now explicitly retained.

**R206/F05 amendment.** The expressions in this note assume DD normalization for the clock. With an arbitrary fixed kinetic coefficient k > 0, divide the scalar-induced log shifts and the clock row by k. The [review](../R206/F05.md) restores this factor and the joint-zero rank exception omitted at f852b4d. Without independent normalization, calibrated clock and acceleration contrasts constrain the same scaled charge product.
