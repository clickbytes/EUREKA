# R179 · Which durations survive a fixed laboratory energy?

2026-12-23 · coordinator · Atlas 10. STO 27f8d868ed16cc121bd908dd641cb5859611d6a4. Visible design controls.
A03/A04/A08. Base b1c2f12. [STO duration P1–P3](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/proofs/duration.py), R178/F03–05, E-020 and E-039–040. Compare fixed energy to fixed momentum P071/F03 only to distinguish preparation.

Timelike point trace only, no apparatus. Three-dimensional flat laboratory. T>0 seconds and E=γmc²>0 joules are prescribed, E constant on every segment. Permit finitely many instantaneous changes of direction, mass or speed consistent with E, continuous position and no impulse contribution in this assigned point term. No isolated probe dynamics inferred. Let X=mc²/E lie in [a,b] with 0<a≤b≤1. Set q=I/(ET), r=τ/T, d=|R|/(cT) for net displacement R.

1. F01 derive the first and second lab-time moments from R178. Check positivity and units. Resolve constant mass and consistency.
2. F02 derive sharp r bounds without specified displacement. Realize all intermediate values with few support masses, handle collapsed bands and boundary q.
3. F03 independently derive the greatest mean speed compatible with q and r, including atoms at rest. Test a quadratic majorant of sqrt(1−X²) on [a,b] tight at a and one interior contact. Distinguish Jensen's bound using only q from the joint problem.
4. F04 impose displacement d. Derive an exact criterion and invert for the sharp interval of r if possible, respecting equality and rejecting spurious roots. Construct finite histories with each allowed displacement direction.
5. F05 challenge uniqueness under the extra constraints. Check equal energy, T, I, displacement in two histories with fractions 5/7 constant versus 1/7 and 1 for equal times. Explicitly find a displacement cutting off part but not all of the original r interval, or prove an obstruction.

Bounds must hold for every admissible profile, with exact witnesses. Do not equate constant E with constant mass or a physical transition gap. Next compare the extended body and its supporting stresses.

One analytical batch. F01 → (F02,F03 independently) → F04 → F05. Separate hand reviewer. Stop per target at proof, counterexample or scoped obstruction. Preserve failures and amendments. No simulation, fit, experimental or novelty claim. Exact symbolic tolerance zero. Replay .venv/bin/python experiments/R179/check.py, .venv/bin/python experiments/B02/check.py and .venv/bin/python tools/check.py --analytical --pins.
