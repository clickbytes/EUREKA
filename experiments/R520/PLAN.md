# R520 · Is channel projection sufficient for a common linear drift?

E-477 · 2026-12-26 · EUREKA session 74, block 1. R514 first draft fea6156 and R513 at 1e06094 known. L4 appears to transfer a sharp arbitrary-nuisance result into the more restrictive shared-slope model. Candidate interval argument inspected. No blind or novelty claim.

For two synchronized dimensionless readings at −T,0,T, unknown per-channel offsets, fixed known response k, nonzero or zero drift direction b, fixed positive harmonic amplitude, freely fitted common slope in either hypothesis and equal per-component closed error intervals, derive an exact separation test. R1 eliminate offsets for a fixed phase → R2 express slope feasibility by interval intersection in both channels → R3 handle b=0 or one zero component and parallel responses → R4 exhibit a strict counterexample to projected sharpness or prove it → R5 quantify the short-spacing limit and attainable phase, compare with R513 and R514. Check positive and negative response signs, common gain scaling, touching, aliases, fixed amplitude and zero. Distinguish a projected sufficient condition from optimal use of raw readings.

Python 3.12.16 with SymPy, python -B experiments/R520/check.py. No simulation or numerical phase search. Independent review. Stop at the five targets with a proof or bounded obstruction.
