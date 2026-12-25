# R371 · Independent check of the time eigenvector

E-326 · 2026-12-25 UTC. The R369 worker read [the note](NOTES.md) and [plan](PLAN.md) at 02:41:32 and ran `.venv/bin/python -B experiments/R371/check.py` at 02:41:45. Passed. The extra skew-ray check below passed twice, including the rerun at 02:41:53 after a separate [R375](../R375/review.md) comparison failure.

**Direct construction for two rays.** Let D=−k·q>0 for distinct directions, and T=A k⊗k+B q⊗q with A,B>0. Put w=√A k+√B q. Then w²=−2√(AB)D, and contraction gives T·w=−√(AB)D w. The normalized w is the required future time axis. With A=9, B=4 in J/m³, k=(1,1,0,0), q=(1,3/5,4/5,0), D=2/5, the norm squared is −24/5 J/m³ and the minimum energy density is 12/5 J/m³. The axis remains timelike as long as D>0. At D=0 the normalization fails exactly where all photons are codirected.

**General proof check.** Along any unit-speed hyperbolic geodesic u(t) the second derivative of e is 2e+2T(u′,u′)>0 whenever a beam is present. This gives another uniqueness proof and cannot give existence by itself, as the single-ray example shows. For two distinct directions the angular sum in F03 is positive on the compact sphere and bounded away from zero. The radial lower bound then ensures existence. Signs in j match T·u=−eu at stationarity. Vanishing trace requires the mixed tensor. With a time orientation fixed, rest-space eigenspace rotations and reflections account for the surviving stabilizer. If time reversal is admitted the time ray also changes orientation.

**Verdict.** Conditional pass. Aligning an observer to the radiation energy frame requires stress data or equivalent observables. The frame itself supplies no calibration of a material clock. No formula correction required.
