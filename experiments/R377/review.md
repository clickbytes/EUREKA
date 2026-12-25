# R377 · Independent drift audit

2026-12-25 02:45:20 UTC · E-332. Reviewed [plan](PLAN.md), [notes](NOTES.md) and replayed `.venv/bin/python -B experiments/R377/check.py` from the root. PASS R377 interval slopes, irregular interpolation, both sharp endpoints, free drift.

**F01–F03.** With tagged B event as local variable, dt_emit/dt=1−b and dt_receive/dt=1+b give X/Y=h′²/(1−b²). The positive square root picks the stated log signal. To eliminate offset and slope, coefficients must annihilate the columns 1 and t. Normalize the middle coefficient to one. The two outer coefficients then solve a 2×2 system with determinant L+R. At (0,1,3) they are −2/3 and −1/3. With the three stated exponentiated values one gets (15/2)/(2²×54)^(1/3)=5/4. The equal-weight ratio squared is 25/48<1, reversing the sign. Clock readings inside logarithms are ratios in matched units. Simultaneous gain scaling in a re-expression of the instrument cannot create the contrast.

**F04.** Set t₀=0 locally. The functional on g is the negative integral of g″ against a nonnegative tent function. On [−L,0] the weight is R(t+L)/(L+R), on [0,R] it is L(R−t)/(L+R). Integration by parts cancels the middle slopes and reproduces g(0) minus the weighted endpoints. Its area is LR/2 s². Constant curvature attains the claimed extremum with sign opposite the curvature. For L=1 s, R=2 s the curvature allowance is 1/10. Independent rate uncertainties add 2/100, yielding 3/25. Common sign-correlated readout offsets instead cancel under the unit-sum weights. Thus the sharpness statement is tied to the specified error set.

**F05.** Polynomial interpolation gives a smooth gain in the prespecified reference time. With discrete distinct samples and no derivative bound, exponentiation supplies a positive detector multiplier for any response table. The calculation does not address gain affine in the drifting instrument's own elapsed counts. The derivative experiment assumes a synchronized turnaround and a stable A reference. Finite pulse widths and acceleration memory remain genuine missing premises for laboratory transfer.

Conditional pass. No equation correction requested.
