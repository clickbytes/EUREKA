# R205 · Independent review of lattice and mass-scale inverses

**F01 conditional pass.** Checked [the central-branch proof](F01.md) and [P026 sheet](../../papers/P026/final-equations.tex). The two partial derivatives of the dispersion give $D^2+v^2\sec^2\theta=1$. At positive $D$ and nonzero speed, the sign of $\tan k$ is the sign of the measured velocity. With $v^2+D^2<1$ this gives one admissible gap and central momentum. The equality boundary would require a vanishing gap or a degeneracy. At $v=0,D=1$, every allowed gap survives. For the supplied example $\sin\omega=20/\sqrt{481}$, giving $|v|=3/5$, $D=12/25$ and the negative inferred continuum share. Rationalizing $1-D_j=t u_j/(1+D_j)$ confirms the sign of the log derivative of the positive-deficit ratio for $u_1<u_2$. Uniform species calibration is essential.

For the distinct unwrapped model $H_{mm}=P^2/H^3$, $H_{km}=-mPP'/H^3$, $H_{kk}=m^2P'^2/H^3+PP''/H$. Their determinant is $P^3P''/H^4$. Its vanishing alone cannot give sufficiency when $P$ is a nonzero constant. The same zero velocity then allows different $m/H$. The revised restriction on an invertible slope addresses this case.

**F03 conditional pass.** Checked [the scale proof](F03.md) and [P028 sheet](../../papers/P028/final-equations.tex). The inversion denominator on the image equals $-J/(a_B+b_Bx)$, so it never vanishes for nonzero determinant. The positive-scale domain excludes finite limiting endpoints. At zero determinant nonzero nonnegative coefficient pairs force proportionality. In the gap example the change of the upper mass minus the change of the lower one is $8/5-1/5=7/5$ per unit of the varying scale. Transition sensitivity need not lie between whole-state fractions.

For static prescribed mass the conserved quantity $m\gamma c^2$ gives $v(m'\gamma+m\gamma^3a/c^2)=0$. This recovers the force away from rest, while the Euler–Lagrange equation in the proof is needed at rest. Unequal speeds prevent cancellation of the common scale gradient. Positive setting-dependent differential gain leaves the two-setting inverse undetermined unless its relative change is independently fixed.

Both exact controls passed at a0d7f0b with the R205 working files.

~~~sh
.venv/bin/python -B experiments/R205/F01.py
.venv/bin/python -B experiments/R205/F03.py
~~~
