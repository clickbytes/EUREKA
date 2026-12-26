# R510 · Can shared theory errors supply the required correlation?

E-467 · EUREKA · 2026-12-26. Analytical follow-up after E-465/466, informed by R498 errors. Same boundaries, units, exclusions and endpoints as [first plan](PLAN.md). Additional source at same base, R498/results.json c986eca7d110bfafe984407c70cfdaa249b9446029446ed5efd398f21ac9a827 and R498/report.py. The rounded helium error in prose differs from the stored one. Use the latter and reconstruct it.

H1 audit variance components → H2 bound total correlation by Cauchy with independent observations → H3 separate independent helium floor and known signed density response from unknown components → H4 classify all high endpoints at 95 percent for all, some or no compatible correlations → H5 repeat with a potentially shared floor. Use the R509 marginal conventions including mixed rate sets. Standard responses held fixed. No invented NACRE signs, no new data, no network runs, no physical covariance estimate.

Check sharpness within an abstract vector model, positive variance remainders, zero and aligned limits, exact interval intersections, independent review. Fail a robust endpoint conclusion if an admissible correlation flips it. Stop at 256 points under both assumptions, python -B experiments/R510/bounds.py, stdlib, variance reconstruction tolerance 1e-14 absolute.
