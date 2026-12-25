# R357 · What three gas readings determine

[Plan](PLAN.md) · [Exact controls](check.py) · E-312 · conditional E1. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4 via [R308](../R308/NOTES.md). Use [R355](../R355/NOTES.md) with known bulk speed, a single massive species, a simultaneous homogeneous census and finite first energy moment. Stress below is kinetic only.

## F01 · Number

A complete lab count in volume V gives n*=N_lab/(ΓV) by F03 of R355. For a stationary moving box the simultaneous lab volume is V*/Γ, so N=n*V*. Recover A=ΓR. At zero count no normalized rate exists.

## F02 · Energy

The gas rest energy density is e*=n*mc²G with G=⟨g⟩*. Compute G from measured particle energies via g=Γ(ε−βcp_x)/(mc²), weighting each lab entry by 1/(1+βq) to undo census bias. If only a lab mean energy is available, expanding F01 and F03 of R355 gives e_lab=Γ²(e*+β²P_xx*) since ⟨gq⟩*=0 is required here in addition to zero number flow. For isotropic gas P_xx*=n*mc²(G−A)/3 by F03 below, hence

    G = [e_lab/(Γ² n*mc²)+β² A/3]/(1+β²/3).

A number rest frame alone need not cancel energy flow. With heat flux add 2β n*mc²⟨gq⟩* inside the parentheses for e_lab. At β=0 direct energy counting suffices.

## F03 · Scalar pressure

Use P_ij*=n* m⟨g u_i u_j⟩*. Summing over axes and using g u²/c²=g−1/g gives P=tr(P_ij*)/3=(e*−n*mc²A)/3. Both terms have units J/m³. Conversely A=(e*−3P)/(n*mc²). Cauchy yields GA≥1, with equality only on one energy shell. For cold matter G=A=1 and P=0. At G→∞ the ratio P/e*→1/3 since A≤1. This relation does not determine the energy from number and rate alone.

## F04 · Anisotropy

Place equal fractions at opposite momenta on x with fixed g>1. Rotating both to y leaves N,G,A,P unchanged while P_xx* falls from 3P to zero. This also defeats the isotropic energy inversion at nonzero boost. A resolved stress measurement distinguishes the preparations.

## F05 · Missing tails

For g=1,2,3,6 take isotropic shell populations (2,0,10,0)/12 or (0,10,0,2)/12. The difference is proportional to (1,−5,5,−1), orthogonal to each of 1,g,1/g. Both give G=8/3, A=4/9, P/(n*mc²)=20/27, yet only the second contains particles above 3mc². Cold equality in F03 excludes such ambiguity. No Maxwell–Jüttner weight or temperature follows from these moments. [R358](../R358/NOTES.md) considers missing bulk information.
