# R207 · Independent F03 review

[The partial audit](F03.md) passes for P038/F01–F04. The coupled trace determinant is κF+6κξ²φ². At F=0 this equals 6ξ while the reduced tensor still has to vanish. The traceless Hessian test is consistent with the separate null-gradient obstruction in [F02](F02.md). Commuting the derivative improvement produces minus the Ricci contraction. Adding the divergence of the Einstein-tensor term leaves −ξRφ times the gradient, as required for the full scalar equation.

For mean 2, the corrected grid mixture at 16/9 and 4 has upper-node weight (2−16/9)/(4−16/9)=1/10. The negative reciprocal average is −(9/10)(9/25)−1/50=−43/125. At mean 21/10 the upper-node weight becomes 29/200, giving −421/1250. The grid upper bound assumes arbitrary positive energy weights on its allowed spectral support. At the lower mean 19/10, the extreme-node lower trace is −31/50. These bounds require the stated removal of cross terms.

For a fixed ball the surface term is outward-positive 3pV on a uniform pressure cut, so subtracting that flux gives E−3pV. The supporting shell cancels this spatial stress only in the complete static system. Its energy remains in the total. The detector and noise claims of P038/F05 are outside this review. Replayed `.venv/bin/python -B experiments/R207/F03.py` successfully.
