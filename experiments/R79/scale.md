# R79/T03–T04 · Geometry and scale comparison

Coordinator branch after reassignment. Frozen plan e32a7d6.
Pinned mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
claims/C-0004.md, C-0005.md and analysis/scales.py.
Pinned SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322,
docs/iterations/iter-114-report.md. C-0004 is a computed reformulation;
C-0005 is a historical reported relation, not a new fit here.

For a Newtonian infinite sheet with areal density Sigma, Gauss's law
gives equal flux on both faces, 2gA=4pi G Sigma A, so
g=2pi G Sigma. For a spherical source, the average projected surface
density inside radius r is defined as M/(pi r²), and g=GM/r²=pi G Sigma.
Thus the same acceleration maps to a surface-density scale differing
by a factor two under these stated conventions. The source's
gdag/(2pi G) is a sheet scale. Its crossing acceleration is separately
(ln 2)² gdag, so the sheet surface scale at crossing is smaller by
(ln 2)². A measured scalar acceleration alone does not determine geometry.

For the pinned source historical H0=67.4 km/s/Mpc held fixed,
R=gdag/(c H0), its variations under changes in gdag are exactly
DeltaR=Delta gdag/(c H0). Use quoted historical random and systematic
accelerations separately, no assertion that they are independent.
The relative error terms are 1/60 and 1/5 respectively. The ratio
is approximately .183, differing from 1/(2pi). SEED iteration 114
used a formula-search null with source uncertainty and reported
corrected p=.860 for this candidate scale combination. That negative
screen remains a negative result; no new fit or significance test
is performed. Source constants and exact resulting numerical values
are printed in scale_check.py.
